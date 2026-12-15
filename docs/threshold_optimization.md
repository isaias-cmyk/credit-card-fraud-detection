# Threshold and Hyperparameter Optimization

## 1. Overview

This document describes the threshold optimization,
hyperparameter tuning, operational evaluation and frozen
model selection implemented in Phase 6 of the Credit Card
Fraud Detection project.

The previous model training phase evaluated 17 classification
configurations using Logistic Regression, Random Forest
and XGBoost.

Phase 6 extended these experiments through:

- Decision threshold sensitivity analysis.
- Fixed threshold grid evaluation.
- Exact threshold optimization.
- Precision and recall constraints.
- Hypothetical operational cost optimization.
- Stratified cross-validation.
- Hyperparameter optimization using GridSearchCV.
- Consolidated model comparison.
- Pareto frontier analysis.
- Champion and challenger selection.
- Model and threshold persistence.
- Independent checkpoint recovery.

The primary objective was to identify reliable operating
points for fraud detection while controlling false positives
and preserving methodological integrity.

## 2. Executive Summary

| Metric | Result |
|---|---:|
| Original model configurations | 17 |
| Optimized model configurations | 10 |
| Consolidated model configurations | 27 |
| Model families | 3 |
| GridSearchCV experiments | 10 |
| Hyperparameter combinations | 62 |
| Cross-validation folds | 5 |
| Cross-validation model fits | 310 |
| Final GridSearchCV refits | 10 |
| Total GridSearchCV fits including refits | 320 |
| Fixed threshold evaluations | 1,683 |
| Consolidated exact threshold scenarios | 1,255,614 |
| Operational cost scenarios | 4 |
| Frozen model configurations | 3 |
| Local checkpoint files | 8 |

The selected Champion was a Random Forest classifier
optimized through GridSearchCV and trained using a
partial random oversampling strategy.

Two additional configurations were retained as challengers
for comparative final evaluation.

## 3. Experimental Design

The experimental workflow preserved the dataset partitions
established during the preprocessing phase.

| Partition | Transactions | Legitimate | Fraudulent |
|---|---:|---:|---:|
| Training | 170,235 | 169,951 | 284 |
| Validation | 56,745 | 56,651 | 94 |
| Holdout test | 56,746 | 56,651 | 95 |
| Total | 283,726 | 283,253 | 473 |

Partition responsibilities:

- Training: model fitting and cross-validation.
- Validation: model comparison and threshold optimization.
- Holdout test: final evaluation after model selection.

The Holdout test partition was not used to select
hyperparameters, decision thresholds or the Champion.

The final Holdout evaluation is documented separately.

[Data Preprocessing Documentation](data_preprocessing.md)

## 4. Data Leakage Prevention

The following controls were maintained during optimization:

- Dataset partitions were preserved.
- Partition fingerprints were verified.
- Training and validation indices were isolated.
- The target variable was excluded from input features.
- Preprocessing parameters were estimated using training data.
- Resampling was restricted to training operations.
- Cross-validation used pipeline-based preprocessing.
- Validation predictions were used for threshold selection.
- Holdout predictions were prohibited before authorization.
- Frozen model configurations were selected before testing.

Preprocessing and resampling within cross-validation
must be performed independently within each training fold.

The original dataset had previously been inspected during
exploratory analysis. Consequently, the Holdout partition
was isolated from model fitting and selection, but was not
a completely unseen external dataset.

## 5. Evaluation Metrics

Fraud detection is a highly imbalanced binary
classification problem.

Accuracy alone is insufficient because a classifier
can achieve high accuracy while failing to detect fraud.

The optimization workflow considered multiple metrics.

### Precision

Precision measures the proportion of fraud alerts
that correspond to actual fraudulent transactions.

Precision = TP / (TP + FP)

### Recall

Recall measures the proportion of fraudulent transactions
successfully detected by the model.

Recall = TP / (TP + FN)

### F1-score

F1 balances precision and recall through their
harmonic mean.

F1 = 2 * Precision * Recall / (Precision + Recall)

### F2-score

