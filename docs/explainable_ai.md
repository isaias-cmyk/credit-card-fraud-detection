# Explainable Artificial Intelligence

## 1. Overview

This document describes the Explainable Artificial
Intelligence (XAI) workflow implemented in Phase 6
of the Credit Card Fraud Detection project.

The explainability workflow extends the predictive
modeling and final evaluation procedures by investigating
how the fitted classifiers generate their prediction scores.

The implementation combines three complementary
explainability approaches:

- Native Feature Importance.
- Permutation Feature Importance.
- SHAP (SHapley Additive exPlanations).

The analysis includes both global model interpretation
and retrospective local explanations of individual
classification outcomes.

The primary objective is to improve transparency
and understanding of the fitted models without
modifying the frozen experimental configurations.

Explainability results are descriptive and do not
establish causal relationships or production readiness.

## 2. Executive Summary

| Metric | Result |
|---|---:|
| Frozen model configurations | 3 |
| Models evaluated with Native Importance | 3 |
| Models evaluated with Permutation Importance | 3 |
| Models explained with global SHAP | 2 |
| Models explained with local SHAP | 1 |
| Predictive features | 30 |
| Native importance records | 90 |
| Permutation importance records | 180 |
| Global SHAP explanation objects | 4 |
| Global SHAP feature contributions | 65,640 |
| Local SHAP observations | 198 |
| Local SHAP feature contributions | 5,940 |
| Total SHAP feature contributions | 71,580 |
| XAI structured evidence tables | 29 |
| XAI graphical artifacts | 19 |
| Final XAI quality controls | 26/26 |
| Exported XAI CSV artifacts | 15 |
| Exported XAI evidence records | 824 |

The implementation investigated both general model
behavior and fraud-specific feature contributions.

The local explanation workflow covered every fraudulent
transaction in the final Holdout partition, every
false positive alert produced by the Champion,
and a deterministic sample of true negatives.

All original evaluation results and frozen model
configurations remained unchanged.

## 3. Explainability Objectives

The explainability workflow was designed to address
the following analytical questions:

1. Which features are most influential in the
   fitted classification models?

2. Are the feature rankings consistent across
   different explainability methods?

3. Do feature contributions differ between
   the general validation population and fraudulent
   transactions?

4. How do individual transformed feature values
   relate to their SHAP contributions?

5. Which features contribute to individual
   fraud detection decisions?

6. How do detected and missed fraudulent transactions
   differ in their model explanations?

7. Which contributions are associated with
   false positive alerts?

8. Can the calculated feature contributions
   mathematically reconstruct the original
   model outputs?

The workflow was not designed to identify
causal fraud mechanisms or establish the
original business meaning of anonymized features.

## 4. Model Governance and Frozen Configurations

The explainability workflow used the three
previously frozen model configurations.

| Role | Model | Strategy |
|---|---|---|
| Champion | Random Forest | GridSearch - Oversampling 0.1 |
| Challenger 1 | Random Forest | Oversampling 0.1 |
| Challenger 2 | XGBoost | Oversampling 0.1 |

The official Champion was selected using
validation-based F2 optimization before
the final Holdout evaluation.

The following configurations remained frozen:

- Model hyperparameters.
- Fitted preprocessing components.
- Fitted classifiers.
- Resampling configurations.
- Exact decision thresholds.
- Champion and challenger designations.

The explainability workflow did not perform
additional model fitting, feature selection,
threshold optimization or model reassignment.

[Threshold Optimization Documentation](threshold_optimization.md)

[Final Model Evaluation Documentation](final_model_evaluation.md)

## 5. Explainability Environment

The explainability implementation used Python
and the existing project environment.

Additional SHAP dependencies were installed
through a controlled dependency resolution procedure.

The dependency installation was evaluated
using pip dry-run before installation.

Existing package versions were preserved.

| Package | Version |
|---|---|
| Python | 3.11.5 |
| SHAP | 0.51.0 |
| Numba | 0.68.1 |
| llvmlite | 0.50.0 |
| slicer | 0.0.8 |
| tqdm | 4.70.1 |

The original machine learning environment
remained unchanged apart from the approved
SHAP-related dependency additions.

The dependency configuration is documented in:

- [Project Requirements](../requirements.txt)
- [Locked Dependencies](../requirements-lock.txt)

The environment validation confirmed
dependency consistency before the
explainability workflow continued.

## 6. Data Partition Responsibilities

The explainability workflow maintained
separate analytical purposes for the
original data partitions.

| Partition | Explainability Purpose |
|---|---|
| Training | Fitted model and preprocessing reference |
| Validation | Permutation importance and global SHAP |
| Holdout | Retrospective local explanations and error analysis |

Global feature contribution analysis was
performed using validation observations.

Local Holdout explanations were generated
only after final evaluation and model selection.

The Holdout results were not used to modify
the frozen model configurations.

The retrospective error analysis provides
diagnostic evidence for future research.

Any future model development informed by
these observations must be evaluated
using a new independent evaluation dataset.

## 7. Feature Schema and Transformation

The models operate on 30 predictive features.

