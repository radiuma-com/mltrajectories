# Contributing to MLTrajectories

Thank you for considering a contribution. Before opening a pull request, read [REPOSITORY_STATUS.md](docs/REPOSITORY_STATUS.md) and [SECURITY.md](SECURITY.md).

## Issues

Use the GitHub issue templates to report reproducible defects or propose features. Provide a minimally reproducible **synthetic or de-identified** example where practical, plus the Python/package versions, operating system, notebook cell, chosen analysis mode/scenario, and the relevant exception. Do not include real patient records.

## Pull requests

1. Open a focused issue or explain the purpose of the change in your PR.
2. Describe which notebook cells changed and why; avoid unrelated notebook-output/metadata churn.
3. Run `python scripts/validate_notebook.py` and `python -m unittest discover -s tests -v`.
4. Include any relevant local verification results; do not claim that structural CI establishes scientific correctness.
5. Update documentation when changing interfaces, settings, or outputs.

The supplied notebook and README are kept unchanged in this starter bundle. Scientific and algorithmic edits require separate code review and validation.

## Licensing

The project license has **not** been established in the provided materials. Contributors and maintainers should agree on contribution and licensing terms before accepting contributions under an open-source license.
