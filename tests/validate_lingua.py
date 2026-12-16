#!/usr/bin/env python3
"""Structural validator for the Lingua v1 specification package.

Run from the repository root:

    uv run --with pyyaml python tests/validate_lingua.py

Exits 0 when every check passes; exits 1 and lists failures otherwise.
"""
import glob
import os
import re
import sys
from collections import Counter

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

MANIFEST_HEADER = "vc.Lingua repository manifest (Lingua v1 specification package)"
RESERVED_WIRE = {"true", "false", "yes", "no", "on", "off"}
GRAMMAR_PROVIDED = {"SUBJECT", "ACTION", "STATE", "RELATION",
                    "CONSTRAINT-TOKEN", "TASK-TOKEN", "TOKEN", "STRING-CHAR"}

errors = []
checks = 0


def check(cond, msg):
    global checks
    checks += 1
    if not cond:
        errors.append(msg)


def load(path):
    with open(path, encoding="utf-8") as fh:
        return yaml.safe_load(fh)


# 1. Language manifest
man = load("language/versions/v1.yaml")
check(man.get("id") == "Lingua.v1", "manifest id is not Lingua.v1")
check(man.get("lexicons") == ["Lex.Human.v1", "Lex.Wire.v1"],
      f"manifest lexicon list is {man.get('lexicons')}")
check(man.get("defaultLexicon") == "Lex.Wire.v1",
      f"default lexicon is {man.get('defaultLexicon')}")
for path, key in [("grammar/versions/v1.ebnf", "grammar"),
                  ("ontology/software/versions/v1.yaml", "ontology"),
                  ("errors/versions/v1.yaml", "errors")]:
    check(os.path.isfile(path), f"{key} component file missing: {path}")

# 2. Lexicon directory set
lex_dirs = sorted(os.listdir("lexicons"))
check(lex_dirs == ["human", "wire"], f"lexicons directory contains {lex_dirs}")

# 3. Ontology concepts
concept_files = sorted(glob.glob("ontology/software/concepts/*.yaml"))
check(bool(concept_files), "no concept files found")
ids, names = [], []
for path in concept_files:
    data = load(path)
    for concept in data["concepts"]:
        ids.append(concept["id"])
        names.append(concept["name"])
        check("compact" not in concept, f"lexicon residue in concept {concept['id']}")
        check(set(concept) <= {"id", "name", "description", "direction"},
              f"unexpected keys in concept {concept['id']}")
check(len(set(ids)) == len(ids), "duplicate concept identifiers")
dup_names = [n for n, c in Counter(names).items() if c > 1]
check(not dup_names, f"duplicate concept names: {dup_names}")
concept_set = set(ids)

# 4. Lexicons
def check_lexicon(path, lex_id, profile, ontology, expected_concepts):
    lex = load(path)
    check(lex.get("id") == lex_id, f"{path}: id is {lex.get('id')}")
    check(lex.get("profile") == profile, f"{path}: profile is {lex.get('profile')}")
    check(lex.get("language") == "Lingua.v1", f"{path}: language mismatch")
    check(lex.get("ontology") == ontology, f"{path}: ontology mismatch")
    mappings = lex.get("mappings", [])
    tokens = [m["token"] for m in mappings]
    check(all(isinstance(t, str) for t in tokens),
          f"{path}: a token is not a string (YAML coercion)")
    mapped = [m["concept"] for m in mappings]
    check(len(mapped) == len(expected_concepts),
          f"{path}: {len(mapped)} mappings for {len(expected_concepts)} concepts")
    check(set(mapped) == expected_concepts, f"{path}: mapping and ontology concept sets differ")
    dups = [t for t, c in Counter(tokens).items() if c > 1]
    check(not dups, f"{path}: duplicate tokens {dups}")
    for t in tokens:
        check(token_allowed(profile, str(t)), f"{path}: token shape violation {t!r}")
    return lex


TOKEN_PATTERNS = {"human": r"[A-Z][A-Za-z]+", "wire": r"[a-z][a-z0-9]{1,3}"}


def token_allowed(profile, token):
    if not re.fullmatch(TOKEN_PATTERNS[profile], token):
        return False
    return profile != "wire" or (
        token not in RESERVED_WIRE and not re.fullmatch(r"v\d[a-z0-9]*", token)
    )