The original feature set includes:

- Time.
- Amount.
- V1 through V28.

The V1 through V28 features represent
anonymized principal components.

The original business attributes associated
with these components are not available.

The preprocessing workflow applies the fitted
transformations established during model training.

The Amount feature is transformed through
the configured logarithmic and scaling
operations.

Time and the principal component features
are processed through the configured scaling
operations.

The explainability workflow reconciles:

- Feature count.
- Feature names.
- Feature ordering.
- Transformed feature dimensions.
- Numerical validity.
- Original fitted pipeline components.

No preprocessing components were fitted
again during the explainability analysis.

No oversampling or undersampling was applied
to the validation or Holdout explanation samples.

[Data Preprocessing Documentation](data_preprocessing.md)

## 8. Explainability Methodology

Three complementary explainability
approaches were implemented.

| Method | Primary Interpretation |
|---|---|
| Native Importance | Importance reported by the fitted tree model |
| Permutation Importance | Performance sensitivity to feature permutation |
| SHAP | Additive contribution to individual model outputs |

These approaches measure different aspects
of model behavior.

Agreement between methods can provide
supporting evidence of feature relevance.

Disagreement does not automatically indicate
an implementation error.

Feature importance depends on the model,
evaluation population, chosen metric and
explainability methodology.

No individual feature importance method
establishes causal effects.

## 9. Native Feature Importance

Native Feature Importance was extracted
from the fitted tree-based classifiers.

The analysis included all three frozen
model configurations.

| Metric | Result |
|---|---:|
| Model configurations | 3 |
| Features per configuration | 30 |
| Native importance records | 90 |

Native importance describes the contribution
of features according to the internal
importance definition of the fitted model.

The resulting values were normalized
and ranked for descriptive comparison.

Native feature importance may be affected by:

- Model architecture.
- Tree construction procedures.
- Feature distributions.
- Correlated predictive features.
- The internal importance definition.

Native importance values from different
model families should not automatically
be interpreted as equivalent measurements.

![Native Feature Importance](../reports/figures/51_native_feature_importance_comparison.png)

The V14 feature consistently appeared
among the most influential variables
in the frozen model configurations.

## 10. Permutation Feature Importance

Permutation Feature Importance evaluates
the sensitivity of model performance
to changes in individual input features.

The general procedure is:

1. Calculate the original evaluation metric.
2. Permute one feature across observations.
3. Recalculate the evaluation metric.
4. Measure the difference from the baseline.
5. Repeat the procedure according to the
   configured permutation experiment.

The analysis used the validation partition.

Two evaluation objectives were considered:

- Average Precision.
- F2-score.

Average Precision captures ranking
performance across classification thresholds.

F2 evaluates classification performance
at the original frozen decision threshold,
assigning greater importance to recall.

The F2 permutation procedure preserved
the original threshold.

The threshold was not optimized again
after feature permutation.

| Metric | Result |
|---|---:|
| Frozen model configurations | 3 |
| Evaluation metrics | 2 |
| Features per configuration and metric | 30 |
| Consolidated permutation records | 180 |

Permutation Importance can be negative.

A negative importance value indicates
that the evaluated performance improved
after permutation in the corresponding
experiment.

This does not establish that the feature
should be removed from the model.

Sampling variability, feature interactions
and correlations must be considered.

![Permutation Feature Importance](../reports/figures/52_permutation_feature_importance.png)

## 11. Feature Importance Ranking Agreement

The native and permutation-based
feature rankings were compared using:

- Spearman rank correlation.
- Top-10 feature overlap.
- Descriptive consensus rankings.

Spearman correlation evaluates the
monotonic relationship between two
feature importance rankings.

Top-10 overlap measures the number
of features shared by the ten highest
ranked variables under two methods.

For two sets of ten features:

Top-10 Agreement = Common Features / 10

The agreement analysis provides a
descriptive comparison of feature
importance methodologies.

It does not define a formal statistical
feature selection procedure.

![Feature Importance Ranking Agreement](../reports/figures/53_feature_importance_ranking_agreement.png)

## 12. SHAP Methodology

SHAP is a model explainability framework
based on Shapley-value concepts from
cooperative game theory.

The approach represents an individual
model output as a reference value
plus feature contributions.

For an observation x:

f(x) = Base Value + Sum of SHAP Contributions

Each feature attribution represents
a contribution to the explained
model output relative to the
reference value.

Positive SHAP values increase
the explained model output.

Negative SHAP values decrease
the explained model output.

A feature contribution is specific
to the model, observation and
explanation methodology.

It must not be interpreted as
a causal effect.

The project used SHAP TreeExplainer
for the supported fitted tree models.

## 13. TreeExplainer Configuration

Global SHAP explanations were generated
for two frozen configurations.

| Role | Model | Explained Output |
|---|---|---|
| Champion | Random Forest | Fraud probability score |
| Challenger 2 | XGBoost | Raw margin |

The implementation used the
tree-path-dependent explanation approach.

This approach uses information from
the fitted tree structure and training
path statistics.

A separate training background sample
was prepared during the workflow.

