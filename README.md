# Credit Card Fraud Detection

### End-to-End Data Engineering, Machine Learning and Explainable AI

![Python](https://img.shields.io/badge/Python-3.11.5-3776AB?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Engineering-150458?logo=pandas)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-Machine%20Learning-F7931E?logo=scikitlearn)
![XGBoost](https://img.shields.io/badge/XGBoost-Gradient%20Boosting-orange)
![SHAP](https://img.shields.io/badge/SHAP-Explainable%20AI-blueviolet)
![Pytest](https://img.shields.io/badge/Pytest-30%20Tests-0A9EDC?logo=pytest)
![Ruff](https://img.shields.io/badge/Ruff-Code%20Quality-D7FF64)
![Status](https://img.shields.io/badge/Analytical%20Workflow-Completed-success)

## Project Overview

An end-to-end credit card fraud detection project combining
data engineering, machine learning, statistical evaluation,
explainable artificial intelligence and reproducible
analytical governance.

The project investigates a highly imbalanced transaction
dataset through a structured experimental workflow,
from raw data acquisition and quality validation to
model optimization, independent checkpoint recovery
and final Holdout evaluation.

Beyond predictive performance, the implementation
emphasizes:

- Data quality and integrity.
- Deterministic data preparation.
- Prevention of training and evaluation leakage.
- Reproducible model experimentation.
- Hyperparameter and threshold optimization.
- Champion-Challenger model governance.
- Explainable AI and retrospective error analysis.
- SHA256-based artifact integrity.
- Structured and independently inspectable evidence.
- Automated software testing.

The project was developed as part of the DIO Python
for Data learning journey and extended into a
comprehensive technical portfolio project.

---

## Executive Results

The official Champion, a Random Forest classifier
optimized using GridSearchCV and partial oversampling,
achieved the following results on the final Holdout
dataset.

| Precision | Recall | F1-score | F2-score |
|---:|---:|---:|---:|
| **96.15%** | **78.95%** | **86.71%** | **81.88%** |

| Operational Metric | Result |
|---|---:|
| Test transactions | 56,746 |
| Fraudulent transactions | 95 |
| Fraudulent transactions detected | 75 |
| Fraudulent transactions missed | 20 |
| False positive alerts | 3 |
| ROC AUC | 0.960531 |
| Average Precision | 0.851216 |
| Matthews Correlation Coefficient | 0.871080 |

### Engineering and Analytical Scope

| Project Metric | Result |
|---|---:|
| Original transactions | 284,807 |
| Transactions after deduplication | 283,726 |
| Predictive features | 30 |
| Model configurations | 27 |
| GridSearchCV experiments | 10 |
| Hyperparameter combinations | 62 |
| Cross-validation fits | 310 |
| Additional GridSearchCV refits | 10 |
| Consolidated threshold scenarios | 1,255,614 |
| SHAP feature contributions | 71,580 |
| Independently recovered model configurations | 27 |
| Independently recovered validation tables | 23 |
| Local checkpoint artifacts | 8 |
| Analytical CSV artifacts | 66 |
| Graphical artifacts | 69 |
| Technical documents | 8 |
| Core package unit tests previously passed | 30 |

These results describe an experimental workflow.

They do not establish production readiness,
guaranteed fraud detection performance or
verified financial savings.

---

## Table of Contents

- [Business Problem](#business-problem)
- [Project Architecture](#project-architecture)
- [Technology Stack](#technology-stack)
- [Dataset and Data Quality](#dataset-and-data-quality)
- [Data Engineering Pipeline](#data-engineering-pipeline)
- [Experimental Methodology](#experimental-methodology)
- [Model Training and Optimization](#model-training-and-optimization)
- [Final Holdout Evaluation](#final-holdout-evaluation)
- [Operational Cost Analysis](#operational-cost-analysis)
- [Explainable AI](#explainable-ai)
- [Reproducibility and Governance](#reproducibility-and-governance)
- [Quality Assurance](#quality-assurance)
- [Repository Structure](#repository-structure)
- [Installation and Execution](#installation-and-execution)
- [Evidence Verification](#evidence-verification)
- [Technical Documentation](#technical-documentation)
- [Project Status](#project-status)
- [Limitations](#limitations)
- [Future Improvements](#future-improvements)
- [Author](#author)

---

## Business Problem

Credit card fraud detection is a challenging binary
classification problem involving a highly imbalanced
distribution of legitimate and fraudulent transactions.

A classifier must identify suspicious transactions
while controlling false alerts and missed frauds.

The operational objectives are often conflicting:

- Higher recall can increase the number of detected frauds.
- Higher precision can reduce unnecessary investigations.
- False positives can increase operational workload.
- False negatives can result in missed fraudulent activity.

Accuracy alone is insufficient to evaluate such a system.

A classifier that predicts every transaction as legitimate
can achieve accuracy above 99% while detecting no fraud.

This project therefore evaluates classification quality,
ranking performance, operational trade-offs and model
interpretability.

---

## Project Architecture

```mermaid
flowchart TD
    A[Raw Credit Card Dataset] --> B[Data Acquisition]
    B --> C[Schema and Data Quality Validation]
    C --> D[Exploratory Data Analysis]
    D --> E[Deterministic Deduplication]
    E --> F[Stratified Data Partitioning]

    F --> G[Training Dataset]
    F --> H[Validation Dataset]
    F --> I[Reserved Holdout Dataset]

    G --> J[Preprocessing and Model Pipelines]
    J --> K[Baseline and Advanced Models]
    K --> L[GridSearchCV Optimization]

    H --> M[Threshold Optimization]
    L --> M

    M --> N[Pareto Analysis]
    N --> O[Frozen Champion and Challengers]

    O --> P[Local Checkpoint Persistence]
    P --> Q[Independent Process Recovery]

    Q --> R[Authorized Final Holdout Evaluation]
    I --> R

    R --> S[Operational Cost Analysis]
    R --> T[Explainable AI]

    S --> U[Structured Evidence Export]
    T --> U

    U --> V[SHA256 Evidence Manifest]
    V --> W[Documentation and Governance]
```

The Holdout partition was excluded from model fitting,
hyperparameter selection and decision threshold
optimization.

Model configurations and decision thresholds were
frozen before the final test evaluation.

Exploratory analysis had previously inspected the
complete original dataset. This limitation is
documented explicitly.

---

## Technology Stack

| Technology | Application |
|---|---|
| Python | Core implementation and analytical workflows |
| Pandas | Data manipulation and structured evidence |
| NumPy | Numerical processing |
| Matplotlib | Analytical visualization |
| Seaborn | Statistical visualization |
| Scikit-learn | Preprocessing, model training and evaluation |
| Imbalanced-learn | Class imbalance treatment |
| XGBoost | Gradient boosting classification |
| SHAP | Global and local model explanations |
| SciPy | Statistical and numerical operations |
| Joblib | Local model checkpoint persistence |
| Jupyter | Controlled analytical experimentation |
| Pytest | Automated software testing |
| pytest-cov | Core package coverage measurement |
| Ruff | Linting and formatting |
| Git and GitHub | Version control and portfolio documentation |
| SHA256 | Dataset and artifact integrity verification |

Dependency versions are maintained in:

- [requirements.txt](requirements.txt)
- [requirements-lock.txt](requirements-lock.txt)

---

## Dataset and Data Quality

The project uses the public Credit Card Fraud Detection
dataset containing historical credit card transactions.

### Dataset Source

https://storage.googleapis.com/download.tensorflow.org/data/creditcard.csv

### Original Dataset Characteristics

| Metric | Value |
|---|---:|
| Transactions | 284,807 |
| Legitimate transactions | 284,315 |
| Fraudulent transactions | 492 |
| Columns | 31 |
| Predictive features | 30 |
| Target variable | Class |
| Exact duplicate rows | 1,081 |
| Missing values | 0 |

The original dataset contains:

- `Time`: elapsed time associated with each transaction.
- `Amount`: transaction amount.
- `V1` through `V28`: anonymized principal components.
- `Class`: binary fraud classification target.

The original business meaning of the principal
component features is unavailable.

### Class Distribution

![Class Distribution](reports/figures/01_class_distribution.png)

The original dataset contains approximately 0.173%
fraudulent transactions.

This substantial class imbalance requires
evaluation metrics beyond accuracy.

### Data Quality Controls

The data quality workflow includes:

- Dataset availability validation.
- Schema and required column validation.
- Missing-value analysis.
- Target label validation.
- Duplicate identification.
- Numerical validity checks.
- Class distribution reconciliation.
- Raw dataset SHA256 verification.

The original raw dataset remains unchanged.

Exact duplicates were removed from a separate
modeling dataset.

| Metric | Original Dataset | Modeling Dataset |
|---|---:|---:|
| Transactions | 284,807 | 283,726 |
| Legitimate transactions | 284,315 | 283,253 |
| Fraudulent transactions | 492 | 473 |

Detailed documentation:

- [Data Quality](docs/data_quality.md)
- [Exploratory Data Analysis](docs/exploratory_data_analysis.md)

---

## Data Engineering Pipeline

The project separates reusable data engineering
components from the analytical experimentation
workflow.

The core Python package is located in:

`src/fraud_detection/`

Its components support:

| Module | Responsibility |
|---|---|
| downloader.py | Dataset acquisition |
| ingestion.py | Dataset loading |
| validation.py | Structured data quality validation |
| reporting.py | Data quality evidence generation |

The analytical notebook extends these components with
data preparation, preprocessing, model experimentation,
evaluation and evidence governance.

### Deterministic Data Preparation

The modeling dataset was generated through:

1. Original dataset integrity verification.
2. Exact duplicate removal.
3. Deterministic index reconstruction.
4. Feature and target separation.
5. Stratified random partitioning.
6. Partition fingerprint generation.
7. Partition isolation validation.

### Dataset Partitioning

| Partition | Transactions | Frauds | Nominal Share |
|---|---:|---:|---:|
| Training | 170,235 | 284 | 60% |
| Validation | 56,745 | 94 | 20% |
| Holdout | 56,746 | 95 | 20% |
| Total | 283,726 | 473 | 100% |

Random state: `42`.

The same partitions were preserved throughout the
modeling workflow.

Their fingerprints were independently recovered
and reconciled during checkpoint validation.

### Feature Transformation

The preprocessing pipelines include:

- Logarithmic transformation of transaction Amount.
- Standardization of Amount.
- Standardization of Time.
- Standardization of the anonymized PCA features.
- Training-only fitting of preprocessing components.
- Training-only resampling where applicable.

The validation and Holdout datasets were not
resampled.

[Data Preprocessing Documentation](docs/data_preprocessing.md)

---

## Experimental Methodology

The project evaluates supervised binary classification
models under substantial class imbalance.

### Evaluation Responsibilities

| Dataset | Responsibility |
|---|---|
| Training | Model fitting and cross-validation |
| Validation | Model comparison and decision threshold selection |
| Holdout | Final evaluation after frozen model selection |

### Evaluation Metrics

The experiments consider:

- Precision.
- Recall.
- F1-score.
- F2-score.
- ROC AUC.
- Average Precision.
- Accuracy.
- Balanced Accuracy.
- Specificity.
- Matthews Correlation Coefficient.
- Confusion matrix components.
- Hypothetical operational costs.

F2-score assigns greater importance to recall than
precision and was used in the validation-based
Champion selection procedure.

### Class Imbalance Strategies

The original experiments investigated different
combinations of classifiers and imbalance treatments.

These included:

- Original training distribution.
- Class weighting.
- Random oversampling.
- Random undersampling.
- SMOTE.

The applicable imbalance treatments varied by
model family and experimental configuration.

![Resampling Comparison](reports/figures/08_resampling_comparison.png)

---

## Model Training and Optimization

### Model Families

Three classification model families were evaluated:

1. Logistic Regression.
2. Random Forest.
3. XGBoost.

### Model Configuration Inventory

| Model | Original Configurations | GridSearchCV Configurations | Total |
|---|---:|---:|---:|
| Logistic Regression | 8 | 4 | 12 |
| Random Forest | 4 | 3 | 7 |
| XGBoost | 5 | 3 | 8 |
| Total | 17 | 10 | 27 |

The original 17 configurations established the
initial experimental reference.

Ten additional optimized configurations extended
the consolidated model registry.

### Baseline Performance

The initial Logistic Regression model using the
original training distribution achieved:

| Metric | Validation Result |
|---|---:|
| Precision | 87.50% |
| Recall | 52.13% |
| F1-score | 65.33% |
| Detected frauds | 49 |
| Missed frauds | 45 |
| False positives | 7 |

These results motivated further experimentation
with model configurations and decision thresholds.

[Model Training Documentation](docs/model_training.md)

### Hyperparameter Optimization

GridSearchCV was implemented using five-fold
stratified cross-validation.

Recall was the primary GridSearchCV scoring
objective.

| Model | Searches | Combinations | CV Fits |
|---|---:|---:|---:|
| Logistic Regression | 4 | 24 | 120 |
| Random Forest | 3 | 24 | 120 |
| XGBoost | 3 | 14 | 70 |
| Total | 10 | 62 | 310 |

Ten final GridSearchCV refits were also performed,
resulting in 320 fits across the search and refit
operations.

### Decision Threshold Optimization

The optimization workflow evaluated:

- Default threshold of 0.5.
- Alternative threshold of 0.3.
- Fixed threshold grids.
- Exact operating points.
- Maximum F1 operating points.
- Maximum F2 operating points.
- Precision and recall constraints.
- Hypothetical operational costs.

A total of 1,255,614 consolidated exact threshold
scenarios were evaluated using validation scores.

No additional model fitting was required for each
threshold scenario.

### Pareto Frontier

![Global Pareto Frontier](reports/figures/41_global_pareto_frontier.png)

Pareto frontier analysis identified non-dominated
precision-recall operating points.

No consolidated validation operating point achieved
both precision and recall of at least 80%.

This limitation was preserved in the analytical
evidence rather than hidden through retrospective
target modification.

### Frozen Model Selection

| Role | Model | Strategy |
|---|---|---|
| Champion | Random Forest | GridSearch - Oversampling 0.1 |
| Challenger 1 | Random Forest | Oversampling 0.1 |
| Challenger 2 | XGBoost | Oversampling 0.1 |

The model configurations were selected and frozen
before final Holdout evaluation.

| Role | Validation Precision | Validation Recall | Validation F2 |
|---|---:|---:|---:|
| Champion | 92.41% | 77.66% | 80.22% |
| Challenger 1 | 94.74% | 76.60% | 79.65% |
| Challenger 2 | 86.05% | 78.72% | 80.09% |

The official Champion was selected through the
validation-based F2 optimization procedure.

[Threshold and Hyperparameter Optimization](docs/threshold_optimization.md)

[Optimization Evidence](reports/metrics/phase6/optimization/)

---

## Final Holdout Evaluation

The final Holdout contained 56,746 transactions,
including 95 fraudulent observations.

All three configurations were evaluated using their
original fitted pipelines and frozen decision thresholds.

### Final Model Comparison

| Metric | Champion | Challenger 1 | Challenger 2 |
|---|---:|---:|---:|
| Precision | **96.15%** | 96.05% | 90.59% |
| Recall | 78.95% | 76.84% | **81.05%** |
| F1-score | **86.71%** | 85.38% | 85.56% |
| F2-score | 81.88% | 80.04% | **82.80%** |
| ROC AUC | 0.960531 | **0.985144** | 0.975094 |
| Average Precision | 0.851216 | **0.853115** | 0.848906 |
| MCC | **0.871080** | 0.858918 | 0.856654 |

### Confusion Matrix

![Final Holdout Confusion Matrices](reports/figures/45_final_test_confusion_matrices.png)

| Classification | Champion | Challenger 1 | Challenger 2 |
|---|---:|---:|---:|
| True negatives | 56,648 | 56,648 | 56,643 |
| False positives | 3 | 3 | 8 |
| False negatives | 20 | 22 | 18 |
| True positives | 75 | 73 | 77 |

### Precision-Recall Performance

![Final Precision-Recall Curves](reports/figures/48_final_test_precision_recall_curves.png)

All three configurations achieved Average Precision
substantially above the positive-class prevalence.

### Statistical Uncertainty

Wilson score intervals were calculated at the 95%
confidence level.

| Champion Metric | Estimate | 95% Confidence Interval |
|---|---:|---:|
| Precision | 96.15% | 89.29% - 98.68% |
| Recall | 78.95% | 69.71% - 85.94% |

The limited number of fraudulent observations
introduces substantial uncertainty.

The observed metrics should not be interpreted
as guaranteed performance on future populations.

### Model Selection Governance

Challenger 2 achieved the highest observed
Holdout recall and F2-score.

It was also the only frozen configuration
whose observed Holdout precision and recall
both exceeded 80%.

However, the official Champion remained unchanged.

The Holdout was used for final evaluation,
not retrospective model selection.

A new model selection informed by the test
results would require a new independent
evaluation dataset.

[Final Holdout Model Evaluation](docs/final_model_evaluation.md)

[Official Holdout Metrics](reports/metrics/phase6/holdout/final_test_results.csv)

---

## Operational Cost Analysis

The project evaluates the hypothetical operational
impact of classification errors.

The cost model is:

```text
Estimated Cost = FP * FP Cost + FN * FN Cost
```

Four hypothetical scenarios were evaluated.

| Scenario | FP Cost | FN Cost |
|---|---:|---:|
| Conservative | 20 | 100 |
| Balanced | 20 | 500 |
| Fraud Priority | 20 | 1,000 |
| High Fraud Risk | 20 | 5,000 |

The same assumptions were applied during
validation and final Holdout evaluation.

### Final Cost Comparison

| Scenario | No Detection | Champion | Challenger 1 | Challenger 2 |
|---|---:|---:|---:|---:|
| Conservative | 9,500 | 2,060 | 2,260 | 1,960 |
| Balanced | 47,500 | 10,060 | 11,060 | 9,160 |
| Fraud Priority | 95,000 | 20,060 | 22,060 | 18,160 |
| High Fraud Risk | 475,000 | 100,060 | 110,060 | 90,160 |

![Operational Cost Comparison](reports/figures/49_final_test_operational_costs.png)

The Champion achieved a hypothetical cost
reduction of approximately 78.32% to 78.93%
relative to the no-detection reference.

Challenger 2 produced the lowest estimated cost
across the four scenarios.

These values represent hypothetical monetary units.

They do not represent actual financial losses,
verified savings, prevented fraud losses or
production return on investment.

[Operational Cost Evidence](reports/metrics/phase6/holdout/operational_cost_results.csv)

---

## Explainable AI

The project implements three complementary
model interpretation approaches.

| Method | Application |
|---|---|
| Native Feature Importance | Internal tree-based importance |
| Permutation Importance | Sensitivity of AP and F2 to feature permutation |
| SHAP | Global and local additive model explanations |

### Explainability Scope

| Metric | Result |
|---|---:|
| Models evaluated using Native Importance | 3 |
| Models evaluated using Permutation Importance | 3 |
| Models evaluated using global SHAP | 2 |
| Global SHAP contributions | 65,640 |
| Local SHAP observations | 198 |
| Local SHAP contributions | 5,940 |
| Total SHAP contributions | 71,580 |
| XAI graphical artifacts | 19 |
| XAI quality controls | 26/26 |

Global SHAP explanations were produced using
validation data.

Retrospective local explanations were produced
after final Holdout evaluation.

### Global Feature Importance

![Global SHAP Feature Importance](reports/figures/54_shap_global_feature_importance.png)

The five leading global SHAP features of
the Champion were:

| Rank | Feature | Normalized Importance |
|---|---|---:|
| 1 | V14 | 19.45% |
| 2 | V12 | 12.73% |
| 3 | V17 | 10.24% |
| 4 | V10 | 9.67% |
| 5 | V11 | 7.18% |

The five leading features accounted for
approximately 59.27% of normalized global
SHAP importance.

The ten leading features accounted for
approximately 82.93%.

These values describe contribution magnitudes
within the fitted model.

They do not establish causal fraud indicators.

### Local Explainability

The Champion local explanation population
included:

| Classification Category | Explained Observations |
|---|---:|
| True positives | 75 |
| False negatives | 20 |
| False positives | 3 |
| Sampled true negatives | 100 |
| Total | 198 |

The sample was intentionally enriched with
fraudulent observations and classification
errors.

It is not representative of the natural
Holdout class distribution.

### Retrospective Error Analysis

![Correct vs Error SHAP Comparison](reports/figures/67_shap_correct_vs_error_comparison.png)

The analysis identified substantial differences
in average model contributions between detected
and missed fraudulent transactions.

None of the 20 false negatives was located
within 0.05 of the frozen decision threshold.

Fourteen of the twenty false negatives were
at least 0.25 away from the threshold.

The analysis therefore showed that the missed
fraud cases were not simply concentrated
immediately below the classification boundary.

The findings are retrospective and were not
used to modify the original models.

### Mathematical Validation

The SHAP explanation outputs were reconciled
with the corresponding original model outputs.

All configured global and local additivity
checks passed.

Random Forest and XGBoost explanations used
different output spaces.

Their raw SHAP magnitudes should not be
compared directly.

[Explainable AI Documentation](docs/explainable_ai.md)

[Explainability Evidence](reports/metrics/phase6/explainability/)

---

## Reproducibility and Governance

A central engineering objective of the project
was to preserve the experimental state and avoid
unnecessary repetition of expensive computations.

### Dataset Integrity

The original dataset was verified using SHA256.

```text
76274B691B16A6C49D3F159C883398E03CCD6D1EE12D9D8EE38F4B4B98551A89
```

The deterministic modeling partitions were also
associated with reproducible fingerprints.

### Local Checkpoint Architecture

Eight local checkpoint files preserve the fitted
experimental state.

They include:

- Original and consolidated model registries.
- Fitted GridSearchCV objects.
- Validation prediction and evidence state.
- Individual frozen models.
- Exact threshold metadata.
- Checkpoint integrity metadata.

The checkpoint directory occupies approximately
62.52 MiB.

Serialized checkpoint files remain local and
excluded from Git version control.

### Independent Process Recovery

The existing experimental state was recovered
in an independent Python process.

| Recovery Control | Result |
|---|---:|
| Dataset partition fingerprints | 3/3 |
| Consolidated model configurations | 27/27 |
| GridSearchCV objects | 10/10 |
| Structured validation tables | 23/23 |
| Hyperparameter combinations | 62 |
| Exact threshold scenarios | 1,255,614 |

The maximum observed validation prediction
difference was approximately 1.11e-16.

The recovery did not require model retraining.

These results demonstrate numerical consistency
within the validated environment, not guaranteed
cross-platform bitwise reproduction.

### Structured Evidence

The project contains historical evidence and
a dedicated Phase 6 evidence directory.

| Category | CSV Files | Records |
|---|---:|---:|
| Optimization | 12 | 272 |
| Holdout | 8 | 46 |
| Explainability | 15 | 824 |
| Governance | 7 | 117 |
| Phase 6 Total | 42 | 1,259 |

An additional 24 historical CSV files document
the earlier analytical phases.

### Evidence Manifest

The Phase 6 manifest indexes:

- 42 CSV artifacts.
- 69 graphical artifacts.
- File dimensions and sizes.
- SHA256 hashes.
- Frozen model configurations.
- Exact decision thresholds.
- Environment metadata.
- Dataset and checkpoint lineage.
- Analytical quality results.
- Methodological limitations.

[SHA256 Evidence Manifest](reports/metrics/phase6/evidence_manifest.json)

The structured evidence excludes serialized models,
the original dataset, complete transaction-level
prediction arrays and complete individual
SHAP attribution matrices.

[Reproducibility and Evidence Governance](docs/reproducibility.md)

---

## Quality Assurance

The project combines automated unit testing,
analytical assertions and artifact integrity
validation.

### Core Package Testing

The previous validated core package test
execution reported:

| Software Quality Metric | Result |
|---|---:|
| Unit tests | 30 passed |
| Core package coverage | 100% |
| Configured coverage validation threshold | 95% |

The coverage result applies to the reusable
core Python package.

It does not represent complete notebook
or machine learning workflow coverage.

### Analytical Quality Gates

| Quality Gate | Result |
|---|---:|
| Explainable AI | 26/26 |
| Operational Cost Reconciliation | 13/13 |
| Structured Evidence Export | 24/24 |
| Total of these three gates | 63/63 |

Additional controls verified:

- Original dataset integrity.
- Partition identity.
- Checkpoint recovery.
- Frozen model selection.
- Exact threshold preservation.
- Holdout result preservation.
- CSV round-trip reconciliation.
- Graphical artifact integrity.
- Documentation integrity.

These controls validate specific analytical
invariants.

They do not constitute independent certification,
production testing or complete model verification.

### Development Quality Commands

```bash
python -m ruff check .
python -m ruff format --check .
python -m pytest
python -m pip check
```

Coverage validation:

```bash
python -m pytest --cov=fraud_detection --cov-report=term-missing --cov-fail-under=95
```

[Tests](tests/)

[Project Configuration](pyproject.toml)

---

## Repository Structure

```text
credit-card-fraud-detection/
|
|-- data/
|   |-- raw/
|   `-- processed/
|
|-- docs/
|   |-- data_quality.md
|   |-- exploratory_data_analysis.md
|   |-- data_preprocessing.md
|   |-- model_training.md
|   |-- threshold_optimization.md
|   |-- final_model_evaluation.md
|   |-- explainable_ai.md
|   `-- reproducibility.md
|
|-- notebooks/
|   `-- 01_credit_card_fraud_detection.ipynb
|
|-- reports/
|   |-- evidence/
|   |-- figures/
|   `-- metrics/
|       `-- phase6/
|           |-- optimization/
|           |-- holdout/
|           |-- explainability/
|           |-- governance/
|           `-- evidence_manifest.json
|
|-- src/
|   `-- fraud_detection/
|       |-- __init__.py
|       |-- downloader.py
|       |-- ingestion.py
|       |-- reporting.py
|       `-- validation.py
|
|-- tests/
|
|-- .gitignore
|-- main.py
|-- pyproject.toml
|-- requirements.txt
|-- requirements-lock.txt
`-- README.md
```

Local runtime artifacts, including datasets and
serialized model checkpoints, are excluded from
the public repository.

The local checkpoint location is:

`artifacts/checkpoints/phase6/`

---

## Installation and Execution

The validated development environment used
Windows and Python 3.11.5.

### 1. Clone the Repository

```bash
git clone https://github.com/isaias-cmyk/credit-card-fraud-detection.git
cd credit-card-fraud-detection
```

### 2. Create a Virtual Environment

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

### 3. Install Dependencies

```bash
python -m pip install -r requirements-lock.txt
python -m pip install --no-deps -e .
```

### 4. Validate the Environment

```bash
python --version
python -m pip check
```

### 5. Dataset Acquisition and Validation

```bash
python main.py
```

The original dataset must be available locally
for the complete analytical workflow.

Expected dataset path:

`data/raw/creditcard.csv`

### 6. Analytical Notebook

[Credit Card Fraud Detection Notebook](notebooks/01_credit_card_fraud_detection.ipynb)

The notebook documents the complete experimental
workflow, from exploratory analysis to model
optimization, final evaluation and explainability.

The notebook includes computationally expensive
experiments and controlled artifact creation gates.

Do not execute all cells blindly over an existing
checkpoint or evidence directory.

Three execution modes are distinguished:

1. Evidence inspection without model training.
2. Trusted local recovery using validated checkpoints.
3. Full reconstruction in an isolated environment.

The exact original fitted model state cannot
be recovered from a repository clone alone
because the serialized checkpoints are not
distributed publicly.

Cross-platform dependency compatibility must
be verified independently.

See the [Reproducibility Guide](docs/reproducibility.md)
for details.

---

## Evidence Verification

The Phase 6 evidence can be inspected without
loading serialized models or executing the
analytical notebook.

The following example validates the manifest
and the SHA256 hashes of its indexed artifacts.

Run from the repository root.

```python
import hashlib
import json
from pathlib import Path


base = Path("reports/metrics/phase6")
manifest_path = base / "evidence_manifest.json"

expected = (
    "88F936E3E8C3261E39D5EC2ADECD924C"
    "6172D7F693C496DC15E27C977650FC1A"
)

actual = hashlib.sha256(
    manifest_path.read_bytes()
).hexdigest()

assert actual.upper() == expected.upper()

manifest = json.loads(
    manifest_path.read_text(encoding="utf-8")
)

csv_artifacts = manifest["csv_artifacts"]
figures = manifest["graphical_evidence"]

assert len(csv_artifacts) == 42
assert len(figures) == 69

for artifact in csv_artifacts:
    path = base / artifact["path"]

    assert path.resolve().is_relative_to(
        base.resolve()
    )

    assert path.is_file()

    actual = hashlib.sha256(
        path.read_bytes()
    ).hexdigest()

    assert actual.lower() == artifact["sha256"].lower()

for figure in figures:
    path = Path(figure["path"])

    assert path.resolve().is_relative_to(
        Path("reports/figures").resolve()
    )

    assert path.is_file()

    actual = hashlib.sha256(
        path.read_bytes()
    ).hexdigest()

    assert actual.lower() == figure["sha256"].lower()

print("Evidence manifest: PASSED")
print("CSV artifacts: 42/42")
print("Graphical artifacts: 69/69")
```

The expected SHA256 refers to the original
validated evidence manifest.

Git line-ending configuration must preserve
the audited artifact bytes for this procedure
to succeed after repository checkout.

SHA256 establishes byte-level consistency
with a reference artifact.

It does not independently establish publisher
authenticity or analytical correctness.

---

## Technical Documentation

The project includes eight dedicated
technical documents.

| Document | Description |
|---|---|
| [Data Quality](docs/data_quality.md) | Dataset acquisition, integrity and quality validation |
| [Exploratory Data Analysis](docs/exploratory_data_analysis.md) | Statistical and graphical dataset analysis |
| [Data Preprocessing](docs/data_preprocessing.md) | Deterministic preparation and partitioning |
| [Model Training](docs/model_training.md) | Initial classification experiments |
| [Threshold Optimization](docs/threshold_optimization.md) | Hyperparameter tuning, thresholds and frozen selection |
| [Final Model Evaluation](docs/final_model_evaluation.md) | Holdout metrics, uncertainty and cost analysis |
| [Explainable AI](docs/explainable_ai.md) | Feature importance, SHAP and error investigation |
| [Reproducibility](docs/reproducibility.md) | Checkpoint recovery, evidence and governance |

### Evidence Directories

- [Historical Evidence](reports/evidence/)
- [Phase 6 Optimization](reports/metrics/phase6/optimization/)
- [Final Holdout Evaluation](reports/metrics/phase6/holdout/)
- [Explainability Evidence](reports/metrics/phase6/explainability/)
- [Governance Evidence](reports/metrics/phase6/governance/)
- [Graphical Evidence](reports/figures/)
- [Evidence Manifest](reports/metrics/phase6/evidence_manifest.json)

---

## Project Status

| Stage | Status |
|---|---|
| Project Setup and Architecture | Completed |
| Data Ingestion and Quality | Completed |
| Exploratory Data Analysis | Completed |
| Data Preprocessing | Completed |
| Baseline Modeling | Completed |
| Advanced Modeling | Completed |
| Threshold Optimization | Completed |
| Hyperparameter Optimization | Completed |
| Champion-Challenger Selection | Completed |
| Checkpoint Persistence | Completed |
| Independent Process Recovery | Completed |
| Final Holdout Evaluation | Completed |
| Explainable AI | Completed |
| Operational Cost Reconciliation | Completed |
| Structured Evidence Export | Completed |
| Technical Documentation | Created |
| Final Repository Validation | Pending |
| Production Deployment | Not implemented |

---

## Limitations

The project must be interpreted within the
following experimental constraints:

- The dataset represents a limited historical
  transaction observation period.
- Fraudulent observations are rare.
- The Holdout contains only 95 fraudulent transactions.
- Random stratified partitioning does not establish
  temporal generalization.
- Exploratory analysis included the original dataset
  before the modeling partitions were established.
- The anonymized principal components limit direct
  business interpretation.
- Probability calibration was not independently
  established.
- Operational costs are hypothetical.
- SHAP explanations do not establish causal effects.
- Only three Champion false positive observations
  were available for retrospective explanation.
- No independent external transaction dataset was used.
- Local serialized checkpoints are not distributed
  publicly.
- CSV exports do not guarantee lossless reconstruction
  of original pandas data types.
- Complete cross-platform numerical reproducibility
  was not established.
- No production model serving or monitoring
  infrastructure was implemented.

Any future model modifications informed by the
final Holdout results require a new independent
evaluation dataset.

---

## Future Improvements

Potential extensions include:

### Data Engineering

- Automated pipeline orchestration.
- Formal data contracts.
- Cross-platform reproducibility.
- Automated artifact verification.
- Continuous integration.
- Containerized execution.

### Machine Learning

- Chronological validation.
- Independent external datasets.
- Probability calibration.
- Paired statistical model comparisons.
- Experiment tracking.
- Model registry infrastructure.
- Data and concept drift monitoring.

### Application and Operational Analytics

- Streamlit analytical dashboard.
- Human investigation workflow integration.
- Transaction-specific operational cost analysis.
- Controlled inference API.
- Monitoring and alerting.
- Production deployment evaluation.

These items represent future development
opportunities and are not currently implemented.

---

## Author

**Isaias Oliveira**

Computer Engineering graduate with professional
experience in SQL, enterprise systems, ERP
consulting, business process optimization
and data analytics.

Currently developing a technical portfolio focused
on Data Engineering, reproducible analytical
pipelines, Machine Learning and Explainable AI.

### Professional Interests

- Data Engineering.
- Data Quality and Governance.
- SQL and Python Development.
- Data Analytics and Business Intelligence.
- Machine Learning Engineering.
- Reproducible Data Pipelines.

GitHub: [isaias-cmyk](https://github.com/isaias-cmyk)

---

*Developed as an educational and professional
portfolio project. All reported model results
are experimental and require additional
independent validation before production use.*

---

## Dataset Attribution and Licensing

### Data Source

This project uses the Credit Card Fraud Detection dataset,
collected through a research collaboration between Worldline
and the Machine Learning Group of the Universite Libre de
Bruxelles (ULB).

- [Original dataset - Kaggle](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud)
- [TensorFlow-hosted dataset](https://storage.googleapis.com/download.tensorflow.org/data/creditcard.csv)

### Data Licensing

The original dataset is distributed under the following licenses:

- Database: [Open Database License (ODbL) v1.0](https://opendatacommons.org/licenses/odbl/1-0/).
- Database contents: [Database Contents License (DbCL) v1.0](https://opendatacommons.org/licenses/dbcl/1-0/).

The analytical evidence, visualizations, and evaluation results
presented in this repository contain information derived from
the original dataset, which is available under the Open
Database License (ODbL).

The complete raw and processed transaction datasets and
serialized model checkpoints are excluded from version control.

Data acquisition, preprocessing, modeling, and evaluation
procedures are documented to support reproducibility.

Dataset licensing is separate from any license applicable
to the project's original source code.

### Scientific References

1. Dal Pozzolo, A., Caelen, O., Johnson, R. A., and Bontempi,
   G. (2015). *Calibrating Probability with Undersampling for
   Unbalanced Classification*. IEEE Symposium on Computational
   Intelligence and Data Mining.

2. Dal Pozzolo, A., Caelen, O., Le Borgne, Y. A., Waterschoot,
   S., and Bontempi, G. (2014). *Learned Lessons in Credit Card
   Fraud Detection from a Practitioner Perspective*.
   Expert Systems with Applications, 41(10), 4915-4928.
   [DOI](https://doi.org/10.1016/j.eswa.2014.02.026).

3. Dal Pozzolo, A., Boracchi, G., Caelen, O., Alippi, C.,
   and Bontempi, G. (2018). *Credit Card Fraud Detection:
   A Realistic Modeling and a Novel Learning Strategy*.
   IEEE Transactions on Neural Networks and Learning Systems,
   29(8), 3784-3797.
   [DOI](https://doi.org/10.1109/TNNLS.2017.2736643).

For additional references and related research, consult the
[original dataset publication page](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud).

### Intended Use

This project was developed for educational, research, and
professional portfolio purposes.

It is not a production-ready financial fraud prevention system.
