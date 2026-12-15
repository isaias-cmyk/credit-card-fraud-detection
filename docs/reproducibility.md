# Reproducibility and Evidence Governance

## 1. Overview

This document describes the reproducibility, artifact
management, integrity validation and evidence governance
architecture implemented in the Credit Card Fraud
Detection project.

The project combines data engineering, machine learning,
software engineering and analytical governance practices.

Reproducibility is treated as an engineering requirement
rather than an optional characteristic of the analytical
workflow.

The implementation preserves the original dataset,
experimental configurations, fitted model state,
decision thresholds and analytical evidence.

The main objectives are:

- Reproducible environment configuration.
- Dataset integrity verification.
- Deterministic data preparation.
- Dataset partition identity validation.
- Controlled experiment execution.
- Model checkpoint persistence.
- Independent process recovery.
- Frozen model selection governance.
- Holdout evaluation preservation.
- Structured evidence export.
- SHA256 artifact verification.
- Automated quality assurance.
- Controlled repository publication.

The project does not claim complete production MLOps
implementation or cross-platform bitwise reproducibility.

## 2. Executive Summary

| Metric | Result |
|---|---:|
| Original dataset transactions | 284,807 |
| Modeling dataset transactions | 283,726 |
| Predictive features | 30 |
| Dataset partitions | 3 |
| Original model configurations | 17 |
| Consolidated model configurations | 27 |
| GridSearchCV experiments | 10 |
| Hyperparameter combinations | 62 |
| Cross-validation fits | 310 |
| Final GridSearchCV refits | 10 |
| Consolidated threshold scenarios | 1,255,614 |
| Frozen model configurations | 3 |
| Local checkpoint files | 8 |
| Independently recovered model configurations | 27 |
| Independently reconciled GridSearchCV objects | 10 |
| Independently recovered validation tables | 23 |
| SHAP feature contributions | 71,580 |
| Historical analytical CSV files | 24 |
| Phase 6 analytical CSV files | 42 |
| Total analytical CSV files | 66 |
| Graphical evidence files | 69 |
| Exported Phase 6 evidence records | 1,259 |
| Automated core package unit tests | 30 |
| Previously measured core package coverage | 100% |

The checkpoint recovery workflow demonstrated that
the existing experimental state could be reconstructed
in an independent Python process without retraining
the fitted models.

The structured evidence export provides a compact
representation of the validated analytical results.

## 3. Reproducibility Architecture

The project separates the original dataset,
source code, analytical execution state,
serialized model artifacts and structured evidence.

```mermaid
flowchart TD
    A[Versioned Source Code] --> C[Data Preparation]
    B[Versioned Dependencies] --> C
    D[Raw Dataset] --> E[SHA256 and Data Quality]
    E --> C
    C --> F[Deterministic Dataset Partitions]
    F --> G[Model Training and Optimization]
    G --> H[Consolidated Model Registry]
    H --> I[Frozen Model Selection]
    I --> J[Local Checkpoint Artifacts]
    J --> K[Independent Process Recovery]
    K --> L[Authorized Holdout Evaluation]
    L --> M[Explainable AI]
    M --> N[Operational Cost Reconciliation]
    N --> O[Structured Evidence Export]
    O --> P[SHA256 Evidence Manifest]
    P --> Q[Local Evidence Integrity Validation]
```

The architecture separates computationally expensive
experimental artifacts from the compact evidence
intended for repository inspection.

The checkpoint and evidence manifests serve different
purposes and must not be treated as interchangeable
artifacts.

## 4. Repository Architecture

The repository is organized into the following
logical components.

```text
credit-card-fraud-detection/
|
|-- artifacts/
|   `-- checkpoints/
|       `-- phase6/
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
|-- models/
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
|   |-- test_downloader.py
|   |-- test_ingestion.py
|   |-- test_reporting.py
|   `-- test_validation.py
|
|-- .gitignore
|-- main.py
|-- pyproject.toml
|-- requirements.txt
|-- requirements-lock.txt
`-- README.md
```

The raw dataset, processed datasets and serialized
checkpoints are local runtime artifacts.

They are excluded from Git version control.

The repository contains the source code, documentation
and selected analytical evidence required to understand
the experimental methodology.

The diagram describes the relevant logical structure,
not every generated runtime directory or file.

## 5. Project Execution Environment

The validated experimental environment used:

| Component | Configuration |
|---|---|
| Operating system | Windows |
| Shell | PowerShell |
| Python | 3.11.5 |
| Virtual environment | .venv |
| Notebook environment | Jupyter |
| Development environment | Visual Studio Code |
| Version control | Git |
| Remote repository | GitHub |

The Python virtual environment isolates project
dependencies from the global Python installation.

The virtual environment itself is excluded from
Git version control.

The environment can be reconstructed through the
versioned dependency files.

## 6. Dependency Version Management

The project maintains two dependency files.

| File | Responsibility |
|---|---|
| requirements.txt | Declared project dependencies |
| requirements-lock.txt | Pinned environment dependency versions |

The locked dependency file preserves the versions
used by the project environment.

The following versions were used during independent
model recovery and explainability validation.

