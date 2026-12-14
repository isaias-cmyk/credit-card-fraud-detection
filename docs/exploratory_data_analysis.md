# Exploratory Data Analysis — Credit Card Fraud Detection

## 1. Overview

This document describes the exploratory data analysis performed on the public Credit Card Fraud Detection dataset.

The objective is to understand transaction characteristics, identify data quality issues, investigate class imbalance and establish a reproducible foundation for machine learning experiments.

**Project phase:** Phase 3 — Exploratory Data Analysis

**Author:** Isaias Oliveira

## 2. Dataset Profile

| Metric | Result |
|---|---:|
| Total transactions | 284,807 |
| Total columns | 31 |
| Input features | 30 |
| Target variables | 1 |
| Legitimate transactions | 284,315 |
| Fraudulent transactions | 492 |
| Fraud rate | 0.172749% |
| Missing values | 0 |
| Exact duplicate rows beyond first occurrence | 1,081 |
| Observation period | Approximately 48 hours |

### Data Source

https://storage.googleapis.com/download.tensorflow.org/data/creditcard.csv

The notebook loads the dataset directly from the public source.

The original local dataset is excluded from Git and remains unchanged.

### Dataset Integrity

SHA-256:

`76274B691B16A6C49D3F159C883398E03CCD6D1EE12D9D8EE38F4B4B98551A89`

## 3. Class Imbalance Analysis

The dataset presents a severe class imbalance.

| Class | Transactions | Percentage |
|---|---:|---:|
| Legitimate | 284,315 | 99.827251% |
| Fraud | 492 | 0.172749% |

![Class Distribution](../reports/figures/01_class_distribution.png)

### Naive Classification Baseline

A classifier that predicts every transaction as legitimate achieves high accuracy without detecting any fraudulent transactions.

| Metric | Result |
|---|---:|
| Accuracy | 99.827251% |
| Precision — Fraud | 0% |
| Recall — Fraud | 0% |
| F1-score — Fraud | 0% |

### Confusion Matrix

| Actual / Predicted | Legitimate | Fraud |
|---|---:|---:|
| Legitimate | 284,315 | 0 |
| Fraud | 492 | 0 |

![Naive Confusion Matrix](../reports/figures/02_naive_confusion_matrix.png)

This result demonstrates why accuracy alone is unsuitable for evaluating fraud detection models.

Subsequent experiments will prioritize recall, precision, F1-score and precision-recall metrics.

## 4. Duplicate Analysis

| Class | Original | Duplicates | Without duplicates |
|---|---:|---:|---:|
| Legitimate | 284,315 | 1,062 | 283,253 |
| Fraud | 492 | 19 | 473 |
| Total | 284,807 | 1,081 | 283,726 |

Additional findings:

- 1,854 rows involved in repeated feature combinations.
- 773 groups of repeated observations.
- Zero conflicting target labels.
- Legitimate duplicate rate: 0.373529%.
- Fraudulent duplicate rate: 3.861789%.

The fraudulent duplicate rate is approximately 10.34 times higher than the legitimate duplicate rate.

### Proposed Modeling Strategy

Exact duplicates may introduce data leakage when identical observations appear in different dataset partitions.

A separate deduplicated modeling dataset is proposed for Phase 4.

The original source will remain unchanged.

Because the dataset does not provide a unique transaction identifier, exact duplicates cannot be conclusively classified as ingestion errors.

## 5. Transaction Amount Analysis

| Metric | Legitimate | Fraud |
|---|---:|---:|
| Total amount | 25,102,462.04 | 60,127.97 |
| Mean | 88.29 | 122.21 |
| Median | 22.00 | 9.25 |
| Standard deviation | 250.11 | 256.68 |
| Minimum | 0.00 | 0.00 |
| Maximum | 25,691.16 | 2,125.87 |
| P95 | 364.41 | 640.90 |
| P99 | 1,016.97 | 1,357.43 |

![Transaction Amount Distribution](../reports/figures/03_amount_distribution.png)

Fraudulent transactions present a higher mean amount but a lower median.

Transaction amount alone is therefore insufficient for reliably distinguishing fraudulent observations.

The total fraudulent transaction amount does not represent confirmed financial losses.

## 6. Logarithmic Transformation

The NumPy log1p transformation was applied to investigate the effect of reducing transaction amount skewness.

Formula:

`AmountLog = ln(1 + Amount)`

