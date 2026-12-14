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
| Scikit-learn | Machine learning and preprocessing |
| Imbalanced-learn | Class imbalance strategies |
| XGBoost | Gradient boosting classification |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Pytest | Automated testing |
| Ruff | Linting and formatting |
| Git and GitHub | Version control |

### Planned Technologies

- SHAP
- Streamlit
- GitHub Actions integration


### Planned Technologies

- XGBoost
- SHAP
- Streamlit
- GitHub Actions integration

## Data Source

Public Credit Card Fraud Detection dataset:

https://storage.googleapis.com/download.tensorflow.org/data/creditcard.csv

The dataset is available from the following public URL:

https://storage.googleapis.com/download.tensorflow.org/data/creditcard.csv

The project implements a reusable data ingestion
pipeline for downloading, loading and validating
the dataset.

The raw dataset is stored locally and excluded from
version control.

SHA256 hashing is used to verify the integrity
of the original dataset throughout the project.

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

## Data Preprocessing and Class Imbalance

### Modeling Dataset

Exact duplicate observations were removed from a
separate modeling copy to reduce duplicate-related
data leakage risks.

| Metric | Original | Modeling |
|---|---:|---:|
| Transactions | 284,807 | 283,726 |
| Fraudulent transactions | 492 | 473 |
| Input features | 30 | 30 |
| Duplicate rows | 1,081 | 0 |

### Stratified Dataset Splitting

| Dataset | Transactions | Frauds | Share |
|---|---:|---:|---:|
| Training | 170,235 | 284 | 60% |
| Validation | 56,745 | 94 | 20% |
| Test | 56,746 | 95 | 20% |

No overlapping indices or feature hashes were
detected across dataset partitions.

### Preprocessing Pipeline

A reusable scikit-learn ColumnTransformer implements:

- Log1p transformation for transaction amounts.
- StandardScaler for Amount, Time and PCA features.
- Training-only preprocessing parameter estimation.
- Preservation of all 30 input features.

### Class Imbalance Strategies

Eight training configurations were prepared:

| Strategy | Training rows | Minority proportion |
|---|---:|---:|
| Original | 170,235 | 0.167% |
| Class Weight | 170,235 | 0.167% |
| Undersampling 0.1 | 3,124 | 9.091% |
| Undersampling 1.0 | 568 | 50% |
| Oversampling 0.1 | 186,946 | 9.091% |
| Oversampling 1.0 | 339,902 | 50% |
| SMOTE 0.1 | 186,946 | 9.091% |
| SMOTE 1.0 | 339,902 | 50% |

![Resampling Comparison](reports/figures/08_resampling_comparison.png)

All resampling operations were restricted to
training data.

The prepared class imbalance strategies were evaluated
through predictive modeling experiments.

The results demonstrated that fully balanced training
datasets can increase fraud recall while substantially
increasing false positives.

Partial resampling and class weighting were evaluated
alongside the original training distribution.

The final strategy will be selected after hyperparameter
and decision threshold optimization, considering
predictive performance and operational trade-offs.

[Detailed Preprocessing Documentation](docs/data_preprocessing.md)

## Engineering Quality

| Metric | Result |
|---|---:|
| Automated unit tests | 30 passed |
| Core Python package coverage | 100% |
| Minimum coverage requirement | 95% |
| Ruff lint | Passed |
| Formatted files | 15 |
| EDA reconciliation | Passed |
| Preprocessing reconciliation | Passed |
| Preprocessing warning diagnostic | Zero warnings |
| Feature overlap validation | Passed |
| Resampling configurations validated | 6 |
| Classification experiments validated | 17 |
| ROC curves validated | 17 |
| Precision-Recall curves validated | 17 |
| Operational metrics reconciliation | Passed |
| Pareto frontier analysis | Completed |
| Graphical evidence files | 22 |
| Structured EDA evidence files | 9 |
| Structured preprocessing evidence files | 6 |
| Structured model training evidence files | 9 |
| Total CSV evidence files | 24 |
| Original dataset integrity | Preserved |
| Final test partition | Reserved |

The coverage result refers to the existing core
Python package, not the complete notebook or
machine learning experiments.

Notebook operations and analytical experiments
are validated through assertions, reconciliation
controls and reproducible evidence.

The original dataset integrity is verified using
SHA256 hashing.

## Getting Started

An internet connection is required for initial dataset
acquisition and dependency installation.

Once the dataset and dependencies are available locally,
analytical experiments can be executed offline.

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

| Document | Description |
|---|---|
| [Data Ingestion and Quality](docs/data_quality.md) | Dataset ingestion, validation rules and quality controls |
| [Exploratory Data Analysis](docs/exploratory_data_analysis.md) | Statistical analysis and analytical findings |
| [Data Preprocessing and Class Imbalance](docs/data_preprocessing.md) | Feature engineering, dataset splitting and resampling |
| [Machine Learning Model Training](docs/model_training.md) | Classification experiments and comparative evaluation |

### Analytical Evidence

- [Data Quality Baseline](reports/evidence/data_quality_baseline.json)
- [Structured Analytical Evidence](reports/evidence/)
- [Graphical Evidence](reports/figures/)
- [Complete Jupyter Notebook](notebooks/01_credit_card_fraud_detection.ipynb)

## Machine Learning Experiments

The project implements 17 classification experiments
using three supervised machine learning algorithms.

