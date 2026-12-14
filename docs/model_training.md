# Machine Learning Model Training

## 1. Overview

This phase implements and evaluates supervised machine learning models for credit card fraud detection.

The objective is to identify classification configurations capable of detecting fraudulent transactions while maintaining acceptable precision and operational false positive rates.

## 2. Dataset

| Dataset | Transactions | Fraudulent |
|---|---:|---:|
| Original dataset | 284,807 | 492 |
| Modeling dataset | 283,726 | 473 |
| Training | 170,235 | 284 |
| Validation | 56,745 | 94 |
| Test | 56,746 | 95 |

The original dataset was preserved.

A total of 1,081 exact duplicate observations were removed from the modeling dataset to mitigate duplicate-related data leakage.

The test partition remains reserved for final model performance evaluation.

## 3. Machine Learning Architecture

The classification pipelines integrate preprocessing, optional resampling and model training.

Preprocessing includes:

- Logarithmic transformation of transaction amounts using NumPy log1p.
- Numerical standardization using StandardScaler.
- Feature-specific transformations using ColumnTransformer.
- Preservation of all 30 input features.
- Training-only estimation of preprocessing parameters.

Resampling operations are integrated into imbalanced-learn pipelines and applied exclusively during model fitting.

## 4. Classification Experiments

Seventeen classification experiments were conducted across three machine learning algorithms.

### 4.1. Logistic Regression

Eight configurations:

- Original distribution.
- Class Weight.
- Undersampling 0.1.
- Undersampling 1.0.
- Oversampling 0.1.
- Oversampling 1.0.
- SMOTE 0.1.
- SMOTE 1.0.

Logistic Regression provides an interpretable classification baseline and supports the evaluation of alternative class imbalance strategies.

### 4.2. Random Forest

Four configurations:

- Original distribution.
- Class Weight.
- Balanced Subsample.
- Oversampling 0.1.

Random Forest introduces nonlinear classification capabilities through an ensemble of decision trees.

### 4.3. XGBoost

Five configurations:

- Original distribution.
- Weight 10.
- Weight 100.
- Full Class Weight.
- Oversampling 0.1.

XGBoost introduces gradient boosting and configurable positive-class weighting.

## 5. Evaluation Methodology

All experiments were evaluated using the same validation partition and a default decision threshold of 0.5.

Evaluation metrics include:

- Accuracy.
- Precision.
- Recall.
- F1 score.
- ROC AUC.
- Average Precision.
- True positives.
- True negatives.
- False positives.
- False negatives.
- Training execution time.

ROC and Precision-Recall curves were generated for all 17 configurations.

## 6. Best Classification Results

| Metric | Model | Strategy | Score |
|---|---|---|---:|
| Accuracy | XGBoost | Weight 10 | 0.999471 |
| Precision | Random Forest | Oversampling 0.1 | 0.944444 |
| Recall | Logistic Regression | Class Weight | 0.840426 |
| F1 | XGBoost | Weight 10 | 0.827586 |
| ROC AUC | Random Forest | Original | 0.972819 |
| Average Precision | Random Forest | Class Weight | 0.796308 |

The highest accuracy was shared by three configurations.

The highest recall was shared by four Logistic Regression configurations.

No individual classification configuration dominated every evaluation metric.

## 7. Operational Performance Analysis

| Model | Strategy | Detected frauds | Missed frauds | False positives |
|---|---|---:|---:|---:|
| Logistic Regression | Original | 49 | 45 | 7 |
| Logistic Regression | Class Weight | 79 | 15 | 1,343 |
| Logistic Regression | Oversampling 0.1 | 76 | 18 | 131 |
| Random Forest | Oversampling 0.1 | 68 | 26 | 4 |
| Random Forest | Balanced Subsample | 69 | 25 | 5 |
| Random Forest | Class Weight | 73 | 21 | 12 |
| XGBoost | Weight 10 | 72 | 22 | 8 |
| XGBoost | Oversampling 0.1 | 73 | 21 | 12 |
| XGBoost | Full Class Weight | 75 | 19 | 35 |

The results demonstrate the trade-off between fraud detection and operational false alarms.

Class weighting and resampling should not be selected solely according to recall.

## 8. Pareto Frontier Analysis

A Pareto frontier was calculated using two operational objectives:

- Maximize detected fraudulent transactions.
- Minimize false positive alerts.

Eight nondominated configurations were identified at the default decision threshold, including configurations with identical operational results.

The Pareto frontier supports candidate selection for subsequent threshold optimization.

## 9. ROC Analysis

Random Forest Original achieved the highest ROC AUC:

**0.972819**

The ROC analysis also examined the low false positive region, which is particularly relevant for financial fraud detection systems.

## 10. Precision-Recall Analysis

Random Forest Class Weight achieved the highest Average Precision:

**0.796308**

Precision-Recall analysis is particularly relevant because fraudulent transactions represent a very small proportion of the dataset.

An exploratory target region was defined using:

- Precision greater than or equal to 0.80.
- Recall greater than or equal to 0.80.

Achieving both targets has not yet been confirmed through numerical threshold optimization.

## 11. Reproducible Evidence

Nine structured evidence files were generated under `reports/evidence/`:

- model_training_logistic_results.csv
- model_training_random_forest_results.csv
- model_training_xgboost_results.csv
- model_training_all_results.csv
- model_training_best_metrics.csv
- model_training_roc_summary.csv
- model_training_precision_recall_summary.csv
- model_training_operational_results.csv
- model_training_pareto_summary.csv

Fourteen additional figures were generated during this phase, resulting in 22 accumulated graphical artifacts.

Evidence validation includes:

- File existence.
- Structured data reconciliation.
- PNG signature validation.
- File size verification.
- SHA256 hash calculation.
- Duplicate graphical content detection.

Existing evidence files are preserved to prevent accidental replacement.

## 12. Quality Assurance

Validation results:

| Quality indicator | Result |
|---|---|
| Classification experiments | 17/17 passed |
| ROC curves | 17/17 validated |
| Precision-Recall curves | 17/17 validated |
| Original dataset hash | Unchanged |
| Automated regression tests | 30/30 passed |
| Package test coverage | 100% |
| Required package coverage | 95% |
| Ruff linting | Passed |
| Ruff formatting | Passed |
| Structured training evidence | 9 files |
| Accumulated graphical evidence | 22 files |

The package coverage measurement applies to the existing fraud_detection Python package. Notebook-based model training is validated separately through analytical assertions.

## 13. Limitations

- Model selection is based on a single stratified validation partition.
- Random splitting does not simulate a strictly chronological production deployment.
- Class weighting and resampling can affect probability calibration.
- The decision threshold of 0.5 may not be operationally optimal.
- False positive and false negative costs have not been established using real financial business requirements.
- The dataset contains anonymized PCA features, limiting direct business interpretation.
- The final test performance has not yet been established.

## 14. Next Phase

Phase 6 will focus on threshold and hyperparameter optimization.

Planned activities include:

- Comparison of thresholds 0.5 and 0.3.
- Extended threshold exploration.
- Precision and recall target validation.
- Operational constraint analysis.
- Hyperparameter optimization using GridSearchCV.
- Stratified cross-validation.
- Final candidate selection.

The test dataset will remain reserved for final evaluation.

## 15. Phase Status

Machine learning training and analytical validation: PASSED.

Final model selection: PENDING.

Threshold optimization: PENDING.

Hyperparameter optimization: PENDING.

Final test evaluation: PENDING.