However, the prepared background sample
was not passed to TreeExplainer under
the selected tree-path-dependent
configuration.

The background sample must therefore
not be described as the reference
population directly supplied to
the final SHAP calculations.

The explainers operated on transformed
features using the original fitted
classifier components.

## 14. SHAP Output Spaces

The two globally explained model
families use different output spaces.

### 14.1. Random Forest

The Champion explanations were
represented in positive-class
probability-score units.

The reconstructed score was:

Fraud Score = Base Value + Sum of SHAP Values

The reconstructed values were compared
with the original classifier outputs.

### 14.2. XGBoost

The Challenger 2 explanations were
represented in raw margin units.

The raw margin was reconstructed as:

Raw Margin = Base Value + Sum of SHAP Values

The corresponding positive-class
probability score was recovered
through the logistic sigmoid function.

Probability Score = 1 / (1 + exp(-Raw Margin))

The resulting values were reconciled
with the original classifier outputs.

### 14.3. Cross-Model Interpretation

The absolute magnitude of SHAP values
must not be compared directly between
the two model output spaces.

The analysis used normalized
importance shares and feature rankings
to support descriptive cross-model
comparisons.

Even normalized rankings do not
make the underlying attribution
methodologies identical.

## 15. Global Explanation Sample Design

The global explainability workflow
used two validation populations.

| Population | Observations | Fraudulent | Legitimate |
|---|---:|---:|---:|
| Global Validation | 1,000 | 2 | 998 |
| Fraud Validation | 94 | 94 | 0 |

The global validation sample
provides a general view of
model behavior.

The fraud-specific validation
sample includes every fraudulent
transaction available in the
validation partition.

The separate fraud population
was important because the general
validation sample contains only
two fraudulent observations.

The two populations are not
fully independent.

The two fraudulent observations
in the global sample are also
included in the complete fraud
validation population.

The fraud-specific sample is
intentionally conditioned on
the positive class.

It does not represent the
original class prevalence.

## 16. Global SHAP Execution

Each globally explained model
was evaluated using both
validation populations.

| Model | Global Sample | Fraud Sample |
|---|---:|---:|
| Champion | 1,000 | 94 |
| Challenger 2 | 1,000 | 94 |

Four explanation objects were
produced.

The total number of explained
model-observation combinations was:

2 * (1,000 + 94) = 2,188

Each explanation contains
30 feature contributions.

Total Global SHAP Contributions:

2,188 * 30 = 65,640

The 2,188 explained model-observation
combinations do not represent
2,188 distinct transactions.

Observations are shared across
models and between the two
validation populations.

## 17. Mathematical Additivity Validation

The SHAP explanations were validated
mathematically against the original
model outputs.

For each explanation:

Reconstructed Output =
    Base Value + Sum of Feature Contributions

Additivity Error =
    Absolute Value of
    (Reconstructed Output - Expected Output)

The validation checked:

- Explanation dimensions.
- Feature ordering.
- Numerical validity.
- Base value compatibility.
- Model output reconstruction.
- Positive-class probability reconciliation.
- Configured numerical tolerances.

| Model | Sample | Result |
|---|---|---|
| Champion | Global Validation | Passed |
| Champion | Fraud Validation | Passed |
| Challenger 2 | Global Validation | Passed |
| Challenger 2 | Fraud Validation | Passed |

All four global explanation objects
passed the configured additivity checks.

The Random Forest output reconstruction
tolerance was 1e-6.

The XGBoost raw margin reconstruction
tolerance was 1e-4.

The XGBoost probability reconstruction
was also validated separately.

Passing additivity checks demonstrates
consistency between the explanation
values and the corresponding model output.

It does not prove that the model
is correct, unbiased or causally valid.

[SHAP Additivity Evidence](../reports/metrics/phase6/governance/shap_additivity_validation.csv)

## 18. Global SHAP Feature Importance

Global feature importance was calculated
using the mean absolute SHAP contribution.

For feature j:

Importance(j) =
    Mean of Absolute SHAP Values
    Across the Explained Observations

Absolute values measure contribution
magnitude regardless of direction.

The mean signed SHAP value was also
calculated to investigate the average
direction of feature contributions.

Normalized importance was calculated
by dividing each feature's mean
absolute contribution by the sum
across all features.

The normalized importance shares
sum to one for each model-population
combination.

| Metric | Result |
|---|---:|
| Globally explained models | 2 |
| Populations per model | 2 |
| Features per population | 30 |
| Global importance records | 120 |

![Global SHAP Feature Importance](../reports/figures/54_shap_global_feature_importance.png)

[Global SHAP Importance Evidence](../reports/metrics/phase6/explainability/global_shap_importance.csv)

## 19. Champion Global Feature Rankings

The Champion global SHAP analysis
identified the following leading
features.

| Rank | Feature | Normalized Importance |
|---|---|---:|
| 1 | V14 | 19.45% |
| 2 | V12 | 12.73% |
| 3 | V17 | 10.24% |
| 4 | V10 | 9.67% |
| 5 | V11 | 7.18% |
| 6 | V3 | 7.14% |
| 7 | V4 | 7.12% |
| 8 | V16 | 4.42% |
| 9 | V7 | 2.92% |
| 10 | V9 | 2.06% |

