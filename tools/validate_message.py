#!/usr/bin/env python3
"""Validate Lingua messages against an exported specification."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import sys

import yaml

from lingua_grammar import load_profiles, load_yaml, parse_message

WARNING = ("Steps 5-7 were not evaluated: no artifact context "
           "loaded (semantic-validation.md steps 5-7).")
LIFECYCLES = {"work.task": "taskLifecycle", "work.attempt": "attemptLifecycle"}


class Specification:
    """Verify the export before loading the selected profiles."""

    def __init__(self, root):
        root = Path(root).resolve()
        manifest = json.loads((root / "export-manifest.json").read_bytes())
        if manifest["schemaVersion"] != 1 or manifest["language"] != "Lingua.v1":
            raise ValueError("unsupported export version")
        self.revision = manifest["sourceRevision"]
        files = manifest["files"]
        actual = {path.relative_to(root).as_posix() for path in root.rglob("*") if path.is_file()}
        if actual != set(files) | {"export-manifest.json"}:
            raise ValueError("export file inventory does not match its manifest")
        for path, digest in sorted(files.items()):
            source = root / path
            if not source.resolve().is_relative_to(root) or sha256(source.read_bytes()).hexdigest() != digest:
                raise ValueError(f"export digest does not match: {path}")
        self.profiles = load_profiles(root)
        if set(self.profiles) != set(manifest["profiles"]):
            raise ValueError("export profile selection does not match its manifest")
        self.workflow = load_yaml("ontology/software/workflow/v1.yaml", root)


def lifecycle_errors(ast, profile, workflow):
    if ast["kind"] != "declaration" or ast["body"]["kind"] != "state":
        return []
    body = ast["body"]
    token = body["reference"].rsplit("/", 1)[-1].split("#", 1)[0]
    lifecycle = LIFECYCLES.get(profile.concept_of(token))
    if lifecycle is None:
        return []
    result = body["result"]
    state_name = profile.concept_names.get(profile.concept_of(result))
    if state_name in workflow[lifecycle]:
        return []
    return [{
        "code": "E501",
        "message": f"The state {result!r} is not a state of the {lifecycle} lifecycle that applies to {token!r}.",
        "position": body["result_position"],
    }]


def validate_message(text, profile_name, spec, context_resolver=None):
    profile = spec.profiles.get(profile_name)
    if profile is None:
        return {"ok": False, "errors": [{
            "code": "E101", "message": f"Profile {profile_name!r} is unavailable in this export.", "position": 0,
        }], "warnings": []}
    ast, errors = parse_message(text, profile)
    if not errors:
        errors = lifecycle_errors(ast, profile, spec.workflow)
    warnings = []
    if not errors:
        if context_resolver is None:
            warnings.append(WARNING)
        else:
            errors = list(context_resolver(ast))
    return {"ok": not errors, "errors": errors, "warnings": warnings}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--spec", required=True, type=Path)
    parser.add_argument("--profile", choices=("wire", "human"), default="wire")
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--message")
    source.add_argument("--input", type=Path)
    args = parser.parse_args()
    try:
        spec = Specification(args.spec)
        messages = ([args.message] if args.message is not None else
                    [line.strip() for line in args.input.read_text(encoding="utf-8").splitlines() if line.strip()])
    except (OSError, KeyError, ValueError, yaml.YAMLError) as error:
        parser.exit(2, f"Spec integrity or input error: {error}\n")
    success = True
    for message in messages:
        report = validate_message(message, args.profile, spec)
        print(json.dumps(report, sort_keys=True, ensure_ascii=True))
        success = success and report["ok"]
    return 0 if success else 1


if __name__ == "__main__":
    sys.exit(main())
