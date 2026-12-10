import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class StructureTests(unittest.TestCase):
    def test_schemas_parse(self):
        for name in ("report", "assurance"):
            schema = json.loads((ROOT / "schemas" / f"{name}.schema.json").read_text(encoding="utf-8"))
            self.assertIsInstance(schema, dict)
            self.assertEqual(schema, json.loads((ROOT / "plugins/aegis-audit/references" / f"{name}.schema.json").read_text(encoding="utf-8")))

    def test_development_cases(self):
        cases = [json.loads(line) for line in (ROOT / "benchmark/development.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()]
        self.assertEqual(len({c["id"] for c in cases}), len(cases))
        for c in cases:
            self.assertEqual(c["split"], "development")
            self.assertTrue(c["fictional"])
            self.assertEqual(c["reference_status"], "provisional")

    def test_normative_documents(self):
        for n in range(1, 5):
            self.assertTrue((ROOT / f"docs/specification/AEGIS-SPEC-{n:03}.md").stat().st_size > 100)

if __name__ == "__main__":
    unittest.main()