The five highest ranked features
account for approximately 59%
of the normalized global importance.

The ten highest ranked features
account for approximately 83%.

These values represent normalized
shares of the mean absolute
SHAP contributions.

They do not represent:

- The percentage of frauds
  detected by individual features.
- Causal fraud probabilities.
- The contribution of individual
  features to actual financial loss.
- Independent predictive performance.

## 20. Fraud-Specific SHAP Analysis

Fraud-specific feature importance
was calculated using all 94
fraudulent validation transactions.

This complementary analysis
investigates model behavior
within the minority class.

![Fraud-Specific SHAP Feature Importance](../reports/figures/55_shap_fraud_feature_importance.png)

The fraud-specific population
revealed substantial differences
in contribution magnitudes compared
with the general validation sample.

The Champion's leading features
included V14, V17, V10 and V12.

These features exhibited stronger
mean absolute SHAP contributions
within the fraudulent population.

The result illustrates why
population-specific interpretation
is valuable for highly imbalanced
classification problems.

A global explanation population
dominated by legitimate transactions
may not fully characterize the
model's behavior on fraud cases.

## 21. Global and Fraud Population Agreement

The global and fraud-specific
feature rankings were compared
for both globally explained models.

| Role | Spearman Correlation | Common Top-10 Features |
|---|---:|---:|
| Champion | Approximately 0.846 | 10/10 |
| Challenger 2 | Approximately 0.885 | 8/10 |

The Champion maintained the same
set of ten leading features
across the two populations,
although the feature ordering changed.

The Challenger 2 maintained
eight common features among
its ten leading variables.

The agreement supports the
consistency of several important
features within the experiment.

The two populations overlap,
and these agreement measurements
must not be interpreted as
independent external validation.

[SHAP Population Comparison](../reports/metrics/phase6/explainability/shap_population_comparison.csv)

[SHAP Population Agreement](../reports/metrics/phase6/explainability/shap_population_agreement.csv)

## 22. Agreement Across Explainability Methods

The workflow compared the following
four feature ranking approaches:

- Native Feature Importance.
- Permutation Average Precision.
- Permutation F2.
- Global SHAP.

For the Champion, V14 ranked first
under all four approaches.

The leading features included
V14, V12, V17, V10, V11,
V3 and V4.

The observed agreement provides
supporting evidence of predictive
relevance within the fitted model.

| Champion Comparison | Spearman Correlation | Top-10 Agreement |
|---|---:|---:|
| Native Importance vs SHAP | 0.951057 | 90% |
| Permutation AP vs SHAP | 0.668966 | 80% |
| Permutation F2 vs SHAP | 0.637496 | 90% |

The strongest observed agreement
occurred between Native Importance
and Global SHAP.

The lower correlations involving
Permutation Importance are not
necessarily contradictory.

Permutation Importance evaluates
performance sensitivity, while
SHAP evaluates contributions
to model outputs.

A descriptive consensus ranking
was also calculated.

The consensus ranking was not
used to remove features or
retrain the frozen models.

[SHAP Method Comparison](../reports/metrics/phase6/explainability/shap_method_comparison.csv)

[SHAP Method Agreement](../reports/metrics/phase6/explainability/shap_method_agreement.csv)

## 23. SHAP Beeswarm Analysis

Beeswarm plots summarize the
distribution of individual
feature contributions.

Each point represents an
explained observation.

The horizontal axis represents
the SHAP contribution.

The vertical axis represents
features ranked by importance.

The color represents the
corresponding transformed
feature value.

Positive contributions increase
the explained model output.

Negative contributions decrease
the explained model output.

### 23.1. Champion Global Validation

![Champion Global Beeswarm](../reports/figures/56_shap_champion_global_beeswarm.png)

### 23.2. Champion Fraud Validation

![Champion Fraud Beeswarm](../reports/figures/57_shap_champion_fraud_beeswarm.png)

### 23.3. Challenger 2 Global Validation

![XGBoost Global Beeswarm](../reports/figures/58_shap_xgboost_global_beeswarm.png)

### 23.4. Challenger 2 Fraud Validation

![XGBoost Fraud Beeswarm](../reports/figures/59_shap_xgboost_fraud_beeswarm.png)

The Random Forest and XGBoost
plots use different output scales.

Their horizontal axis magnitudes
must not be compared directly.

The displayed feature values
represent the transformed
model input scale.

## 24. SHAP Dependence Analysis

Dependence analysis investigates
relationships between transformed
feature values and their associated
SHAP contributions.

Four features were selected
for detailed investigation:

| Feature | Selection Rationale |
|---|---|
| V14 | Consistent leading importance |
| V12 | Strong Random Forest relevance |
| V10 | Consistent ranking across methods |
| V4 | Relevant permutation performance |

The analysis considered both
global and fraud-specific
validation observations.

