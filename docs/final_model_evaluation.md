# Final Holdout Model Evaluation

## 1. Overview

This document presents the final Holdout evaluation
of the three frozen classification models developed
in the Credit Card Fraud Detection project.

The evaluation was conducted after the completion of
model training, hyperparameter optimization, decision
threshold selection and independent checkpoint recovery.

The primary objective was to measure the generalization
performance of previously selected model configurations
on a reserved test partition.

The evaluation included:

- Frozen model recovery.
- Dataset and partition integrity verification.
- Decision threshold reconciliation.
- Final binary classification.
- Confusion matrix analysis.
- Classification performance metrics.
- ROC and Precision-Recall curves.
- Validation-to-test generalization analysis.
- Operational alert analysis.
- Hypothetical operational cost evaluation.
- Statistical confidence intervals.
- Final model governance and integrity validation.

No additional model training or threshold optimization
was performed during the final Holdout evaluation.

## 2. Executive Summary

The official Champion achieved high precision while
maintaining competitive fraud detection recall.

| Champion Metric | Final Holdout Result |
|---|---:|
| Test transactions | 56,746 |
| Actual fraudulent transactions | 95 |
| Detected fraudulent transactions | 75 |
| Missed fraudulent transactions | 20 |
| False positive alerts | 3 |
| Correct legitimate classifications | 56,648 |
| Precision | 96.1538% |
| Recall | 78.9474% |
| F1-score | 86.7052% |
| F2-score | 81.8777% |
| ROC AUC | 96.0531% |
| Average Precision | 85.1216% |
| Matthews Correlation Coefficient | 0.871080 |
| Accuracy | 99.9595% |

The Champion retained its original designation
throughout the evaluation.

Challenger 2 achieved higher recall and lower
hypothetical operational costs, but these results
were not used to retrospectively change the
validation-based model selection.

The results demonstrate promising experimental
fraud detection performance, but do not establish
production readiness or external generalization.

## 3. Evaluation Authorization and Governance

The final Holdout evaluation was subject to an
explicit authorization gate.

Before authorization, the test partition remained
reserved and was not used for:

- Model fitting.
- Cross-validation.
- Hyperparameter selection.
- Decision threshold optimization.
- Champion and challenger selection.

Before test predictions were generated, the workflow
verified:

- Dataset SHA256.
- Checkpoint directory integrity.
- Checkpoint file inventory.
- Checkpoint manifest integrity.
- Frozen model configurations.
- Exact frozen decision thresholds.
- Git protection of local artifacts.
- Dataset partition identity.
- Partition isolation.
- Input feature schema.

All preflight integrity controls passed.

The final test evaluation was subsequently executed
using the three previously frozen model configurations.

## 4. Dataset and Partition Integrity

### 4.1. Original Dataset

The original credit card transaction dataset contained:

| Metric | Count |
|---|---:|
| Transactions | 284,807 |
| Legitimate transactions | 284,315 |
| Fraudulent transactions | 492 |
| Input features | 30 |
| Exact duplicate rows removed | 1,081 |

After duplicate removal, the modeling dataset
contained 283,726 transactions, including 473
fraudulent transactions.

[Data Quality Documentation](data_quality.md)

### 4.2. Modeling Dataset Partitions

| Partition | Transactions | Legitimate | Fraudulent |
|---|---:|---:|---:|
| Training | 170,235 | 169,951 | 284 |
| Validation | 56,745 | 56,651 | 94 |
| Holdout test | 56,746 | 56,651 | 95 |
| Total | 283,726 | 283,253 | 473 |

The original partitioning procedure used stratified
random splitting with a fixed random state of 42.

The nominal partition proportions were:

- Training: 60%.
- Validation: 20%.
- Holdout test: 20%.

### 4.3. Holdout Class Distribution

The final Holdout contained:

| Class | Transactions | Percentage |
|---|---:|---:|
| Legitimate | 56,651 | 99.8326% |
| Fraudulent | 95 | 0.1674% |
| Total | 56,746 | 100.0000% |