F2 assigns greater importance to recall than precision.

F2 = 5 * Precision * Recall /
     (4 * Precision + Recall)

This metric is particularly relevant when missing fraud
is considered more costly than generating false alerts.

### ROC AUC

ROC AUC measures the ranking performance of a classifier
across classification thresholds.

### Average Precision

Average Precision summarizes precision-recall performance
and is particularly informative for highly imbalanced
classification problems.

### Operational Metrics

Operational analysis included:

- Detected fraudulent transactions.
- Missed fraudulent transactions.
- False positive alerts.
- Alert volume.
- False positive rate.
- Hypothetical operational costs.

## 6. Baseline Threshold Evaluation

The initial classification experiments used
a decision threshold of 0.5.

A binary classification was produced from the estimated
positive-class score using the following decision rule:

- Score greater than or equal to threshold: fraud.
- Score below threshold: legitimate.

The initial Logistic Regression model using the original
training distribution produced:

| Metric | Validation result |
|---|---:|
| Threshold | 0.5 |
| Precision | 0.875000 |
| Recall | 0.521277 |
| F1-score | 0.653333 |
| True positives | 49 |
| False negatives | 45 |
| False positives | 7 |

Although precision was relatively high, the model failed
to detect a substantial proportion of fraudulent
transactions.

This motivated decision threshold optimization.

[Initial Model Training](model_training.md)

## 7. Threshold Sensitivity Analysis

The first threshold experiment compared the initial
decision threshold of 0.5 with an alternative threshold
of 0.3 across the original model configurations.

A total of 34 model-threshold combinations were evaluated.

Reducing the decision threshold can increase fraud recall
by classifying additional transactions as suspicious.

However, this may also increase:

- False positive alerts.
- Manual investigation requirements.
- Operational processing costs.
- Potential customer inconvenience.

The relationship between threshold and operational
performance must therefore be evaluated empirically.

![Threshold Recall Comparison](../reports/figures/23_threshold_recall_comparison.png)

![False Positive Impact](../reports/figures/24_threshold_false_positive_impact.png)

![Threshold F1 Comparison](../reports/figures/25_threshold_f1_comparison.png)

## 8. Fixed Threshold Grid Evaluation

A fixed threshold grid was evaluated across the
17 original model configurations.

| Metric | Result |
|---|---:|
| Model configurations | 17 |
| Thresholds per configuration | 99 |
| Total evaluations | 1,683 |

This experiment provided an initial view of the relationship
between classification thresholds and predictive performance.

The fixed threshold grid was subsequently complemented
by exact threshold optimization.

![Threshold Optimization Curves](../reports/figures/26_threshold_optimization_curves.png)

## 9. Exact Threshold Optimization

Fixed threshold grids may miss relevant classification
operating points because predicted scores are not
necessarily distributed at regular intervals.

Exact threshold optimization evaluates decision boundaries
derived from the validation prediction scores.

The workflow consolidated candidate operating points
across original and optimized models.

| Metric | Result |
|---|---:|
| Consolidated configurations | 27 |
| Exact threshold scenarios | 1,255,614 |

Threshold evaluation reused previously generated
validation prediction scores.

No additional model training was required for each
candidate threshold.

The complete threshold evaluation table was preserved
in the local checkpoint architecture.

Only compact analytical summaries were exported to the
public evidence directory.

This separation reduces repository size while preserving
the detailed experimental state locally.

## 10. F1 and F2 Optimization

F1 and F2 were used to evaluate alternative decision
thresholds.

The maximum F1 operating point represents a balance
between precision and recall.

The maximum F2 operating point places greater emphasis
on fraud detection recall.

These objectives can lead to different optimal thresholds,
even when the underlying classifier remains unchanged.

![F1 Threshold Optimization](../reports/figures/27_f1_threshold_optimization_comparison.png)

![F2 Threshold Optimization](../reports/figures/28_f2_threshold_optimization_comparison.png)

The final Champion was selected using validation-based
F2 optimization and the established model selection
procedure.

## 11. Precision and Recall Constraints

Additional operating points were evaluated under
precision and recall constraints.