| Package | Version |
|---|---|
| NumPy | 2.4.6 |
| Pandas | 3.1.2 |
| Scikit-learn | 1.9.1 |
| Imbalanced-learn | 0.14.2 |
| XGBoost | 3.2.0 |
| Joblib | 1.6.0 |
| SciPy | 1.17.1 |
| SHAP | 0.51.0 |
| Numba | 0.68.1 |
| llvmlite | 0.50.0 |
| slicer | 0.0.8 |
| tqdm | 4.70.1 |

The original environment was preserved during
the approved installation of SHAP and its
additional dependencies.

Dependency resolution was inspected before
installation.

The final dependency consistency check reported
no broken requirements.

The pinned versions describe the environment used
for the recorded experiment.

Availability on other operating systems or Python
versions must be verified independently.

[Project Requirements](../requirements.txt)

[Locked Dependencies](../requirements-lock.txt)

## 7. Environment Reconstruction

A clean experimental environment can be prepared
using the repository source code and locked
dependency configuration.

The commands below are intended for a new
working copy of the project.

They are not instructions to restart or
reinstall the existing validated environment.

### 7.1. Clone the Repository

```bash
git clone https://github.com/isaias-cmyk/credit-card-fraud-detection.git
cd credit-card-fraud-detection
```

### 7.2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 7.3. Activate the Virtual Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux or macOS:

```bash
source .venv/bin/activate
```

### 7.4. Install Locked Dependencies

```bash
python -m pip install -r requirements-lock.txt
python -m pip install --no-deps -e .
```

### 7.5. Validate the Environment

```bash
python --version
python -m pip check
```

For the closest reconstruction of the original
experiment, Python 3.11.5 should be used.

Cross-platform dependency resolution and
execution are not guaranteed by the
original Windows validation.

## 8. Dataset Acquisition

The project uses the public Credit Card
Fraud Detection dataset.

Dataset source:

https://storage.googleapis.com/download.tensorflow.org/data/creditcard.csv

The original dataset is stored locally at:

```text
data/raw/creditcard.csv
```

The raw dataset is not included in the
Git repository.

The core Python package provides reusable
components for downloading, loading,
validating and reporting dataset quality.

The ingestion entry point can be executed
using:

```bash
python main.py
```

This command is intended for authorized
dataset acquisition and validation.

An internet connection may be required
when the dataset is not already available
locally.

[Data Ingestion and Quality](data_quality.md)

## 9. Raw Dataset Integrity

The original dataset is protected through
SHA256 verification.

| Property | Value |
|---|---:|
| Filename | creditcard.csv |
| File size in bytes | 150,828,752 |
| Rows | 284,807 |
| Columns | 31 |
| Predictive features | 30 |
| Target columns | 1 |

The original dataset SHA256 is:

```text
76274B691B16A6C49D3F159C883398E03CCD6D1EE12D9D8EE38F4B4B98551A89
```

The SHA256 hash identifies the exact byte
representation of the dataset used during
the recorded experiment.

The raw dataset remained unchanged throughout
the analytical workflow.

Hash equality establishes byte-level
consistency with the reference artifact.

It does not independently establish the
accuracy, legality, authenticity or completeness
of the original data source.

## 10. Data Quality and Deterministic Preparation

The original dataset underwent structured
data quality validation.

The preparation workflow considered:

- Dataset schema.
- Column availability.
- Target label validity.
- Missing values.
- Duplicate observations.
- Numerical validity.
- Feature consistency.
- Class distribution.

A separate modeling copy was created
by removing exact duplicate observations.

| Metric | Original Dataset | Modeling Dataset |
|---|---:|---:|
| Transactions | 284,807 | 283,726 |
| Fraudulent transactions | 492 | 473 |
| Exact duplicate rows | 1,081 | 0 |

The original raw dataset was preserved.

The deduplicated modeling dataset was
reindexed to produce the expected
deterministic partition identities.

Index reconstruction was important
during independent process recovery.

Removing duplicates without restoring
the expected index structure produced
different partition fingerprints.

The reconstruction procedure was corrected
and all original partition fingerprints
were subsequently recovered.

[Exploratory Data Analysis](exploratory_data_analysis.md)

[Data Preprocessing](data_preprocessing.md)

## 11. Deterministic Dataset Partitioning

The modeling dataset was partitioned
using stratified random splitting.

The configured random state was 42.

| Partition | Rows | Frauds | Nominal Share |
|---|---:|---:|---:|
| Training | 170,235 | 284 | 60% |
| Validation | 56,745 | 94 | 20% |
| Holdout | 56,746 | 95 | 20% |

The dataset partitions had distinct
analytical responsibilities.

The training partition was used
for model fitting and cross-validation.

The validation partition was used
for model comparison and operating
point selection.

The Holdout partition was reserved
for final evaluation after model
selection.

The partitioning design was random
and stratified rather than chronological.

It does not establish temporal
generalization to future fraud patterns.

## 12. Dataset Partition Fingerprints

The original experimental partitions
were associated with deterministic
fingerprints.

Training partition:

```text
1f4e669f82c98deff3f74732068d746dfcd0680cf7fec2fe533b0bdc42e44bac
```

Validation partition:

```text
b968a29eb37080e962f31e2558719d42e92e0d5dd9e6611dc50b49d1423742f5
```

Holdout partition:

```text
4930d1dcd4e0b8a05da2123750f7062b72593edd0a58005e7dc5e19cf752f04e
```

The fingerprints are defined by the
partition fingerprint implementation
used in the analytical notebook.

They must not be interpreted as
simple SHA256 hashes of arbitrary
CSV exports.

The independent recovery workflow
reconstructed the original partitions
and compared their fingerprints
with the previously established
reference values.

All three partition fingerprints
were successfully reconciled.

## 13. Model Training Reproducibility

The project evaluated three model families:

- Logistic Regression.
- Random Forest.
- XGBoost.

The model configurations used
controlled preprocessing pipelines
and class imbalance strategies.

Preprocessing parameters were
estimated from the appropriate
training data.

The validation and Holdout
datasets were not resampled.

The original model configurations
were consolidated with the
GridSearchCV-optimized configurations.

| Experiment Scope | Count |
|---|---:|
| Original configurations | 17 |
| GridSearchCV configurations | 10 |
| Consolidated configurations | 27 |

The consolidated registry preserved
the fitted model configurations and
their corresponding experimental
identities.

The notebook also preserved
validation predictions and
analytical comparison tables.

[Model Training Documentation](model_training.md)

[Threshold Optimization Documentation](threshold_optimization.md)

## 14. Hyperparameter Experiment Governance

Ten GridSearchCV experiments
were conducted using five-fold
stratified cross-validation.

| Model Family | Searches | Combinations | CV Fits |
|---|---:|---:|---:|
| Logistic Regression | 4 | 24 | 120 |
| Random Forest | 3 | 24 | 120 |
| XGBoost | 3 | 14 | 70 |
| Total | 10 | 62 | 310 |

Ten additional GridSearchCV
refits were performed.

The total number of GridSearchCV
fits including refits was 320.

The experimental state included
selected parameters, cross-validation
results, fitted estimators and
validation evidence.

The Random Forest GridSearchCV
experiments represented a substantial
computational workload.

Persisting the experimental state
reduced the need to repeat these
computationally expensive operations
during later project stages.

## 15. Frozen Model Selection Governance

The project selected three
model configurations before
the final Holdout evaluation.

| Role | Model | Strategy |
|---|---|---|
| Champion | Random Forest | GridSearch - Oversampling 0.1 |
| Challenger 1 | Random Forest | Oversampling 0.1 |
| Challenger 2 | XGBoost | Oversampling 0.1 |

The Champion was selected using
the validation-based F2
optimization procedure.

The following elements were
preserved after model selection:

- Model configuration identity.
- Fitted preprocessing components.
- Fitted model estimators.
- Hyperparameter values.
- Resampling configurations.
- Exact decision thresholds.
- Model role assignments.
- Validation evidence.

Holdout results were not used
to change the original selection.

## 16. Exact Decision Threshold Persistence

Decision thresholds were preserved
with their original floating-point
precision.

| Role | Frozen Threshold |
|---|---:|
| Champion | 0.5024369269026271 |
| Challenger 1 | 0.47946335152439107 |
| Challenger 2 | 0.4954429864883423 |

The hexadecimal representations were:

| Role | Hexadecimal Threshold |
|---|---|
| Champion | `0x1.013f69b2b2f51p-1` |
| Challenger 1 | `0x1.eaf870d9b6143p-2` |
| Challenger 2 | `0x1.fb55680000000p-2` |

The hexadecimal representations
support exact binary floating-point
reconstruction.

For example:

```python
threshold = float.fromhex(
    "0x1.013f69b2b2f51p-1"
)
```

Rounded threshold values displayed
in reports are intended for
human-readable interpretation.

The exact values must be used
when reproducing the frozen
classification decisions.

## 17. Checkpoint Architecture

The checkpoint architecture was
implemented to preserve the
computationally expensive
experimental state.

The checkpoint directory is:

```text
artifacts/checkpoints/phase6/
```

This directory is local
and excluded from Git.

The checkpoint workflow separates:

- Original model registry.
- Consolidated model registry.
- GridSearchCV objects.
- Validation evidence.
- Frozen individual models.
- Selection metadata.
- Integrity metadata.

Serialized checkpoint objects
allow the existing fitted state
to be recovered without
performing model retraining.

Checkpoint creation and
publication were controlled
through an explicit authorization
procedure.

The workflow used a temporary
staging location, integrity
verification and subsequent
local directory publication.

Existing checkpoint files
were not overwritten during
the original publication
procedure.

## 18. Checkpoint Artifact Inventory

Eight checkpoint files were
created during Phase 6.

| File | Size in Bytes |
|---|---:|
| model_registry.joblib | 8,896,877 |
| grid_searches.joblib | 4,298,016 |
| validation_state.joblib | 49,114,607 |
| champion.joblib | 1,829,821 |
| challenger_1.joblib | 987,694 |
| challenger_2.joblib | 416,830 |
| selection_manifest.json | 6,824 |
| checkpoint_manifest.json | 5,017 |
| Total | 65,555,686 |

The complete checkpoint directory
occupies approximately 62.52 MiB.

The validation state artifact
contains a substantial portion
of the detailed experimental
evidence.

The checkpoints remain outside
the public Git repository.

They are intended for trusted
local experiment recovery.

## 19. Checkpoint Responsibilities