Approximately one fraudulent transaction was
observed for every 597 test transactions.

This substantial class imbalance motivates the
use of precision, recall, F-scores, Average
Precision and operational metrics rather than
accuracy alone.

### 4.4. Integrity Validation

The reconstructed dataset partitions were
reconciled with their original fingerprints.

The following controls passed:

- Dataset reconstruction.
- Partition identity.
- Partition overlap verification.
- Feature schema validation.
- Target exclusion from input features.
- Original class distribution reconciliation.

No overlapping partition indices were identified.

[Data Preprocessing Documentation](data_preprocessing.md)

## 5. Frozen Model Configurations

Three configurations were selected before the
final Holdout evaluation.

| Role | Model | Training Strategy |
|---|---|---|
| Champion | Random Forest | GridSearch - Oversampling 0.1 |
| Challenger 1 | Random Forest | Oversampling 0.1 |
| Challenger 2 | XGBoost | Oversampling 0.1 |

The Champion represents the Random Forest
configuration selected through the validation-based
F2 optimization procedure.

Challenger 1 provides an alternative Random Forest
configuration without the final GridSearchCV
optimization.

Challenger 2 provides a gradient boosting alternative.

The oversampling ratio of 0.1 represents the
minority-to-majority class ratio after the
applicable training resampling operation.

It does not represent the original fraud prevalence.

[Threshold and Hyperparameter Optimization](threshold_optimization.md)

## 6. Frozen Decision Thresholds

The decision thresholds were established using
validation data before the Holdout evaluation.

| Role | Threshold (rounded) | Exact Hexadecimal Representation |
|---|---:|---|
| Champion | 0.502437 | `0x1.013f69b2b2f51p-1` |
| Challenger 1 | 0.479463 | `0x1.eaf870d9b6143p-2` |
| Challenger 2 | 0.495443 | `0x1.fb55680000000p-2` |

The hexadecimal representations preserve the
original binary floating-point values.

The rounded decimal values are provided for
human-readable documentation only.

They must not replace the exact decision thresholds
stored in the frozen model selection metadata.

The classification rule was:

- Fraud score >= frozen threshold: fraud.
- Fraud score < frozen threshold: legitimate.

No alternative decision thresholds were evaluated
as part of the final model selection process.

ROC and Precision-Recall curves were calculated
for descriptive evaluation, not threshold selection.

## 7. Final Evaluation Methodology

The frozen model pipelines were recovered from
the validated local checkpoint architecture.

The evaluation workflow followed this sequence:

1. Validate evaluation authorization.
2. Verify dataset and checkpoint integrity.
3. Reconstruct the original data partitions.
4. Recover the frozen model configurations.
5. Reconcile exact decision thresholds.
6. Generate positive-class prediction scores.
7. Apply the original frozen thresholds.
8. Calculate final classification metrics.
9. Reconcile confusion matrix components.
10. Calculate ranking performance metrics.
11. Compare validation and Holdout performance.
12. Calculate hypothetical operational costs.
13. Estimate statistical confidence intervals.
14. Validate the final evaluation state.

Preprocessing was performed using the fitted
pipeline components.

No new preprocessing fitting or resampling was
performed on the Holdout partition.

The three models each generated 56,746 positive-class
scores, resulting in 170,238 score values.

These scores were reused for the subsequent
classification and evaluation calculations.

## 8. Final Classification Performance

The following table presents the definitive
Holdout metrics for the frozen configurations.

| Metric | Champion | Challenger 1 | Challenger 2 |
|---|---:|---:|---:|
| Precision | 0.961538 | 0.960526 | 0.905882 |
| Recall | 0.789474 | 0.768421 | 0.810526 |
| F1-score | 0.867052 | 0.853801 | 0.855556 |
| F2-score | 0.818777 | 0.800439 | 0.827957 |
| ROC AUC | 0.960531 | 0.985144 | 0.975094 |
| Average Precision | 0.851216 | 0.853115 | 0.848906 |
| MCC | 0.871080 | 0.858918 | 0.856654 |
| Accuracy | 0.999595 | 0.999559 | 0.999542 |