Spearman correlation was
calculated between transformed
feature values and corresponding
SHAP contributions.

| Metric | Result |
|---|---:|
| Models | 2 |
| Populations per model | 2 |
| Selected features | 4 |
| Dependence summary records | 16 |

For the Champion, lower transformed
values of V14 and V12 were
generally associated with higher
fraud-score contributions.

V10 demonstrated a nonlinear
relationship with its associated
contributions.

Higher transformed V4 values
were generally associated with
increased fraud-score contributions.

These are descriptive relationships.

They do not establish that
changing a feature would
cause the corresponding fraud
probability to change by the
observed SHAP amount.

![Champion Dependence Analysis](../reports/figures/60_shap_champion_dependence_analysis.png)

![XGBoost Dependence Analysis](../reports/figures/61_shap_xgboost_dependence_analysis.png)

[SHAP Dependence Evidence](../reports/metrics/phase6/explainability/shap_dependence_summary.csv)

## 25. Local Prediction Explainability

Local explainability investigates
the contributions associated
with individual model predictions.

The local analysis focused on
the official Champion.

The original Holdout predictions
were reused to identify the
four classification categories:

- True Positive.
- False Negative.
- False Positive.
- True Negative.

The analysis was conducted
retrospectively after the
final Holdout evaluation.

No alternative thresholds
or model configurations
were tested.

The original classification
outcomes remained unchanged.

## 26. Local Explanation Population

The complete Champion Holdout
confusion matrix was used
to establish the explanation
population.

| Category | Holdout Observations | Explained Observations |
|---|---:|---:|
| True Positive | 75 | 75 |
| False Negative | 20 | 20 |
| False Positive | 3 | 3 |
| True Negative | 56,648 | 100 |
| Total | 56,746 | 198 |

All 95 fraudulent Holdout
transactions were included.

All three false positive alerts
were also included.

A deterministic sample of 100
true negative transactions
completed the explanation
population.

This sample is intentionally
enriched with fraudulent
observations and classification
errors.

It is not a representative
sample of the complete
Holdout population.

Consequently, metrics derived
from the explanation sample
must not be interpreted as
population-level classification
performance.

## 27. Local SHAP Additivity

The fitted Champion TreeExplainer
was applied to the selected
198 Holdout observations.

The local explanation output
contained 30 contributions
per observation.

Local SHAP Contributions:

198 * 30 = 5,940

The reconstructed probability
scores were compared with
the original stored Holdout
scores.

The configured numerical
tolerance was 1e-6.

All local explanation
observations passed the
additivity validation.

The procedure did not require
additional Holdout predict_proba
calls.

The original Holdout probability
array remained unchanged.

The global and local explanation
contribution counts were:

| Explanation Type | Contributions |
|---|---:|
| Global SHAP | 65,640 |
| Local SHAP | 5,940 |
| Total | 71,580 |

## 28. Individual Classification Case Selection

Four individual cases were
selected for detailed
Waterfall visualization.

One representative example
was selected from each
classification category.

The selection procedure identified
the observation with the score
closest to the category median
within the explanation population.

This deterministic selection
criterion reduces reliance on
subjective selection of
visually interesting cases.

| Case | Category |
|---|---|
| CASE_01 | True Positive |
| CASE_02 | False Negative |
| CASE_03 | False Positive |
| CASE_04 | True Negative |

These cases illustrate individual
model decisions.

They do not represent every
observation within their
corresponding classification
categories.

## 29. SHAP Waterfall Analysis

Waterfall plots illustrate how
individual feature contributions
combine with the explainer base
value to reconstruct the
corresponding model output.

The local plots explain the
Champion's positive-class
probability score.

The frozen classification
threshold remains approximately
0.502437.

### 29.1. True Positive

The selected true positive
illustrates a correctly detected
fraudulent transaction.

[True Positive Waterfall](../reports/figures/62_shap_true_positive_waterfall.png)

The individual explanation
identifies contributions that
increased and decreased the
fraud score.

### 29.2. False Negative

The selected false negative
illustrates a fraudulent
transaction classified as
legitimate.

[False Negative Waterfall](../reports/figures/63_shap_false_negative_waterfall.png)

This explanation investigates
how the combined feature
contributions resulted in
a score below the frozen
decision threshold.

### 29.3. False Positive

The selected false positive
illustrates a legitimate
transaction classified as
fraudulent.

[False Positive Waterfall](../reports/figures/64_shap_false_positive_waterfall.png)

The explanation describes the
contributions associated with
the incorrect fraud alert.

### 29.4. True Negative

The selected true negative
illustrates a correctly classified
legitimate transaction.

[True Negative Waterfall](../reports/figures/65_shap_true_negative_waterfall.png)

The explanation describes the
feature contributions associated
with the low fraud score.

### 29.5. Publication Considerations

Individual Waterfall plots may
contain transformed feature
values associated with
specific observations.

These figures and the corresponding
notebook outputs require
publication review.

The complete individual SHAP
matrices and transaction-level
classification arrays were
excluded from the structured
evidence export.

## 30. Retrospective Classification Error Analysis