### 19.1. Model Registry

The model registry preserves
the fitted model configurations
and their experimental identities.

It includes original,
consolidated and frozen model
registries.

The frozen threshold registry
is preserved alongside
the selected model state.

### 19.2. GridSearchCV Registry

The GridSearchCV registry preserves
the original fitted search objects.

It includes the Logistic
Regression, Random Forest
and XGBoost search experiments.

The recovered search objects
retain their corresponding
cross-validation results and
selected configurations.

### 19.3. Validation State

The validation state preserves
structured analytical evidence
and validation prediction
registries.

The recovered evidence includes
23 validation tables.

The detailed consolidated
threshold search table is
also preserved locally.

### 19.4. Individual Frozen Models

The Champion and two challenger
configurations are preserved
in separate serialized artifacts.

These artifacts support
controlled recovery of the
selected fitted pipelines.

### 19.5. Selection Manifest

The selection manifest preserves
metadata associated with the
frozen experimental configurations.

This includes model identity
and decision threshold
information.

### 19.6. Checkpoint Manifest

The checkpoint manifest records
the integrity metadata used
to verify the checkpoint
artifact inventory.

It provides a reference for
controlled local recovery
and reconciliation.

## 20. Checkpoint Manifest Integrity

The original checkpoint manifest
SHA256 is:

```text
3D828C51C85B1D7C943645CED66529D65BE77E62792095A5861ECF5BAE97F862
```

The checkpoint manifest
remained unchanged during:

- Independent process recovery.
- Final Holdout evaluation.
- Explainability analysis.
- Operational cost reconciliation.
- Structured evidence export.
- Technical documentation validation.

All eight checkpoint files
were preserved throughout
the subsequent analytical
workflow.

The checkpoint manifest hash
is independent of the
structured evidence manifest
hash.

## 21. Safe Checkpoint Recovery

Joblib artifacts contain
serialized Python objects.

Loading serialized Python
objects from untrusted sources
can execute arbitrary code.

Checkpoint recovery must
therefore be restricted to:

- Trusted artifacts generated
  by the project.
- Known local checkpoint paths.
- Previously validated manifests.
- Verified SHA256 hashes.
- Compatible Python environments.

A matching SHA256 hash confirms
consistency with a reference
artifact.

It does not make an untrusted
serialized object inherently safe.

The project does not distribute
the serialized model artifacts
through GitHub.

The original experimental
checkpoint state must not
be replaced with arbitrary
downloaded model files.

## 22. Independent Process Recovery

The checkpoint architecture was
validated using an independent
Python process.

This procedure tested whether
the experimental state could
be reconstructed outside the
original notebook kernel.

The independent process
performed the following stages:

1. Validate the execution environment.
2. Verify dependency versions.
3. Verify the original dataset hash.
4. Verify the checkpoint inventory.
5. Reconstruct the modeling dataset.
6. Reconstruct the original partitions.
7. Reconcile partition fingerprints.
8. Recover model registries.
9. Recover GridSearchCV objects.
10. Recover validation evidence.
11. Reconcile prediction outputs.
12. Reconcile nested parameter values.
13. Reconcile frozen model metadata.

The recovery procedure did not
perform new model training.

The final Holdout remained
reserved during the independent
validation recovery stage.

## 23. Independent Recovery Results

| Validation | Result |
|---|---:|
| Original dataset integrity | Passed |
| Checkpoint inventory | 8/8 |
| Partition fingerprint recovery | 3/3 |
| Consolidated model recovery | 27/27 |
| GridSearchCV recovery | 10/10 |
| Structured validation tables | 23/23 |
| Hyperparameter combinations | 62/62 |
| Exact threshold scenarios | 1,255,614 |
| Frozen model configurations | 3/3 |

Independent validation predictions
were reconciled across all
27 consolidated model configurations.

The maximum observed numerical
prediction difference was
approximately 1.11e-16.

This difference is consistent
with a very small floating-point
variation.

It demonstrates numerical
agreement within the validated
environment.

It does not establish universal
bitwise equality across all
hardware and software platforms.

## 24. Nested Parameter Reconciliation

Some recovered estimator
parameters contain nested
Python objects, arrays or
missing floating-point values.

Direct equality comparisons
may be inappropriate for
these structures.

In particular, NaN values
do not follow ordinary
scalar equality semantics.

The recovery procedure used
recursive value reconciliation
to validate supported nested
parameter structures.

The reconciliation considered:

- Mapping keys.
- Nested parameter values.
- Sequence dimensions.
- Numerical values.
- Arrays.
- Missing values.
- NaN semantics.

This procedure was used to
resolve comparison issues
without modifying the
original model configurations
or checkpoint artifacts.

## 25. Holdout Evaluation Governance

The final Holdout evaluation
required explicit authorization.

The evaluation used only
the three previously frozen
model configurations.

No model retraining,
hyperparameter optimization
or decision threshold selection
was performed on the
Holdout partition.

The workflow preserved:

- Original model roles.
- Exact frozen thresholds.
- Original validation results.
- Checkpoint hashes.
- Dataset integrity.
- Holdout prediction scores.
- Holdout classification results.
- Final evaluation metrics.

The retrospective comparison
of the three configurations
did not result in reassignment
of the official Champion.