### 8.1. Precision

The Champion achieved precision of 96.1538%.

Of the 78 transactions classified as fraudulent,
75 were actual fraudulent transactions.

Only three legitimate transactions were incorrectly
classified as fraud.

### 8.2. Recall

The Champion detected 75 of the 95 fraudulent
transactions in the Holdout dataset.

This corresponds to recall of 78.9474%.

Challenger 2 detected two additional fraudulent
transactions, achieving recall of 81.0526%.

### 8.3. F1-score

The Champion achieved the highest Holdout F1-score
among the three frozen configurations.

Its F1-score of 0.867052 reflects a competitive
balance between precision and recall.

### 8.4. F2-score

Challenger 2 achieved the highest Holdout F2-score.

This metric places greater emphasis on recall
than precision.

The result is consistent with the higher fraud
detection recall achieved by Challenger 2.

### 8.5. Accuracy

All three models achieved accuracy above 99.95%.

However, a hypothetical classifier predicting
every transaction as legitimate would achieve
approximately 99.8326% accuracy.

Such a classifier would detect zero fraudulent
transactions.

Consequently, accuracy must not be interpreted
as the primary indicator of fraud detection
effectiveness.

### 8.6. Matthews Correlation Coefficient

The Matthews Correlation Coefficient incorporates
all four confusion matrix components.

Its possible values range from -1 to 1.

The Champion achieved the highest observed MCC,
with a value of 0.871080.

This provides an additional measure of binary
classification performance under substantial
class imbalance.

## 9. Confusion Matrix Analysis

### 9.1. Consolidated Confusion Matrices

| Classification | Champion | Challenger 1 | Challenger 2 |
|---|---:|---:|---:|
| True negatives | 56,648 | 56,648 | 56,643 |
| False positives | 3 | 3 | 8 |
| False negatives | 20 | 22 | 18 |
| True positives | 75 | 73 | 77 |
| Total | 56,746 | 56,746 | 56,746 |

All confusion matrix components were reconciled
with the original Holdout class distribution.

For each model:

- TN + FP = 56,651.
- FN + TP = 95.
- TN + FP + FN + TP = 56,746.

![Final Holdout Confusion Matrices](../reports/figures/45_final_test_confusion_matrices.png)

### 9.2. Champion Confusion Matrix

| Actual / Predicted | Legitimate | Fraud |
|---|---:|---:|
| Legitimate | 56,648 | 3 |
| Fraud | 20 | 75 |

The Champion generated a relatively small number
of false alerts.

However, 20 fraudulent transactions remained
undetected.

These missed transactions represent an important
limitation of the selected operating point.

Their retrospective analysis is addressed in
the explainability workflow.

### 9.3. Challenger Trade-Offs

Compared with the Champion, Challenger 1:

- Detected two fewer fraudulent transactions.
- Missed two additional fraudulent transactions.
- Generated the same number of false positives.

Compared with the Champion, Challenger 2:

- Detected two additional fraudulent transactions.
- Missed two fewer fraudulent transactions.
- Generated five additional false positives.
- Generated seven additional fraud alerts.

These are observed Holdout differences.

They do not establish statistically significant
superiority or production suitability.

## 10. Receiver Operating Characteristic Analysis

ROC AUC evaluates the ranking ability of a
classifier across decision thresholds.

| Role | ROC AUC |
|---|---:|
| Champion | 0.960531 |
| Challenger 1 | 0.985144 |
| Challenger 2 | 0.975094 |

Challenger 1 achieved the highest observed
ROC AUC on the Holdout dataset.

![Final Holdout ROC Curves](../reports/figures/47_final_test_roc_curves.png)

ROC AUC measures discrimination independently
of the selected decision threshold.