The analysis considered the operational objective of
simultaneously achieving:

- Precision of at least 0.80.
- Recall of at least 0.80.

No consolidated validation operating point satisfied
both requirements simultaneously.

This result was retained as experimental evidence.

The target was not artificially relaxed to report
a successful outcome.

![False Positive Constraints](../reports/figures/29_operational_false_positive_constraints.png)

![Precision Constraints](../reports/figures/30_operational_precision_constraints.png)

## 12. Operational Cost Optimization

A hypothetical operational cost framework was used
to evaluate the relationship between missed fraud
and false alerts.

The cost function was:

Estimated Cost = FP * FP Cost + FN * FN Cost

Four scenarios were evaluated.

| Scenario | False positive cost | False negative cost | FN / FP ratio |
|---|---:|---:|---:|
| Conservative | 20 | 100 | 5 |
| Balanced | 20 | 500 | 25 |
| Fraud Priority | 20 | 1,000 | 50 |
| High Fraud Risk | 20 | 5,000 | 250 |

All costs represent hypothetical monetary units.

They are not actual transaction losses, observed
investigation costs or verified financial savings.

The framework illustrates how different business
assumptions can influence model operating points.

![Operational Cost Optimization](../reports/figures/31_operational_cost_optimization.png)

The same cost assumptions were subsequently applied
during the final Holdout evaluation.

## 13. Hyperparameter Optimization

GridSearchCV was used to evaluate alternative
hyperparameter configurations.

The optimization design included:

- Five-fold stratified cross-validation.
- Multiple classification evaluation metrics.
- Recall as the primary GridSearchCV scoring objective.
- Pipeline-based preprocessing.
- Training-fold resampling where applicable.
- Final refitting using the selected parameter configuration.
- Independent validation dataset evaluation.

Cross-validation scores were used to compare
hyperparameter configurations.

The validation dataset was subsequently used to evaluate
the selected configurations and their decision thresholds.

| Model family | Grid searches | Parameter combinations | CV fits | Refits |
|---|---:|---:|---:|---:|
| Logistic Regression | 4 | 24 | 120 | 4 |
| Random Forest | 3 | 24 | 120 | 3 |
| XGBoost | 3 | 14 | 70 | 3 |
| Total | 10 | 62 | 310 | 10 |

The 310 cross-validation fits exclude the ten final
GridSearchCV refits.

## 14. Logistic Regression Optimization

Four Logistic Regression GridSearchCV experiments
were conducted.

| Strategy | Parameter combinations | CV fits |
|---|---:|---:|
| Original | 4 | 20 |
| Class Weight | 4 | 20 |
| SMOTE | 8 | 40 |
| Undersampling | 8 | 40 |
| Total | 24 | 120 |

The experiments evaluated Logistic Regression under
different approaches to class imbalance.

Logistic Regression remained an important interpretable
baseline for comparing more complex ensemble models.

![Logistic Regression CV Metrics](../reports/figures/32_logistic_gridsearch_cv_metrics.png)

![Logistic Regression Recall Stability](../reports/figures/33_logistic_gridsearch_recall_stability.png)

![Logistic Regression Optimization](../reports/figures/34_logistic_gridsearch_optimization_comparison.png)

## 15. Random Forest Optimization

Three Random Forest GridSearchCV experiments
were conducted.

| Strategy | Parameter combinations | CV fits |
|---|---:|---:|
| Original | 8 | 40 |
| Class Weight | 8 | 40 |
| Oversampling 0.1 | 8 | 40 |
| Total | 24 | 120 |

Random Forest provided competitive operating points
for precision, recall and F2-score.

The GridSearchCV experiments represented a substantial
portion of the total computational workload.

Checkpoint persistence was therefore particularly
important to preserve the trained model state and
avoid unnecessary retraining.

![Random Forest CV Metrics](../reports/figures/35_random_forest_gridsearch_cv_metrics.png)

![Random Forest Recall Stability](../reports/figures/36_random_forest_gridsearch_recall_stability.png)