[Final Holdout Model Evaluation](final_model_evaluation.md)

## 26. Explainability Governance

The explainability workflow
was conducted using the
frozen model configurations.

Native Importance, Permutation
Importance and SHAP provided
descriptive interpretation
of the fitted models.

The global explanation workflow
used validation data.

Local Holdout explanations
were conducted retrospectively
after final model evaluation.

| Metric | Result |
|---|---:|
| Global SHAP contributions | 65,640 |
| Local SHAP contributions | 5,940 |
| Total SHAP contributions | 71,580 |
| XAI evidence tables | 29 |
| XAI graphical artifacts | 19 |
| XAI quality controls | 26/26 |

The explanation outputs were
validated through mathematical
additivity checks.

The original predictions,
metrics and model configurations
were preserved.

The local explanations must
not be used to optimize
the existing model against
the same Holdout dataset.

[Explainable AI Documentation](explainable_ai.md)

## 27. Operational Cost Governance

The final cost evaluation
used the same hypothetical
cost assumptions established
during validation.

Four operational scenarios
were reconciled across
three frozen configurations.

| Control | Result |
|---|---:|
| Validation cost scenarios | 4 |
| Holdout cost scenarios | 4 |
| Reconciled model-scenario records | 12 |
| Cost reconciliation differences | 0 |
| Operational cost quality controls | 13/13 |

The cost framework illustrates
the potential trade-off
between false alerts and
missed fraudulent transactions.

It does not establish
actual financial losses,
verified savings or
production return on investment.

The original historical
cost figures were preserved.

## 28. Structured Evidence Architecture

The project maintains separate
directories for historical and
Phase 6 analytical evidence.

Historical evidence:

```text
reports/evidence/
```

Phase 6 evidence:

```text
reports/metrics/phase6/
```

Graphical evidence:

```text
reports/figures/
```

The directory separation
preserves the original
historical artifacts without
requiring file migration.

The compact Phase 6 evidence
does not contain the full
serialized experimental state.

## 29. Historical Evidence Inventory

The historical analytical evidence
contains 24 CSV files.

| Category | CSV Files |
|---|---:|
| Exploratory Data Analysis | 9 |
| Data Preprocessing | 6 |
| Model Training | 9 |
| Total | 24 |

These artifacts document the
analytical stages completed
before Phase 6 optimization.

The historical evidence also
includes a data quality
baseline JSON artifact.

The Phase 6 export did not
overwrite these historical
analytical files.

[Historical Evidence Directory](../reports/evidence/)

## 30. Phase 6 Evidence Inventory

The structured Phase 6
evidence contains 42 CSV
artifacts and one JSON
manifest.

| Category | CSV Files | Records |
|---|---:|---:|
| Optimization | 12 | 272 |
| Holdout | 8 | 46 |
| Explainability | 15 | 824 |
| Governance | 7 | 117 |
| Total | 42 | 1,259 |

The exported records represent
analytical evidence rather
than distinct transactions.

The exported artifacts include:

- Consolidated model metrics.
- GridSearchCV summaries.
- Threshold optimization summaries.
- Frozen model metadata.
- Final Holdout metrics.
- Confidence intervals.
- Hypothetical cost estimates.
- Feature importance summaries.
- Aggregated SHAP evidence.
- Independent recovery summaries.
- Analytical quality gates.

The complete threshold search
table was retained locally
rather than included in the
structured evidence export.

[Phase 6 Evidence Directory](../reports/metrics/phase6/)

## 31. Controlled Evidence Export

The Phase 6 evidence was
generated using an explicit
export authorization workflow.

The procedure included:

1. Validate export authorization.
2. Verify protected artifact integrity.
3. Establish an explicit evidence registry.
4. Validate permitted evidence granularity.
5. Prepare deterministic CSV payloads.
6. Create an exclusive staging directory.
7. Write new CSV files without overwriting.
8. Validate file sizes and SHA256 hashes.
9. Perform CSV round-trip reconciliation.
10. Generate the evidence manifest.
11. Validate the complete staging inventory.
12. Publish the validated local directory.
13. Execute the final export quality gate.

The export did not perform
additional model training,
inference, threshold optimization
or SHAP calculation.

The historical evidence and
checkpoint artifacts remained
unchanged.

The final directory publication
used Windows directory rename
semantics with destination
existence checks.

Equivalent cross-platform
publication behavior would
require independent validation.

## 32. Public Evidence Boundaries

The structured export excluded:

- The original raw dataset.
- Complete transaction-level
  classification results.
- Complete prediction
  probability arrays.
- Individual SHAP attribution
  matrices.
- Serialized model artifacts.
- Complete threshold search
  results.

The exported evidence was
restricted to explicitly
selected analytical tables.

Automated safety checks
included evidence dimensions,
column inspection, supported
serialization types and
potentially sensitive text.

These controls reduce the
risk of accidental publication
of unintended artifacts.

They do not replace a
complete human review
of the repository.

Notebook outputs, individual
SHAP visualizations and
other graphical evidence
require publication review.

The anonymization of the
source dataset does not
eliminate the need for
responsible data handling.

## 33. CSV Serialization Contract

The Phase 6 evidence uses
a deterministic CSV
serialization procedure.