A model with higher ROC AUC does not necessarily
provide the best operational results at its
frozen classification threshold.

The Holdout ROC curves were generated for
descriptive evaluation only.

They were not used to reoptimize decision
thresholds or modify model selection.

## 11. Precision-Recall Analysis

Precision-Recall analysis is particularly relevant
for fraud detection because the positive class
represents a small proportion of all observations.

| Role | Average Precision |
|---|---:|
| Champion | 0.851216 |
| Challenger 1 | 0.853115 |
| Challenger 2 | 0.848906 |

The no-skill Average Precision reference
corresponds to the positive-class prevalence.

Holdout prevalence = 95 / 56,746

Holdout prevalence is approximately 0.001674.

All three models achieved Average Precision
substantially above this reference.

![Final Holdout Precision-Recall Curves](../reports/figures/48_final_test_precision_recall_curves.png)

Average Precision summarizes the precision-recall
relationship across score operating points.

It is distinct from the precision obtained at
a single frozen decision threshold.

Average Precision also differs from trapezoidal
integration of the Precision-Recall curve.

## 12. Validation-to-Test Generalization

The evaluation compared the original validation
metrics with the final Holdout metrics.

### 12.1. Champion

| Metric | Validation | Holdout | Difference (pp) |
|---|---:|---:|---:|
| Precision | 92.4051% | 96.1538% | +3.7488 |
| Recall | 77.6596% | 78.9474% | +1.2878 |
| F1-score | 84.3931% | 86.7052% | +2.3121 |
| F2-score | 80.2198% | 81.8777% | +1.6579 |

### 12.2. Challenger 1

| Metric | Validation | Holdout | Difference (pp) |
|---|---:|---:|---:|
| Precision | 94.7368% | 96.0526% | +1.3158 |
| Recall | 76.5957% | 76.8421% | +0.2464 |
| F1-score | 84.7059% | 85.3801% | +0.6742 |
| F2-score | 79.6460% | 80.0439% | +0.3978 |

### 12.3. Challenger 2

| Metric | Validation | Holdout | Difference (pp) |
|---|---:|---:|---:|
| Precision | 86.0465% | 90.5882% | +4.5417 |
| Recall | 78.7234% | 81.0526% | +2.3292 |
| F1-score | 82.2222% | 85.5556% | +3.3333 |
| F2-score | 80.0866% | 82.7957% | +2.7091 |

All three models demonstrated positive observed
differences across the four evaluated metrics.

The results did not indicate a deterioration
in these metrics between validation and Holdout.

However, positive differences do not prove
the absence of overfitting.

Sampling variation, limited fraud observations
and the random partitioning strategy must be
considered when interpreting generalization.

![Validation-to-Test Generalization](../reports/figures/46_validation_test_generalization.png)

The differences are expressed in percentage
points rather than relative percentages.

Minor rounding differences may occur between
displayed values and full-precision calculations.

## 13. Operational Alert Analysis

A fraud detection classifier can be interpreted
as a mechanism for generating investigation alerts.

The number of predicted fraudulent transactions
represents the potential alert workload.

| Metric | Champion | Challenger 1 | Challenger 2 |
|---|---:|---:|---:|
| Total transactions | 56,746 | 56,746 | 56,746 |
| Fraud alerts | 78 | 76 | 85 |
| Valid fraud alerts | 75 | 73 | 77 |
| False alerts | 3 | 3 | 8 |
| Alert rate | 0.137455% | 0.133930% | 0.149790% |
| False positive rate | 0.005296% | 0.005296% | 0.014122% |

### 13.1. Alert Rate

Alert Rate = (TP + FP) / Total Transactions

The Champion classified approximately 0.1375%
of all Holdout transactions as fraudulent.

### 13.2. False Positive Rate

False Positive Rate = FP / (FP + TN)

The Champion and Challenger 1 each generated
three false positives among 56,651 legitimate
transactions.

