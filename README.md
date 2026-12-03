# MLTrajectories: Supervised and Semi-Supervised Tabular Machine-Learning Analysis

[GitHub](https://github.com/radiuma-com/MLTrajectories)

**Source Code:** `MLTrajectories.ipynb`  
**MLTrajectories** is a comprehensive, configurable Python-based machine-learning framework designed for supervised and semi-supervised classification of tabular datasets. It integrates data preprocessing, feature selection, attribute extraction, classifier training, hyperparameter optimization, and model evaluation within a unified analytical workflow. The framework provides **five configurable analysis scenarios**, incorporating **65 feature-selection methods, 32 attribute-extraction methods, and 32 machine-learning classifiers**, enabling researchers to systematically explore and compare different machine-learning approaches. It supports CSV and Excel datasets (`.csv`, `.xlsx`, `.xls`), multiple dataset processing, missing-value imputation, feature scaling, stratified cross-validation, randomized hyperparameter search, and semi-supervised pseudo-labeling of unlabeled training observations.

**MLTrajectories** supports internal and independent external testing and evaluates classification performance using **Accuracy, Precision, Sensitivity, Specificity, F1-Score, AUC, NPV, FPR, FNR, and FDR**. It generates comprehensive Excel reports containing up to **11 worksheets**, including confusion matrices, selected features, attribute-extraction information, patient-wise predictions, cross-validation results, performance summaries, and SHAP-based feature-contribution analysis. By combining multiple analytical strategies with structured evaluation and reporting, MLTrajectories facilitates reproducible configuration, systematic comparison, and interpretation of machine-learning classification experiments. However, the compatibility of individual methods and their combinations depends on the selected analysis scenario, dataset characteristics, and implementation restrictions.

**Code Overview:** `MLTrajectories` is a Python-based machine-learning framework designed for supervised and semi-supervised classification of tabular datasets. It integrates data preprocessing, feature selection, attribute extraction, classifier training, hyperparameter optimization, cross-validation, and model evaluation within a unified analytical workflow. The framework supports **five analysis scenarios, 65 feature-selection methods, 32 attribute-extraction methods, and 32 classifiers**, enabling systematic comparison of different machine-learning trajectories. It accepts CSV and Excel datasets, supports internal and external testing, and generates comprehensive Excel reports containing classification metrics, patient-wise predictions, confusion matrices, and SHAP-based feature-contribution analysis.

The code provides three main configuration components:

- **Data and Output Configuration (Cells 3–4):** Controls training dataset directories, Excel worksheet selection, independent external testing datasets, internal testing percentages, and output directories through parameters such as `train_data_address`, `external_dataset_address`, `test_portion`, and `results_folder_address`.
- **Analysis Configuration (Cells 5–6):** Controls supervised and semi-supervised learning, five analysis scenarios, feature-selection and attribute-extraction methods, and classifier selection through `ANALYSIS_MODE`, `scenario`, `FEATURE_SELECTION_METHOD`, `ATTRIBUTE_EXTRACTION_METHOD`, and `Classifier`.
- **Model Training and Evaluation Configuration (Cell 6):** Controls cross-validation, reproducibility, feature preprocessing, and hyperparameter optimization through parameters including `N_FOLDS`, `RANDOM_SEED`, `NOF`, `SCALING_METHOD`, `IMPUTATION_STRATEGY`, and `RANDOM_SEARCH_N_ITER`.

**Analysis Modes:** `"Supervised"` performs classification using labeled observations, `"Semi-Supervised"` incorporates both labeled and unlabeled training observations through pseudo-labeling, and `"Both"` requests separate supervised and semi-supervised analyses. The five scenarios determine whether classification is performed directly or preceded by feature selection, attribute extraction, or both in different orders.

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
- [🎯 Code Examples](#-Code-examples)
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
- **Optional plotting helper definitions** for best-AUC waterfall figures and fold confusion heatmaps. Their definitions appear near the end of the provided source, but that source does not call either `_best_save_fold_heatmaps` or `_best_save_waterfall`.

## 📚 Code Usage

### Quick Start

1. **Prepare the data:** Use a `.csv`, `.xlsx`, or `.xls` file with patient IDs in the **first** column, numeric predictors between, and outcome in the **last** column (see Data Structure Requirements).
2. **Locate Cell 3**, headed `SECTION 3: USER DATASET SETTINGS`. Set `train_data_address`, optionally `train_sheet_name`, and choose `external_dataset_address`, `test_portion`, and `test_sheet_name`.
3. **Locate Cell 4**, headed `SECTION 4: OUTPUT CONFIGURATION`. Set `results_folder_address` to a directory writable by your environment.
4. **Locate Cell 5**, headed `Section 5: SCENARIO CONFIGURATION`. Choose `scenario` (1–5).
5. **Locate Cell 6**, headed `SECTION 6: HYPERPARAMETER CONFIGURATION`. Choose `ANALYSIS_MODE`, `Classifier`, `FEATURE_SELECTION_METHOD`, `ATTRIBUTE_EXTRACTION_METHOD`, `N_FOLDS`, and `NOF`. Start with conservative selections and a small dataset.
6. **Check the Code compatibility note under Installation** before trying to run all cells. Successful output is an Excel file named from the input dataset and run timestamp in `results_folder_address` (see Output Structure).

### Analysis Modes

| `ANALYSIS_MODE` | Intended behavior | Excel filename |
| --- | --- | --- |
| `"Supervised"` | Uses rows with observed outcome labels; removes missing-outcome rows before modeling | `<dataset>_YYYY-MM-DD_HH-MM-SS.xlsx` |
| `"Semi-Supervised"` | Retains missing-outcome rows for fold-local pseudo-labeling; requires both labeled and unlabeled records | `<dataset>_YYYY-MM-DD_HH-MM-SS.xlsx` |
| `"Both"` | Starts a separate supervised run and a separate semi-supervised run | `supervised_<dataset>_YYYY-MM-DD_HH-MM-SS.xlsx` and `semi-supervised_<dataset>_YYYY-MM-DD_HH-MM-SS.xlsx` |

## 📂 Data Structure Requirements

| Requirement | Actual behavior | Where defined |
| --- | --- | --- |
| Supported data files | `.xlsx`, `.xls`, `.csv` |  |
| Batch input | `train_data_address` is treated as a **directory**; supported files are enumerated |  |
| Patient ID column | **First column** becomes `PatientID` by default | Cell **8**, `standardize_dataset_columns` |
| Outcome column | **Last column** becomes `Outcome` by default | Cell **8**, `standardize_dataset_columns` |
| Excel worksheet | `None` reads the first sheet; a named sheet can be configured |  |
| Test data | External file or internal labeled split, depending on settings |  |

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
| `train_data_address` | `r"E:\ML_classification\Input"` | Input directory/path, overridden by an internal environment variable during batch execution |
| `results_folder_address` | `r"E:\ML_classification\Results"` | Location for generated workbooks |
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
| `FEATURE_SELECTION_METHOD` | `"1,2"` or `None` | User can select feature selection method(s) here |
| `ATTRIBUTE_EXTRACTION_METHOD` | `"1,2"` or `None` | User can select attribute extraction method(s) here |
| `NOF` | `5` | user can control number of output features/components here |
| `N_FOLDS` | `5` | user can control Outer cross-validation folds here |
| `CV_SHUFFLE` | `True` | user can control whether the code use Shuffle CV samples or not |
| `SCALING_METHOD` | `"StandardScaler"` | User can select feature scaling method |
| `IMPUTATION_STRATEGY` | `"mean"` | User can select numeric missing-value imputation strategy |
| `IMPUTATION_FILL_VALUE` | `0` | Fill value when constant imputation is selected |
| `RANDOM_SEARCH_N_ITER` | `5` | Randomized-search configurations to sample |
| `RANDOM_SEARCH_CV` | `3` | Maximum inner search folds, constrained by class counts |
| `RANDOM_SEARCH_SCORING` | `"accuracy"` | User can select search optimization metric here |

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
| `RANDOM_SEARCH_SCORING` | Accuracy, sensitivity, specificity, ROC-AUC, or F1 selections are described in Section 6; see the script's actual scoring string handling before using another value |

### Scenarios

**Change in Cell 5 → `scenario`; choose method names in Cell 6.**

| Value | Actual order | Required selection in Cell 6 |
| ---: | --- | --- |
| `1` | Input Data → Classification | `Classifier`; feature methods not used |
| `2` | Feature Selection → Classification | `FEATURE_SELECTION_METHOD` and `Classifier` |
| `3` | Attribute Extraction → Classification | `ATTRIBUTE_EXTRACTION_METHOD` and `Classifier` |
| `4` | Feature Selection → Attribute Extraction → Classification | Both method settings and `Classifier` |
| `5` | Attribute Extraction → Feature Selection → Classification | Both method settings and `Classifier` |

### Feature-selection method IDs (65 feaure selection methods)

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
| 3 | `apply_t_sne` | **Explicitly rejected** by Cell 22 |
| 4 | `apply_umap_extraction` | Registered; requires valid fit/transform for the dataset |
| 5 | `apply_kernel_pca_extraction` | Registered; requires valid fit/transform for the dataset |
| 6 | `apply_truncated_svd_extraction` | Registered; requires valid fit/transform for the dataset |
| 7 | `apply_feature_agglomeration_extraction` | Registered; requires valid fit/transform for the dataset |
| 8 | `apply_isomap_extraction` | Registered; requires valid fit/transform for the dataset |
| 9 | `apply_gaussian_random_projection_extraction` | Registered; requires valid fit/transform for the dataset |
| 10 | `apply_sparse_random_projection_extraction` | Registered; requires valid fit/transform for the dataset |
| 11 | `apply_autoencoder_extraction` | **Explicitly rejected** by Cell 22 |
| 12 | `apply_autoencoder_deep` | **Explicitly rejected** by Cell 22 |
| 13 | `apply_truncated_pca` | Registered; requires valid fit/transform for the dataset |
| 14 | `apply_factor_analysis` | Registered; requires valid fit/transform for the dataset |
| 15 | `apply_sparse_pca` | Registered; requires valid fit/transform for the dataset |
| 16 | `apply_nmf` | Registered; requires valid fit/transform for the dataset |
| 17 | `apply_fastica` | Registered; requires valid fit/transform for the dataset |
| 18 | `apply_independent_component_analysis` | Registered; requires valid fit/transform for the dataset |
| 19 | `apply_locally_linear_embedding` | Registered; requires valid fit/transform for the dataset |
| 20 | `apply_mds` | **Explicitly rejected** by Cell 22 |
| 21 | `apply_isomap_alternative` | Registered; requires valid fit/transform for the dataset |
| 22 | `apply_lda_extraction` | Registered; requires valid fit/transform for the dataset |
| 23 | `apply_spectral_embedding_extraction` | **Explicitly rejected** by Cell 22 |
| 24 | `apply_mds_different_params` | **Explicitly rejected** by Cell 22 |
| 25 | `apply_t_sne_enhanced` | **Explicitly rejected** by Cell 22 |
| 26 | `apply_feature_hashing` | Registered; requires valid fit/transform for the dataset |
| 27 | `apply_umap_min_dist_extraction` | Registered; requires valid fit/transform for the dataset |
| 28 | `apply_kernel_pca_poly_extraction` | Registered; requires valid fit/transform for the dataset |
| 29 | `apply_diffusion_map_extraction` | **Explicitly rejected** by Cell 22 |
| 30 | `apply_pca_dictionary` | Registered; requires valid fit/transform for the dataset |
| 31 | `apply_principal_component_analysis` | Registered; requires valid fit/transform for the dataset |
| 32 | `apply_feature_agglomeration` | Registered; requires valid fit/transform for the dataset |

**Examples:**

```python
# Scenario 2
FEATURE_SELECTION_METHOD = "1,2"
ATTRIBUTE_EXTRACTION_METHOD = None

# Scenario 3
FEATURE_SELECTION_METHOD = None
ATTRIBUTE_EXTRACTION_METHOD = "1"  # apply_pca
```

### Classifiers (31 classifiers)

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

| If you choose… | Check this first | Related cells |
| --- | --- | --- |
| `scenario = 1` | No selection/extraction methods are needed |  |
| `scenario = 2` | Nonempty feature selection setting |  |
| `scenario = 3` | Nonempty, attribute extraction setting |  |
| `scenario = 4` or `5` | Both feature selection and attribute extraction methods; order depends on scenario |  |
| `ANALYSIS_MODE = "Supervised"` | Labeled outcomes and sufficient class sizes |  |
| `ANALYSIS_MODE = "Semi-Supervised"` | Some labeled and some unlabeled training rows; held-out test labels must be known |  |
| `ANALYSIS_MODE = "Both"` | Script subprocess support (`__file__`) |  |
| `external_dataset_address != "NO"` | External file must exist; feature columns should align with training features; unseen classes are rejected |  |
| `test_portion = 0` | No held-out test; downstream **Cell 27** expects external AUC when choosing a best external model, which may fail |  |
| `N_FOLDS = 5` | Sufficient labeled observations in every class; code may skip CV if invalid |  |
| `NOF = 5` | Compatible with available features/components and each method |  |
| Chi-square selection | Inputs must meet relevant chi-square requirements; some code uses a fallback |  |
| `SCALING_METHOD = None` | No scaling step; make sure models/methods support feature scales |  |

## 📚 Code and Function Reference

| Section | Purpose | Important implementation |
| --- | --- | --- |
| 1 | Google Drive setup | Commented optional Colab mount |
| 2 | Dataset settings | Input/test paths and sheet choices |
| 3 | Output configuration | Results folder |
| 5 | Scenario configuration | `scenario` |
| 6 | Hyperparameter configuration | Modes, classifiers, feature/extraction methods, CV, preprocessing, search grids |
| 7 | Imports and batch dispatch | Dependency check; subprocess mode/batch launching |
| 8 | Data preparation | `load_dataframe`, `standardize_dataset_columns`, `prepare_test_dataset` |
| 9 | Excel/report helpers | DataFrame worksheet and report helper functions |
| 10 | Metrics and autoencoder helpers | `compute_auc_and_specificity`; unimplemented autoencoder helpers |
| 11 | Feature selection implementations | Registered `apply_*` selector functions |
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
| 22 | CV and model training | `FoldFeatureTransformer`, `_build_fold_pipeline`, model search/fit/pseudo-labeling |
| 23 | Model evaluation | Fold-level metrics, predictions, confusion counts |
| 24 | Statistical aggregation | Aggregate results |
| 25 | Final Excel output | Creates core report worksheets |
| 26 | Completion checks | Confirms workbook sheets and prints status |
| 27 | SHAP contributions | SHAP calculation and `SHAP` worksheet addition |
| Final trailing block | Best-AUC helpers | Defines confusion heatmap and waterfall plotting functions; selects best-AUC model keys |

## 📊 Output Structure

**Output destination:** `results_folder_address` 

The output is **Excel workbook per processed input/mode run**, conditional on execution reaching the reporting cells. The core workbook is created with **10 worksheets** 

| Excel sheet (exact spelling) | What it contains | Created in cell |
| --- | --- | ---: |
| `Confusion matrix` | Per-trajectory/fold confusion counts for validation and external test |  |
| `Dictionary` | Definitions of the five scenarios |  |
| `Spliting` | Training/validation/test sample counts by fold; spelling is literal |  |
| `Feature_Selection` | Selected feature names with method, fold, trajectory and classifier |  |
| `Attribute_Extraction` | Attribute-extraction method report; the code currently prepares **empty extracted-value arrays**, so do not expect a patient-component matrix here |  |
| `Classification_Results` | Validation and external-test metrics per trajectory/fold |  |
| `Patient-wise_CV_Results` | Per-patient CV records and predictions |  |
| `CV_Test_Results` | Held-out test records and predictions |  |
| `Average` | Aggregated mean metrics |  |
| `STD` | Standard deviations across folds |  |
| `SHAP` | Per-trajectory/per-predicted-label feature contribution percentages where calculable |  |

### Classification performance measures

MLTrajectories calculates and reports **10 classification performance metrics** to evaluate model performance during cross-validation and external testing. The `Classification_Results` worksheet contains two metric groups: `CV_Results` and `CV_External_Test`.

| Metric | Formula |
| --- | --- |
| **Accuracy** | \(\displaystyle \frac{TP+TN}{TP+TN+FP+FN}\) |
| **Precision (Positive Predictive Value)** | \(\displaystyle \frac{TP}{TP+FP}\) |
| **Sensitivity (Recall / True Positive Rate)** | \(\displaystyle \frac{TP}{TP+FN}\) |
| **Specificity (True Negative Rate)** | \(\displaystyle \frac{TN}{TN+FP}\) |
| **F1-Score** | \(\displaystyle \frac{2\times Precision\times Sensitivity}{Precision+Sensitivity}=\frac{2TP}{2TP+FP+FN}\) |
| **Area Under the ROC Curve (AUC)** | \(\displaystyle \int_0^1 TPR(FPR)\,d(FPR)\) |
| **Negative Predictive Value (NPV)** | \(\displaystyle \frac{TN}{TN+FN}\) |
| **False Positive Rate (FPR)** | \(\displaystyle \frac{FP}{FP+TN}\) |
| **False Negative Rate (FNR)** | \(\displaystyle \frac{FN}{FN+TP}\) |
| **False Discovery Rate (FDR)** | \(\displaystyle \frac{FP}{FP+TP}\) |

**Definitions:**

- **TP (True Positive):** Positive observations correctly classified as positive.
- **TN (True Negative):** Negative observations correctly classified as negative.
- **FP (False Positive):** Negative observations incorrectly classified as positive.
- **FN (False Negative):** Positive observations incorrectly classified as negative.
- **TPR:** True Positive Rate (Sensitivity).
- **FPR:** False Positive Rate.

### SHAP interpretation and figure limitation

Compute SHAP contribution percentages from fold validation observations using fitted models. The`SHAP` worksheet reports model explanations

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

9. **Use appropriate preprocessing settings.** Configure `SCALING_METHOD` and `IMPUTATION_STRATEGY` in **Cell 6** according to the selected algorithms and dataset characteristics. Preprocessing operations are fitted within training folds to avoid direct leakage from validation or testing observations.

10. **Limit computationally expensive experiments during initial testing.** Begin with a small dataset, fewer classifiers, and fewer feature-processing methods before expanding to comprehensive model comparisons.

11. **Review classification results and model stability.** Examine the `Average`, `STD`, `Classification_Results`, and `Confusion matrix` worksheets to assess predictive performance and variability across cross-validation folds.

12. **Preserve reproducibility.** Keep `RANDOM_SEED`, dataset versions, preprocessing settings, and model configurations consistent when comparing analytical trajectories.

13. **Interpret SHAP results appropriately.** The `SHAP` worksheet provides feature-contribution information where calculations succeed. These contributions describe model behavior and should not be interpreted as causal relationships.

14. **Consider execution environment limitations.** MLTrajectories uses subprocess-based execution for batch processing and `Both` mode. Its existing `__file__` dependency can affect direct execution in Jupyter Notebook environments.

15. **Benchmark performance on your own datasets.** The provided MLTrajectories notebook does not include verified execution-time, memory-consumption, or scalability benchmarks; therefore, no specific computational speed or performance guarantees are claimed.

## ❓ Troubleshooting

| Symptom | Likely source / check | Exact cell to inspect |
| --- | --- | ---: |
| `Input directory does not exist` | `train_data_address` must be a real input directory |  |
| No `.xlsx`, `.xls`, or `.csv` found | Add supported files to the input directory |  |
| `NameError: __file__ is not defined` | Cell 7's subprocess batch dispatcher requires a script path; ordinary Code cells do not provide it |  |
| Path resembles `E:\...` on Linux/JupyterHub | Replace Windows examples with valid server paths |  |
| `No numeric feature columns were found` | Make predictor columns numeric and keep ID/outcome in first/last positions |  |
| Unexpected labels or class-mapping failure | Check `SELECTED_CLASSES` and `CLASS_MAPPING` |  |
| Semi-supervised mode complains about unlabeled/labeled data | Ensure both labeled and unlabeled training outcomes exist |  |
| Patient-ID overlap error | Unique IDs within and across train/test sets are required when held-out test exists |  |
| Cross-validation skipped or fails | Check class sizes, internal split, `N_FOLDS` |  |
| Feature method fails | Check method input requirements and fit/transform support |  |
| Extractor rejected for unseen patients | Method is in `UNSUPPORTED_OUT_OF_SAMPLE_METHODS` |  |
| Autoencoder method raises `NotImplementedError` | Autoencoder training path is not implemented |  |
| Missing package / module | Install dependencies in the Code's active Python kernel |  |
| Workbook absent | Look for earlier exceptions in training/report stages |  |
| SHAP worksheet or final best-AUC step fails | SHAP may be unavailable; final step expects finite CV/external AUC |  |
| PNG waterfall/heatmap files absent | Corresponding plot functions are **not invoked** in the uploaded Code |  |

### Get Help

- **Documentation:** Refer to this README for installation, configuration, supported formats, and usage examples.
- **Execution:** See the **Script Execution** section for standalone and embedded usage.
- **Troubleshooting:** Check the **Troubleshooting** section for common errors and solutions.
- **Issues and Bug Reports:** [GitHub Issues](https://github.com/radiuma-com/mltrajectories/issues).
- **Technical Support:** Contact the development team using the details in the **Contact** or **Maintenance** section. 

## 🕒 Version History
text
'''
v0.0.0

- Supervised and semi-supervised machine-learning classification
- Five configurable analysis scenarios
- 65 feature-selection methods
- 32 attribute-extraction methods
- 32 machine-learning classifiers
- Stratified cross-validation and hyperparameter optimization
- Internal and external test dataset evaluation
- Excel reporting of classification metrics, predictions, and SHAP feature contributions
'''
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

This open-source software is released under the MIT License, which grants permission to use, modify, and distribute it for any purpose, including research or commercial use, without requiring modified versions to be shared as open source. See the LICENSE file for details.

---

## Support

- **Issues**: [GitHub Issues](https://github.com/radiuma-com/mltrajectories/issues)
- **Documentation**: This README and the included guides
- **Examples**: See `examples/basic_usage.py`

## 🙏 Acknowledgment

- [🔬 **Qu**antitative **R**adiomolecular **I**maging and **T**herapy (Qurit) Lab, University of British Columbia, Vancouver, BC, Canada](https://www.qurit.ca)  
- [🏥 BC Cancer Research Institute, Department of Basic and Translational Research, Vancouver, BC, Canada](https://www.bccrc.ca/)  
- [💻 **Vir**tual **Collab**oration (VirCollab) Group, Vancouver, BC, Canada](https://vircollab.com/#/) 
- [🏭 **Tec**hnological **Vi**rtual **Co**llaboration **Corp**oration (TECVICO Corp.), Vancouver, BC, Canada](https://www.tecvico.com)  
