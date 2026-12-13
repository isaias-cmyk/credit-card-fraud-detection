
# Data Ingestion and Quality

## 1. Overview

This document describes the data ingestion process,
data quality rules, validation results, and known
limitations of the Credit Card Fraud Detection project.

## 2. Data Source

Dataset: Credit Card Fraud Detection

Source URL:

https://storage.googleapis.com/download.tensorflow.org/data/creditcard.csv

Local storage:

data/raw/creditcard.csv

The original dataset is preserved without modifications
and excluded from Git version control.

## 3. Dataset Integrity

- File size: 150,828,752 bytes
- Hash algorithm: SHA-256
- Total rows: 284,807
- Total columns: 31
- Acquisition date: 2026-12-13

Observed SHA-256:

76274B691B16A6C49D3F159C883398E03CCD6D1EE12D9D8EE38F4B4B98551A89

This hash records the locally downloaded dataset.
It has not been independently verified against an
official reference checksum.

## 4. Dataset Schema

| Column | Data Type | Description |
|---|---|---|
| Time | float64 | Seconds elapsed since the first transaction |
| V1-V28 | float64 | Anonymized PCA-transformed features |
| Amount | float64 | Transaction amount |
| Class | int64 | Binary fraud classification target |

Target values:

- 0: Legitimate transaction
- 1: Fraudulent transaction

## 5. Data Quality Rules

| ID | Rule | Severity | Result |
|---|---|---|---|
| DQ01 | Non-empty dataset | Critical | PASS |
| DQ02 | Expected schema | Critical | PASS |
| DQ03 | Real numeric data types | Critical | PASS |
| DQ04 | No missing values | Critical | PASS |
| DQ05 | Valid target classes | Critical | PASS |
| DQ06 | Non-negative amount | Critical | PASS |
| DQ07 | Non-negative time | Critical | PASS |
| DQ08 | No duplicate records | Warning | WARN |
| DQ09 | Both classes present | Critical | PASS |
| DQ10 | No infinite values | Critical | PASS |

## 6. Validation Results

Validation date: 2026-12-13

Overall status: PASSED_WITH_WARNINGS

- Total rules: 10
- Passed rules: 9
- Critical failures: 0
- Warnings: 1
- Missing values: 0
- Duplicate rows: 1,081
- Infinite values: 0
- Negative amounts: 0
- Negative time values: 0

## 7. Class Distribution

| Class | Transactions | Percentage |
|---|---:|---:|
| Legitimate | 284,315 | 99.827251% |
| Fraudulent | 492 | 0.172749% |
| Total | 284,807 | 100% |

The dataset is highly imbalanced.

Accuracy alone is not an appropriate metric for
evaluating fraud detection performance.

## 8. Duplicate Handling

The dataset contains 1,081 duplicate rows beyond
their first occurrence.

No records were removed during data ingestion.

Duplicates will be investigated before model training
to prevent potential data leakage between training
and evaluation datasets.

The absence of a unique transaction identifier limits
the ability to distinguish genuine repeated
transactions from duplicated records.

## 9. Implemented Components

- DataDownloader: Dataset acquisition.
- DataIngestion: CSV loading.
- DataValidator: Data quality rules.
- ValidationResult: Structured rule results.
- QualityReport: JSON report generation.

## 10. Error Handling

Critical data quality failures stop the pipeline.

Warnings are recorded without blocking execution.

Existing datasets and reports are preserved during
normal sequential execution.

## 11. Automated Testing

| Module | Tests | Coverage |
|---|---:|---:|
| Downloader | 4 | 100% |
| Ingestion | 3 | 100% |
| Validation | 16 | 100% |
| Reporting | 7 | 100% |
| Total | 30 | 100% |

Coverage applies to the fraud_detection package,
not the entire application entry point.

## 12. Known Limitations

- No concurrent download protection.
- No external reference checksum verification.
- Existing files are reused without integrity validation.
- No unique transaction identifier.
- Historical and highly imbalanced dataset.
- Anonymized features limit business interpretation.
- No production monitoring or real-time processing.
- Data quality rules do not establish model reliability.
- Application entry point is not covered by unit tests.

## 13. Next Steps

- Exploratory data analysis.
- Duplicate impact investigation.
- Data leakage prevention.
- Feature preprocessing.
- Imbalanced classification.
- Model evaluation and explainability.