### 13.3. False Alerts per Detected Fraud

False Alerts per Detected Fraud = FP / TP

| Role | False Alerts per Detected Fraud |
|---|---:|
| Champion | 0.040000 |
| Challenger 1 | 0.041096 |
| Challenger 2 | 0.103896 |

The Champion generated one false alert for
approximately every 25 detected fraudulent
transactions in this test sample.

This observed ratio is specific to the dataset
and the frozen decision threshold.

It must not be treated as a guaranteed
production operating characteristic.

## 14. Hypothetical Operational Cost Framework

The evaluation incorporated a hypothetical
cost model to illustrate the potential business
impact of classification errors.

The cost function was:

Estimated Cost = FP * FP Cost + FN * FN Cost

Where:

- FP represents false positive classifications.
- FN represents false negative classifications.
- FP Cost represents the assumed cost of a false alert.
- FN Cost represents the assumed cost of missed fraud.

The framework assumes a constant cost per
classification error within each scenario.

It does not estimate actual financial losses.

## 15. Cost Assumptions

Four scenarios were defined before the final
Holdout evaluation.

| Scenario | FP Cost | FN Cost | FN / FP Ratio |
|---|---:|---:|---:|
| Conservative | 20 | 100 | 5 |
| Balanced | 20 | 500 | 25 |
| Fraud Priority | 20 | 1,000 | 50 |
| High Fraud Risk | 20 | 5,000 | 250 |

The validation and Holdout cost configurations
were subsequently reconciled.

All four scenarios used identical assumptions
in both evaluation stages.

No retrospective modification of cost assumptions
was required.

The values represent hypothetical monetary units.

No specific currency or actual fraud loss
was assigned to these assumptions.

## 16. Estimated Holdout Operational Costs

| Scenario | Champion | Challenger 1 | Challenger 2 |
|---|---:|---:|---:|
| Conservative | 2,060 | 2,260 | 1,960 |
| Balanced | 10,060 | 11,060 | 9,160 |
| Fraud Priority | 20,060 | 22,060 | 18,160 |
| High Fraud Risk | 100,060 | 110,060 | 90,160 |

Challenger 2 achieved the lowest estimated
cost across all four evaluated scenarios.

This outcome reflects the greater cost assigned
to missed fraudulent transactions.

![Final Holdout Operational Costs](../reports/figures/49_final_test_operational_costs.png)

### 16.1. Example: Balanced Scenario

The Balanced scenario assumes:

- False positive cost: 20 monetary units.
- False negative cost: 500 monetary units.

Champion:

Estimated Cost = 3 * 20 + 20 * 500

Estimated Cost = 10,060

Challenger 1:

Estimated Cost = 3 * 20 + 22 * 500

Estimated Cost = 11,060

Challenger 2:

Estimated Cost = 8 * 20 + 18 * 500

Estimated Cost = 9,160

The calculated costs were reconciled with
the original evaluation records and
historical graphical evidence.

All twelve model-scenario cost records passed
the operational cost reconciliation.

## 17. No-Detection Baseline

A hypothetical no-detection classifier was
used as the operational reference.

This reference classifies every transaction
as legitimate.

Its confusion matrix would contain:

| Classification | Transactions |
|---|---:|
| True negatives | 56,651 |
| False positives | 0 |
| False negatives | 95 |
| True positives | 0 |

The hypothetical baseline cost is:

No-Detection Cost = 95 * FN Cost

| Scenario | No-Detection Cost |
|---|---:|
| Conservative | 9,500 |
| Balanced | 47,500 |
| Fraud Priority | 95,000 |
| High Fraud Risk | 475,000 |

The baseline provides a simplified reference
for comparing the modeled costs of classification
errors.

It does not represent a real financial
institution's existing fraud detection process.

## 18. Hypothetical Avoided Costs

Avoided Cost = No-Detection Cost - Estimated Model Cost

Avoided Cost Percentage = Avoided Cost /
                          No-Detection Cost * 100

