# MLTrajectories quick start

This repository distributes the existing `MLTrajectories.ipynb` and its provided `README.md`. It is **not** a published Python library, an HTTP API, or a command-line tool.

## 1. Set up Python

The notebook metadata identifies a Python 3 kernel (original saved environment: Python 3.12.7), but there is no validated lockfile or guaranteed supported-version range.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip install notebook ipykernel
python -m ipykernel install --user --name mltrajectories --display-name "Python (MLTrajectories)"
```

On Windows PowerShell, activate using `.venv\Scripts\Activate.ps1` instead.

## 2. Prepare inputs

Place `.csv`, `.xlsx`, or `.xls` datasets in a local directory, for example `Input/`. **Never commit real patient-level datasets to GitHub.** The notebook treats the first column as a patient identifier, last as the outcome, and intermediate numeric columns as predictors. See [DATA_FORMAT.md](DATA_FORMAT.md).

## 3. Edit notebook settings

Open `MLTrajectories.ipynb` in Jupyter. **Cell numbers are 1-based notebook positions.**

| Cell | Settings to configure |
|---|---|
| 3 | `train_data_address`, `train_sheet_name`, `external_dataset_address`, `test_sheet_name`, `test_portion` |
| 4 | `results_folder_address` |
| 5 | `scenario` (1 to 5) |
| 6 | `ANALYSIS_MODE`, method IDs, `Classifier`, `N_FOLDS`, `NOF`, preprocessing/search settings |
| 27 | `SHAP_BACKGROUND_SAMPLES` |

`train_data_address` is a **directory**, not necessarily one file. `external_dataset_address = "NO"` selects the internal-test/training-only pathway. Choose paths that exist in your own environment.

## 4. Important execution limitation

**The uploaded notebook's cell 7 batch/mode dispatcher uses `__file__` and launches subprocesses.** A normal notebook kernel typically has no `__file__`, so installing packages and editing cells does **not** guarantee the end-to-end notebook will run. This repository deliberately leaves the scientific notebook unchanged. The included automated checks validate structure only; they do not train models or fix the dispatcher. Do not interpret a successful GitHub Actions check as a validated ML experiment.

## 5. Find results

On successful execution, the configured `results_folder_address` receives per-dataset `.xlsx` workbooks; the notebook writes 10 core worksheets and conditionally adds `SHAP`. See [OUTPUTS.md](OUTPUTS.md) and the existing README for details.
