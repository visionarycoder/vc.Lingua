#!/usr/bin/env python3
"""Reference parser for Gram.v1 (grammar/versions/v1.ebnf).

Reference implementation for the Lingua v1 specification package.
It is deterministic: no randomness, no network, no language-model inference.
The same input always produces the same result.

The parser is driven by the repository's own specification artifacts, which
it loads from paths relative to the repository root:

    lexicons/wire/v1.yaml            Lex.Wire.v1 token mappings
    lexicons/human/v1.yaml           Lex.Human.v1 token mappings
    ontology/software/concepts/*.yaml  Ont.Software.v1 concepts
    language/versions/v1.yaml       industry ontology and lexicon registry
    errors/versions/v1.yaml          Err.v1 error codes

Semantic validation follows docs/semantic-validation.md steps 1-4:
lexical form, parse, token resolution through the active lexicon, and
concept resolution against the ontology.

Error codes come from Err.v1. Every error carries a stable code, a
deterministic message, and a token position.

Usage (CLI):

    uv run --with pyyaml python tests/gram_reference.py --profile wire < file
    uv run --with pyyaml python tests/gram_reference.py --profile human file

Each input line is one message. One JSON result is printed per line:

    {"ok": true, "errors": []}
    {"ok": false, "errors": [{"code": "E300", "message": "...", "position": 12}]}
"""
import glob
import json
import os
from pathlib import Path
import re
import sys

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Err.v1 codes used by this parser (errors/versions/v1.yaml).
E100 = "E100"  # MalformedMessage
E101 = "E101"  # UnexpectedToken
E102 = "E102"  # InvalidValue
E103 = "E103"  # InvalidIdentifier
E104 = "E104"  # InvalidEnvelope
E300 = "E300"  # UnknownSymbol
E301 = "E301"  # InvalidConceptCategory

SPECIAL_DOMAINS = {"action", "state", "relation", "constraint"}

MESSAGE_KINDS = {
    "Decl": "declaration",
    "Req": "request",
    "Rep": "report",
    "Err": "error",
    "Fix": "fix",
    "Dlt": "delta",
    "Neg": "negotiation",
    "Ack": "ack",
    "Nak": "nak",
    "Ext": "extension",
}

FRAGMENT_PRODUCTIONS = {
    "LOCAL-REFERENCE",
    "PATH-REFERENCE",
    "RELATION-DECLARATION",
    "STATE-DECLARATION",
    "TASK-DEFINITION",
    "DECLARATION",
    "OPERATION-EXPRESSION",
}


class LinguaError(Exception):
    """A validation error with a stable Err.v1 code and a token position."""

    def __init__(self, code, message, position):
        super().__init__(message)
        self.code = code
        self.message = message
        self.position = position

    def to_dict(self):
        return {"code": self.code, "message": self.message,
                "position": self.position}