The retrospective error analysis
investigated the classification
outcomes of the frozen Champion.

Two analytical populations
were considered:

1. The complete Holdout
   population for prediction
   score distribution analysis.

2. The 198-observation local
   explanation population for
   SHAP contribution analysis.

The analysis reused the
original predictions and
probability scores.

The previously calculated local
SHAP values were also reused.

No additional model inference,
SHAP calculation, training
or threshold optimization
was required for this block.

## 31. Decision Threshold Distance

The original frozen threshold
was used as the reference
for score distance analysis.

Absolute Threshold Distance =
    Absolute Value of
    (Fraud Score - Frozen Threshold)

Three descriptive bands
were defined.

| Band | Absolute Distance |
|---|---|
| Near Threshold | At most 0.05 |
| Intermediate | Greater than 0.05 and less than 0.25 |
| Far From Threshold | At least 0.25 |

These bands describe the
distance between an observed
score and the existing
classification threshold.

They are not alternative
decision thresholds.

The analysis did not test
or select new classification
operating points.

## 32. Holdout Score Distribution

The complete Champion Holdout
population was analyzed
according to classification
category.

| Category | Transactions | Mean Fraud Score |
|---|---:|---:|
| True Positive | 75 | Approximately 93.49% |
| False Negative | 20 | Approximately 10.68% |
| False Positive | 3 | Approximately 83.20% |
| True Negative | 56,648 | Approximately 0.069% |

The highest observed fraud
score among the 20 false
negative transactions was
approximately 36.56%.

This was substantially below
the frozen threshold of
approximately 50.24%.

None of the 20 false negative
transactions fell within
the defined five-percentage-point
distance band around the
threshold.

The result indicates that
the missed frauds were not
simply concentrated immediately
below the decision boundary.

Small threshold adjustments
would not recover these
specific missed frauds.

This observation is retrospective.

It must not be used to
optimize a new threshold
on the existing Holdout
partition.

![Holdout Score Distribution](../reports/figures/66_holdout_score_distribution_by_category.png)

[Error Score Distribution Evidence](../reports/metrics/phase6/explainability/error_score_distribution.csv)

## 33. Aggregated SHAP Contributions by Category

The 198 local explanations
were aggregated according to
classification category.

The analysis calculated:

- Mean signed SHAP contribution.
- Mean absolute SHAP contribution.
- Median SHAP contribution.
- SHAP standard deviation.
- Positive contribution frequency.
- Negative contribution frequency.
- Zero contribution frequency.

Each classification category
was associated with 30
feature-level summaries.

| Metric | Result |
|---|---:|
| Classification categories | 4 |
| Features per category | 30 |
| Aggregated feature records | 120 |

The aggregated summaries
retain the descriptive behavior
of the local explanation sample.

They do not establish
causal relationships.

[Error Feature Summary](../reports/metrics/phase6/explainability/error_feature_summary.csv)

## 34. Detected and Missed Fraud Comparison

The explanation workflow
compared the feature
contributions associated
with detected and missed
fraudulent transactions.

All 75 true positive and
20 false negative observations
were included.

The comparison calculated:

Mean SHAP Difference =
    Mean SHAP for False Negatives
    - Mean SHAP for True Positives

Negative differences indicate
lower mean signed contributions
among the missed fraud cases.

The largest observed differences
included the following features.

| Feature | Mean SHAP TP | Mean SHAP FN |
|---|---:|---:|
| V14 | +0.241278 | +0.029720 |
| V10 | +0.118094 | -0.024524 |
| V17 | +0.189872 | +0.059959 |
| V12 | +0.115025 | +0.014290 |
| V11 | +0.062095 | +0.004958 |
| V3 | +0.033221 | -0.014582 |
| V16 | +0.039431 | +0.006562 |
| V4 | +0.044256 | +0.014504 |

The V14, V10, V17 and V12
features accounted for a
substantial proportion of
the difference between
the mean model scores of
the two fraud groups.

V10 and V3 also demonstrated
a reversal in their average
signed contribution direction.

These results explain differences
in the fitted model's behavior.

They do not identify the
original business attributes
or causal mechanisms responsible
for missed fraudulent transactions.

## 35. Correct Legitimate and False Alert Comparison

The explanation workflow also
compared correctly classified
legitimate transactions with
false positive alerts.

The comparison included:

- 100 sampled true negatives.
- All three false positives.

The comparison investigates
how feature contributions
differ between correctly
classified legitimate observations
and incorrect fraud alerts.

The false positive population
contains only three observations.

Consequently, the resulting
feature summaries are highly
sensitive to individual cases.

The findings must not
support broad claims about
the complete legitimate
transaction population or
future false positive behavior.

![Correct vs Error SHAP Comparison](../reports/figures/67_shap_correct_vs_error_comparison.png)

[Correct vs Error Feature Comparison](../reports/metrics/phase6/explainability/correct_vs_error_feature_comparison.csv)

## 36. SHAP Contribution Heatmap

A heatmap was generated
to compare mean signed
feature contributions across
the four classification
categories.