| Property | Configuration |
|---|---|
| Encoding | UTF-8 |
| Delimiter | Comma |
| Line terminator | LF |
| Floating-point representation | Python repr |
| Scalar missing values | Empty field |
| Nested parameters | JSON |
| DataFrame index | Not exported |

Nested parameter structures
were converted into
JSON-compatible representations.

Special nested floating-point
values were represented
using explicit markers.

For example:

```json
{"__float__":"NaN"}
```

The serialization procedure
rejects unsupported object
types rather than silently
writing arbitrary Python
object representations.

The CSV format preserves
the validated textual
representation of the
exported evidence.

It does not guarantee
lossless reconstruction of
all original pandas data
types or missing-value
semantics.

## 34. CSV Round-Trip Validation

Each exported CSV file
was independently read
from the staging directory.

The validation reconciled:

- Header names.
- Column ordering.
- Row counts.
- Column counts.
- Serialized cell values.
- File sizes.
- SHA256 hashes.
- Compatibility with pandas.

The source evidence was
also serialized again to
verify consistency with
the prepared CSV payload.

All 42 CSV files passed
the configured round-trip
validation.

The final publication
procedure repeated file
integrity checks against
the evidence manifest.

## 35. Evidence Manifest Architecture

The structured evidence
manifest is available at:

```text
reports/metrics/phase6/evidence_manifest.json
```

The manifest schema version
is 1.0.

The manifest includes:

- Project metadata.
- Analytical phase identification.
- Creation timestamp.
- Dataset lineage.
- Environment versions.
- Checkpoint lineage.
- Frozen model configurations.
- Exact decision thresholds.
- Analytical summary.
- Quality assurance results.
- Artifact inventory.
- File dimensions.
- File sizes.
- File SHA256 hashes.
- Source DataFrame types.
- CSV serialization contract.
- Graphical evidence metadata.
- Methodological limitations.
- Excluded artifact categories.

The manifest indexes all
42 exported CSV files
and 69 historical
graphical artifacts.

The manifest does not
contain its own SHA256 hash.

Including its own hash
would create a circular
integrity reference.

[Evidence Manifest](../reports/metrics/phase6/evidence_manifest.json)

## 36. Evidence Manifest Reference Hash

The original Phase 6
evidence manifest SHA256 is:

```text
88F936E3E8C3261E39D5EC2ADECD924C6172D7F693C496DC15E27C977650FC1A
```

The reference hash was
validated independently
using Python and
Windows PowerShell.

The manifest remained
unchanged during the
technical documentation
workflow.

The reference hash provides
a fixed integrity reference
for the recorded Phase 6
evidence export.

It is not a cryptographic
signature or an independent
certification of the
analytical results.

## 37. Evidence Artifact Verification

The following procedure
verifies the exported
evidence using the
manifest.

The script uses only
the Python standard
library.

It does not load
serialized model artifacts,
execute the notebook
or modify evidence files.

Run from the repository
root.

```python
import csv
import hashlib
import json

from pathlib import Path


base = Path("reports/metrics/phase6")

manifest_path = base / "evidence_manifest.json"

expected_manifest_hash = (
    "88f936e3e8c3261e39d5ec2adecd924c"
    "6172d7f693c496dc15e27c977650fc1a"
)

manifest_hash = hashlib.sha256(
    manifest_path.read_bytes()
).hexdigest()

assert manifest_hash == expected_manifest_hash

manifest = json.loads(
    manifest_path.read_text(encoding="utf-8")
)

artifacts = manifest["csv_artifacts"]

assert len(artifacts) == 42

total_rows = 0

for artifact in artifacts:

    path = base / artifact["path"]

    assert path.resolve().is_relative_to(
        base.resolve()
    )

    assert path.is_file()

    actual_hash = hashlib.sha256(
        path.read_bytes()
    ).hexdigest()

    assert actual_hash.lower() == (
        artifact["sha256"].lower()
    )

    assert path.stat().st_size == (
        artifact["size_bytes"]
    )

    with path.open(
        encoding="utf-8",
        newline="",
    ) as file:

        reader = csv.reader(file)

        header = next(reader)

        rows = list(reader)

    assert header == artifact["column_names"]

    assert len(rows) == artifact["rows"]

    assert len(header) == artifact["columns"]

    assert all(
        len(row) == len(header)
        for row in rows
    )

    total_rows += len(rows)

    print(f"PASS: {artifact['path']}")

assert total_rows == 1259

print("Evidence manifest: PASSED")
print("CSV artifacts: 42/42")
print("Evidence records:", total_rows)
```

A failed integrity check must
be investigated before
the affected artifact is
used as a trusted
analytical reference.

The procedure should not
automatically replace
the expected hashes
with newly calculated
values.

## 38. Graphical Evidence Verification

The evidence manifest also
indexes 69 graphical artifacts.

The graphical artifacts
represent the completed
analytical stages, including:

- Exploratory data analysis.
- Data preprocessing.
- Model training.
- Threshold optimization.
- Hyperparameter optimization.
- Final Holdout evaluation.
- Explainable AI.

The following read-only
verification procedure can
be used from the
repository root.

