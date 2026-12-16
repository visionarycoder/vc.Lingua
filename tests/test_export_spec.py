"""Verify the semantic asset selection and exact output bytes."""

import hashlib
import json
from pathlib import Path
import runpy
import tempfile
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]
EXPORTER = runpy.run_path(str(ROOT / "tools" / "export_spec.py"))
SOFTWARE = "Ont.Software.v1"
TRADING = "Ont.FinancialServices.Trading.v1"
DAY_TRADING = "Ont.FinancialServices.DayTrading.v1"
LEGAL = "Ont.Legal.US.v1"
REVISION = "1" * 40


class ExportTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        paths = (ROOT / "MANIFEST.txt").read_text(encoding="utf-8").splitlines()[1:]
        cls.files = {path: (ROOT / path).read_bytes() for path in paths}

    def test_dependency_closure_and_profile_bytes(self):
        for selected, closure in (
            (SOFTWARE, [SOFTWARE]),
            (TRADING, [SOFTWARE, TRADING]),
            (DAY_TRADING, [SOFTWARE, TRADING, DAY_TRADING]),
            (LEGAL, [SOFTWARE, LEGAL]),
        ):
            for profile in ("human", "wire"):
                with self.subTest(ontology=selected, profile=profile):
                    result = EXPORTER["build_export"](self.files, REVISION, [selected], [profile])
                    manifest = json.loads(result["export-manifest.json"])
                    self.assertEqual(manifest["ontologies"], closure)
                    self.assertEqual(manifest["profiles"], [profile])
                    self.assertEqual(manifest["sourceRevision"], REVISION)
                    for path, digest in manifest["files"].items():
                        self.assertEqual(digest, hashlib.sha256(result[path]).hexdigest())
                        if path != "language/versions/v1.yaml":
                            self.assertEqual(result[path], self.files[path])
                    for path in result:
                        if "/lexicons/" in path or path.startswith("lexicons/"):
                            self.assertIn(f"/{profile}/", path)

    def test_default_is_complete_and_order_independent(self):
        generate = EXPORTER["build_export"]
        result = generate(self.files, REVISION)
        different_order = dict(reversed(list(self.files.items())))
        self.assertEqual(result, generate(different_order, REVISION, [DAY_TRADING, LEGAL, TRADING],
                                          ["wire", "human", "wire"]))
        self.assertEqual(set(json.loads(result["export-manifest.json"])["ontologies"]),
                         {SOFTWARE, TRADING, DAY_TRADING, LEGAL})

    def test_unknown_version_and_profile(self):
        generate = EXPORTER["build_export"]
        with self.assertRaisesRegex(ValueError, "unknown ontology version"):
            generate(self.files, REVISION, ["Ont.Software.v999"])
        with self.assertRaisesRegex(ValueError, "registered profile"):
            generate(self.files, REVISION, profiles=["unknown"])

    def test_rejects_missing_dependencies_and_cycles(self):
        generate = EXPORTER["build_export"]
        path = "ontology/financial-services/day-trading/versions/v1.yaml"
        changed = dict(self.files)
        for dependency, error in (("Ont.Missing.v1", "unknown ontology"), (DAY_TRADING, "dependency cycle")):
            with self.subTest(dependency=dependency), self.assertRaisesRegex(ValueError, error):
                domain = yaml.safe_load(self.files[path])
                domain["dependencies"] = [dependency]
                changed[path] = yaml.safe_dump(domain).encode()
                generate(changed, REVISION, [DAY_TRADING])

    def test_rejects_missing_files_and_token_collisions(self):
        generate = EXPORTER["build_export"]
        path = "ontology/financial-services/trading/lexicons/wire/v1.yaml"
        changed = dict(self.files)
        changed.pop(path)
        with self.assertRaises(KeyError):
            generate(changed, REVISION, [TRADING], ["wire"])
        mapping = yaml.safe_load(self.files[path])
        baseline = yaml.safe_load(self.files["lexicons/wire/v1.yaml"])
        mapping["mappings"][0]["token"] = baseline["mappings"][0]["token"]
        changed[path] = yaml.safe_dump(mapping).encode()
        with self.assertRaisesRegex(ValueError, "duplicate wire token"):
            generate(changed, REVISION, [TRADING], ["wire"])

    def test_refuses_to_overwrite_an_export(self):
        result = EXPORTER["build_export"](self.files, REVISION, [SOFTWARE])
        with tempfile.TemporaryDirectory() as temp:
            destination = Path(temp) / "spec"
            EXPORTER["write_export"](destination, result)
            self.assertEqual((destination / "export-manifest.json").read_bytes(), result["export-manifest.json"])
            with self.assertRaisesRegex(ValueError, "destination already exists"):
                EXPORTER["write_export"](destination, result)


if __name__ == "__main__":
    unittest.main()
