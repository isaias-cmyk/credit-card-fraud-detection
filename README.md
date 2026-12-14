# Credit Card Fraud Detection

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Tests](https://img.shields.io/badge/Tests-30%20passed-brightgreen)
![Coverage](https://img.shields.io/badge/Core%20Coverage-100%25-brightgreen)
![Ruff](https://img.shields.io/badge/Ruff-Passed-brightgreen)
![Status](https://img.shields.io/badge/Status-In%20Development-orange)

## Overview

An end-to-end Python project focused on detecting fraudulent credit card transactions using data engineering, machine learning and software engineering practices.

This project was inspired by the DIO Python for Data course final challenge and extends the original requirements with modular architecture, automated testing, data quality controls and reproducible analytical evidence.

## Business Problem

Credit card fraud detection is a highly imbalanced binary classification problem.

The dataset contains 284,807 transactions, of which only 492 are fraudulent.

A classifier that predicts every transaction as legitimate can achieve approximately 99.83% accuracy while detecting no fraud.

Therefore, the project prioritizes recall, precision, F1-score and precision-recall metrics instead of relying exclusively on accuracy.

## Objectives

- Build a reproducible data ingestion pipeline.
- Validate transaction data quality.
- Perform exploratory data analysis.
- Prevent potential data leakage.
- Handle imbalanced classification datasets.
- Train and compare machine learning models.
- Optimize classification thresholds and hyperparameters.
- Implement automated tests and code quality checks.
- Provide model explainability and visualization.

## Technologies

| Technology | Purpose |
|---|---|
| Python | Core development |
| Pandas | Data manipulation |
| NumPy | Numerical transformations |
| Jupyter Notebook | Exploratory analysis and experiments |
| Scikit-learn | Machine learning |
| Imbalanced-learn | Class imbalance experiments |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Pytest | Automated testing |
| Ruff | Linting and formatting |
| Git and GitHub | Version control |

### Planned Technologies

- XGBoost
- SHAP
- Streamlit
- GitHub Actions integration

## Data Source

Public Credit Card Fraud Detection dataset:

https://storage.googleapis.com/download.tensorflow.org/data/creditcard.csv

The notebook loads the dataset directly from the official challenge URL.

The raw dataset is not included in this repository.

## Project Structure

- `data/`: Local raw and processed datasets.
- `src/`: Core Python modules.
- `notebooks/`: Exploratory analysis and machine learning experiments.
- `tests/`: Automated tests.
- `models/`: Reserved for trained machine learning models.
- `reports/`: Analytical evidence, evaluation results and visualizations.
- `docs/`: Technical documentation.

## Data Engineering Results

| Metric | Result |
|---|---:|
| Total transactions | 284,807 |
| Dataset columns | 31 |
| Legitimate transactions | 284,315 |
| Fraudulent transactions | 492 |
| Fraud rate | 0.172749% |
| Missing values | 0 |
| Duplicate rows | 1,081 |
| Data quality rules | 10 |
| Critical quality failures | 0 |

Data quality status: **PASSED_WITH_WARNINGS**

Exact duplicate records were preserved in the original dataset and investigated during exploratory analysis.

## Exploratory Data Analysis

### Class Imbalance

![Class Distribution](reports/figures/01_class_distribution.png)

The dataset contains approximately 578 legitimate transactions for every fraudulent transaction.

### Why Accuracy Is Misleading

![Naive Confusion Matrix](reports/figures/02_naive_confusion_matrix.png)

| Metric | Naive baseline |
|---|---:|
| Accuracy | 99.827251% |
| Precision — Fraud | 0% |
| Recall — Fraud | 0% |
| F1-score — Fraud | 0% |

### Duplicate Investigation

| Metric | Original | Without duplicates |
|---|---:|---:|
| Transactions | 284,807 | 283,726 |
| Fraudulent transactions | 492 | 473 |
| Fraud rate | 0.172749% | 0.166710% |

No conflicting target labels were found among identical feature combinations.

### Logarithmic Transformation

![Amount Transformation](reports/figures/04_amount_log1p.png)

| Metric | Original | Log1p |
|---|---:|---:|
| Skewness | 16.977724 | 0.162703 |

Relative reduction in skewness: approximately **99.04%**.

### Temporal Analysis

![Temporal Analysis](reports/figures/05_temporal_analysis.png)

The highest observed hourly fraud rate was approximately 2.05%, at elapsed hour 26.

### Feature Correlations

![Feature Correlations](reports/figures/06_feature_correlations.png)

V17, V14 and V12 exhibited the strongest absolute Pearson correlations with the target variable.

Correlation does not imply causation or definitive model importance.

## Engineering Quality

| Metric | Result |
|---|---:|
| Automated unit tests | 30 passed |
| Core Python package coverage | 100% |
| Minimum coverage requirement | 95% |
| Ruff lint | Passed |
| Formatted files | 13 |
| EDA reconciliation | Passed |
| Graphical evidence files | 7 |
| Distinct graphical evidence hashes | 7 |
| Structured EDA evidence files | 9 |
| Original dataset integrity | Preserved |

The coverage result refers to the existing core Python package, not the complete notebook.

## Getting Started

### Clone the repository

```bash
git clone https://github.com/isaias-cmyk/credit-card-fraud-detection.git
cd credit-card-fraud-detection
```

### Create a virtual environment

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux or macOS:

```bash
source .venv/bin/activate
```

### Install dependencies

```bash
python -m pip install -r requirements-lock.txt
python -m pip install --no-deps -e .
```

### Run the data ingestion pipeline

```bash
python main.py
```

### Run automated tests

```bash
python -m pytest --cov=fraud_detection --cov-report=term-missing --cov-fail-under=95
```

### Run code quality checks

```bash
python -m ruff check .
python -m ruff format --check .
```

### Open the notebook

Open the following notebook in VS Code with the Python and Jupyter extensions installed:

[Credit Card Fraud Detection Notebook](notebooks/01_credit_card_fraud_detection.ipynb)

Select the project's virtual environment as the kernel.

Execute all cells from top to bottom.

An internet connection is required to load the public dataset.

## Technical Documentation

- [Data Ingestion and Quality](docs/data_quality.md)
- [Exploratory Data Analysis](docs/exploratory_data_analysis.md)
- [Data Quality Baseline Evidence](reports/evidence/data_quality_baseline.json)
- [Structured Analytical Evidence](reports/evidence/)
- [Graphical Evidence](reports/figures/)

## Project Status

- [x] Environment setup
- [x] Python project architecture
- [x] Data ingestion
- [x] Data quality validation
- [x] Initial automated testing
- [x] Exploratory data analysis
- [ ] Data preprocessing
- [ ] Imbalanced classification experiments
- [ ] Logistic Regression baseline
- [ ] Random Forest
- [ ] XGBoost
- [ ] Model evaluation
- [ ] Hyperparameter optimization
- [ ] Decision threshold optimization
- [ ] SHAP model explainability
- [ ] Final DIO challenge delivery
- [ ] Interactive dashboard
- [ ] CI/CD integration

## Current Limitations

Machine learning models have not yet been trained.

The current release focuses on data ingestion, data quality, exploratory analysis and reproducible engineering foundations.

Predictive performance metrics will be reported after model training and independent evaluation.

## Author

**Isaias Oliveira**

GitHub: https://github.com/isaias-cmyk

## Acknowledgments

Inspired by the DIO Python for Data final challenge on credit card fraud detection.