The displayed features
were selected from the
leading fraud-specific
validation SHAP rankings.

The heatmap facilitates
descriptive comparison of:

- Detected frauds.
- Missed frauds.
- Incorrect fraud alerts.
- Correct legitimate classifications.

![SHAP Error Category Heatmap](../reports/figures/68_shap_error_category_heatmap.png)

The displayed category
sample sizes differ
substantially.

The heatmap represents
average contributions,
not the total number of
transactions affected by
each feature.

## 37. Aggregated Score Composition

The explanation workflow
also evaluated the
composition of model
scores by classification
category.

For an observation:

Model Score =
    Base Value
    + Total Positive Contributions
    + Total Negative Contributions

This relationship was
reconciled for individual
observations and the
aggregated category means.

The detected fraud population
exhibited stronger positive
contributions than the missed
fraud population.

In the missed fraud population,
positive contributions were
substantially smaller and
were partly offset by
negative contributions.

This mathematical decomposition
explains the difference
between the mean model
scores of the two groups.

![Aggregated SHAP Score Composition](../reports/figures/69_shap_aggregated_score_composition.png)

[Error Contribution Summary](../reports/metrics/phase6/explainability/error_contribution_summary.csv)

## 38. Explainability Findings

The main findings of the
explainability workflow were:

1. V14 demonstrated consistent
   relevance across the four
   evaluated feature ranking
   approaches for the Champion.

2. Fraud-specific interpretation
   revealed contribution patterns
   that were less prominent
   in the general validation
   population.

3. Native Importance and
   Global SHAP demonstrated
   strong ranking agreement
   for the Champion.

4. Feature contribution
   relationships were not
   necessarily linear.

5. The missed fraud cases
   were not concentrated
   immediately below the
   frozen decision threshold.

6. The detected and missed
   fraud populations demonstrated
   substantial differences in
   mean feature contributions.

7. The false positive
   explanations provided
   useful individual diagnostic
   evidence, but the sample
   was too small for broad
   population-level conclusions.

8. The global and local
   explanation outputs passed
   their mathematical
   reconstruction checks.

The findings provide
descriptive evidence for
future model investigation.

They did not result in
changes to the existing
frozen model configurations.

## 39. Explainability Quality Assurance

The explainability workflow
included a final quality
gate with 26 controls.

| Control Area | Result |
|---|---|
| Native importance evidence | Passed |
| Permutation importance evidence | Passed |
| Feature ranking comparison | Passed |
| Global SHAP explanations | Passed |
| Global SHAP additivity | Passed |
| Fraud-specific interpretation | Passed |
| Dependence analysis | Passed |
| Local SHAP explanations | Passed |
| Local SHAP additivity | Passed |
| Retrospective error analysis | Passed |
| Aggregated score reconciliation | Passed |
| Structured evidence inventory | Passed |
| Historical figure integrity | Passed |
| Raw dataset integrity | Passed |
| Checkpoint integrity | Passed |
| Holdout metrics preservation | Passed |
| Holdout probability integrity | Passed |
| Holdout prediction integrity | Passed |
| Frozen threshold preservation | Passed |

The final XAI quality gate
reported 26 of 26 controls
passed.

The structured evidence
inventory contained 29
tables.

All eight original checkpoint
files remained preserved.

The complete project graphical
inventory contained 69 figures
after the explainability workflow.

[XAI Quality Gate](../reports/metrics/phase6/governance/xai_quality_gate.csv)

[XAI Evidence Inventory](../reports/metrics/phase6/governance/xai_evidence_inventory.csv)

## 40. Structured Explainability Evidence

Fifteen aggregated explainability
CSV artifacts were selected
for controlled export.

| Evidence | File |
|---|---|
| Native Feature Importance | native_feature_importance.csv |
| Permutation Baselines | permutation_baselines.csv |
| Permutation Importance | permutation_feature_importance.csv |
| Importance Comparison | feature_importance_comparison.csv |
| Importance Agreement | feature_importance_agreement.csv |
| Global SHAP Importance | global_shap_importance.csv |
| SHAP Population Comparison | shap_population_comparison.csv |
| SHAP Population Agreement | shap_population_agreement.csv |
| SHAP Method Comparison | shap_method_comparison.csv |
| SHAP Method Agreement | shap_method_agreement.csv |
| SHAP Dependence | shap_dependence_summary.csv |
| Error Score Distribution | error_score_distribution.csv |
| Error Feature Summary | error_feature_summary.csv |
| Error Contribution Summary | error_contribution_summary.csv |
| Correct vs Error Comparison | correct_vs_error_feature_comparison.csv |

The exported explainability
evidence contains 824 records.

These records represent
analytical summaries rather
than distinct transactions.

[Explainability Evidence Directory](../reports/metrics/phase6/explainability/)

[Evidence Manifest](../reports/metrics/phase6/evidence_manifest.json)

The manifest records file
dimensions, sizes and SHA256
hashes for the exported
structured evidence.

## 41. Graphical Evidence Inventory

Nineteen graphical artifacts
were generated during
the explainability workflow.

