# Results and reporting

When model execution succeeds, the pipeline writes dataset-specific timestamped `.xlsx` results to `results_folder_address` (configured in notebook cell 4). `ANALYSIS_MODE = "Both"` requests separately named supervised and semi-supervised outputs. File creation is conditional on successful training/report generation.

| Worksheet | Purpose |
|---|---|
| `Confusion matrix` | Per-trajectory/fold confusion counts |
| `Dictionary` | Workbook field/scenario descriptors |
| `Spliting` | Split information, retaining the notebook's spelling |
| `Feature_Selection` | Feature-selection records |
| `Attribute_Extraction` | Extractor-related reporting (not a full patient-by-component matrix in the supplied source) |
| `Classification_Results` | Validation and external-test metrics |
| `Patient-wise_CV_Results` | Patient-level CV predictions |
| `CV_Test_Results` | Held-out test predictions |
| `Average` | Means of reported metrics |
| `STD` | Standard deviations |
| `SHAP` | Feature contribution percentages when the SHAP stage completes |

The notebook reports Accuracy, Precision, Sensitivity, Specificity, F1-Score, AUC, NPV, FPR, FNR, and FDR. Undefined/unavailable quantities can be `NaN`. The source defines optional plotting helper functions at the end but does not automatically invoke them. SHAP contributions are explanatory model quantities, not causal effects.

Inspect the supplied README for its complete metric table and reporting details. Preserve your notebook version, input dataset version, and configured parameter values when comparing runs.
