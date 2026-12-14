# Data Preprocessing and Class Imbalance

## 1. Overview

This document describes the data preprocessing, feature engineering, dataset partitioning and class imbalance strategies implemented in Phase 4 of the Credit Card Fraud Detection project.

The main objective is to establish a reproducible machine learning foundation while reducing the risk of data leakage and preserving the original dataset.

**Author:** Isaias Oliveira

**Phase:** Phase 4 — Data Preprocessing and Class Imbalance

## 2. Modeling Dataset

A separate modeling dataset was created by removing exact duplicate rows from the original dataset.

| Metric | Original dataset | Modeling dataset |
|---|---:|---:|
| Transactions | 284,807 | 283,726 |
| Columns | 31 | 31 |
| Legitimate transactions | 284,315 | 283,253 |
| Fraudulent transactions | 492 | 473 |
| Fraud rate | 0.172749% | 0.166710% |

A total of 1,081 duplicate observations were removed from the modeling copy, including 19 fraudulent observations.

The original dataset remains unchanged.

### Methodological Decision

Deduplication was introduced to reduce the risk of identical observations appearing in different dataset partitions.

Since the dataset does not provide a unique transaction identifier, exact duplicates cannot be conclusively classified as invalid transactions.

This decision extends the original DIO challenge requirements.

## 3. Feature and Target Separation

The modeling dataset was separated into:

- X: 30 input features.
- y: Binary classification target.

Input features:

- Time.
- Amount.
- V1 through V28.

Target:

- Class 0: Legitimate transaction.
- Class 1: Fraudulent transaction.

The target variable is excluded from the input features.

All input features were validated for finite values, duplicate observations and alignment with target labels.

## 4. Stratified Dataset Partitioning

The dataset was divided using scikit-learn train_test_split with stratification and random_state=42.

| Dataset | Transactions | Legitimate | Fraud | Fraud rate |
|---|---:|---:|---:|---:|
| Training | 170,235 | 169,951 | 284 | 0.166828% |
| Validation | 56,745 | 56,651 | 94 | 0.165653% |
| Test | 56,746 | 56,651 | 95 | 0.167413% |
| Total | 283,726 | 283,253 | 473 | 0.166710% |

### Partition Responsibilities

- Training: Model fitting and preprocessing parameter estimation.
- Validation: Model comparison and decision threshold selection.
- Test: Final model evaluation after model selection.

The validation and test datasets retain their natural class distributions.

## 5. Data Leakage Prevention

The following controls were implemented:

- Disjoint row indices across partitions.
- Complete transaction reconciliation.
- Complete fraudulent observation reconciliation.
- Feature and target index alignment.
- Feature hash overlap detection.
- Training-only preprocessing parameter estimation.
- Training-only resampling.

### Feature Hash Validation

| Comparison | Overlapping hashes |
|---|---:|
| Training vs Validation | 0 |
| Training vs Test | 0 |
| Validation vs Test | 0 |

No identical feature hash overlap was detected between partitions.

These controls reduce duplicate-related leakage risks but do not eliminate every possible form of data leakage.

## 6. Feature Engineering

### Transaction Amount Transformation

The Amount feature is transformed using NumPy log1p:

`AmountLog = ln(1 + Amount)`

The transformation reduces skewness and supports zero-valued observations.

The inverse transformation, np.expm1, was also validated.

### Feature Standardization

StandardScaler was fitted exclusively on training data.

The learned parameters were subsequently applied to validation and test data.

Example results for the Time feature:

| Dataset | Scaled mean | Scaled standard deviation |
|---|---:|---:|
| Training | 0.000000 | 1.000000 |
| Validation | -0.010655 | 0.999183 |
| Test | -0.007753 | 0.997947 |

Training-only parameter estimation prevents evaluation datasets from influencing fitted preprocessing statistics.

## 7. Preprocessing Architecture

A reusable scikit-learn ColumnTransformer was implemented.

| Feature group | Transformation |
|---|---|
| Amount | FunctionTransformer with Log1p, followed by StandardScaler |
| Time | StandardScaler |
| V1–V28 | StandardScaler |

All 30 input features were preserved.

### Transformed Dataset Dimensions

| Dataset | Rows | Features |
|---|---:|---:|
| Training | 170,235 | 30 |
| Validation | 56,745 | 30 |
| Test | 56,746 | 30 |

All transformed feature values were validated for numerical finiteness.

The FunctionTransformer configuration was adjusted to use validate=False, supported by explicit numerical validation controls.

A dedicated diagnostic confirmed zero warnings across the standalone transformer, Amount Pipeline and complete ColumnTransformer during the tested fitting operations.

### Cross-Validation Requirements

The preprocessing component must be fitted independently within each training fold.

Previously transformed datasets must not be used as input for cross-validation when preprocessing parameters were estimated from the complete training partition.

## 8. Class Weight Analysis

Balanced class weights were calculated using training labels only.

