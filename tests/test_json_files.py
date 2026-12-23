"""Basic automated checks for repository JSON-LD examples and templates."""

import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
JSON_FILES = sorted(ROOT.rglob("*.json"))


class JsonLdFileTests(unittest.TestCase):
    def test_repository_contains_json_files(self):
        self.assertTrue(JSON_FILES, "No JSON files were found in the repository.")

    def test_all_json_files_parse(self):
        for path in JSON_FILES:
            with self.subTest(file=path.relative_to(ROOT).as_posix()):
                with path.open(encoding="utf-8") as file:
                    data = json.load(file)
                self.assertIsInstance(data, dict)

    def test_all_json_files_use_schema_org_context(self):
        for path in JSON_FILES:
            with self.subTest(file=path.relative_to(ROOT).as_posix()):
                with path.open(encoding="utf-8") as file:
                    data = json.load(file)
                self.assertEqual(
                    data.get("@context"),
                    "https://schema.org",
                    "Expected the top-level @context to be https://schema.org.",
                )

    def test_all_json_files_define_a_type_or_graph(self):
        for path in JSON_FILES:
            with self.subTest(file=path.relative_to(ROOT).as_posix()):
                with path.open(encoding="utf-8") as file:
                    data = json.load(file)
                self.assertTrue(
                    data.get("@type") or isinstance(data.get("@graph"), list),
                    "Expected a top-level @type or an @graph array.",
                )


if __name__ == "__main__":
    unittest.main()
