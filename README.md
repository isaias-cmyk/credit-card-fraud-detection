
# Credit Card Fraud Detection

## Overview

An end-to-end Python project focused on detecting
potentially fraudulent credit card transactions
using machine learning and data engineering practices.

This project was initially inspired by the
DIO Python for Data course final challenge.

## Objectives

- Build a reproducible data ingestion pipeline.
- Validate transaction data quality.
- Perform exploratory data analysis.
- Handle imbalanced classification datasets.
- Train and evaluate machine learning models.
- Implement automated tests and code quality checks.
- Provide model explainability and visualization.

## Technologies

- Python
- Pandas
- NumPy
- Scikit-learn
- Imbalanced-learn
- Matplotlib
- Seaborn
- Pytest
- Ruff
- Git and GitHub

## Project Structure

- `data/`: Raw and processed datasets.
- `src/`: Core Python modules.
- `notebooks/`: Exploratory data analysis.
- `tests/`: Automated tests.
- `models/`: Trained machine learning models.
- `reports/`: Evaluation results and visualizations.
- `docs/`: Technical documentation.

## Project Status


## Data Engineering Results

| Metric | Result |
|---|---:|
| Total transactions | 284,807 |
| Dataset features and target | 31 |
| Fraudulent transactions | 492 |
| Fraud rate | 0.172749% |
| Missing values | 0 |
| Duplicate rows | 1,081 |
| Data quality rules | 10 |
| Critical quality failures | 0 |
| Automated tests | 30 |
| Core package coverage | 100% |

Data quality status: **PASSED_WITH_WARNINGS**

The duplicate records are preserved for further
investigation during preprocessing.

## Technical Documentation

- [Data Ingestion and Quality](docs/data_quality.md)
- [Data Quality Evidence](reports/evidence/data_quality_baseline.json)

## Project Status

- [x] Environment setup
- [x] Python project architecture
- [x] Data ingestion
- [x] Data quality validation
- [x] Initial automated testing
- [ ] Exploratory data analysis
- [ ] Data preprocessing
- [ ] Imbalanced classification
- [ ] Model training
- [ ] Model evaluation
- [ ] Model explainability
- [ ] Interactive dashboard
- [ ] CI/CD integration


## Author

Isaias Oliveira

GitHub: https://github.com/isaias-cmyk
