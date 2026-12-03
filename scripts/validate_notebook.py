#!/usr/bin/env python3
"""Validate MLTrajectories notebook structure without executing cells."""
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
NB = ROOT / "MLTrajectories.ipynb"
README = ROOT / "README.md"

EXPECTED = {
    2: "GOOGLE DRIVE SETUP",
    3: "USER DATASET SETTINGS",
    4: "OUTPUT CONFIGURATION",
    5: "SCENARIO CONFIGURATION",
    6: "HYPERPARAMETER CONFIGURATION",
    7: "IMPORT LIBRARIES",
    22: "K-FOLD CROSS-VALIDATION AND MODEL TRAINING",
    25: "FINAL EXCEL OUTPUT AND REPORTING",
    27: "SHAP FEATURE CONTRIBUTION PERCENTAGES",
}


def validate():
    errors = []
    try:
        data = json.loads(NB.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        return [f"Cannot load notebook JSON: {exc}"]
    cells = data.get("cells")
    if not isinstance(cells, list):
        return ["Notebook has no cells list"]
    if not README.is_file():
        errors.append("README.md is missing")
    if not isinstance(data.get("nbformat"), int):
        errors.append("Missing notebook nbformat")
    for i, cell in enumerate(cells, start=1):
        if cell.get("cell_type") not in ("markdown", "code", "raw"):
            errors.append(f"Cell {i}: invalid cell_type")
        if not isinstance(cell.get("source"), (list, str)):
            errors.append(f"Cell {i}: source is not text/list")
    for i, marker in EXPECTED.items():
        if len(cells) < i:
            errors.append(f"Missing cell {i}")
            continue
        source = cells[i - 1].get("source", [])
        src = ''.join(source) if isinstance(source, list) else source
        if marker not in src:
            errors.append(f"Cell {i}: expected heading {marker!r} not present")
        if cells[i - 1].get("cell_type") != "code":
            errors.append(f"Cell {i}: expected code cell")
    if cells and cells[0].get("cell_type") != "markdown":
        errors.append("First cell is expected to be Markdown")
    return errors


if __name__ == "__main__":
    errors = validate()
    if errors:
        for err in errors:
            print("FAIL:", err, file=sys.stderr)
        sys.exit(1)
    print("PASS: notebook JSON, expected configuration/implementation cells, and README exist")
    print("NOTE: No notebook cells were executed; no ML accuracy or runtime was checked.")