| Class | Observations | Balanced weight |
|---|---:|---:|
| Legitimate | 169,951 | 0.500836 |
| Fraud | 284 | 299.709507 |

Total weighted contribution:

- Legitimate class: 85,117.50.
- Fraud class: 85,117.50.

The corresponding initial XGBoost scale_pos_weight value is:

`598.419014`

These weights are experimental starting points and do not guarantee optimal predictive performance.

## 9. Resampling Strategies

Six resampling configurations were implemented using imbalanced-learn.

| Strategy | Legitimate | Minority class | Total | Minority proportion |
|---|---:|---:|---:|---:|
| Original | 169,951 | 284 | 170,235 | 0.166828% |
| Class Weight | 169,951 | 284 | 170,235 | 0.166828% |
| Undersampling 0.1 | 2,840 | 284 | 3,124 | 9.090909% |
| Undersampling 1.0 | 284 | 284 | 568 | 50% |
| Oversampling 0.1 | 169,951 | 16,995 | 186,946 | 9.090860% |
| Oversampling 1.0 | 169,951 | 169,951 | 339,902 | 50% |
| SMOTE 0.1 | 169,951 | 16,995 | 186,946 | 9.090860% |
| SMOTE 1.0 | 169,951 | 169,951 | 339,902 | 50% |

![Resampling Strategy Comparison](../reports/figures/08_resampling_comparison.png)

### Random Undersampling

Reduces the majority class population.

Main limitation: Potential loss of relevant legitimate transaction patterns.

### Random Oversampling

Replicates minority class observations.

Main limitation: Increased risk of overfitting repeated observations.

### SMOTE

Generates synthetic minority observations using interpolation between neighboring minority samples.

Main limitation: Synthetic observations may not fully represent realistic fraudulent behavior.

### Class Weight

Increases the contribution of minority class observations without changing the dataset size.

Main limitation: Potential increase in false positive predictions.

No strategy has yet been selected as superior.

## 10. Resampling and Cross-Validation

All resampling demonstrations were performed exclusively on training data.

During model optimization, preprocessing and resampling must be integrated into an imbalanced-learn Pipeline.

The expected training flow is:

`Training fold → Preprocessing → Resampling → Classifier`

Evaluation folds must not undergo resampling.

## 11. Reproducible Evidence

The following aggregated CSV evidence files were generated:

- [Dataset Partition Summary](../reports/evidence/preprocessing_split_summary.csv)
- [Feature Overlap Summary](../reports/evidence/preprocessing_overlap_summary.csv)
- [Scaler Summary](../reports/evidence/preprocessing_scaler_summary.csv)
- [Feature Statistics](../reports/evidence/preprocessing_feature_statistics.csv)
- [Class Weights](../reports/evidence/preprocessing_class_weights.csv)
- [Resampling Summary](../reports/evidence/preprocessing_resampling_summary.csv)

The six evidence files contain 49 aggregated records.

The notebook validates exported CSV content against the corresponding in-memory DataFrames.

Eight PNG figures are available across the project, with eight distinct SHA-256 hashes.

Raw and resampled transaction datasets are excluded from the repository.

## 12. Quality Assurance

| Control | Result |
|---|---|
| Automated unit tests | 30 passed |
| Core Python package coverage | 100% |
| Minimum required coverage | 95% |
| Ruff lint | Passed |
| Ruff formatting | 14 files compliant |
| Preprocessing warning diagnostic | Zero warnings |
| Feature overlap validation | Passed |
| Class weight validation | Passed |
| Resampling configurations | 6/6 validated |
| Structured preprocessing evidence | 6 CSV files |
| Graphical evidence | 8 PNG files |
| Unique graphical evidence hashes | 8 |
| Original dataset integrity | Preserved |

The reported unit test coverage applies to the existing core Python package.

Preprocessing operations are currently validated through notebook assertions and reconciliation controls.

## 13. Dataset Integrity

The original local dataset SHA-256 remains:

`76274B691B16A6C49D3F159C883398E03CCD6D1EE12D9D8EE38F4B4B98551A89`

## 14. Limitations

- Exact duplicates may represent legitimate repeated transactions.
- Random stratified splitting does not reproduce a chronological production deployment.
- The complete dataset was previously examined during exploratory analysis.
- The dataset does not contain customer or card identifiers.
- PCA features limit direct business interpretation.
- Synthetic observations are not independently observed fraudulent transactions.
- Predictive model performance has not yet been evaluated.

## 15. Next Phase

Phase 5 — Machine Learning Model Training:

- Train an unweighted Logistic Regression baseline.
- Evaluate balanced class weights.
- Compare undersampling, oversampling and SMOTE.
- Train Random Forest.
- Train XGBoost.
- Evaluate fraud-specific precision, recall, F1-score and Average Precision.
- Compare candidate models using validation data.
- Reserve test-set predictive performance for final evaluation.