![Random Forest Optimization](../reports/figures/37_random_forest_gridsearch_optimization_comparison.png)

## 16. XGBoost Optimization

Three XGBoost GridSearchCV experiments were conducted.

| Strategy | Parameter combinations | CV fits |
|---|---:|---:|
| Original | 4 | 20 |
| Class Weight | 6 | 30 |
| Oversampling 0.1 | 4 | 20 |
| Total | 14 | 70 |

The experiments evaluated gradient boosting
configurations under different imbalance strategies.

XGBoost provided competitive fraud detection performance
and was retained in the final challenger set.

![XGBoost CV Metrics](../reports/figures/38_xgboost_gridsearch_cv_metrics.png)

![XGBoost Recall Stability](../reports/figures/39_xgboost_gridsearch_recall_stability.png)

![XGBoost Optimization](../reports/figures/40_xgboost_gridsearch_optimization_comparison.png)

## 17. Consolidated Model Comparison

The original and optimized model configurations
were consolidated into a common evaluation framework.

| Model family | Original | GridSearchCV | Total |
|---|---:|---:|---:|
| Logistic Regression | 8 | 4 | 12 |
| Random Forest | 4 | 3 | 7 |
| XGBoost | 5 | 3 | 8 |
| Total | 17 | 10 | 27 |

Each consolidated model configuration was associated with
validation prediction scores and threshold optimization
results.

The comparison considered:

- Default threshold performance.
- Maximum F1 operating points.
- Maximum F2 operating points.
- Precision constraints.
- Recall constraints.
- Hypothetical operational costs.
- Precision-recall trade-offs.

![Global F1 Ranking](../reports/figures/42_global_f1_model_ranking.png)

![Global F2 Ranking](../reports/figures/43_global_f2_model_ranking.png)

## 18. Pareto Frontier Analysis

Pareto frontier analysis was used to identify
non-dominated precision-recall operating points.

An operating point is dominated when another available
operating point provides at least equivalent precision
and recall, with a strict improvement in at least one
of these metrics.

The Pareto frontier provides a structured representation
of the trade-off between competing classification
objectives.

It does not automatically identify a universally
optimal model.

The final operating point must also consider the
selected evaluation objective and operational
assumptions.

![Global Pareto Frontier](../reports/figures/41_global_pareto_frontier.png)

![Precision-Recall Operating Points](../reports/figures/44_global_precision_recall_operating_points.png)

## 19. Champion and Challenger Selection

Three model configurations were selected and frozen
before the final Holdout evaluation.

| Role | Model | Strategy |
|---|---|---|
| Champion | Random Forest | GridSearch - Oversampling 0.1 |
| Challenger 1 | Random Forest | Oversampling 0.1 |
| Challenger 2 | XGBoost | Oversampling 0.1 |

The Champion represents the configuration selected
through the validation-based F2 optimization procedure.

Challenger 1 represents the original Random Forest
configuration with partial oversampling.

Challenger 2 provides an alternative gradient boosting
configuration with partial oversampling.

The challengers were retained for comparative
evaluation without modifying the original
Champion designation.

### 19.1. Frozen Validation Results

| Metric | Champion | Challenger 1 | Challenger 2 |
|---|---:|---:|---:|
| Precision | 0.924051 | 0.947368 | 0.860465 |
| Recall | 0.776596 | 0.765957 | 0.787234 |
| F1-score | 0.843931 | 0.847059 | 0.822222 |
| F2-score | 0.802198 | 0.796460 | 0.800866 |
| True negatives | 56,645 | 56,647 | 56,639 |
| False positives | 6 | 4 | 12 |
| False negatives | 21 | 22 | 20 |
| True positives | 73 | 72 | 74 |

All results in this table were obtained using
the validation dataset.

They must not be confused with the final
Holdout test results.

## 20. Frozen Decision Thresholds

Decision thresholds were persisted using exact
floating-point representations.

| Role | Threshold rounded to six decimals |
|---|---:|
| Champion | 0.502437 |
| Challenger 1 | 0.479463 |
| Challenger 2 | 0.495443 |

The values displayed above are rounded for readability.