class Profile:
    """One lexical profile: token mappings plus ontology concept metadata."""

    def __init__(self, name, lexicon_path, concepts_path, root=ROOT):
        self.name = name
        self.root = root
        data = load_yaml(lexicon_path, root)
        self.id = data["id"]
        self.tok2concept = {m["token"]: m["concept"] for m in data["mappings"]}
        self.concept2tok = {m["concept"]: m["token"] for m in data["mappings"]}
        self.categories = {}   # token -> domain (action/state/relation/constraint/subject)
        for tok, concept in self.tok2concept.items():
            domain = concept.split(".")[0]
            self.categories[tok] = domain if domain in SPECIAL_DOMAINS else "subject"
        # Err.v1 codes (MSG-10: a well-formed code outside the loaded Err
        # package is a semantic error, rejected with E100).
        err_doc = load_yaml("errors/versions/v1.yaml", root)
        self.err_codes = set()
        for group in err_doc.get("groups", {}).values():
            for entry in group:
                self.err_codes.add(entry["code"])
        # Ontology concepts (step 4: concept resolution).
        self.ontology_ids = set()
        self.concept_names = {}
        for path in sorted(glob.glob(os.path.join(self.root, concepts_path))):
            doc = load_yaml(path, self.root)
            for concept in doc.get("concepts", []):
                self.ontology_ids.add(concept["id"])
                self.concept_names[concept["id"]] = concept["name"]

    def add_domain(self, lexicon_path, ontology, concepts_path):
        data = load_yaml(lexicon_path, self.root)
        if data["base"] != self.id or data["profile"] != self.name or data["ontology"] != ontology:
            raise ValueError(f"{lexicon_path}: lexicon metadata does not match the active profile")
        concept_ids = set()
        for path in sorted(glob.glob(os.path.join(self.root, concepts_path))):
            concept_ids.update(concept["id"] for concept in load_yaml(path, self.root)["concepts"])

        for mapping in data["mappings"]:
            local_id, token = mapping["concept"], mapping["token"]
            qualified = f"{ontology}:{local_id}"
            if local_id not in concept_ids:
                raise ValueError(f"{lexicon_path}: unknown concept {local_id!r}")
            if token in self.tok2concept or qualified in self.concept2tok:
                raise ValueError(f"{lexicon_path}: duplicate mapping for {token!r} or {qualified!r}")
            domain = local_id.split(".")[0]
            self.tok2concept[token] = qualified
            self.concept2tok[qualified] = token
            self.categories[token] = domain if domain in SPECIAL_DOMAINS else "subject"
            self.ontology_ids.add(qualified)

    def concept_of(self, token):
        return self.tok2concept.get(token)

    def category_of(self, token):
        return self.categories.get(token)

    def is_known(self, token):
        concept = self.tok2concept.get(token)
        return concept is not None and concept in self.ontology_ids

    def require_token(self, token, position, expected_domain):
        """Resolve a token; raise E300/E301 with a deterministic message."""
        concept = self.tok2concept.get(token)
        if concept is None or concept not in self.ontology_ids:
            raise LinguaError(E300,
                              "The active lexicon does not define the symbol "
                              + repr(token) + ".", position)
        domain = self.categories[token]
        if expected_domain is not None and domain != expected_domain:
            raise LinguaError(E301,
                              "The symbol " + repr(token) + " belongs to the "
                              + domain + " category and is not valid in this "
                              "grammar position.", position)
        return concept


# ---------------------------------------------------------------------------
# Lexical analysis (docs/semantic-validation.md step 1; lexical contract in
# docs/semantic-validation.md "Lexical analysis contract").
#
# Rules: max-munch tokenization; the VERSION literal "Lingua.v" splits from
# its NUMBER; no implicit whitespace inside tokens; two conformant
# implementations must agree on acceptance for any input.
# ---------------------------------------------------------------------------

WORD_RE = re.compile(r"[A-Za-z0-9._-]+")
STR_RE = re.compile(r'"[^"]*"')
VERSION_SPLIT_RE = re.compile(r"Lingua\.v(\d+)")
LITERALS2 = ("<<", "->", ":=", "=>")
LITERALS1 = "@#/:,[]{}=!?"


def tokenize(text):
    """Return a list of (kind, value, position). Raises LinguaError E101."""
    toks = []
    i = 0
    pos = 0
    while i < len(text):
        c = text[i]
        if c == " ":
            i += 1
            pos += 1
            continue
        m = STR_RE.match(text, i)
        if m:
            toks.append(("STR", m.group(0), pos))
            i = m.end()
            pos = i
            continue
        two = text[i:i + 2]
        if two in LITERALS2:
            toks.append((two, two, pos))
            i += 2
            pos = i
            continue
        if c in LITERALS1:
            toks.append((c, c, pos))
            i += 1
            pos = i
            continue
        m = WORD_RE.match(text, i)
        if m:
            word = m.group(0)
            vm = VERSION_SPLIT_RE.fullmatch(word)
            if vm:
                toks.append(("VLIT", "Lingua.v", pos))
                toks.append(("NUM", vm.group(1), pos))
            else:
                toks.append(("WORD", word, pos))
            i = m.end()
            pos = i
            continue
        raise LinguaError(E101,
                          "The character " + repr(c) + " is not valid in Lingua "
                          "lexical form.", pos)
    return toks


# ---------------------------------------------------------------------------
# Parser (Gram.v1 recursive descent, backtracking on alternatives).
# ---------------------------------------------------------------------------