```python
import hashlib
import json

from pathlib import Path


manifest = json.loads(
    Path(
        "reports/metrics/phase6/"
        "evidence_manifest.json"
    ).read_text(encoding="utf-8")
)

figures = manifest["graphical_evidence"]

assert len(figures) == 69

for figure in figures:

    path = Path(figure["path"])

    assert path.is_file()

    actual_hash = hashlib.sha256(
        path.read_bytes()
    ).hexdigest()

    assert actual_hash.lower() == (
        figure["sha256"].lower()
    )

    assert path.stat().st_size == (
        figure["size_bytes"]
    )

    print(f"PASS: {path}")

print("Graphical evidence: 69/69")
```

Graphical integrity validation
confirms byte-level consistency
with the reference manifest.

It does not evaluate
the interpretation, visual
quality or publication
suitability of each
figure.

[Graphical Evidence Directory](../reports/figures/)

## 39. Analytical Quality Gates

The project uses analytical
quality gates to validate
the experimental workflow.

Three major Phase 6
quality gates were
consolidated.

| Quality Gate | Controls |
|---|---:|
| Explainable AI | 26/26 |
| Operational Cost Reconciliation | 13/13 |
| Structured Evidence Export | 24/24 |
| Total | 63/63 |

These controls cover
analytical consistency,
artifact integrity and
preservation of the
frozen experiment.

They must not be
confused with the
automated unit tests
implemented for the
core Python package.

The quality gates
validate the configured
experimental invariants.

They do not establish
complete model correctness
or production reliability.

[Governance Evidence Directory](../reports/metrics/phase6/governance/)

## 40. Automated Software Testing

The core Python package
includes automated tests
for the reusable data
engineering components.

The test modules are:

- test_downloader.py
- test_ingestion.py
- test_reporting.py
- test_validation.py

The previous validated
test execution reported:

| Metric | Result |
|---|---:|
| Automated unit tests | 30 passed |
| Core package coverage | 100% |
| Configured coverage threshold for validation | 95% |

The coverage result applies
to the core Python package.

It does not represent
complete notebook coverage
or complete machine
learning workflow coverage.

The analytical notebook
uses assertions and
reconciliation controls
to validate its
experimental operations.

The test suite can
be executed using:

```bash
python -m pytest
```

Coverage validation:

```bash
python -m pytest --cov=fraud_detection --cov-report=term-missing --cov-fail-under=95
```

[Test Directory](../tests/)

## 41. Code Quality and Environment Checks

Ruff is used for
Python linting and
formatting validation.

The project configuration
defines the Python target
version and linting rules.

The quality checks
include:

```bash
python -m ruff check .
```

```bash
python -m ruff format --check .
```

Dependency consistency
can be verified using:

```bash
python -m pip check
```

The existing project
environment previously
passed these controls.

The final repository
audit must execute
the appropriate checks
again against the
current working tree.

[Project Configuration](../pyproject.toml)

## 42. Git Artifact Protection

The repository excludes
local datasets, virtual
environments and serialized
model artifacts.

Relevant protected
locations include:

```gitignore
data/raw/*
data/processed/*
models/*
/artifacts/checkpoints/
*.joblib
*.pkl
*.pickle
```

Selected .gitkeep files
preserve the directory
structure in Git.

The exclusion policy
also covers local
environment variables,
runtime caches and
development configuration.

The raw dataset and
serialized checkpoints
must not be included
in repository commits.

Git ignore rules do
not automatically remove
files that are already
tracked.

The tracked file inventory
must therefore be checked
before external publication.

The project previously
verified that the raw
dataset and checkpoint
artifacts were ignored.

[Git Ignore Configuration](../.gitignore)

## 43. Line Ending Integrity

The validated Phase 6
CSV and JSON artifacts
were written using
LF line endings.

The Windows Git
environment was
configured with:

```text
core.autocrlf=true
```

Automatic line ending
conversion may alter
the byte representation
of text artifacts
during Git checkout.

Such conversion can
invalidate SHA256
verification even when
the visible analytical
content remains equivalent.

Before repository publication,
the project should
establish an explicit
Git attributes policy
that preserves the
audited evidence bytes.

The recommended scope
is the Phase 6
evidence directory.

For example:

```gitattributes
reports/metrics/phase6/** -text
*.png binary
```

This configuration is
a proposed publication
control.

Its implementation and
validation remain subject
to the final repository
audit.

Existing historical files
should not be
renormalized automatically.

Git blob hashes and
artifact hashes should
be compared before
and after publication.

## 44. Reproduction and Recovery Modes

The project distinguishes
three reproducibility
objectives.

### 44.1. Evidence Inspection

A reviewer can inspect
the repository documentation,
selected CSV files and
graphical artifacts.

This does not require
retraining the models.

The manifest provides
integrity metadata for
the indexed evidence.

### 44.2. Trusted Local Recovery

An authorized local
environment containing
the original checkpoint
artifacts can recover
the fitted experimental
state.

The checkpoint integrity
and dependency compatibility
must be verified before
loading the artifacts.

This mode avoids
repeating the expensive
GridSearchCV experiments.

The checkpoint artifacts
are not distributed
through the public
repository.

### 44.3. Full Experimental Reconstruction

A new experimental
environment can reconstruct
the original dataset,
preprocessing workflow
and model training
procedures using the
notebook and source code.

This mode requires
the original dataset,
compatible dependencies
and sufficient computing
resources.