### 18.1. Champion

| Scenario | Baseline Cost | Model Cost | Avoided Cost | Avoided Cost (%) |
|---|---:|---:|---:|---:|
| Conservative | 9,500 | 2,060 | 7,440 | 78.32% |
| Balanced | 47,500 | 10,060 | 37,440 | 78.82% |
| Fraud Priority | 95,000 | 20,060 | 74,940 | 78.88% |
| High Fraud Risk | 475,000 | 100,060 | 374,940 | 78.93% |

### 18.2. Model Comparison

| Scenario | Champion | Challenger 1 | Challenger 2 |
|---|---:|---:|---:|
| Conservative | 78.32% | 76.21% | 79.37% |
| Balanced | 78.82% | 76.72% | 80.72% |
| Fraud Priority | 78.88% | 76.78% | 80.88% |
| High Fraud Risk | 78.93% | 76.83% | 81.02% |

These reductions are hypothetical differences
in the modeled classification error costs.

They must not be reported as:

- Actual financial savings.
- Confirmed prevented fraud losses.
- Verified return on investment.
- Production cost reductions.
- Guaranteed operational benefits.

The cost framework excludes actual transaction
amounts, investigation outcomes, infrastructure
costs, customer impact and other business
considerations.

## 19. Statistical Confidence Intervals

The Holdout dataset contains only 95 fraudulent
transactions.

Consequently, observed precision and recall
estimates are subject to sampling uncertainty.

Wilson score confidence intervals were calculated
at the 95% confidence level.

### 19.1. Precision Confidence Intervals

| Role | Precision | Lower 95% CI | Upper 95% CI | Sample Size |
|---|---:|---:|---:|---:|
| Champion | 96.1538% | 89.2916% | 98.6834% | 78 |
| Challenger 1 | 96.0526% | 89.0252% | 98.6485% | 76 |
| Challenger 2 | 90.5882% | 82.5129% | 95.1535% | 85 |

The denominator for each precision interval
corresponds to the number of predicted positive
observations.

### 19.2. Recall Confidence Intervals

| Role | Recall | Lower 95% CI | Upper 95% CI | Sample Size |
|---|---:|---:|---:|---:|
| Champion | 78.9474% | 69.7069% | 85.9378% | 95 |
| Challenger 1 | 76.8421% | 67.4175% | 84.1803% | 95 |
| Challenger 2 | 81.0526% | 72.0264% | 87.6651% | 95 |

The denominator for each recall interval
corresponds to the number of actual fraudulent
transactions.

![Final Holdout Confidence Intervals](../reports/figures/50_final_test_confidence_intervals.png)

### 19.3. Interpretation

The confidence intervals illustrate uncertainty
around the observed classification metrics.

The Champion recall interval extends from
approximately 69.71% to 85.94%.

This indicates substantial uncertainty despite
the relatively large total dataset size.

The number of minority-class observations
is more relevant to recall uncertainty than
the total transaction count.

The intervals rely on binomial sampling
assumptions and do not account for every
possible source of transaction dependence,
distribution shift or model selection uncertainty.

The models were evaluated on the same test
observations.

A formal comparison between models would
require a suitable paired statistical procedure.

Separate confidence intervals do not establish
statistical superiority between models.

## 20. Precision and Recall Target Assessment

The exploratory operational target was:

- Precision >= 80%.
- Recall >= 80%.

No consolidated validation operating point
satisfied both requirements simultaneously.

The following results were observed during
the final Holdout evaluation.

| Role | Precision Target | Recall Target | Both Targets |
|---|---|---|---|
| Champion | Met | Not met | No |
| Challenger 1 | Met | Not met | No |
| Challenger 2 | Met | Met | Yes |

Challenger 2 was the only frozen configuration
whose observed Holdout point estimates satisfied
both targets.

This is a retrospective observation.

The Champion was not reassigned based on
the Holdout results.

Furthermore, Challenger 2's recall confidence
interval includes values below 80%.

