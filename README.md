<p align="center">
  <img src="./docs/MLTrajectories_high_resolution.png"
       alt="MLTrajectories Logo"
       width="250">
</p>

# MLTrajectories: A Comprehensive Framework for Supervised and Semi-Supervised Machine Learning, Feature Engineering, and Classification
# MLTrajectories: A Comprehensive Framework for Supervised and Semi-Supervised Machine Learning, Feature Engineering, and Classification

[GitHub](https://github.com/radiuma-com/MLTrajectories)

**Source Code:** `MLTrajectories.ipynb`  
**MLTrajectories** is a comprehensive, configurable Python-based machine-learning framework designed for supervised and semi-supervised classification of tabular datasets. It integrates data preprocessing, feature selection, attribute extraction, classifier training, hyperparameter optimization, and model evaluation within a unified analytical workflow. The framework provides **five configurable analysis scenarios**, incorporating **65 feature-selection methods, 32 attribute-extraction methods, and 32 machine-learning classifiers**, enabling researchers to systematically explore and compare different machine-learning approaches. It supports CSV and Excel datasets (`.csv`, `.xlsx`, `.xls`), multiple dataset processing, missing-value imputation, feature scaling, stratified cross-validation, randomized hyperparameter search, and semi-supervised pseudo-labeling of unlabeled training observations.

**MLTrajectories** supports internal and independent external testing and evaluates classification performance using **Accuracy, Precision, Sensitivity, Specificity, F1-Score, AUC, NPV, FPR, FNR, and FDR**. It generates comprehensive Excel reports containing up to **11 worksheets**, including confusion matrices, selected features, attribute-extraction information, patient-wise predictions, cross-validation results, performance summaries, and SHAP-based feature-contribution analysis. By combining multiple analytical strategies with structured evaluation and reporting, MLTrajectories facilitates reproducible configuration, systematic comparison, and interpretation of machine-learning classification experiments. However, the compatibility of individual methods and their combinations depends on the selected analysis scenario, dataset characteristics, and implementation restrictions.

**Code Overview:** `MLTrajectories` is a Python-based machine-learning framework designed for supervised and semi-supervised classification of tabular datasets. It integrates data preprocessing, feature selection, attribute extraction, classifier training, hyperparameter optimization, cross-validation, and model evaluation within a unified analytical workflow. The framework supports **five analysis scenarios, 65 feature-selection methods, 32 attribute-extraction methods, and 32 classifiers**, enabling systematic comparison of different machine-learning trajectories. It accepts CSV and Excel datasets, supports internal and external testing, and generates comprehensive Excel reports containing classification metrics, patient-wise predictions, confusion matrices, and SHAP-based feature-contribution analysis.

The code provides three main configuration components:

- **Data and Output Configuration (Cells 3–4):** Controls training dataset files or directories, Excel worksheet selection, independent external testing datasets, internal testing percentages, the saved notebook path, and output directories through parameters such as `train_data_address`, `external_dataset_address`, `test_portion`, `notebook_path`, and `results_folder_address`.
- **Analysis Configuration (Cells 5–6):** Controls supervised and semi-supervised learning, five analysis scenarios, feature-selection and attribute-extraction methods, and classifier selection through `ANALYSIS_MODE`, `scenario`, `FEATURE_SELECTION_METHOD`, `ATTRIBUTE_EXTRACTION_METHOD`, and `Classifier`.
- **Model Training and Evaluation Configuration (Cell 6):** Controls cross-validation, reproducibility, feature preprocessing, and hyperparameter optimization through parameters including `N_FOLDS`, `RANDOM_SEED`, `NOF`, `SCALING_METHOD`, `IMPUTATION_STRATEGY`, and `RANDOM_SEARCH_N_ITER`.

**Analysis Modes:** `"Supervised"` performs classification using labeled observations, `"Semi-Supervised"` incorporates both labeled and unlabeled training observations through pseudo-labeling, and `"Both"` requests separate, sequential supervised and semi-supervised analyses. The five scenarios determine whether classification is performed directly or preceded by feature selection, attribute extraction, or both in different orders.

## 🔍 Table of Contents

- [🎥 YouTube Tutorials](#-youtube-tutorials)
- [🧩 Pipeline and Evaluation Design](#-pipeline-and-evaluation-design)
- [✨ Key Features](#-key-features)
- [📚 Code Usage](#-code-usage)
- [📂 Data Structure Requirements](#-data-structure-requirements)
- [📋 User-Controlled Parameters](#-user-controlled-parameters)
- [📊 Parameter Compatibility](#-parameter-compatibility)
- [📚 Code and Function Reference](#-code-and-function-reference)
- [📊 Output Structure](#-output-structure)
- [📁 Supported File Formats](#-supported-file-formats)
- [🎯 Code Examples](#-code-examples)
- [⚡ Performance Tips](#-performance-tips)
- [❓ Troubleshooting](#-troubleshooting)
- [🕒 Version History](#-version-history)
- [📬 Contact](#-contact)
- [🛠️ Maintenance](#️-maintenance)
- [👥 Authors](#-authors)
- [📚 Citation](#-citation)
- [🙏 Acknowledgment](#-acknowledgment)
- [📜 License](#-license)

## 🎥 YouTube Tutorials

Video 1 (Coming Soon)

## 🧩 Pipeline and Evaluation Design

The source builds a scikit-learn `Pipeline` in Section 22. Its stages follow this order:

```text
Input tabular dataset
  → PatientID / Outcome column standardization
  → Class selection and labeled/unlabeled handling
  → Labeled train/test split (or external test / training-only)
  → Stratified outer cross-validation, when eligible
  → Fold-local imputation
  → Fold-local scaling
  → Configured feature selection / attribute extraction stages
  → Classifier fitting and optional inner randomized search
  → Semi-supervised fold-local pseudo-labeling and refit (if selected)
  → Validation and held-out evaluation
  → Excel metrics, confusion counts, statistical summaries and SHAP percentages
```

For `apply_chi_square` and `apply_chi2_pvalue_selection`, a dedicated `MinMaxScaler(feature_range=(0, 1), clip=True)` is fitted on the corresponding training-fold input immediately before Chi-square feature selection. The fitted scaler and selected feature indices are retained and reused for validation and held-out test data without refitting. This also applies when Chi-square follows attribute extraction in Scenario 5. The global `SCALING_METHOD` setting and unrelated feature-selection trajectories are unchanged. `apply_chi_square` uses `SelectKBest(score_func=chi2)`; `apply_chi2_pvalue_selection` ranks features by Chi-square p-values. Neither method substitutes mutual information for Chi-square. Invalid inputs or undefined statistics produce informative errors or warnings; non-negative scaling alone does not establish that arbitrary continuous predictors are suitable for formal Chi-square significance testing.

## ✨ Key Features

- **Three analysis settings:** `Supervised`, `Semi-Supervised`, and `Both`.
- **Five processing scenarios:** direct classification, feature selection, attribute extraction, and two stage orderings.
- **65 registered feature-selection methods**, selectable by method name or numeric ID.
- **32 registered attribute-extraction methods**, with out-of-sample safeguards for incompatible methods.
- **32 registered classifiers**, including KNN, Extra Trees, logistic-regression variants, Random Forest, SVM, XGBoost, LightGBM, and ensemble models.
- **Stratified CV** with a configurable number of folds; unavailable/invalid fold configurations can skip CV.
- **Optional randomized hyperparameter search** inside training folds.
- **Missing numeric-feature imputation and configurable scaling** within fitted pipelines.
- **Semi-supervised fold-local pseudo-labeling** of unlabeled training records, followed by refitting.
- **Batch directory support** for supported Excel/CSV input files.
- **Excel reports** with confusion counts, fold results, averages, standard deviations, and SHAP feature contributions.
- **Excel-based explanations and confusion matrices:** PNG SHAP waterfall plots and fold confusion-matrix heatmaps are not generated by the current implementation.

## 📚 Code Usage

### Installation

Use a Python environment with Jupyter Notebook or JupyterLab and select the corresponding Python kernel. Cell 7 checks for missing dependencies and attempts to install them using the active Python interpreter. Alternatively, install the required packages in that environment before running the notebook:

```bash
python -m pip install numpy pandas scikit-learn xgboost lightgbm imbalanced-learn boruta shap scipy skrebate statsmodels openpyxl xlrd umap-learn
```

Internet access and permission to install packages are required if dependencies are missing. Check package compatibility in the chosen environment; no specific combination of dependency versions is guaranteed.

**Code compatibility note:** For directory processing or `ANALYSIS_MODE = "Both"` in Jupyter, set `notebook_path` to the actual saved notebook path and save your changes before running. Cell 7 reads the saved notebook to create subprocess workers when `__file__` is unavailable.

### Quick Start

1. **Prepare the data:** Use a `.csv`, `.xlsx`, or `.xls` file with patient IDs in the **first** column, numeric predictors between, and outcome in the **last** column (see Data Structure Requirements).
2. **Locate Cell 3**, headed `SECTION 3: USER DATASET SETTINGS`. Set `train_data_address`, optionally `train_sheet_name`, and choose `external_dataset_address`, `test_portion`, and `test_sheet_name`. For batch processing or `"Both"` mode in Jupyter, also set `notebook_path` to the current saved notebook.
3. **Locate Cell 4**, headed `SECTION 4: OUTPUT CONFIGURATION`. Set `results_folder_address` to a directory writable by your environment.
4. **Locate Cell 5**, headed `Section 5: SCENARIO CONFIGURATION`. Choose `scenario` (1–5).
5. **Locate Cell 6**, headed `SECTION 6: HYPERPARAMETER CONFIGURATION`. Choose `ANALYSIS_MODE`, `Classifier`, `FEATURE_SELECTION_METHOD`, `ATTRIBUTE_EXTRACTION_METHOD`, `N_FOLDS`, and `NOF`. Start with conservative selections and a small dataset.
6. **Check the Code compatibility note under [Installation](#installation)** before saving the notebook and running all cells. Successful output is an Excel file named from the input dataset and run timestamp in `results_folder_address` (see Output Structure).

### Analysis Modes

| `ANALYSIS_MODE` | Intended behavior | Output filename |
| --- | --- | --- |
| `"Supervised"` | Uses rows with observed outcome labels; removes missing-outcome rows before modeling | `<dataset>_YYYY-MM-DD_HH-MM-SS.xlsx` |
| `"Semi-Supervised"` | Retains missing-outcome rows for fold-local pseudo-labeling; requires both labeled and unlabeled records | `<dataset>_YYYY-MM-DD_HH-MM-SS.xlsx` |
| `"Both"` | Starts a supervised run followed by a separate semi-supervised run, sequentially | `supervised_<dataset>_YYYY-MM-DD_HH-MM-SS.xlsx` and `semi-supervised_<dataset>_YYYY-MM-DD_HH-MM-SS.xlsx` |

### Script Execution

- **Jupyter:** Open the notebook, configure Cells 3–6, and run all code cells in order. For a single dataset, `train_data_address` can be a supported file path. For batch processing, provide a directory containing supported input files.
- **Batch and Both mode in Jupyter:** Set `notebook_path` to the saved notebook file (for this attached revision, `r"MLTrajectories.ipynb"`, or its actual absolute path). Save configuration changes before execution because the subprocess reads code from the saved notebook, not unsaved cell edits. `"Both"` launches supervised and semi-supervised runs sequentially. The dispatcher ends the parent run after the subprocess runs complete.
- **Standalone script:** Export the configured notebook to a Python script using Jupyter and run the exported file from the appropriate Python environment (for example, `python MLTrajectories_3.py` if exported with that name). In script mode, Cell 7 uses `__file__` to launch worker processes.
- **Results:** Successful input/mode runs generate timestamped Excel workbooks in `results_folder_address`. See Output Structure for worksheet details and Troubleshooting for known limitations.

## 📂 Data Structure Requirements

| Requirement | Actual behavior |
| --- | --- |
| Supported data files | `.xlsx`, `.xls`, `.csv` |  
| Batch input | `train_data_address` may be a supported individual file or a **directory**; supported files in a directory are enumerated |  
| Patient ID column | **First column** becomes `PatientID` by default | 
| Outcome column | **Last column** becomes `Outcome` by default |
| Excel worksheet | `None` reads the first sheet; a named sheet can be configured |
| Test data | External file or internal labeled split, depending on settings |

**Example dataset** (illustrative column names, not an included sample file):

```csv
Patient_ID,Age,Biomarker_1,Biomarker_2,Outcome
P001,51,0.12,3.8,0
P002,63,0.25,4.2,1
P003,58,0.18,3.9,0
```

**Directory example** (illustrative):

```text
project/
├── Input/
│   ├── cohort_a.xlsx
│   └── cohort_b.csv
└── Results/
```

## 📋 User-Controlled Parameters

The settings below are the **literal values present in the uploaded source**, not recommended values for every research dataset.

### Analysis and data configuration

| Setting | Uploaded value | Purpose |
| --- | --- | --- |
| `train_data_address` | `r"Input_Directoey"` | Input directory/path, overridden by an internal environment variable during batch execution |
| `notebook_path` | `r"MLTrajectories_modified.ipynb"` | Saved notebook path for Jupyter subprocess execution; set it to the actual notebook filename, such as `r"MLTrajectories.ipynb"` for this revision |
| `results_folder_address` | `r"Output_Directory"` | Location for generated workbooks |
| `train_sheet_name` | `None` | Excel training worksheet; `None` selects first sheet |
| `external_dataset_address` | `"NO"` | No independent external test input configured |
| `test_sheet_name` | `None` | Excel external-test worksheet |
| `test_portion` | `"20%"` | Internal test fraction when an external test file is not selected |
| `ANALYSIS_MODE` | `"Semi-Supervised"` | Supervised, Semi-Supervised, or Both |
| `scenario` | `2` | Feature selection followed by classification |
| `RANDOM_SEED` | `42` | Random-number seed |
| `SELECTED_CLASSES` | `None` | Detect all nonmissing class labels by default |
| `CLASS_MAPPING` | `None` | Generate a dense numeric class mapping |
| `CLASS_SELECTION_PERCENT` | `None` | Keep all selected class rows by default |

### Models, features, and preprocessing

| Setting | Uploaded value | Purpose |
| --- | --- | --- |
| `Classifier` | `"1,2"` | User can select classifiers here |
| `FEATURE_SELECTION_METHOD` | `"1,2"` | User can select feature selection method(s) here |
| `ATTRIBUTE_EXTRACTION_METHOD` | `None` | User can select attribute extraction method(s) here |
| `NOF` | `5` | Controls the requested number of output features/components |
| `N_FOLDS` | `5` | Controls outer cross-validation folds |
| `CV_SHUFFLE` | `True` | Controls whether cross-validation samples are shuffled |
| `SCALING_METHOD` | `"StandardScaler"` | User can select feature scaling method |
| `IMPUTATION_STRATEGY` | `"mean"` | User can select numeric missing-value imputation strategy |
| `IMPUTATION_FILL_VALUE` | `0` | Fill value when constant imputation is selected |
| `RANDOM_SEARCH_N_ITER` | `5` | Randomized-search configurations to sample |
| `RANDOM_SEARCH_CV` | `3` | Maximum inner search folds, constrained by class counts |
| `RANDOM_SEARCH_SCORING` | `"accuracy"` | User can select search optimization metric here |
| `RANDOM_SEARCH_N_JOBS` | `-1` | Parallel search workers; `-1` uses all available processors |
| `RANDOM_SEARCH_VERBOSE` | `1` | Randomized-search verbosity |

### Configuration options supported in the source

| Variable | Supported choices documented or implemented |
| --- | --- |
| `ANALYSIS_MODE` | `"Supervised"`, `"Semi-Supervised"`, `"Both"`; explicit lowercase variants are normalized for `supervised` and `semi-supervised` |
| `scenario` | `1`, `2`, `3`, `4`, `5` |
| `FEATURE_SELECTION_METHOD` | Method name, numeric ID, comma-separated selections, `"all"`, or `None`/empty |
| `ATTRIBUTE_EXTRACTION_METHOD` | Method name, numeric ID, comma-separated selections, `"all"`, or `None`/empty |
| `Classifier` | Classifier name, numeric ID, comma-separated selections, or `"all"` |
| `SCALING_METHOD` | `MinMaxScaler`, `StandardScaler`, `RobustScaler`, `Normalizer`, `MaxAbsScaler`, `z-score`, or `None` |
| `IMPUTATION_STRATEGY` | `mean`, `median`, `mode`, `most_frequent`, `constant` |
| `RANDOM_SEARCH_SCORING` | `"accuracy"` (default), `"sensitivity"`, `"specificity"`, `"roc_auc"`, `"f1"`, or another valid single scikit-learn scorer (a valid scorer callable or `None` is also accepted) |

For binary classification, the custom `"sensitivity"` and `"specificity"` scorers use `sklearn.metrics.make_scorer` with `recall_score` and the higher and lower encoded classes, respectively (normally 1 and 0). Both custom scorers maximize the specified metric and require exactly two labeled outcome classes. Built-in scorers such as `"roc_auc"` and `"f1"` require compatibility with the chosen task and estimator; use an appropriate multiclass scorer for multiclass outcomes. Scoring names/types and the custom scorers' binary-class requirement are validated before the fold-level training exception handlers, so invalid scoring configurations raise an informative error instead of silently using default parameters. Other model-fitting/search failures may still trigger the existing default-parameter fallback.

### Scenarios

**Change in Cell 5 → `scenario`; choose method names in Cell 6.**

| Value | Actual order | Required selection in Cell 6 |
| ---: | --- | --- |
| `1` | Input Data → Classification | `Classifier`; feature methods not used |
| `2` | Feature Selection → Classification | `FEATURE_SELECTION_METHOD` and `Classifier` |
| `3` | Attribute Extraction → Classification | `ATTRIBUTE_EXTRACTION_METHOD` and `Classifier` |
| `4` | Feature Selection → Attribute Extraction → Classification | Both method settings and `Classifier` |
| `5` | Attribute Extraction → Feature Selection → Classification | Both method settings and `Classifier` |

### Feature-selection method IDs (65 feature-selection methods)

| ID | Exact method name | ID | Exact method name |
| ---: | --- | ---: | --- |
| 1 | `apply_chi_square` | 2 | `apply_correlation_coefficient` |
| 3 | `apply_mutual_information` | 4 | `apply_variance_threshold` |
| 5 | `apply_anova_f_test` | 6 | `apply_information_gain` |
| 7 | `apply_univariate_feature_selection` | 8 | `apply_lasso_fs` |
| 9 | `apply_rfe_fs` | 10 | `apply_elastic_net_fs` |
| 11 | `apply_sequential_feature_selector_func` | 12 | `apply_select_fdr` |
| 13 | `apply_select_fwe` | 14 | `apply_chi2_pvalue_selection` |
| 15 | `apply_anova_pvalue_selection` | 16 | `apply_feature_importance_rf` |
| 17 | `apply_permutation_importance_fs` | 18 | `apply_relief_f` |
| 19 | `apply_mutual_info_selection` | 20 | `apply_select_from_model_lr` |
| 21 | `apply_extra_trees_importance` | 22 | `apply_embedded_elastic_net` |
| 23 | `apply_pca_loadings_selection` | 24 | `apply_vif_selection` |
| 25 | `apply_stability_lasso_selection` | 26 | `apply_mutual_info_gain_ratio` |
| 27 | `apply_spearman_correlation` | 28 | `apply_redundancy_reduction` |
| 29 | `apply_bootstrap_selection` | 30 | `apply_roc_prefilter` |
| 31 | `apply_correlation_filtering_lasso` | 32 | `apply_repeatability_spearman_elasticnet` |
| 33 | `apply_lasso_logistic_regression` | 34 | `apply_random_forest_feature_selection` |
| 35 | `apply_boruta` | 36 | `apply_select_from_model` |
| 37 | `apply_univariable_logistic_regression_screening` | 38 | `apply_multivariable_logistic_regression_selection` |
| 39 | `apply_backward_stepwise_logistic_regression` | 40 | `apply_permutation_feature_importance` |
| 41 | `apply_random_forest_variable_importance` | 42 | `apply_breiman_cutler_permutation_importance` |
| 43 | `apply_gradient_boosting_variable_importance` | 44 | `apply_shap_top_k` |
| 45 | `apply_random_forest_minimal_depth` | 46 | `apply_random_forest_variable_hunting` |
| 47 | `apply_variable_hunting_with_importance` | 48 | `apply_recursive_feature_elimination` |
| 49 | `apply_linear_svm_rfe` | 50 | `apply_genetic_algorithm_feature_selection` |
| 51 | `apply_mifs` | 52 | `apply_mrmr` |
| 53 | `apply_relieff` | 54 | `apply_information_gain_ratio` |
| 55 | `apply_gini_index` | 56 | `apply_two_sample_t_test` |
| 57 | `apply_wilcoxon_rank_sum` | 58 | `apply_roc_auc_filtering` |
| 59 | `apply_pearson_correlation_filtering` | 60 | `apply_spearman_correlation_filtering` |
| 61 | `apply_correlation_based_redundancy_filtering` | 62 | `apply_covariance_pearson_redundancy_filtering` |
| 63 | `apply_pearson_spearman_redundancy_filtering` | 64 | `apply_vif_collinearity_filtering` |
| 65 | `apply_pearson_spearman_outcome_ranking` | — | — |

### Attribute-extraction method IDs (32 attribute extraction methods)

| ID | Exact method name | Status in this pipeline |
| ---: | --- | --- |
| 1 | `apply_pca` | Registered; requires valid fit/transform for the dataset |
| 2 | `apply_ica` | Registered; requires valid fit/transform for the dataset |
| 3 | `apply_t_sne` | **Explicitly rejected** by Cell 21 (Section 22) |
| 4 | `apply_umap_extraction` | Registered; requires valid fit/transform for the dataset |
| 5 | `apply_kernel_pca_extraction` | Registered; requires valid fit/transform for the dataset |
| 6 | `apply_truncated_svd_extraction` | Registered; requires valid fit/transform for the dataset |
| 7 | `apply_feature_agglomeration_extraction` | Registered; requires valid fit/transform for the dataset |
| 8 | `apply_isomap_extraction` | Registered; requires valid fit/transform for the dataset |
| 9 | `apply_gaussian_random_projection_extraction` | Registered; requires valid fit/transform for the dataset |
| 10 | `apply_sparse_random_projection_extraction` | Registered; requires valid fit/transform for the dataset |
| 11 | `apply_autoencoder_extraction` | **Explicitly rejected** by Cell 21 (Section 22) |
| 12 | `apply_autoencoder_deep` | **Explicitly rejected** by Cell 21 (Section 22) |
| 13 | `apply_truncated_pca` | Registered; requires valid fit/transform for the dataset |
| 14 | `apply_factor_analysis` | Registered; requires valid fit/transform for the dataset |
| 15 | `apply_sparse_pca` | Registered; requires valid fit/transform for the dataset |
| 16 | `apply_nmf` | Registered; requires valid fit/transform for the dataset |
| 17 | `apply_fastica` | Registered; requires valid fit/transform for the dataset |
| 18 | `apply_independent_component_analysis` | Registered; requires valid fit/transform for the dataset |
| 19 | `apply_locally_linear_embedding` | Registered; requires valid fit/transform for the dataset |
| 20 | `apply_mds` | **Explicitly rejected** by Cell 21 (Section 22) |
| 21 | `apply_isomap_alternative` | Registered; requires valid fit/transform for the dataset |
| 22 | `apply_lda_extraction` | Registered; requires valid fit/transform for the dataset |
| 23 | `apply_spectral_embedding_extraction` | **Explicitly rejected** by Cell 21 (Section 22) |
| 24 | `apply_mds_different_params` | **Explicitly rejected** by Cell 21 (Section 22) |
| 25 | `apply_t_sne_enhanced` | **Explicitly rejected** by Cell 21 (Section 22) |
| 26 | `apply_feature_hashing` | Registered; requires valid fit/transform for the dataset |
| 27 | `apply_umap_min_dist_extraction` | Registered; requires valid fit/transform for the dataset |
| 28 | `apply_kernel_pca_poly_extraction` | Registered; requires valid fit/transform for the dataset |
| 29 | `apply_diffusion_map_extraction` | **Explicitly rejected** by Cell 21 (Section 22) |
| 30 | `apply_pca_dictionary` | Registered; requires valid fit/transform for the dataset |
| 31 | `apply_principal_component_analysis` | Registered; requires valid fit/transform for the dataset |
| 32 | `apply_feature_agglomeration` | Registered; requires valid fit/transform for the dataset |

Of the 32 registered attribute-extraction methods, eight are explicitly rejected by the current predictive pipeline. The remaining 24 are subject to method, dataset, and fit/transform compatibility. Selecting `ATTRIBUTE_EXTRACTION_METHOD = "all"` also requests the eight unsupported methods; it does not exclude them automatically. Selecting `"all"` for any method or classifier registry does not guarantee that all trajectories will complete successfully.

**Examples:**

```python
# Scenario 2
FEATURE_SELECTION_METHOD = "1,2"
ATTRIBUTE_EXTRACTION_METHOD = None

# Scenario 3
FEATURE_SELECTION_METHOD = None
ATTRIBUTE_EXTRACTION_METHOD = "1"  # apply_pca
```

### Classifiers (32 classifiers)

| ID | Exact classifier name | ID | Exact classifier name |
| ---: | --- | ---: | --- |
| 1 | K-Nearest Neighbors | 2 | ExtraTrees |
| 3 | GaussianProcess | 4 | Gaussian Naive Bayes |
| 5 | LASSO Logistic Regression | 6 | Balanced Random Forest |
| 7 | Elastic Net Logistic Regression | 8 | Decision Tree |
| 9 | Logistic Regression | 10 | Linear Discriminant Analysis |
| 11 | Bernoulli Naive Bayes | 12 | Complement Naive Bayes |
| 13 | Random Forest | 14 | Ridge Classifier |
| 15 | Support Vector Machine | 16 | XGBoost |
| 17 | LightGBM | 18 | Multi-Layer Perceptron Classifier |
| 19 | Stacking | 20 | VEML |
| 21 | AdaBoost | 22 | Gradient Boosting Classifier |
| 23 | Bagging Classifier | 24 | HistGradient Boosting Classifier |
| 25 | Nearest Centroid | 26 | ExtraTreesClassifier_Variant |
| 27 | Dummy Classifier | 28 | ExtraTreesClassifier_New |
| 29 | GaussianNB_Variant | 30 | DecisionStump |
| 31 | LogisticRegressionCV | 32 | Stochastic Gradient Descent Classifier |

Examples:

```python
Classifier = "1"         # K-Nearest Neighbors
Classifier = "2"         # ExtraTrees
Classifier = "1,2"       # Compare two classifiers
Classifier = "Random Forest"  # Exact registered display name
Classifier = "all"       # Request every registered classifier
```

## 📊 Parameter Compatibility

| If you choose… | Check this first |
| --- | --- |
| `scenario = 1` | No selection/extraction methods are needed |
| `scenario = 2` | Nonempty feature selection setting |
| `scenario = 3` | Nonempty attribute extraction setting |
| `scenario = 4` or `5` | Both feature selection and attribute extraction methods; order depends on scenario |
| `ANALYSIS_MODE = "Supervised"` | Labeled outcomes and sufficient class sizes |
| `ANALYSIS_MODE = "Semi-Supervised"` | Some labeled and some unlabeled training rows; held-out test labels must be known |
| `ANALYSIS_MODE = "Both"` | Conducts separate supervised and semi-supervised analyses sequentially |
| `external_dataset_address != "NO"` | External file must exist; feature columns should align with training features; unseen classes are rejected | 
| `test_portion = 0` | No held-out test if no external dataset is configured; downstream **Cell 26 (Section 27)** expects external AUC when choosing a best external model, which may fail |  
| `N_FOLDS = 5` | Sufficient labeled observations in every class; code may skip CV if invalid |  
| `NOF = 5` | Compatible with available features/components and each method |  
| Chi-square selection | Both dedicated Chi-square methods fit a non-negative MinMaxScaler on training-fold inputs, reuse it for validation/test data, and do not fall back to mutual information; predictors must still meet relevant Chi-square assumptions |  
| `SCALING_METHOD = None` | No global scaling step; make sure models/methods support feature scales. Chi-square-specific non-negative preprocessing still applies when a dedicated Chi-square method is selected |  
| `RANDOM_SEARCH_SCORING = "sensitivity"` or `"specificity"` | Both custom scorers require binary outcomes; invalid scoring settings raise an informative error before fold training |

## 📚 Code and Function Reference

| Section | Purpose | Important implementation |
| --- | --- | --- |
| 1 | Developer guide | Instructions for extending the feature and classifier implementations (Markdown) |
| 2 | Google Drive setup | Commented optional Colab mount |
| 3 | Dataset settings | Input/test paths, saved notebook path, and sheet choices |
| 4 | Output configuration | Results folder |
| 5 | Scenario configuration | `scenario` |
| 6 | Hyperparameter configuration | Modes, classifiers, feature/extraction methods, CV, preprocessing, search grids |
| 7 | Imports and batch dispatch | Dependency check; subprocess mode/batch launching |
| 8 | Data preparation | `load_dataframe`, `standardize_dataset_columns`, `prepare_test_dataset` |
| 9 | Excel/report helpers | DataFrame worksheet and report helper functions |
| 10 | Metrics and autoencoder helpers | `compute_auc_and_specificity`; unimplemented autoencoder helpers |
| 11 | Feature selection implementations | Registered `apply_*` selector functions; dedicated Chi-square preprocessing |
| 12 | Attribute extraction implementations | Registered `apply_*` extractors |
| 13 | Method function mapping | `feature_selector_functions` |
| 14 | Classifier configuration | `AVAILABLE_CLASSIFIERS`, `CLASSIFIER_IDS`, `INVOLVED_CLASSIFIERS` |
| 15 | Active feature methods | Lists, numeric method IDs, configuration resolution |
| 16 | Dataset loading and filtering | Class selection, outcome cleanup, numeric features |
| 17 | Train/test preparation | Labeled stratification; held-out data; preprocessing input matrices |
| 18 | Dataset/preprocessing reporting | Dataset and class summary DataFrames |
| 19 | Outcome handling / CV setup | Fold objects and result containers |
| 20 | Trajectory enumeration | Stage combinations for each scenario |
| 21 | Model setup | Selected feature/classifier configurations |
| 22 | CV and model training | `FoldFeatureTransformer`, `_build_fold_pipeline`, scoring validation, model search/fit/pseudo-labeling (physical Cell 21) |
| 23 | Model evaluation | Fold-level metrics, predictions, confusion counts |
| 24 | Statistical aggregation | Aggregate results |
| 25 | Final Excel output | Creates core report worksheets |
| 26 | Completion checks | Confirms workbook sheets and prints status |
| 27 | SHAP contributions | SHAP calculation, `SHAP` worksheet addition, and best-AUC reporting (physical Cell 26) |

## 📊 Output Structure

**Output destination:** `results_folder_address` 

The output is an **Excel workbook per processed input/mode run**, conditional on execution reaching the reporting cells. The core workbook is created with **10 worksheets**; the SHAP reporting section adds the eleventh worksheet when reached.

| Excel sheet (exact spelling) | What it contains |
| --- | --- |
| `Confusion matrix` | Per-trajectory/fold confusion counts for training, validation and external/held-out test datasets (when available) |  
| `Dictionary` | Definitions of the five scenarios |  
| `Spliting` | Training/validation/test sample counts by fold; spelling is literal |  
| `Feature_Selection` | Selected feature names with method, fold, trajectory and classifier |  
| `Attribute_Extraction` | Attribute-extraction method report; the code currently prepares **empty extracted-value arrays**, so do not expect a patient-component matrix here |  
| `Classification_Results` | Validation and external-test metrics per trajectory/fold |  
| `Patient-wise_CV_Results` | Per-patient CV records and predictions |  
| `CV_Test_Results` | Held-out test records and predictions, with each test patient evaluated by every successfully trained fold |  
| `Average` | Aggregated mean metrics across available folds; missing/undefined metric values are excluded |  
| `STD` | Sample standard deviations across available folds (not confidence intervals); missing/undefined metric values are excluded |  
| `SHAP` | Per-trajectory/per-output-class feature contribution percentages where calculable |  

With all configured folds completed, `CV_Test_Results` contains one row per held-out patient per fold; for example, five folds and 100 held-out patients produce 500 fold-patient records, not 500 independent patients. Failed folds can leave missing results, and comparisons of trajectory averages may involve unequal numbers of successful folds. If held-out records do not cover all configured folds, a final row-count assertion may also fail.

**Best-AUC reporting:** Section 27 reads the `Average` worksheet and prints the trajectories with the highest finite mean CV AUC and highest finite mean external-test AUC separately. The current final step expects both values, so it may fail when external testing is disabled or no finite AUC is available. Choosing a trajectory based on its external-test AUC is exploratory comparison, not unbiased independent confirmation of the selected trajectory's performance.

### Classification performance measures

MLTrajectories calculates and reports **10 classification performance metrics** to evaluate model performance during cross-validation and external testing. The `Classification_Results` worksheet contains two metric groups: `CV_Results` and `CV_External_Test`. The formulas below describe binary classification.

| Metric | Formula |
| --- | :---: |
| **Accuracy** | $\displaystyle \frac{TP+TN}{TP+TN+FP+FN}$ |
| **Precision (Positive Predictive Value)** | $\displaystyle \frac{TP}{TP+FP}$ |
| **Sensitivity (Recall / True Positive Rate)** | $\displaystyle \frac{TP}{TP+FN}$ |
| **Specificity (True Negative Rate)** | $\displaystyle \frac{TN}{TN+FP}$ |
| **F1-Score** | $\displaystyle \frac{2\times\mathrm{Precision}\times\mathrm{Sensitivity}}{\mathrm{Precision}+\mathrm{Sensitivity}}=\frac{2TP}{2TP+FP+FN}$ |
| **Area Under the ROC Curve (AUC)** | $\displaystyle \int_{0}^{1}TPR(FPR)\,\mathrm{d}(FPR)$ |
| **Negative Predictive Value (NPV)** | $\displaystyle \frac{TN}{TN+FN}$ |
| **False Positive Rate (FPR)** | $\displaystyle \frac{FP}{FP+TN}$ |
| **False Negative Rate (FNR)** | $\displaystyle \frac{FN}{FN+TP}$ |
| **False Discovery Rate (FDR)** | $\displaystyle \frac{FP}{FP+TP}$ |

**Definitions:**

- **TP (True Positive):** Positive observations correctly classified as positive.
- **TN (True Negative):** Negative observations correctly classified as negative.
- **FP (False Positive):** Negative observations incorrectly classified as positive.
- **FN (False Negative):** Positive observations incorrectly classified as negative.
- **TPR:** True Positive Rate (Sensitivity).
- **FPR:** False Positive Rate.

**Binary class convention:** Outcome labels are internally encoded as dense numeric classes. In binary classification, the higher encoded class (normally 1) is treated as positive and the lower class (normally 0) as negative. This is also the convention used by the custom sensitivity and specificity scorers. The positive class is not automatically inferred from clinical meaning; verify `CLASS_MAPPING` and the resulting encoding.

**Multiclass evaluation:** Accuracy is overall accuracy. Precision, sensitivity (recall), and F1 use macro averaging over classes. Specificity, NPV, FPR, FNR, and FDR use per-class one-vs-rest calculations and average their defined values. Multiclass ROC-AUC uses one-vs-rest where valid scores and the necessary classes are present. AUC and other metrics may be undefined for incompatible evaluation partitions or estimators; such values are not interpreted as successful measurements.

### SHAP interpretation and figure limitation

Compute SHAP contribution percentages from fold validation observations using fitted models and training-fold background observations. The `SHAP` worksheet reports model explanations for each model output class (probability, decision score, or predicted-class indicator, depending on estimator support) across the validation observations, not only observations predicted as that class. Contributions are based on normalized absolute SHAP values and averaged over valid observations; percentages describe magnitude, not whether a feature increases or decreases the output. The current notebook generates no PNG SHAP waterfall plots or fold confusion-matrix heatmaps; SHAP calculations and Excel confusion matrices remain available.

### Workbook filenames

```text
Results/
├── Dataset_A_YYYY-MM-DD_HH-MM-SS.xlsx
├── Dataset_B_YYYY-MM-DD_HH-MM-SS.xlsx
└── ...
```

When `ANALYSIS_MODE = "Both"`, the two intended workbook filename prefixes are `supervised_` and `semi-supervised_`. The output location is controlled by `results_folder_address`.

## 📁 Supported File Formats

| Input format | Supported by dataset reader | Notes |
| --- | --- | --- |
| `.csv` | Yes | Uses `pandas.read_csv` |
| `.xlsx` | Yes | Uses `pandas.read_excel` and selected/first worksheet |
| `.xls` | Included in dispatch/loader | May require an additional Excel-reading engine depending on environment |

## 🎯 Code Examples

**Example 1: Supervised Classification Without Feature Selection (Scenario 1)**

Workflow: Input Data → Classification

```python
# CELL 3: 

train_data_address = r"/path/to/Input"
train_sheet_name = None

external_dataset_address = "NO"
test_sheet_name = None
test_portion = "20%"

# CELL 4: 

results_folder_address = r"/path/to/Results"

# CELL 5: SCENARIO CONFIGURATION

scenario = 1

# CELL 6: 

ANALYSIS_MODE = "Supervised"

FEATURE_SELECTION_METHOD = None
ATTRIBUTE_EXTRACTION_METHOD = None

Classifier = "1,2"

NOF = 5
N_FOLDS = 5
CV_SHUFFLE = True
RANDOM_SEED = 42

SCALING_METHOD = "StandardScaler"
IMPUTATION_STRATEGY = "mean"
IMPUTATION_FILL_VALUE = 0

RANDOM_SEARCH_N_ITER = 5
RANDOM_SEARCH_CV = 3
RANDOM_SEARCH_SCORING = "accuracy"
RANDOM_SEARCH_N_JOBS = -1
RANDOM_SEARCH_VERBOSE = 1
```

Expected results: Classification metrics, confusion matrices, patient-wise predictions, and available SHAP contributions for K-Nearest Neighbors and ExtraTrees.

**Example 2: Supervised Classification With Feature Selection (Scenario 2)**

Workflow: Feature Selection → Classification

```python
# CELL 3: 

train_data_address = r"/path/to/Input"
train_sheet_name = None

external_dataset_address = "NO"
test_sheet_name = None
test_portion = "20%"

# CELL 4: 

results_folder_address = r"/path/to/Results"

# CELL 5
scenario = 2

# CELL 6
ANALYSIS_MODE = "Supervised"

# 1 = Chi-square
# 2 = Correlation coefficient
FEATURE_SELECTION_METHOD = "1,2"

ATTRIBUTE_EXTRACTION_METHOD = None

# 1 = K-Nearest Neighbors
# 2 = ExtraTrees
Classifier = "1,2"

NOF = 5

N_FOLDS = 5
CV_SHUFFLE = True
RANDOM_SEED = 42

SCALING_METHOD = "StandardScaler"
IMPUTATION_STRATEGY = "mean"
```

Expected results: Classification performance for each selected feature-selection method and classifier combination.

**Example 3: Supervised Classification With Attribute Extraction (Scenario 3)**

Workflow: Attribute Extraction → Classification

```python
# CELL 3: 

train_data_address = r"/path/to/Input"
train_sheet_name = None

external_dataset_address = "NO"
test_sheet_name = None
test_portion = "20%"

# CELL 4: 

results_folder_address = r"/path/to/Results"

# CELL 5
scenario = 3

# CELL 6
ANALYSIS_MODE = "Supervised"

FEATURE_SELECTION_METHOD = None

# 1 = Principal Component Analysis (PCA)
ATTRIBUTE_EXTRACTION_METHOD = "1"

# 1 = K-Nearest Neighbors
# 2 = ExtraTrees
Classifier = "1,2"

NOF = 5

N_FOLDS = 5
CV_SHUFFLE = True
RANDOM_SEED = 42

SCALING_METHOD = "StandardScaler"
IMPUTATION_STRATEGY = "mean"
```

Expected results: Classification performance using PCA-based dimensionality reduction.

**Example 4: Feature Selection Followed by Attribute Extraction (Scenario 4)**

Workflow: Feature Selection → Attribute Extraction → Classification

```python
# CELL 3: 

train_data_address = r"/path/to/Input"
train_sheet_name = None

external_dataset_address = "NO"
test_sheet_name = None
test_portion = "20%"

# CELL 4: 

results_folder_address = r"/path/to/Results"

# CELL 5
scenario = 4

# CELL 6
ANALYSIS_MODE = "Supervised"

# Chi-square and correlation coefficient
FEATURE_SELECTION_METHOD = "1,2"

# Principal Component Analysis
ATTRIBUTE_EXTRACTION_METHOD = "1"

# K-Nearest Neighbors and ExtraTrees
Classifier = "1,2"

NOF = 5

N_FOLDS = 5
CV_SHUFFLE = True
RANDOM_SEED = 42

SCALING_METHOD = "StandardScaler"
IMPUTATION_STRATEGY = "mean"
```

Expected results: Performance comparisons of feature-selection, attribute-extraction, and classification trajectories.

**Example 5: Attribute Extraction Followed by Feature Selection (Scenario 5)**

Workflow: Attribute Extraction → Feature Selection → Classification

```python
# CELL 3: 

train_data_address = r"/path/to/Input"
train_sheet_name = None

external_dataset_address = "NO"
test_sheet_name = None
test_portion = "20%"

# CELL 4: 

results_folder_address = r"/path/to/Results"

# CELL 5
scenario = 5

# CELL 6
ANALYSIS_MODE = "Supervised"

# Principal Component Analysis
ATTRIBUTE_EXTRACTION_METHOD = "1"

# Correlation coefficient feature selection
FEATURE_SELECTION_METHOD = "2"

# K-Nearest Neighbors and ExtraTrees
Classifier = "1,2"

NOF = 5

N_FOLDS = 5
CV_SHUFFLE = True
RANDOM_SEED = 42

SCALING_METHOD = "StandardScaler"
IMPUTATION_STRATEGY = "mean"
```

Expected results: Performance comparisons of extraction-first machine-learning trajectories.

**Example 6: Semi-Supervised Classification With Feature Selection (Scenario 2)**

Workflow: Feature Selection → Classification, with semi-supervised pseudo-labeling

```python
# CELL 3: 

train_data_address = r"/path/to/Input"
train_sheet_name = None

external_dataset_address = "NO"
test_sheet_name = None
test_portion = "20%"

# CELL 4: 

results_folder_address = r"/path/to/Results"

# CELL 5
scenario = 2

# CELL 6
ANALYSIS_MODE = "Semi-Supervised"

FEATURE_SELECTION_METHOD = "1,2"
ATTRIBUTE_EXTRACTION_METHOD = None

Classifier = "1,2"

NOF = 5

N_FOLDS = 5
CV_SHUFFLE = True
RANDOM_SEED = 42

SCALING_METHOD = "StandardScaler"
IMPUTATION_STRATEGY = "mean"
```

Input requirement: The training dataset must contain both labeled and unlabeled observations. Missing outcomes identify unlabeled samples.

Expected results: Classification metrics and predictions generated using the implemented fold-local semi-supervised learning process.

**Example 7: Compare Supervised and Semi-Supervised Classification (Scenario 2)**

Workflow: Feature Selection → Classification, executed separately for both analysis modes

```python
# CELL 3: 

train_data_address = r"/path/to/Input"
train_sheet_name = None

external_dataset_address = "NO"
test_sheet_name = None
test_portion = "20%"

# CELL 4: 

results_folder_address = r"/path/to/Results"

# CELL 5
scenario = 2

# CELL 6
ANALYSIS_MODE = "Both"

FEATURE_SELECTION_METHOD = "1,2"
ATTRIBUTE_EXTRACTION_METHOD = None

Classifier = "1,2"

NOF = 5

N_FOLDS = 5
CV_SHUFFLE = True
RANDOM_SEED = 42

SCALING_METHOD = "StandardScaler"
IMPUTATION_STRATEGY = "mean"
```

Expected output files:

```text
Results/
├── supervised_DatasetName_YYYY-MM-DD_HH-MM-SS.xlsx
└── semi-supervised_DatasetName_YYYY-MM-DD_HH-MM-SS.xlsx
```

**Example 8: Supervised Classification With Independent External Testing (Scenario 2)**

Workflow: Feature Selection → Classification → External Test Evaluation

```python
# CELL 3: 

train_data_address = r"/path/to/Input"
train_sheet_name = None

# Independent external test dataset
external_dataset_address = r"/path/to/ExternalTest.xlsx"
test_sheet_name = None

# when an external dataset is configured
test_portion = "20%"

# CELL 4: 

results_folder_address = r"/path/to/Results"

# CELL 5: 

scenario = 2

# CELL 6:

ANALYSIS_MODE = "Supervised"

FEATURE_SELECTION_METHOD = "1,2"
ATTRIBUTE_EXTRACTION_METHOD = None

Classifier = "1,2"

NOF = 5
N_FOLDS = 5
CV_SHUFFLE = True
RANDOM_SEED = 42

SCALING_METHOD = "StandardScaler"
IMPUTATION_STRATEGY = "mean"
```

Expected results: Cross-validation metrics and independent external testing metrics recorded in the generated Excel workbook.

## ⚡ Performance Tips

1. **Start with a limited number of methods and classifiers.** Selecting multiple feature-selection methods, attribute-extraction methods, and classifiers increases the number of analytical trajectories and model-training operations.

2. **Optimize cross-validation and hyperparameter search settings.** Adjust `N_FOLDS`, `RANDOM_SEARCH_N_ITER`, and `RANDOM_SEARCH_CV` in **Cell 6** to balance computational cost and model evaluation requirements.

3. **Select the appropriate analysis scenario.** Use `scenario = 1` in **Cell 5** for direct classification when feature selection or attribute extraction is unnecessary. Scenarios 2–5 introduce additional processing stages and computational requirements.

4. **Control the number of selected features or extracted components.** Configure `NOF` in **Cell 6** according to the dataset's feature dimensionality and the requirements of the selected methods.

5. **Manage parallel processing and memory consumption.** Configure `RANDOM_SEARCH_N_JOBS` in **Cell 6** according to available CPU and memory resources. Using `-1` enables parallel execution across available processors and may increase memory usage.

6. **Ensure sufficient labeled observations for cross-validation.** Verify class distributions before selecting `N_FOLDS`, particularly when using stratified cross-validation or semi-supervised learning.

7. **Use compatible feature-selection and attribute-extraction methods.** Some registered attribute-extraction methods cannot transform unseen observations and are explicitly unsupported in the existing cross-validation pipeline.

8. **Prepare datasets carefully before analysis.** Ensure numeric feature columns, consistent outcome labels, unique patient IDs, and compatible training/testing features to minimize preprocessing and model-fitting failures.

9. **Use appropriate preprocessing settings.** Configure `SCALING_METHOD` and `IMPUTATION_STRATEGY` in **Cell 6** according to the selected algorithms and dataset characteristics. Preprocessing operations are fitted within training folds to avoid direct leakage from validation or testing observations. The two dedicated Chi-square methods additionally fit and retain a training-fold MinMaxScaler; the global scaling configuration remains unchanged.

10. **Limit computationally expensive experiments during initial testing.** Begin with a small dataset, fewer classifiers, and fewer feature-processing methods before expanding to comprehensive model comparisons.

11. **Review classification results and model stability.** Examine the `Average`, `STD`, `Classification_Results`, and `Confusion matrix` worksheets to assess predictive performance and variability across cross-validation folds.

12. **Preserve reproducibility.** Keep `RANDOM_SEED`, dataset versions, preprocessing settings, and model configurations consistent when comparing analytical trajectories.

13. **Interpret SHAP results appropriately.** The `SHAP` worksheet provides feature-contribution information where calculations succeed. These contributions describe model behavior and should not be interpreted as causal relationships.

14. **Consider execution environment limitations.** MLTrajectories uses subprocess-based execution for batch processing and `Both` mode. Script mode uses `__file__`; Jupyter mode falls back to the saved notebook specified by `notebook_path`. Set the correct path and save changes before starting the subprocess workflow.

15. **Benchmark performance on your own datasets.** The provided MLTrajectories notebook does not include verified execution-time, memory-consumption, or scalability benchmarks; therefore, no specific computational speed or performance guarantees are claimed.

## ❓ Troubleshooting

| Symptom | Likely source / check | 
| --- | --- |
| Input directory/file does not exist | `train_data_address` must point to a real input directory or supported dataset file |  
| No `.xlsx`, `.xls`, or `.csv` found | Add supported files to the input directory |  
| Jupyter batch or Both-mode subprocess fails to open the notebook | Set `notebook_path` to the actual saved notebook and save changes before launching; Cell 7 uses this fallback when `__file__` is unavailable | 
| Path resembles `E:\...` on Linux/JupyterHub | Replace Windows examples with valid server paths |  
| `No numeric feature columns were found` | Make predictor columns numeric and keep ID/outcome in first/last positions |  
| Unexpected labels or class-mapping failure | Check `SELECTED_CLASSES` and `CLASS_MAPPING` |  
| Semi-supervised mode complains about unlabeled/labeled data | Ensure both labeled and unlabeled training outcomes exist |  
| Patient-ID overlap error | Unique IDs within and across train/test sets are required when held-out test exists |  
| Cross-validation skipped or fails | Check class sizes, internal split, `N_FOLDS` |  
| Feature method fails | Check method input requirements and fit/transform support | 
| Invalid `RANDOM_SEARCH_SCORING` | Select a valid single scoring option; invalid scoring configurations are rejected before fold training |  
| Sensitivity/specificity scorer error | Both custom scorers require exactly two labeled outcome classes |  
| Chi-square selection fails or warns | Check invalid or constant predictors, undefined Chi-square statistics, and whether the predictors meet Chi-square assumptions; the dedicated methods do not substitute mutual information |  
| Linear Discriminant Analysis hyperparameter search fails | Its list-of-dictionaries grid is incompatible with the current dictionary-only search-grid prefixing code |  
| Some trajectories or folds are missing | Training failures are logged and excluded; some failed search attempts use default parameters. Mean metrics may use unequal numbers of successful folds. Check the execution log and available fold results |  
| Extractor rejected for unseen patients | Method is in `UNSUPPORTED_OUT_OF_SAMPLE_METHODS` |  
| Autoencoder method raises `NotImplementedError` | Autoencoder training path is not implemented |  
| Missing package / module | Install dependencies in the Code's active Python kernel |  
| Workbook absent | Look for earlier exceptions in training/report stages |  
| SHAP worksheet or final best-AUC step fails | SHAP calculations may fail or be unavailable; the final best-AUC step separately expects finite CV and external-test AUC, even in training-only mode |  
| PNG waterfall/heatmap files absent | The current implementation does not generate these figures; Excel-based confusion matrices and SHAP contributions remain available |  

### Get Help

- **Documentation:** Refer to [Installation](#installation), configuration, supported formats, and usage examples in this README.
- **Execution:** See the [**Script Execution**](#script-execution) section for standalone and embedded usage.
- **Troubleshooting:** Check the **Troubleshooting** section for common errors and solutions.
- **Issues and Bug Reports:** [GitHub Issues](https://github.com/radiuma-com/mltrajectories/issues).
- **Technical Support:** Contact the development team using the details in the **Contact** or **Maintenance** section. 

## 🕒 Version History
```text
v0.0.0

- Supervised and semi-supervised machine-learning classification
- Five configurable analysis scenarios
- 65 feature-selection methods
- 32 attribute-extraction methods
- 32 machine-learning classifiers
- Stratified cross-validation and hyperparameter optimization
- Internal and external test dataset evaluation
- Excel reporting of classification metrics, predictions, and SHAP feature contributions
- Implemented and validated custom sensitivity and specificity scorers for hyperparameter optimization; invalid scoring configurations raise informative errors
- Removed unused SHAP waterfall and fold confusion-matrix heatmap functions
- Implemented fold-local MinMax preprocessing for both Chi-square methods and removed the mutual-information fallback
```
## 📬 Contact

MLTrajectories is available **free of charge**.
For access, questions, or feedback:

**Dr. Mohammad R. Salmanpour (Team Lead)**  
📧[msalman@bccrc.ca](mailto:msalman@bccrc.ca) | [m.salmanpoor66@gmail.com](mailto:m.salmanpoor66@gmail.com), [m.salmanpour@ubc.ca](mailto:m.salmanpour@ubc.ca)

---

## 🛠️ Maintenance

For technical support and maintenance inquiries, please contact:

**Dr. Mohammad R. Salmanpour (Team Lead)**  
 msalman@bccrc.ca – m.salmanpoor66@gmail.com – m.salmanpour@ubc.ca

**Ramin Afrah (Maintainer)**  
 afrah.ramin@gmail.com

## 👥 Authors

- **Dr. Mohammad R. Salmanpour (Team Lead, Fund Provider, Evaluator, Backend Development, Code Refactoring, Debugging, Code Managemen)** – [msalman@bccrc.ca](mailto:msalman@bccrc.ca), [m.salmanpoor66@gmail.com](mailto:m.salmanpoor66@gmail.com), [m.salmanpour@ubc.ca](mailto:m.salmanpour@ubc.ca)
- **Ramin Afrah (Development, Code Refactoring, Debugging, and Code Management)** - [afrah.ramin@gmail.com](mailto:afrah.ramin@gmail.com)
- **Dr. Mehrdad Oveisi (Evaluator and Software Engineer)** 
- **Dr. Arman Rahmim (Fund Provider, Evaluator, and Advisor)** 

## 📚 Citation

Coming soon

## 📜 License

This open-source software is released under the MIT License, which grants permission to use, modify, and distribute it for any purpose, including research or commercial use, without requiring modified versions to be shared as open source. See the repository's `LICENSE` file for details, if present in your checkout.

---

## Support

- **Issues**: [GitHub Issues](https://github.com/radiuma-com/mltrajectories/issues)
- **Documentation**: This README and any additional guides provided with the repository checkout
- **Examples**: See Code Examples in this README, and `examples/basic_usage.py` if present in the repository checkout

## 🙏 Acknowledgment

- [💻 **Vir**tual **Collab**oration (VirCollab) Group, Vancouver, BC, Canada](https://vircollab.com/#/) 
- [🏭 **Tec**hnological **Vi**rtual **Co**llaboration **Corp**oration (TECVICO Corp.), Vancouver, BC, Canada](https://www.tecvico.com)  
- [🔬 **Qu**antitative **R**adiomolecular **I**maging and **T**herapy (Qurit) Lab, University of British Columbia, Vancouver, BC, Canada](https://www.qurit.ca)  
- [🏥 BC Cancer Research Institute, Department of Basic and Translational Research, Vancouver, BC, Canada](https://www.bccrc.ca/)  