The notebook contains
authorization gates and
protected publication
procedures.

It must not be
executed blindly over
existing checkpoint or
evidence directories.

A fresh working copy
and controlled execution
are recommended.

Exact cross-platform
numerical or byte-level
reproduction is not
guaranteed.

## 45. Troubleshooting and Recovery Principles

If dataset integrity
validation fails:

- Preserve the original
  reference hash.
- Inspect the dataset
  acquisition process.
- Confirm file size
  and source identity.
- Do not continue
  with unverified data.

If partition reconciliation
fails:

- Inspect duplicate
  removal.
- Inspect index
  reconstruction.
- Verify the configured
  random state.
- Verify partitioning
  order and dimensions.

If checkpoint integrity
validation fails:

- Do not load the
  affected serialized
  artifacts.
- Preserve the existing
  files for investigation.
- Reconcile the artifact
  inventory and manifest.

If dependency validation
fails:

- Inspect the locked
  dependency file.
- Identify the incompatible
  packages.
- Use an isolated
  environment for
  reconstruction.
- Do not silently
  replace validated
  package versions.

If evidence validation
fails:

- Preserve the original
  manifest.
- Compare the actual
  artifact hash with
  the reference hash.
- Inspect potential
  line ending conversion.
- Inspect file dimensions
  and serialization.
- Do not redefine
  the reference hash
  merely to pass
  the validation.

## 46. Reproducibility Limitations

The following limitations
apply to the project.

### 46.1. Hardware and Software Variation

Different processors,
operating systems,
numerical libraries
and package builds
may produce small
floating-point differences.

### 46.2. Randomized Algorithms

Controlled random states
improve reproducibility.

They do not independently
guarantee deterministic
behavior across all
software and hardware
configurations.

### 46.3. Local Checkpoint Availability

The original fitted
checkpoint artifacts
are not published
in the Git repository.

External reviewers
cannot directly recover
these exact fitted
objects from a
repository clone alone.

### 46.4. CSV Type Reconstruction

The CSV evidence
preserves validated
textual values.

It does not retain
all original pandas
data types or
missing-value distinctions.

### 46.5. Historical Data

The dataset represents
a limited historical
observation period.

Reproducibility of the
experiment does not
establish performance
against future fraud
patterns.

### 46.6. Independent External Validation

No external financial
institution dataset
was evaluated.

Independent process
recovery is not
equivalent to external
model validation.

### 46.7. Notebook Execution

The notebook contains
computationally expensive
experiments and controlled
artifact creation steps.

A complete unattended
reproduction workflow
was not established
as a production
automation pipeline.

### 46.8. Integrity and Authenticity

SHA256 hashes establish
consistency with known
reference artifacts.

They do not independently
establish the authenticity
of a publisher, model
correctness or analytical
validity.

### 46.9. Production Readiness

The project does not
implement production
model serving,
automated deployment,
continuous model
monitoring or a
complete production
MLOps platform.

### 46.10. Publication Review

The original notebook
outputs and graphical
artifacts require
review before
external publication.

The evidence inventory
and integrity controls
do not replace
this review.

## 47. Future Engineering Improvements

Potential improvements include:

- Automated experiment
  execution scripts.
- A dedicated evidence
  verification command.
- Environment build
  automation.
- Continuous integration.
- Automated documentation
  consistency checks.
- Cross-platform
  reproducibility validation.
- Containerized experiment
  execution.
- Formal data and
  model versioning.
- Experiment tracking
  infrastructure.
- Temporal model
  validation.
- Model calibration.
- Data and model
  drift monitoring.
- Production inference
  services.
- Automated publication
  checks.

These improvements
are future opportunities
rather than implemented
production capabilities.

## 48. Related Documentation

| Document | Purpose |
|---|---|
| [Data Quality](data_quality.md) | Dataset acquisition and integrity |
| [Exploratory Data Analysis](exploratory_data_analysis.md) | Statistical investigation |
| [Data Preprocessing](data_preprocessing.md) | Modeling data preparation |
| [Model Training](model_training.md) | Initial predictive experiments |
| [Threshold Optimization](threshold_optimization.md) | Optimization and frozen selection |
| [Final Model Evaluation](final_model_evaluation.md) | Final Holdout results |
| [Explainable AI](explainable_ai.md) | Model interpretation |
| [Project README](../README.md) | Executive project overview |

## 49. Conclusion

The reproducibility architecture
preserved the original
dataset, model configurations,
experimental metadata and
analytical evidence.

The project successfully
recovered 27 consolidated
model configurations,
ten GridSearchCV objects
and 23 structured
validation tables in
an independent
Python process.

The checkpoint architecture
preserved eight local
artifacts without requiring
additional model training.

The final evaluation
maintained the frozen
model configurations
and decision thresholds.

The structured evidence
export produced 42 CSV
files and one SHA256
manifest while preserving
the historical analytical
artifacts.

The complete project
contains 66 analytical
CSV files and 69
graphical evidence
artifacts.

The resulting implementation
demonstrates the integration
of data engineering,
machine learning,
software engineering,
reproducible experimentation
and evidence governance.

Further automation,
external validation and
production engineering
would be required
to transform the
experimental workflow
into a production
fraud detection platform.