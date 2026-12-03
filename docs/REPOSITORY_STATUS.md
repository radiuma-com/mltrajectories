# Repository status and scope

This bundle contains the **original uploaded notebook and README without modification**, plus supporting files for GitHub maintenance.

- **Not a pip package:** No `pyproject.toml`, `setup.py`, package API, or executable entry point has been fabricated.
- **Not a new HTTP API:** The notebook is configured by editing notebook cells.
- **Notebook execution caution:** Cell 7's subprocess dispatcher relies on `__file__`; an ordinary interactive notebook may not define it. Automated repository checks deliberately do not execute the training pipeline.
- **No verified benchmark:** There is no independently validated execution-time, throughput, or predictive accuracy benchmark included.
- **No approved license in supplied source:** No license file is added automatically. A repository maintainer should select and approve a license before publicly claiming the project is open-source or granting usage rights.
- **Citation and release:** The supplied README says citation is pending and describes v0.0.0. This bundle does not claim an externally published release or DOI.
- **Security and privacy:** Do not publish patient-level data or results with identifiers. The ignore rules are a convenience, not a substitute for checking staged files before pushing.

The GitHub workflow validates repository structure only. It does not import scientific packages, train a model, process private datasets, or confirm scientific performance.
