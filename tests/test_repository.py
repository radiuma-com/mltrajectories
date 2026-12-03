"""Lightweight structural tests only; research code is not executed."""
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from validate_notebook import validate


class RepositoryChecks(unittest.TestCase):
    def test_notebook_structure(self):
        self.assertEqual(validate(), [])

    def test_readme_present(self):
        text = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("MLTrajectories", text)

    def test_no_notebook_code_mutations_by_test(self):
        # Read-only structural check: load JSON and assert its expected shape.
        data = json.loads((ROOT / "MLTrajectories.ipynb").read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(data["cells"]), 27)
        self.assertEqual(data["cells"][0]["cell_type"], "markdown")


if __name__ == "__main__":
    unittest.main()