Therefore, its observed point estimate does
not guarantee that the target would be met
on future transaction populations.

## 21. Champion-Challenger Assessment

### 21.1. Champion Strengths

The Champion achieved:

- Highest observed precision.
- Highest observed F1-score.
- Highest observed MCC.
- Joint-lowest false positive count.
- Competitive fraud detection recall.
- Positive validation-to-test metric differences.

### 21.2. Challenger 1 Strengths

Challenger 1 achieved:

- Highest observed ROC AUC.
- Highest observed Average Precision.
- Joint-lowest false positive count.
- Lowest observed alert volume.

### 21.3. Challenger 2 Strengths

Challenger 2 achieved:

- Highest observed recall.
- Highest observed F2-score.
- Highest number of detected fraudulent transactions.
- Lowest number of missed fraudulent transactions.
- Lowest hypothetical classification error cost
  across the four evaluated scenarios.

### 21.4. Final Governance Decision

The official Champion remained unchanged.

The Holdout dataset was used to evaluate the
previously established selection, not to
perform additional model selection.

The comparative results should inform future
research and evaluation planning.

Any new model selection, threshold optimization
or configuration modification informed by
these Holdout results would require a new
independent evaluation dataset.

No production model deployment decision was
established by this experiment.

## 22. Operational Cost Reconciliation

A dedicated reconciliation procedure verified
the consistency of the cost assumptions and
calculated evidence.

| Control | Result |
|---|---|
| Validation cost scenarios | 4/4 |
| Holdout cost scenarios | 4/4 |
| Matching cost assumptions | 4/4 |
| Reconciled Holdout cost records | 12/12 |
| Cost differences | 0 |
| Historical chart correction required | No |
| Operational cost quality controls | 13/13 |

The reconciliation reused the original Holdout
classification results.

No additional model inference, model training
or threshold optimization was required.

The historical operational cost chart was
preserved without modification.

## 23. Evaluation Integrity Controls

The final Holdout workflow included the
following integrity checks.

| Control | Result |
|---|---|
| Evaluation authorization | Passed |
| Dataset integrity | Passed |
| Partition identity | Passed |
| Partition isolation | Passed |
| Feature schema | Passed |
| Frozen model recovery | 3/3 |
| Frozen threshold reconciliation | 3/3 |
| Probability reconciliation | Passed |
| Confusion matrix reconciliation | Passed |
| ROC AUC reconciliation | Passed |
| Average Precision reconciliation | Passed |
| F2-score reconciliation | Passed |
| Champion designation | Preserved |
| Checkpoint files | 8/8 preserved |
| Checkpoint modifications | 0 |
| Raw dataset SHA256 | Preserved |
| Additional model training | Not performed |
| Threshold reoptimization | Not performed |

The subsequent explainability and evidence
export workflows also preserved the original
Holdout metrics, prediction scores and
classification results.

Retrospective Holdout explanations were
permitted for diagnostic interpretation,
but were not used to modify the models.

## 24. Evaluation Evidence

### 24.1. Structured Evidence

The final Holdout evidence is available in:

[Holdout Evaluation Evidence](../reports/metrics/phase6/holdout/)

The directory contains eight CSV artifacts
with 46 exported evidence records.

The exported files contain evaluation summaries
rather than complete transaction-level predictions.

### 24.2. Governance Evidence

[Governance Evidence](../reports/metrics/phase6/governance/)

This directory contains seven CSV artifacts
covering governance and validation evidence.

### 24.3. Evidence Manifest

[SHA256 Evidence Manifest](../reports/metrics/phase6/evidence_manifest.json)

The manifest records the integrity metadata
associated with the exported Phase 6 evidence
and indexed graphical artifacts.

### 24.4. Graphical Evidence