class Parser:
    def __init__(self, toks, profile):
        self.toks = toks
        self.i = 0
        self.profile = profile

    # -- token helpers ------------------------------------------------------
    def peek(self):
        if self.i < len(self.toks):
            return self.toks[self.i]
        return (None, None, None)

    def pos(self):
        return self.toks[self.i][2] if self.i < len(self.toks) else (
            self.toks[-1][2] if self.toks else 0)

    def pos_at(self, i):
        if 0 <= i < len(self.toks):
            return self.toks[i][2]
        return self.pos()

    def at_end(self):
        return self.i >= len(self.toks)

    def take(self, kind=None):
        k, v, _ = self.peek()
        if kind is not None and k != kind:
            return None
        self.i += 1
        return v

    def expect(self, kind, value=None):
        k, v, p = self.peek()
        if k != kind or (value is not None and v != value):
            want = kind + ("=" + value if value is not None else "")
            raise LinguaError(E101, "Expected " + want + " but found "
                              + str(k) + "=" + repr(v) + ".", p)
        self.i += 1
        return v

    # -- productions ---------------------------------------------------------
    def parse_version(self):
        self.expect("VLIT", "Lingua.v")
        self.expect("NUM")

    def parse_id(self, what):
        _, v, p = self.peek()
        if v is None or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", str(v)):
            raise LinguaError(E103, "The " + what + " is not a valid identifier.", p)
        self.i += 1
        return v

    def parse_envelope(self):
        start = self.i
        try:
            self.expect("@")
            to = self.parse_id("recipient Agent")
            self.expect("<<")
            frm = self.parse_id("sender Agent")
            msgid = None
            if self.peek()[0] == "#":
                self.take("#")
                msgid = self.parse_id("Message identifier")
            return {"to": to, "from": frm, "msgid": msgid}
        except LinguaError as e:
            raise LinguaError(E104, "The Agent envelope is not valid. "
                              + e.message, self.pos_at(start))

    def parse_address_segment(self):
        _, v, p = self.peek()
        token = self.parse_id("reference segment")
        self.profile.require_token(token, p, "subject")
        self.expect("#")
        ident = self.parse_id("Artifact identifier")
        return token + "#" + ident

    def parse_path_reference(self):
        segs = [self.parse_address_segment()]
        while self.peek()[0] == "/":
            self.take("/")
            segs.append(self.parse_address_segment())
        return "/".join(segs)

    def parse_local_reference(self):
        seg = self.parse_address_segment()
        if self.peek()[0] == "/":
            raise LinguaError(E101, "A local reference has one segment; the "
                              "path continues. Use a qualified ArtifactAddress.",
                              self.pos())
        return seg

    def parse_reference(self):
        # REFERENCE = LOCAL-REFERENCE | PATH-REFERENCE. A single segment
        # matches both productions; acceptance is the union.
        return self.parse_path_reference()

    def parse_task_reference(self):
        # Gram.v1 (as amended by MSG-10): TASK-REFERENCE = TASK-PATH, and
        # every TASK-PATH segment is a TASK-ADDRESS-SEGMENT. A TASK-TOKEN is
        # a subject token whose ontology concept belongs to the work domain
        # (work.*). A non-work-domain path is not a task reference.
        segs = []
        while True:
            _, v, p = self.peek()
            token = self.parse_id("task reference segment")
            self.profile.require_token(token, p, "subject")
            concept = self.profile.concept_of(token)
            if not concept.startswith("work."):
                raise LinguaError(E301, "The symbol " + repr(token)
                                  + " is not a work-domain symbol. A task "
                                  "reference requires symbols from the work "
                                  "domain (work.*).", p)
            self.expect("#")
            ident = self.parse_id("Artifact identifier")
            segs.append(token + "#" + ident)
            if self.peek()[0] == "/":
                self.take("/")
                continue
            break
        return "/".join(segs)

    def parse_state(self):
        _, v, p = self.peek()
        token = self.parse_id("state")
        self.profile.require_token(token, p, "state")
        return token

    def parse_result(self):
        if self.peek()[0] == "->":
            self.take("->")
            self.result_position = self.pos()
            return self.parse_state()
        return None

    def parse_value(self):
        k, v, p = self.peek()
        if k == "STR":
            self.take()
            return v
        if k == "WORD" and v in ("true", "false"):
            self.take()
            return v
        if k == "WORD" and re.fullmatch(r"\d+", str(v)):
            self.take()
            return v
        if k == "WORD" and self.profile.is_known(v):
            self.take()
            return v  # TOKEN from the active lexicon
        # REFERENCE as value (backtrack on failure).
        save = self.i
        try:
            return self.parse_reference()
        except LinguaError:
            self.i = save
        raise LinguaError(E102, "The value is not valid. Expected STRING, "
                          "BOOLEAN, NUMBER, REFERENCE, or TOKEN.", p)

    def parse_constraints(self):
        if self.peek()[0] != "[":
            return None
        open_pos = self.pos()
        self.take("[")
        out = {}
        while True:
            _, v, p = self.peek()
            token = self.parse_id("constraint")
            self.profile.require_token(token, p, "constraint")
            self.expect("=")
            out[token] = self.parse_value()
            if self.peek()[0] == ",":
                self.take(",")
                continue
            break
        self.expect("]")
        return out

    def parse_attributes(self):
        if self.peek()[0] != "{":
            return None
        self.take("{")
        out = {}
        while True:
            key = self.parse_id("attribute key")
            self.expect(":")
            out[key] = self.parse_value()
            if self.peek()[0] == ",":
                self.take(",")
                continue
            break
        self.expect("}")
        return out

    def parse_operation_expression(self):
        _, v, p = self.peek()
        action = self.parse_id("Action")
        self.profile.require_token(action, p, "action")
        ref = self.parse_reference()
        cons = self.parse_constraints()
        res = self.parse_result()
        attrs = self.parse_attributes()
        return {"kind": "operation", "action": action, "reference": ref,
                "constraints": cons, "result": res, "attributes": attrs}

    def parse_error_ref(self):
        self.expect("!")
        return self.parse_id("error reference")

    def parse_version_ref(self):
        _, v, p = self.peek()
        if v is None or not re.fullmatch(r"v\d+(\.\d+){0,2}", str(v)):
            raise LinguaError(E101, "Expected a version reference of the form "
                              "v<major>[.<minor>[.<patch>]].", p)
        self.i += 1
        return v

    def parse_message(self):
        self.parse_version()
        env = self.parse_envelope()
        self.expect(":")
        _, kind_tok, kp = self.peek()
        if kind_tok not in MESSAGE_KINDS:
            raise LinguaError(E101, "Unknown message kind " + repr(kind_tok)
                              + ".", kp)
        self.take("WORD")
        kind = MESSAGE_KINDS[kind_tok]
        body = self.parse_body(kind)
        if not self.at_end():
            raise LinguaError(E100, "The message has trailing tokens. The "
                              "input is not a valid Lingua message.", self.pos())
        return {"envelope": env, "kind": kind, "body": body}

    def parse_body(self, kind):
        if kind == "declaration":
            return self.parse_declaration()
        if kind == "request":
            return self.parse_request()
        if kind == "report":
            return self.parse_operation_expression()
        if kind == "error":
            ref = self.parse_reference()
            _, code_tok, cp = self.peek()
            if code_tok is None or not re.fullmatch(r"E\d{3}", str(code_tok)):
                raise LinguaError(E101, "Expected an error code of the form "
                                  "E###.", cp)
            self.take("WORD")
            if code_tok not in self.profile.err_codes:
                raise LinguaError(E100, "The error code " + str(code_tok)
                                  + " is well formed, but the loaded Err "
                                  "package does not define it.", cp)
            attrs = self.parse_attributes()
            return {"reference": ref, "code": code_tok, "attributes": attrs}
        if kind == "fix":
            ref = self.parse_reference()
            eref = self.parse_error_ref()
            cons = self.parse_constraints()
            res = self.parse_result()
            attrs = self.parse_attributes()
            return {"reference": ref, "errorRef": eref, "constraints": cons,
                    "result": res, "attributes": attrs}
        if kind == "delta":
            ref = self.parse_reference()
            old = self.parse_version_ref()
            self.expect("=>")
            new = self.parse_version_ref()
            attrs = self.parse_attributes()
            return {"reference": ref, "from": old, "to": new, "attributes": attrs}
        if kind == "negotiation":
            _, word, wp = self.peek()
            if word == "Offer":
                self.take("WORD")
                versions = [self.parse_version_ref()]
                while self.peek()[0] == ",":
                    self.take(",")
                    versions.append(self.parse_version_ref())
                return {"form": "offer", "versions": versions}
            if word in ("Accept", "Decline"):
                self.take("WORD")
                version = self.parse_version_ref()
                return {"form": word.lower(), "version": version}
            if word == "Query":
                self.take("WORD")
                return {"form": "query"}
            raise LinguaError(E101, "Expected Offer, Accept, Decline, or Query "
                              "in a negotiation.", wp)
        if kind == "ack":
            self.expect("#")
            return {"msgid": self.parse_id("Message identifier")}
        if kind == "nak":
            self.expect("#")
            msgid = self.parse_id("Message identifier")
            code = None
            k, v, cp = self.peek()
            if v is not None and re.fullmatch(r"E\d{3}", str(v)):
                if v not in self.profile.err_codes:
                    raise LinguaError(E100, "The error code " + str(v)
                                      + " is well formed, but the loaded Err "
                                      "package does not define it.", cp)
                self.take("WORD")
                code = v
            return {"msgid": msgid, "code": code}
        if kind == "extension":
            _, type_tok, tp = self.peek()
            if type_tok not in ("Ont", "Lex", "Gram", "Err"):
                raise LinguaError(E101, "Expected an extension type Ont, Lex, "
                                  "Gram, or Err.", tp)
            self.take("WORD")
            ext_id = self.parse_id("extension identifier")
            attrs = self.parse_attributes()
            return {"type": type_tok, "id": ext_id, "attributes": attrs}
        raise LinguaError(E100, "The message kind " + kind + " is not valid.",
                          self.pos())

    def parse_declaration(self):
        # DECLARATION-BODY = STATE-DECLARATION | RELATION-DECLARATION |
        # TASK-DEFINITION (EBNF order). Report the first alternative's error
        # as the root cause when none matches.
        errs = []
        save = self.i
        try:
            ref = self.parse_reference()
            res = self.parse_result()
            if res is not None:
                attrs = self.parse_attributes()
                return {"kind": "state", "reference": ref, "result": res,
                        "result_position": self.result_position, "attributes": attrs}
            self.i = save
            errs.append("no '-> RESULT' after the reference "
                        "(not a STATE-DECLARATION)")
        except LinguaError as e:
            self.i = save
            errs.append("STATE-DECLARATION: " + e.message)
        save = self.i
        try:
            ref1 = self.parse_reference()
            _, rel, rp = self.peek()
            self.profile.require_token(rel, rp, "relation")
            self.take("WORD")
            ref2 = self.parse_reference()
            attrs = self.parse_attributes()
            return {"kind": "relation", "source": ref1, "relation": rel,
                    "target": ref2, "attributes": attrs}
        except LinguaError as e:
            self.i = save
            errs.append("RELATION-DECLARATION: " + e.message)
        save = self.i
        try:
            task = self.parse_task_reference()
            self.expect(":=")
            op = self.parse_operation_expression()
            return {"kind": "task-definition", "task": task, "operation": op}
        except LinguaError as e:
            self.i = save
            errs.append("TASK-DEFINITION: " + e.message)
        raise LinguaError(E100, "The declaration does not match any "
                          "DECLARATION-BODY alternative. " + " | ".join(errs),
                          self.pos_at(save))

    def parse_request(self):
        # REQUEST-BODY = OPERATION-EXPRESSION | TASK-REFERENCE (EBNF order).
        save = self.i
        try:
            return self.parse_operation_expression()
        except LinguaError as e:
            op_err = e
            self.i = save
        try:
            task = self.parse_task_reference()
            return {"kind": "task-reference", "task": task}
        except LinguaError:
            raise LinguaError(E100, "The request does not match REQUEST-BODY. "
                              "Root cause (OPERATION-EXPRESSION): "
                              + op_err.message, self.pos_at(save))

    # -- fragment entry points ------------------------------------------------
    def parse_fragment(self, production):
        if production == "LOCAL-REFERENCE":
            return {"production": production, "reference": self.parse_local_reference()}
        if production == "PATH-REFERENCE":
            return {"production": production, "reference": self.parse_path_reference()}
        if production == "RELATION-DECLARATION":
            ref1 = self.parse_reference()
            _, rel, rp = self.peek()
            self.profile.require_token(rel, rp, "relation")
            self.take("WORD")
            ref2 = self.parse_reference()
            attrs = self.parse_attributes()
            return {"production": production, "source": ref1, "relation": rel,
                    "target": ref2, "attributes": attrs}
        if production == "STATE-DECLARATION":
            ref = self.parse_reference()
            res = self.parse_result()
            if res is None:
                raise LinguaError(E101, "Expected '-> RESULT' in a state "
                                  "declaration.", self.pos())
            attrs = self.parse_attributes()
            return {"production": production, "reference": ref, "result": res,
                    "attributes": attrs}
        if production == "TASK-DEFINITION":
            task = self.parse_task_reference()
            self.expect(":=")
            op = self.parse_operation_expression()
            return {"production": production, "task": task, "operation": op}
        if production == "DECLARATION":
            self.expect("WORD", "Decl")
            body = self.parse_declaration()
            return {"production": production, "body": body}
        if production == "OPERATION-EXPRESSION":
            op = self.parse_operation_expression()
            return {"production": production, **op}
        raise LinguaError(E101, "Unknown fragment production "
                          + repr(production) + ".", 0)