| Metric | Original | Log1p |
|---|---:|---:|
| Observations | 284,807 | 284,807 |
| Mean | 88.349619 | 3.152188 |
| Standard deviation | 250.120109 | 1.656648 |
| Median | 22.000000 | 3.135494 |
| Maximum | 25,691.160000 | 10.153941 |
| Skewness | 16.977724 | 0.162703 |

Relative skewness reduction: approximately **99.04%**.

![Logarithmic Transformation](../reports/figures/04_amount_log1p.png)

The transformation substantially reduces skewness while preserving the number of observations and supporting zero-valued transactions.

Its predictive effectiveness will be evaluated during model development.

## 7. Temporal Analysis

The Time variable represents elapsed seconds since the first recorded transaction.

The dataset was grouped into one-hour intervals.

| Elapsed hour | Transactions | Frauds | Fraud rate |
|---|---:|---:|---:|
| 26 | 1,752 | 36 | 2.054795% |
| 28 | 1,127 | 17 | 1.508429% |
| 2 | 1,576 | 21 | 1.332487% |
| 3 | 1,821 | 13 | 0.713893% |
| 7 | 3,368 | 23 | 0.682898% |

![Temporal Analysis](../reports/figures/05_temporal_analysis.png)

The highest observed hourly fraud rate was approximately 2.05%, at elapsed hour 26.

The dataset covers only approximately 48 hours. Long-term recurring patterns cannot be established from this observation period.

Elapsed hours must not be interpreted as absolute local clock hours.

## 8. Feature Correlation Analysis

Pearson correlation was used to investigate linear associations between numerical features and the target variable.

| Feature | Pearson correlation |
|---|---:|
| V17 | -0.326481 |
| V14 | -0.302544 |
| V12 | -0.260593 |
| V10 | -0.216883 |
| V16 | -0.196539 |
| V3 | -0.192961 |
| V7 | -0.187257 |
| V11 | 0.154876 |
| V4 | 0.133447 |
| V18 | -0.111485 |

![Feature Correlations](../reports/figures/06_feature_correlations.png)

![Correlation Heatmap](../reports/figures/07_correlation_heatmap.png)

V17, V14 and V12 present the strongest absolute linear correlations with the target variable.

Correlation does not imply causation or establish definitive model importance.

The results are descriptive and will not be used to select features based on evaluation data.

## 9. Reproducible Evidence

### Notebook

[Credit Card Fraud Detection Notebook](../notebooks/01_credit_card_fraud_detection.ipynb)

### Structured Evidence

- [Class Distribution](../reports/evidence/eda_class_distribution.csv)
- [Duplicate Summary](../reports/evidence/eda_duplicate_summary.csv)
- [Duplicate Comparison](../reports/evidence/eda_duplicate_comparison.csv)
- [Amount Summary](../reports/evidence/eda_amount_summary.csv)
- [Amount Percentiles](../reports/evidence/eda_amount_percentiles.csv)
- [Amount Transformation](../reports/evidence/eda_amount_transformation.csv)
- [Skewness Comparison](../reports/evidence/eda_skewness_comparison.csv)
- [Hourly Summary](../reports/evidence/eda_hourly_summary.csv)
- [Feature Correlations](../reports/evidence/eda_feature_correlations.csv)

### Graphical Evidence

Seven PNG files were exported.

Automated controls verified file existence, non-empty content and seven distinct SHA-256 hashes.

Existing evidence files are protected against accidental replacement.

## 10. Quality Assurance

| Control | Result |
|---|---|
| Automated unit tests | 30 passed |
| Core package coverage | 100% |
| Minimum required coverage | 95% |
| Ruff lint | Passed |
| Ruff formatting | 13 files compliant |
| EDA reconciliation | Passed |
| Graphical evidence existence | 7/7 |
| Unique graphical evidence hashes | 7/7 |
| Structured evidence files | 9/9 |
| Original local dataset integrity | Preserved |

Coverage applies to the existing core Python package and does not represent coverage of the complete notebook or future machine learning components.

## 11. Limitations

- Severe class imbalance.
- Limited temporal observation period.
- Anonymized PCA features.
- No unique transaction identifier.
- No customer-level transaction history.
- No confirmed financial loss information.
- Correlation is not equivalent to model importance.
- Predictive model performance has not yet been evaluated.

## 12. Next Phase

Phase 4 — Data Preprocessing and Class Imbalance:

- Create a separate modeling dataset.
- Investigate and prevent duplicate-related data leakage.
- Implement stratified training, validation and test partitions.
- Apply logarithmic transformation to transaction amounts.
- Standardize numerical features using training data only.
- Evaluate class weighting and resampling strategies.
- Preserve reproducibility and dataset integrity.