| Figure | Description |
|---|---|
| 51 | Native Feature Importance |
| 52 | Permutation Feature Importance |
| 53 | Feature Ranking Agreement |
| 54 | Global SHAP Importance |
| 55 | Fraud-Specific SHAP Importance |
| 56 | Champion Global Beeswarm |
| 57 | Champion Fraud Beeswarm |
| 58 | XGBoost Global Beeswarm |
| 59 | XGBoost Fraud Beeswarm |
| 60 | Champion Dependence Analysis |
| 61 | XGBoost Dependence Analysis |
| 62 | True Positive Waterfall |
| 63 | False Negative Waterfall |
| 64 | False Positive Waterfall |
| 65 | True Negative Waterfall |
| 66 | Holdout Score Distribution |
| 67 | Correct vs Error Comparison |
| 68 | Classification Category Heatmap |
| 69 | Aggregated Score Composition |

[Graphical Evidence Directory](../reports/figures/)

The explainability workflow
preserved all 50 graphical
artifacts generated during
the previous analytical stages.

## 42. Responsible Interpretation

The explainability results
must be interpreted within
the experimental context.

SHAP describes contributions
to a fitted model output.

It does not independently
establish:

- Causal relationships.
- Actual fraudulent intent.
- The original meaning of
  anonymized PCA features.
- Fairness across customer
  populations.
- Regulatory compliance.
- Operational fraud prevention.
- Guaranteed financial savings.

Feature importance is
conditional on the fitted
model and the explanation
population.

Highly ranked variables
should not automatically
be treated as independent
causal fraud indicators.

Human review and additional
domain-specific evidence
would be necessary for
production fraud investigation.

## 43. Methodological Limitations

### 43.1. Anonymized Principal Components

The original business meanings
of V1 through V28 are
unavailable.

The analysis cannot determine
whether an individual component
represents geography, purchasing
behavior, customer history
or another original attribute.

### 43.2. Population Imbalance

The general validation sample
contains only two fraudulent
observations.

The fraud-specific population
provides complementary evidence
but does not represent
natural class prevalence.

### 43.3. Limited Fraud Observations

The validation population
contains 94 fraudulent
transactions.

The Holdout population
contains 95 fraudulent
transactions.

The limited number of
fraud cases constrains
the statistical robustness
of the conclusions.

### 43.4. Limited False Positive Sample

Only three false positives
were produced by the
Champion on the Holdout.

Their explanations are
useful for individual
diagnostic investigation.

They do not support broad
generalization about false
positive behavior.

### 43.5. Different Model Output Spaces

Random Forest and XGBoost
SHAP values were expressed
in different output spaces.

Direct magnitude comparisons
are therefore inappropriate.

### 43.6. Feature Dependence

Feature correlations and
interactions can influence
importance rankings and
individual attributions.

The tree-path-dependent
explanation method has
its own assumptions about
feature dependence.

### 43.7. Probability Calibration

The explained fraud scores
were not independently
validated as calibrated
real-world probabilities.

A high model score is
not necessarily equivalent
to a verified probability
of fraud.

### 43.8. Retrospective Holdout Analysis

The local explanations
were produced after
final Holdout evaluation.

Any subsequent model
changes informed by
these observations would
require a new independent
evaluation dataset.

### 43.9. Temporal and External Validity

The experiment used
random stratified partitions
from a historical dataset.

The stability of the
explanations over time
and across independent
transaction populations
was not established.

### 43.10. Publication Scope

Individual figures and
notebook outputs require
review before external
publication.

The aggregated CSV export
does not replace a broader
review of the complete
repository contents.

## 44. Future Improvements

Potential future research
and engineering improvements
include:

- Explainability stability
  across temporal partitions.
- Independent external
  validation datasets.
- Probability calibration.
- SHAP interaction analysis.
- Comparison of alternative
  feature dependence assumptions.
- Explanation stability under
  distribution shift.
- Explainability monitoring
  for production models.
- Human investigator feedback.
- Domain-specific interpretation
  using non-anonymized features.
- Model fairness assessment
  when appropriate data
  becomes available.
- Automated explanation
  evidence generation.

These improvements remain
outside the current
frozen experimental scope.

## 45. Conclusion

The explainability workflow
extended the Credit Card
Fraud Detection project
beyond predictive model
evaluation.

Native Feature Importance,
Permutation Feature Importance
and SHAP provided complementary
descriptive views of model
behavior.

A total of 71,580 SHAP
feature contributions
were calculated across
the global and local
explanation workflows.

The analysis investigated
all 95 fraudulent Holdout
transactions and all
three false positive alerts
produced by the Champion.

The explainability workflow
identified meaningful differences
between detected and missed
fraud cases while preserving
the original classification
results.

All 26 final explainability
quality controls passed.

The original dataset,
checkpoint artifacts, frozen
thresholds and Holdout results
remained unchanged.

The resulting implementation
demonstrates the integration
of machine learning
interpretability, mathematical
validation, data engineering,
evidence governance and
responsible analytical
interpretation.

Further independent validation
is required before applying
these findings in a production
fraud detection environment.