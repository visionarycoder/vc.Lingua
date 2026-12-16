"""Run Lingua conformance against the released interface."""

import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from export_spec import build_export, write_export
from validate_message import Specification, validate_message


class ConformanceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        paths = (ROOT / "MANIFEST.txt").read_text(encoding="utf-8").splitlines()[1:]
        cls.files = {path: (ROOT / path).read_bytes() for path in paths}
        temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(temp.cleanup)
        cls.root = Path(temp.name)
        cls.destination = cls.root / "spec"
        write_export(cls.destination, build_export(cls.files, "1" * 40))
        cls.spec = Specification(cls.destination)

    def test_shared_compatibility_corpus(self):
        corpus = json.loads((ROOT / "tests" / "message_corpus.json").read_bytes())
        for key in ("positive", "negative"):
            for case in corpus[key]:
                with self.subTest(case=case["id"]):
                    report = validate_message(case["text"], case["profile"], self.spec)
                    self.assertEqual(report["ok"], key == "positive", report)
                    if "expectCode" in case:
                        self.assertEqual(report["errors"][0]["code"], case["expectCode"])

    def test_context_checks_are_unobserved_until_context_is_supplied(self):
        message = "Lingua.v1 @validator<<scribe#m42:Req va sp#auth -> sco"
        self.assertIn("not evaluated", validate_message(message, "wire", self.spec)["warnings"][0])
        error = {"code": "E401", "message": "Artifact reference is ambiguous.", "position": 0}
        report = validate_message(message, "wire", self.spec, lambda ast: [error])
        self.assertEqual(report, {"ok": False, "errors": [error], "warnings": []})

    def test_selection_limits_domain_and_profile(self):
        destination = self.root / "software"
        write_export(destination, build_export(self.files, "1" * 40, ["Ont.Software.v1"], ["wire"]))
        spec = Specification(destination)
        industry = "Lingua.v1 @validator<<scribe#m42:Req va ins#symbol -> sco"
        self.assertTrue(validate_message(industry, "wire", self.spec)["ok"])
        rejected = validate_message(industry, "wire", spec)
        self.assertFalse(rejected["ok"])
        self.assertIn("does not define the symbol", rejected["errors"][0]["message"])
        self.assertEqual(validate_message(industry, "human", spec)["errors"][0]["code"], "E101")

    def test_tampered_export_is_rejected(self):
        destination = self.root / "tampered"
        write_export(destination, build_export(self.files, "1" * 40))
        (destination / "grammar" / "versions" / "v1.ebnf").write_bytes(b"changed")
        with self.assertRaisesRegex(ValueError, "digest does not match"):
            Specification(destination)


if __name__ == "__main__":
    unittest.main()