base_lexicons = {}
for profile in TOKEN_PATTERNS:
    base_lexicons[profile] = check_lexicon(
        f"lexicons/{profile}/v1.yaml", f"Lex.{profile.title()}.v1", profile,
        man["ontology"], concept_set
    )

# 4b. Component status coherence (docs/versioning.md: component status)
STATUS_VALUES = {"draft", "frozen"}
manifest_status = load("language/versions/v1.yaml").get("status")
check(manifest_status in STATUS_VALUES,
      f"language manifest: status {manifest_status!r} is not one of {sorted(STATUS_VALUES)}")
for path in ["ontology/software/versions/v1.yaml", "errors/versions/v1.yaml"]:
    st = load(path).get("status")
    check(st in STATUS_VALUES, f"{path}: status {st!r} is not one of {sorted(STATUS_VALUES)}")
# The language manifest and both lexicons must agree; a mixed state fails.
for path in ["lexicons/human/v1.yaml", "lexicons/wire/v1.yaml"]:
    st = load(path).get("status")
    check(st in STATUS_VALUES, f"{path}: status {st!r} is not one of {sorted(STATUS_VALUES)}")
    check(st == manifest_status,
          f"{path}: status {st!r} does not agree with the language manifest status {manifest_status!r}")


# 4c. Registered industry ontologies
domain_concepts = {}
for manifest_path in man.get("domainOntologies", []):
    spec = load(manifest_path)
    ontology = spec["id"]
    check(ontology != man["ontology"] and ontology not in domain_concepts,
          f"{manifest_path}: duplicate ontology ID {ontology}")
    check(spec.get("status") in STATUS_VALUES, f"{ontology}: invalid status")
    check(isinstance(spec.get("scope"), str) and bool(spec["scope"].strip()),
          f"{ontology}: missing scope")
    dependencies = spec["dependencies"]
    check(len(set(dependencies)) == len(dependencies),
          f"{ontology}: duplicate dependencies")
    check(ontology not in dependencies and set(dependencies) <= domain_concepts.keys(),
          f"{ontology}: register each dependency before its dependents")

    base = os.path.dirname(manifest_path)
    paths = sorted(glob.glob(os.path.join(base, spec["concepts"], "*.yaml")))
    check(bool(paths), f"{ontology}: no concept files")
    concepts = [concept for path in paths for concept in load(path)["concepts"]]
    ids = {concept["id"] for concept in concepts}
    names = {concept["name"] for concept in concepts}
    check(len(ids) == len(concepts), f"{ontology}: duplicate concept IDs")
    check(len(names) == len(concepts), f"{ontology}: duplicate concept names")
    for concept in concepts:
        check(set(concept) <= {"id", "name", "description", "direction"},
              f"{ontology}:{concept['id']}: unexpected concept fields")
        check(bool(re.fullmatch(r"[a-z][a-z0-9-]*(?:\.[a-z][a-z0-9-]*)+", concept["id"])),
              f"{ontology}:{concept['id']}: invalid local ID")
    domain_concepts[ontology] = ids

    if "rules" in spec:
        rules = load(os.path.join(base, spec["rules"]))["rules"]
        check(bool(rules), f"{ontology}: no rules")
        check(len({rule["id"] for rule in rules}) == len(rules),
              f"{ontology}: duplicate rule IDs")
        permitted = {ontology, *dependencies}
        for rule in rules:
            check(isinstance(rule.get("requirement"), str) and bool(rule["requirement"].strip()),
                  f"{ontology}:{rule['id']}: missing requirement")
            references = rule["references"]
            check(bool(references) and len(set(references)) == len(references),
                  f"{ontology}:{rule['id']}: missing or duplicate references")
            for reference in references:
                owner, separator, local_id = reference.partition(":")
                check(bool(separator) and owner in permitted
                      and local_id in domain_concepts.get(owner, set()),
                      f"{ontology}:{rule['id']}: unresolved or undeclared reference {reference}")