| Algorithm | Experiments |
|---|---:|
| Logistic Regression | 8 |
| Random Forest | 4 |
| XGBoost | 5 |
| Total | 17 |

### Best Validation Results

| Metric | Score | Model | Strategy |
|---|---:|---|---|
| Precision | 94.44% | Random Forest | Oversampling 0.1 |
| Recall | 84.04% | Logistic Regression | Class Weight |
| F1 | 82.76% | XGBoost | Weight 10 |
| ROC AUC | 97.28% | Random Forest | Original |
| Average Precision | 79.63% | Random Forest | Class Weight |

All experiments were evaluated on the validation
dataset using a decision threshold of 0.5.

The final test dataset remains reserved.

### Operational Performance

The following results were obtained using the
validation dataset and a classification threshold
of 0.5.

| Model | Strategy | Precision | Recall | F1 | Detected Frauds | Missed Frauds | False Positives |
|---|---|---:|---:|---:|---:|---:|---:|
| Logistic Regression | Original | 87.50% | 52.13% | 65.33% | 49 | 45 | 7 |
| Logistic Regression | Class Weight | 5.56% | 84.04% | 10.42% | 79 | 15 | 1,343 |
| Logistic Regression | Oversampling 0.1 | 36.71% | 80.85% | 50.50% | 76 | 18 | 131 |
| Random Forest | Class Weight | 85.88% | 77.66% | 81.56% | 73 | 21 | 12 |
| Random Forest | Balanced Subsample | 93.24% | 73.40% | 82.14% | 69 | 25 | 5 |
| Random Forest | Oversampling 0.1 | 94.44% | 72.34% | 81.93% | 68 | 26 | 4 |
| XGBoost | Weight 10 | 90.00% | 76.60% | 82.76% | 72 | 22 | 8 |
| XGBoost | Full Class Weight | 68.18% | 79.79% | 73.53% | 75 | 19 | 35 |

### Key Findings

- XGBoost with Weight 10 achieved the highest F1-score.
- Random Forest with Class Weight achieved the highest
  Average Precision.
- Random Forest with Oversampling 0.1 achieved the
  highest precision.
- Four Logistic Regression configurations achieved
  the highest recall, but generated substantially
  more false positives.
- Ensemble models demonstrated favorable trade-offs
  between fraud detection and false alerts.
- No final model has been selected.

Model selection will be performed after hyperparameter
and decision threshold optimization.

The independent test dataset remains reserved
for final evaluation.

### Model Comparison

![Model comparison](reports/figures/18_all_models_metrics_comparison.png)

### ROC Curve Analysis

![ROC curves](reports/figures/19_roc_curves_top_models.png)

### Precision-Recall Analysis

![Precision-Recall curves](reports/figures/21_precision_recall_top_models.png)

### Technical Documentation

[Machine Learning Model Training](docs/model_training.md)

## Project Status

- [x] Environment setup
- [x] Python project architecture
- [x] Data ingestion
- [x] Data quality validation
- [x] Initial automated testing
- [x] Exploratory data analysis
- [x] Data preprocessing
- [x] Data leakage prevention controls
- [x] Class imbalance strategy preparation
- [x] Predictive evaluation of class imbalance strategies
- [x] Logistic Regression baseline
- [x] Logistic Regression experiments
- [x] Random Forest experiments
- [x] XGBoost experiments
- [x] Validation dataset model evaluation
- [x] Confusion matrix analysis
- [x] ROC curve analysis
- [x] Precision-Recall curve analysis
- [x] Operational performance evaluation
- [x] Pareto frontier analysis
- [ ] Decision threshold optimization
- [ ] Hyperparameter optimization
- [ ] Final model selection
- [ ] Independent test dataset evaluation
- [ ] Feature importance analysis
- [ ] SHAP model explainability
- [ ] Model persistence
- [ ] Final DIO challenge completion
- [ ] Interactive dashboard
- [ ] CI/CD integration


## Current Limitations

The current release includes 17 supervised
classification experiments using Logistic Regression,
Random Forest and XGBoost.

All reported predictive performance metrics were
obtained from the validation dataset.

The final test dataset remains reserved and has
not been used for model performance evaluation.

The following limitations remain:

- Decision thresholds have not yet been optimized.
- Hyperparameter optimization has not yet been performed.
- Final model selection remains pending.
- Independent test dataset evaluation remains pending.
- Model explainability using SHAP remains pending.
- Probability calibration has not yet been evaluated.
- No production deployment has been implemented.

The dataset represents approximately 48 hours of
historical transaction activity.

Random stratified splitting is used for the initial
experimental design. Temporal validation would be
required to better assess generalization to future
transactions.

The original dataset was inspected during exploratory
analysis before splitting. Therefore, the final test
partition is reserved from model fitting and selection,
but is not a completely unseen external dataset.

The anonymized PCA features limit direct business
interpretation of the original transaction attributes.

Class weighting and resampling can affect probability
calibration and increase the number of false alerts.

Reported training times are environment-dependent
and may vary between executions.

The reported test coverage applies to the existing
core Python package, not the complete notebook
or trained machine learning models.

Notebook operations are validated through assertions,
reconciliation controls and analytical evidence.


## Author

**Isaias Oliveira**

GitHub: https://github.com/isaias-cmyk

## Acknowledgments

Inspired by the DIO Python for Data final challenge on credit card fraud detection.