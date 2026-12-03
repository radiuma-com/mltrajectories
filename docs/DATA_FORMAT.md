# Data format and privacy

## Supported file formats

The notebook's data reader accepts `.csv`, `.xlsx`, and `.xls`. Files are enumerated from the directory in `train_data_address`. For Excel files, `train_sheet_name` selects the worksheet; `None` selects the first sheet. External testing has its own `external_dataset_address` and `test_sheet_name`.

## Expected columns

| Position | Meaning |
|---|---|
| First | Patient identifier, standardized to `PatientID` |
| Middle | Numeric features used for classification |
| Last | Class/outcome, standardized to `Outcome` |

Illustrative **schema only**:

```csv
Patient_ID,Feature_A,Feature_B,Outcome
example_001,1.1,2.4,0
example_002,1.5,2.9,1
example_003,1.3,2.6,
```

The above is not a suitable complete training dataset. Semi-supervised analysis requires both labeled and unlabeled training observations; stratified splitting and cross-validation require adequate numbers of labeled examples per class. For supported testing configurations, patient IDs must satisfy the notebook's uniqueness/non-overlap checks. Training and external-test numeric predictors must align.

## Privacy and security

Real research datasets can contain sensitive patient information. Keep inputs and results in access-controlled storage, avoid identifiable IDs in public issues, and do not upload actual patient datasets, exported workbook results, tokens, credentials, or logs containing identifiable information to GitHub. `Input/` and `Results/` are excluded from version control by default.