# 4d. Industry lexicons extend both baseline profiles without shadowing any symbol.
domain_lexicons = man.get("domainLexicons", {})
all_tokens = {
    profile: {mapping["token"] for mapping in lexicon["mappings"]}
    for profile, lexicon in base_lexicons.items()
}
domain_tokens = {"human": {}, "wire": {}}
lexicon_ids = set(man["lexicons"])
for ontology, paths in domain_lexicons.items():
    check(ontology in domain_concepts, f"{ontology}: lexicons require a registered ontology")
    check(set(paths) == set(base_lexicons), f"{ontology}: provide Human and Wire together")
    if ontology not in domain_concepts:
        continue
    for profile in base_lexicons:
        if profile not in paths:
            continue
        path = paths[profile]
        lex = check_lexicon(
            path, f"Lex.{ontology.removeprefix('Ont.').removesuffix('.v1')}.{profile.title()}.v1",
            profile, ontology, domain_concepts[ontology]
        )
        check(lex.get("id") not in lexicon_ids, f"{path}: duplicate lexicon ID")
        lexicon_ids.add(lex.get("id"))
        check(lex.get("base") == base_lexicons[profile]["id"], f"{path}: base profile mismatch")
        check(lex.get("status") == manifest_status, f"{path}: invalid profile component status")
        for mapping in lex["mappings"]:
            token = mapping["token"]
            check(token not in all_tokens[profile], f"{path}: token already allocated {token!r}")
            all_tokens[profile].add(token)
            domain_tokens[profile][f"{ontology}:{mapping['concept']}"] = token

# 5. Grammar terminals
ebnf = open("grammar/versions/v1.ebnf", encoding="utf-8").read()
ebnf_code = re.sub(r"\(\*.*?\*\)", " ", ebnf, flags=re.S)
defined = set(re.findall(r"^([A-Z][A-Z0-9-]*)\s*=", ebnf, flags=re.M))
refs = set()
for line in ebnf_code.splitlines():
    refs.update(re.findall(r"\b[A-Z][A-Z0-9-]*\b", re.sub(r'"[^"]*"', " ", line)))
undefined = sorted(refs - defined - GRAMMAR_PROVIDED)
check(not undefined, f"undefined grammar terminals: {undefined}")
comment = " ".join(re.findall(r"\(\*(.*?)\*\)", ebnf, flags=re.S))
for term in sorted(GRAMMAR_PROVIDED):
    check(term in comment, f"grammar comment does not document {term}")

# 6. Documentation purity
banned = ["Lex.Symbolic", "Lex.Compact", "Lex.Ultra",
          "Symbolic profile", "Compact profile", "Ultra profile",
          "four lexical profiles", "four profiles"]
for path in ["README.md", "tests/README.md"] + sorted(glob.glob("docs/*.md")):
    text = open(path, encoding="utf-8").read()
    for term in banned:
        check(term not in text, f"{path}: removed-profile reference {term!r}")

# 7. MANIFEST.txt matches the repository file list
actual = []
for dirpath, dirnames, filenames in os.walk("."):
    dirnames[:] = [d for d in dirnames if d not in (".git", "__pycache__")]
    for name in filenames:
        rel = os.path.relpath(os.path.join(dirpath, name), ".").replace(os.sep, "/")
        actual.append(rel)
expected = [MANIFEST_HEADER] + sorted(actual, key=str.lower)
manifest = [l for l in open("MANIFEST.txt", encoding="utf-8").read().splitlines() if l.strip()]
check(manifest == expected, "MANIFEST.txt does not match the repository file list")

# 8. Documented examples parse under the reference parser (Gram.v1)
#
# Every indented example line in README.md and docs/*.md must declare its
# profile and kind on a nearby line:
#
#   Example (Wire message):            full message, Lex.Wire.v1
#   Example (Human message):           full message, Lex.Human.v1
#   Example (Human PATH-REFERENCE):    grammar fragment under Lex.Human.v1
#   ... or a lead line ending in the same parenthesised form.
#   Illustration:                      identifier illustration; not Lingua syntax
#
# An indented example line without a declaration fails. A declared example
# is parsed by tests/gram_reference.py; every parse error fails the check.
sys.path.insert(0, os.path.join(ROOT, "tests"))
import gram_reference

