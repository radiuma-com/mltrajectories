# Configuration map

These are **existing notebook variables**, not a new YAML/CLI/API configuration interface. Edit them in the numbered notebook cell. Values shown are values in the supplied notebook, not recommended experimental settings.

| Cell | Variable | Supplied value | Purpose |
|---:|---|---|---|
| 3 | `train_data_address` | `r"Input_Directoey"` | Directory containing input datasets |
| 3 | `train_sheet_name` | `None` | Training workbook worksheet |
| 3 | `external_dataset_address` | `"NO"` | Optional external test file |
| 3 | `test_sheet_name` | `None` | External-test worksheet |
| 3 | `test_portion` | `"20%"` | Internal test fraction when external test is absent |
| 4 | `results_folder_address` | `r"Output_Directory"` | Destination for reports |
| 5 | `scenario` | `2` | Pipeline stage order (1–5) |
| 6 | `ANALYSIS_MODE` | `"Semi-Supervised"` | Supervised, Semi-Supervised, or Both |
| 6 | `Classifier` | `"1,2"` | Registered classifier selection |
| 6 | `FEATURE_SELECTION_METHOD` | `"1,2"` | Feature-selection selection |
| 6 | `ATTRIBUTE_EXTRACTION_METHOD` | `None` | Attribute-extraction selection |
| 6 | `NOF` | `5` | Requested features/components |
| 6 | `N_FOLDS` | `5` | CV fold count |
| 6 | `CV_SHUFFLE` | `True` | CV shuffling |
| 6 | `RANDOM_SEED` | `42` | Random seed |
| 6 | `SCALING_METHOD` | `"StandardScaler"` | Scaling choice |
| 6 | `IMPUTATION_STRATEGY` | `"mean"` | Imputation choice |
| 6 | `IMPUTATION_FILL_VALUE` | `0` | Constant fill value when relevant |
| 6 | `RANDOM_SEARCH_N_ITER` | `5` | Inner randomized search candidates |
| 6 | `RANDOM_SEARCH_CV` | `3` | Inner CV folds |
| 6 | `RANDOM_SEARCH_SCORING` | `"accuracy"` | Search scoring |
| 6 | `RANDOM_SEARCH_N_JOBS` | `-1` | Search parallelism |
| 6 | `RANDOM_SEARCH_VERBOSE` | `1` | Search progress printing |
| 27 | `SHAP_BACKGROUND_SAMPLES` | `50` | SHAP background training samples maximum |

Cells 6 and later define other class-related settings and classifier-specific parameter grids; see the provided README and source code for exact names, values, and method IDs.

## Scenario compatibility

| `scenario` | Stages |
|---:|---|
| 1 | Input → Classification |
| 2 | Feature Selection → Classification |
| 3 | Attribute Extraction → Classification |
| 4 | Feature Selection → Attribute Extraction → Classification |
| 5 | Attribute Extraction → Feature Selection → Classification |

Scenarios 2–5 require the corresponding method selections. Registered extraction methods such as `apply_t_sne`, `apply_mds`, and the autoencoder placeholders are explicitly rejected for unseen observations in cell 22. Registration alone does not establish a runnable trajectory.

The source supports several methods/classifiers and complex hyperparameters; this guide is a quick reference, not a substitute for source validation. Changes in selections can increase CV × model-search computation dramatically.