| Figure | Description |
|---|---|
| [45](../reports/figures/45_final_test_confusion_matrices.png) | Final confusion matrices |
| [46](../reports/figures/46_validation_test_generalization.png) | Validation-to-test generalization |
| [47](../reports/figures/47_final_test_roc_curves.png) | Final ROC curves |
| [48](../reports/figures/48_final_test_precision_recall_curves.png) | Final Precision-Recall curves |
| [49](../reports/figures/49_final_test_operational_costs.png) | Hypothetical operational costs |
| [50](../reports/figures/50_final_test_confidence_intervals.png) | Statistical confidence intervals |

### 24.5. Analytical Notebook

[Credit Card Fraud Detection Notebook](../notebooks/01_credit_card_fraud_detection.ipynb)

The notebook contains the detailed evaluation
procedure and associated analytical controls.

## 25. Methodological Limitations

The final evaluation must be interpreted
within the following limitations.

### 25.1. Limited Fraud Sample

Only 95 fraudulent transactions were available
in the Holdout partition.

Small changes in detected fraudulent transactions
can materially affect recall.

### 25.2. Historical Dataset

The dataset represents historical transactions
from a limited observation period.

The experiment does not establish performance
against current or future fraud patterns.

### 25.3. Random Partitioning

The dataset was partitioned using stratified
random splitting rather than chronological
separation.

Temporal generalization and concept drift
were not independently evaluated.

### 25.4. Exploratory Data Exposure

Exploratory data analysis was performed on
the original dataset before the modeling
partition workflow.

Although the Holdout was excluded from model
fitting, hyperparameter selection and threshold
optimization, it should not be described as
a completely untouched external dataset.

### 25.5. Probability Calibration

The models were trained using strategies
designed to address substantial class imbalance.

Class weighting and resampling may affect
the interpretation of positive-class scores.

Probability calibration was not independently
validated.

A predicted score of 0.90 must not automatically
be interpreted as a verified 90% real-world
probability of fraud.

### 25.6. Anonymized Features

The principal component features V1 through V28
do not disclose their original business meaning.

This limits direct operational interpretation
and causal conclusions.

### 25.7. Hypothetical Costs

The operational cost framework uses assumed
constant costs for false positive and false
negative classifications.

Actual financial losses and savings were
not measured.

### 25.8. External Validity

No external financial institution dataset
was used to validate the final results.

The reported metrics are specific to the
available dataset and evaluation methodology.

### 25.9. Production Readiness

The project does not establish:

- Real-time inference capabilities.
- Production service availability.
- Fraud investigation workflow integration.
- Regulatory compliance.
- Production monitoring.
- Model drift monitoring.
- Business acceptance criteria.
- Production deployment readiness.

These capabilities require additional engineering
and validation.

## 26. Future Evaluation Recommendations

Future improvements should investigate:

- Chronological dataset partitioning.
- Independent external test datasets.
- Probability calibration.
- Paired statistical model comparisons.
- Transaction-specific fraud costs.
- Investigation capacity constraints.
- Model performance under prevalence shifts.
- Data drift and concept drift monitoring.
- Production inference architecture.
- Human review and feedback mechanisms.

Any experiment informed by the final Holdout
results must use an appropriately isolated
evaluation dataset.

The existing frozen configurations and original
evaluation evidence should remain available
as historical experimental references.

## 27. Conclusion

The final Holdout evaluation successfully
measured the performance of three frozen
fraud detection configurations.

The official Champion achieved precision of
96.15%, recall of 78.95% and an F1-score
of 86.71%.

It detected 75 of 95 fraudulent transactions
while generating only three false positive
alerts.

Challenger 2 achieved higher recall and lower
hypothetical operational costs, illustrating
the trade-off between fraud detection
coverage and false alert workload.

The original Champion designation and exact
decision thresholds remained unchanged.

The evaluation maintained dataset integrity,
checkpoint integrity, reproducible evidence
and model selection governance.

The results demonstrate a structured experimental
approach combining machine learning evaluation,
data engineering, operational analytics and
reproducible model governance.

Further independent validation is required
before applying these findings to a production
fraud detection system.