def parse_message(text, profile):
    """Parse one Lingua message. Return (ast_or_None, [error dicts])."""
    try:
        toks = tokenize(text)
    except LinguaError as e:
        return None, [e.to_dict()]
    parser = Parser(toks, profile)
    try:
        ast = parser.parse_message()
    except LinguaError as e:
        return None, [e.to_dict()]
    return ast, []


def parse_fragment(text, profile, production):
    """Parse one grammar fragment. Return (ast_or_None, [error dicts])."""
    if production not in FRAGMENT_PRODUCTIONS:
        return None, [{"code": E101, "message": "Unknown fragment production "
                       + repr(production) + ".", "position": 0}]
    try:
        toks = tokenize(text)
    except LinguaError as e:
        return None, [e.to_dict()]
    parser = Parser(toks, profile)
    try:
        ast = parser.parse_fragment(production)
    except LinguaError as e:
        return None, [e.to_dict()]
    if not parser.at_end():
        return None, [{"code": E100, "message": "The fragment has trailing "
                       "tokens.", "position": parser.pos()}]
    return ast, []


def load_yaml(path, root=ROOT):
    source_root = Path(root).resolve()
    source = (source_root / path).resolve()
    if not source.is_relative_to(source_root):
        raise ValueError(f"specification path escapes root: {path}")
    with source.open(encoding="utf-8") as stream:
        return yaml.safe_load(stream)


