#!/usr/bin/env python3
"""Export selected Lingua v1 specification assets from one Git commit."""

import argparse
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import posixpath
import subprocess
import tempfile
from zipfile import ZipFile

import yaml

LANGUAGE = "language/versions/v1.yaml"
SOFTWARE = "Ont.Software.v1"
SOFTWARE_MANIFEST = "ontology/software/versions/v1.yaml"
PROFILES = ("human", "wire")
ROOT = Path(__file__).resolve().parents[1]


def json_bytes(value):
    return (json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode("utf-8")


def checked_path(path):
    parts = PurePosixPath(path).parts
    if not parts or parts[0] == "/" or ".." in parts or "\\" in path or ":" in path:
        raise ValueError(f"invalid specification path: {path}")
    return PurePosixPath(path).as_posix()


def relative_to_manifest(manifest, path):
    return checked_path(posixpath.normpath(posixpath.join(posixpath.dirname(manifest), path)))


def read_yaml(files, path):
    return yaml.safe_load(files[checked_path(path)])


def domain_closure(requested, domains):
    ordered, visiting, visited = [], set(), {SOFTWARE}

    def visit(ontology_id):
        if ontology_id in visiting:
            raise ValueError(f"ontology dependency cycle: {ontology_id}")
        if ontology_id in visited:
            return
        if ontology_id not in domains:
            raise ValueError(f"unknown ontology version: {ontology_id}")
        visiting.add(ontology_id)
        for dependency in sorted(domains[ontology_id][1]["dependencies"]):
            visit(dependency)
        visiting.remove(ontology_id)
        visited.add(ontology_id)
        ordered.append(ontology_id)

    for ontology_id in sorted(requested):
        visit(ontology_id)
    return ordered


def concept_paths(files, directory):
    matches = sorted(path for path in files if path.startswith(directory + "/") and path.endswith(".yaml"))
    if not matches:
        raise ValueError(f"no concept files found: {directory}")
    return matches


def validate_lexicons(files, paths, ontology_ids, profile):
    tokens = {}
    for path, ontology_id in zip(paths, ontology_ids, strict=True):
        mapping = read_yaml(files, path)
        if mapping["profile"] != profile or mapping["ontology"] != ontology_id:
            raise ValueError(f"lexicon registration mismatch: {path}")
        for entry in mapping["mappings"]:
            token = entry["token"]
            if token in tokens:
                raise ValueError(f"duplicate {profile} token {token!r} in {tokens[token]} and {path}")
            tokens[token] = path


def build_export(files, revision, requested=None, profiles=PROFILES):
    language = read_yaml(files, LANGUAGE)
    if (language["id"], language["grammar"], language["ontology"], language["errors"]) != (
        "Lingua.v1", "Gram.v1", SOFTWARE, "Err.v1"
    ):
        raise ValueError("unsupported language or component version")
    if read_yaml(files, SOFTWARE_MANIFEST)["id"] != SOFTWARE:
        raise ValueError("unexpected Software ontology version")
    profiles = tuple(sorted(set(profiles)))
    if not profiles or set(profiles) - set(PROFILES):
        raise ValueError("select at least one registered profile")

    domains = {}
    for path in language["domainOntologies"]:
        domain = read_yaml(files, path)
        ontology_id = domain["id"]
        if ontology_id == SOFTWARE or ontology_id in domains:
            raise ValueError(f"duplicate ontology registration: {ontology_id}")
        domains[ontology_id] = path, domain
    if domains.keys() != language["domainLexicons"].keys():
        raise ValueError("ontology and lexicon registrations do not match")

    selected = domain_closure(domains if requested is None else requested, domains)
    paths = {
        "LICENSE", "grammar/versions/v1.ebnf", "errors/versions/v1.yaml", SOFTWARE_MANIFEST,
        "ontology/software/containment/v1.yaml", "ontology/software/workflow/v1.yaml",
        *concept_paths(files, "ontology/software/concepts"),
    }
    for ontology_id in selected:
        path, domain = domains[ontology_id]
        paths.add(path)
        paths.add(relative_to_manifest(path, domain["rules"]))
        paths.update(concept_paths(files, relative_to_manifest(path, domain["concepts"])))

    language["domainOntologies"] = [domains[ontology_id][0] for ontology_id in selected]
    language["domainLexicons"] = {
        ontology_id: {profile: language["domainLexicons"][ontology_id][profile] for profile in profiles}
        for ontology_id in selected
    }
    language["lexicons"] = []
    for profile in profiles:
        base = f"lexicons/{profile}/v1.yaml"
        version_id = f"Lex.{profile.title()}.v1"
        if read_yaml(files, base)["id"] != version_id:
            raise ValueError(f"unexpected baseline lexicon version: {base}")
        language["lexicons"].append(version_id)
        layer_paths = [base, *(language["domainLexicons"][ontology_id][profile] for ontology_id in selected)]
        validate_lexicons(files, layer_paths, [SOFTWARE, *selected], profile)
        paths.update(layer_paths)
    language["defaultLexicon"] = "Lex.Wire.v1" if "wire" in profiles else "Lex.Human.v1"
    result = {path: files[path] for path in sorted(paths)}
    result[LANGUAGE] = json_bytes(language)
    result["export-manifest.json"] = json_bytes({
        "schemaVersion": 1,
        "language": language["id"],
        "sourceRevision": revision,
        "ontologies": [SOFTWARE, *selected],
        "profiles": profiles,
        "files": {path: hashlib.sha256(content).hexdigest() for path, content in result.items()},
    })
    return result


def git_snapshot(root, revision):
    commit = subprocess.check_output(
        ["git", "rev-parse", "--verify", "--end-of-options", f"{revision}^{{commit}}"], cwd=root
    ).decode("ascii").strip()
    archive = subprocess.check_output(["git", "archive", "--format=zip", commit], cwd=root)
    with ZipFile(io.BytesIO(archive)) as entries:
        files = {checked_path(item.filename): entries.read(item) for item in entries.infolist() if not item.is_dir()}
    return files, commit


def write_export(target, files):
    target = target.absolute()
    if target.exists():
        raise ValueError("export destination already exists")
    with tempfile.TemporaryDirectory(prefix=".lingua-export-", dir=target.parent) as temporary:
        staging = Path(temporary) / "export"
        for path, content in files.items():
            destination = staging / checked_path(path)
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_bytes(content)
        staging.rename(target)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="new directory inside an existing parent")
    parser.add_argument("--revision", default="HEAD", help="Git commit to export")
    parser.add_argument("--ontology", action="append", help="exact ontology ID, repeat to select multiple")
    parser.add_argument("--profile", choices=PROFILES, action="append", help="repeat to select both profiles")
    args = parser.parse_args()
    try:
        files, commit = git_snapshot(ROOT, args.revision)
        write_export(args.output, build_export(files, commit, args.ontology, args.profile or PROFILES))
    except (OSError, ValueError, KeyError, yaml.YAMLError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"{parser.prog}: {error}\n")


if __name__ == "__main__":
    main()