EXAMPLE_MARKER = re.compile(
    r"\((wire|human) (message|LOCAL-REFERENCE|PATH-REFERENCE|"
    r"RELATION-DECLARATION|STATE-DECLARATION|TASK-DEFINITION|DECLARATION|"
    r"OPERATION-EXPRESSION)\):\s*$", re.IGNORECASE)
ILLUSTRATION_MARKER = re.compile(r"^Illustration:\s*$")
if errors:
    for error in errors:
        print(f"FAIL: {error}")
    sys.exit(1)

profiles = gram_reference.load_profiles()
for name, profile in profiles.items():
    for concept, token in domain_tokens[name].items():
        _, parse_errors = gram_reference.parse_message(
            f"Lingua.v1 @reader<<writer#domain-check:Decl {token}#example -> "
            + profile.concept2tok["state.complete"],
            profile,
        )
        check(not parse_errors and profile.concept_of(token) == concept
              and profile.concept2tok.get(concept) == token,
              f"{name}: {token!r} did not parse and resolve to {concept}")

for path in ["README.md"] + sorted(glob.glob("docs/*.md")):
    lines = open(path, encoding="utf-8").read().splitlines()
    pending = None  # None | ("example", profile, kind) | ("illustration", None, None)
    for idx, line in enumerate(lines, start=1):
        m = EXAMPLE_MARKER.search(line)
        if m and not line.startswith("    "):
            pending = ("example", m.group(1), m.group(2))
            continue
        if ILLUSTRATION_MARKER.match(line) and not line.startswith("    "):
            pending = ("illustration", None, None)
            continue
        if not line.strip():
            continue  # a blank line does not end a pending declaration
        if line.startswith("    "):
            text = line[4:].strip()
            if pending is None:
                check(False, f"{path}:{idx}: indented example has no declaration; "
                             "add 'Example (Wire message):', 'Example (Human message):', "
                             "or 'Illustration:' before the example")
            elif pending[0] == "example":
                checks += 1  # one counted check per declared example line
                profile = profiles[pending[1].lower()]
                kind = pending[2]
                if kind == "message":
                    _, parse_errors = gram_reference.parse_message(text, profile)
                else:
                    _, parse_errors = gram_reference.parse_fragment(text, profile, kind)
                for e in parse_errors:
                    check(False, f"{path}:{idx}: {e['code']} {e['message']}")
            continue
        pending = None  # any other line ends the declaration reach

# 9. Grammar rule fixtures (MSG-10): the three probe-D cases are permanent
# positive and negative tests of the amended Gram.v1 rules.
GRAMMAR_FIXTURES = [
    ("wire", "Lingua.v1 @pm<<dev-a#m7:Req wta#validate-auth", True,
     "a work-domain task reference parses"),
    ("wire", "Lingua.v1 @pm<<dev-a#m7:Req rep#suite/do#readme", False,
     "a non-work-domain path is not a task reference"),
    ("wire", "Lingua.v1 @pm<<dev-a#m8:Err sp#auth E999", False,
     "an undefined error code is rejected"),
    ("wire", "Lingua.v1 @pm<<dev-a#m8:Err sp#auth E300", True,
     "a defined error code parses"),
    ("wire", "Lingua.v1 @pm<<dev-a#m9:Nak #m8 E999", False,
     "an undefined error code in a rejection is rejected"),
    ("wire", "Lingua.v1 @pm<<dev-a#m1:Ack #m0", True,
     "the VERSION literal splits from its NUMBER"),
    ("wire", "Lingua.vX @pm<<dev-a#m1:Ack #m0", False,
     "a malformed version literal fails"),
]
for profile_name, text, must_parse, description in GRAMMAR_FIXTURES:
    checks += 1
    _, fixture_errors = gram_reference.parse_message(text, profiles[profile_name])
    if must_parse and fixture_errors:
        check(False, f"grammar fixture failed ({description}): "
              f"{fixture_errors[0]['code']} {fixture_errors[0]['message']}")
    if not must_parse and not fixture_errors:
        check(False, f"grammar fixture parsed but must fail ({description})")

print(f"{checks} checks run against the Lingua v1 specification package")
if errors:
    for e in errors:
        print(f"FAIL: {e}")
    sys.exit(1)
print("All Lingua v1 specification checks passed")