def load_profiles(root=ROOT):
    manifest = load_yaml("language/versions/v1.yaml", root)
    profiles = {
        name: Profile(name, f"lexicons/{name}/v1.yaml", "ontology/software/concepts/*.yaml", root)
        for name in ("wire", "human") if f"Lex.{name.title()}.v1" in manifest["lexicons"]
    }
    domain_lexicons = manifest.get("domainLexicons", {})
    for manifest_path in manifest.get("domainOntologies", []):
        ontology = load_yaml(manifest_path, root)
        ontology_id = ontology["id"]
        if ontology_id not in domain_lexicons:
            continue
        concepts_path = os.path.join(os.path.dirname(manifest_path), ontology["concepts"], "*.yaml")
        for name, profile in profiles.items():
            profile.add_domain(domain_lexicons[ontology_id][name], ontology_id, concepts_path)
    return profiles


def main(argv):
    profile_name = "wire"
    path = None
    args = argv[1:]
    i = 0
    while i < len(args):
        if args[i] == "--profile":
            profile_name = args[i + 1]
            i += 2
        else:
            path = args[i]
            i += 1
    if profile_name not in ("wire", "human"):
        print("unknown profile " + repr(profile_name), file=sys.stderr)
        return 2
    profiles = load_profiles()
    profile = profiles[profile_name]
    if path:
        lines = open(path, encoding="utf-8").read().splitlines()
    else:
        lines = sys.stdin.read().splitlines()
    failures = 0
    for line in lines:
        if not line.strip():
            continue
        ast, errors = parse_message(line.strip(), profile)
        result = {"ok": not errors, "errors": errors}
        print(json.dumps(result, sort_keys=True))
        if errors:
            failures += 1
    return 1 if failures else 0


if __name__ == "__main__":
    os.chdir(ROOT)
    sys.exit(main(sys.argv))