The executable decision thresholds were preserved
with their original floating-point precision.

The selection manifest also recorded hexadecimal
floating-point representations to support exact
threshold recovery.

The rounded values in this document must not be used
as substitutes for the original frozen thresholds.

The following operations were prohibited after
model selection:

- Threshold reoptimization using Holdout results.
- Hyperparameter adjustment using Holdout results.
- Champion reassignment based on Holdout performance.
- Model refitting as part of the final evaluation.

## 21. Checkpoint Persistence

The optimized model state was persisted locally.

The checkpoint architecture preserved:

- Original model registry.
- Consolidated model registry.
- GridSearchCV objects.
- Validation evidence.
- Frozen model configurations.
- Exact decision thresholds.
- Selection metadata.
- SHA256 integrity metadata.

Eight checkpoint files were created and validated.

The serialized models and complete experimental
state were excluded from Git version control.

Independent process recovery confirmed:

| Control | Result |
|---|---:|
| Consolidated model configurations recovered | 27/27 |
| GridSearchCV objects reconciled | 10/10 |
| Structured validation tables reconciled | 23/23 |
| Hyperparameter combinations reconciled | 62 |
| Exact threshold scenarios recovered | 1,255,614 |

The complete checkpoint architecture and recovery
procedure are documented separately.

## 22. Quality Assurance

The optimization workflow maintained controls for:

| Control | Result |
|---|---|
| Dataset integrity | Passed |
| Partition fingerprint reconciliation | Passed |
| Training and validation isolation | Passed |
| Model registry recovery | Passed |
| GridSearchCV reconciliation | Passed |
| Nested parameter reconciliation | Passed |
| Threshold recovery | Passed |
| Validation evidence recovery | Passed |
| Frozen model preservation | Passed |
| Independent process recovery | Passed |
| Checkpoint integrity | Passed |

Analytical assertions complement the automated
tests implemented in the core Python package.

The existing package coverage metric does not
represent complete notebook test coverage.

## 23. Reproducible Evidence

### Structured Evidence

Optimization evidence is available in:

[Phase 6 Optimization Evidence](../reports/metrics/phase6/optimization/)

The directory contains 12 CSV files with a total
of 272 evidence records.

The public evidence includes consolidated summaries
rather than the complete threshold search table.

The SHA256 manifest is available at:

[Evidence Manifest](../reports/metrics/phase6/evidence_manifest.json)

### Graphical Evidence

Figures 23 through 44 document the threshold
and hyperparameter optimization workflow.

[Graphical Evidence Directory](../reports/figures/)

### Notebook

[Credit Card Fraud Detection Notebook](../notebooks/01_credit_card_fraud_detection.ipynb)

## 24. Methodological Limitations

The experimental results should be interpreted
within the following limitations:

- The dataset represents a short historical
  transaction observation period.
- Dataset partitioning was random and stratified,
  rather than chronological.
- The number of fraudulent observations is limited.
- Threshold optimization can overfit the
  validation dataset.
- Class weighting and resampling can influence
  probability calibration.
- Probability calibration was not independently
  established in this workflow.
- The operational cost assumptions are hypothetical.
- Anonymized PCA features limit direct business
  interpretation.
- Training times depend on the execution environment.
- No external production dataset was evaluated.
- No production deployment was implemented.

A future evaluation should investigate temporal
generalization, probability calibration, additional
independent datasets and production monitoring.

Any model changes informed by the final Holdout results
would require a new independent evaluation dataset.

## 25. Conclusion

Phase 6 extended the initial classification experiments
into a structured model optimization workflow.

A total of 27 model configurations were consolidated,
with 62 hyperparameter combinations evaluated through
310 cross-validation fits and ten final refits.

The threshold optimization process examined
1,255,614 consolidated operating-point scenarios.

Three model configurations were selected and frozen
before the final Holdout evaluation.

The checkpoint and evidence governance procedures
preserved the experimental state and supported
independent recovery without model retraining.

The resulting workflow demonstrates the integration
of machine learning experimentation, data engineering,
operational analytics and reproducible model governance.