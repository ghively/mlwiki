---
name: evaluate-classic-ml
description: Evaluate a classic machine learning model (tabular classifier or regressor, forecaster, anomaly detector or similar) properly, with the metric matched to the decision, leakage-free splits, baselines, confidence intervals, error slices, calibration and drift checks. Use when someone asks whether a model is good enough, why a score looks too good, which metric to report, or how to know a model still works after deployment.
license: CC-BY-4.0
---

# Evaluate a classic ML model properly

The goal is an estimate of how the model will perform on the decision it supports, on data it has never seen, with
an honest uncertainty and a clear comparison to a simple alternative. Most failed evaluations are not caused by
choosing the wrong algorithm; they come from the wrong metric, a leaky split, a missing baseline or a single
lucky test run. For language models and retrieval pipelines, use [[skill:evaluate-llm-and-rag]] instead.

## 1. Tie the metric to the decision

1. Write the decision the model feeds, who makes it, and what a wrong call costs. A false alarm and a missed event
   rarely cost the same.
2. Choose the metric from that cost, not from habit:
   - **Imbalanced classification**: average precision (area under the precision-recall curve), precision and recall
     at the operating threshold, or expected cost with the real cost ratio. Accuracy on a rare-event problem is
     mostly the base rate.
   - **Ranking or prioritising**: normalised discounted cumulative gain or precision at the top k that the team can
     actually review.
   - **Regression**: mean absolute error when outliers are not special, root mean squared error when large errors are
     disproportionately costly. Report the error in the units the decision uses.
   - **Forecasting**: a scaled error such as mean absolute scaled error, so results compare across series.
   - **Anomaly detection**: precision at a review budget, plus the alert rate per day, because the operator's
     capacity is the real limit.
3. Fix the threshold on validation data using the cost, then report test metrics at that threshold. Threshold-free
   metrics such as area under the curve are useful for comparison but do not show what the operator will see.

## 2. Split the data for the question asked

- **Random split** only when rows are independent and identically distributed. Stratify on the target when classes
  are rare.
- **Time-based split** whenever rows have a timestamp: train on the past, validate on a later period, test on the
  latest. For forecasting, use rolling-origin evaluation. A random split of a time series lets the model see the
  future.
- **Group split** when several rows belong to one entity (a patient, a device, a customer, a session). Put each group
  wholly in one fold. Otherwise the model recognises the entity, not the pattern.
- **A final test set** is held back, touched once, after all choices are made. Repeated looks at it turn it into
  a validation set.
- Use repeated cross-validation or a bootstrap when the data is small, and report the spread across folds.

## 3. Check for leakage before trusting a score

1. Fit every preprocessing step inside the training fold only: imputation, scaling, encoding, target encoding,
   feature selection, outlier removal and resampling. Resampling before the split is a common source of inflated
   scores.
2. Remove features that are only known after the outcome: post-event status fields, totals computed over the
   whole period, or identifiers that encode the label. Column profiles from [[skill:explore-and-profile-data]] show
   these fields quickly.
3. Look for duplicates and near-duplicates across splits, including the same record exported twice.
4. Sanity-test the pipeline: shuffle the target and confirm the score falls to chance. Train on a single suspicious
   feature and see whether it alone explains the result.
5. If a score is suspiciously high, suspect the pipeline before the model. Report the leakage check with the result.

## 4. Beat a baseline first

Always report the same metric for:

- the majority class or the training mean (the no-skill baseline);
- the previous rule, process or system the model would replace;
- a simple linear or logistic model with the same features;
- for time series, the seasonal naive forecast and the last value.

A model is useful only if it beats the strongest simple baseline by more than its uncertainty. A gradient-boosted
tree that beats a mean by a little may still lose to a logistic regression that is easier to monitor. Candidate
families for tabular data are listed under [[category:General-purpose classic ML libraries (scikit-learn, mlpack, Weka, Vowpal Wabbit, LIBSVM/LIBLINEAR, Spark MLlib)]],
[[category:Gradient-boosted trees for tables]] and [[category:Tabular foundation models]]. Compare them on the same folds.

## 5. Put uncertainty on every number

- Bootstrap the test set (resample rows, or groups when the split is grouped) and report a confidence interval for
  each metric.
- For model comparison, use paired differences on the same folds or the same bootstrap samples. A difference whose
  interval includes zero is not a win.
- Do not select the best of many configurations on the same test data. Nested cross-validation or a separate
  validation split keeps the selection honest.
- Report the number of positives or events in the test set. Twenty positive cases cannot support a precise recall.

## 6. Check calibration when probabilities are used

A probability is only useful if it matches the observed frequency. Check it with a reliability diagram (drawn with a library from
[[category:Data visualisation and plotting libraries (Matplotlib, seaborn, Plotly, Vega-Altair, Bokeh, Apache ECharts)]]), the Brier
score and log loss. Expected calibration error depends on the binning, so state the bin count and treat it as a
summary, not a verdict.

- Calibrate on a dataset that is separate from both the training and the final test data. Platt scaling and
  isotonic regression are the usual choices; isotonic needs more data.
- For prediction intervals with a coverage guarantee under stated assumptions, see
  [[category:Conformal prediction and calibrated uncertainty (MAPIE, crepes)]]. Check the empirical coverage on held-out
  data, because the guarantee holds only if the assumptions do.

## 7. Slice the errors

Overall scores hide failures. Compute the metric and the confusion matrix for each meaningful slice: subgroup, data
source, time period, region, device, input range and rare class. Set a minimum count per slice and mark slices below
it as unreliable rather than reporting a noisy number.

For each slice where the model is worse than the baseline, read ten or more errors. Look for missing features,
label noise, a shift in the input, or a rule the model cannot express. Feature importance from a model that has
leaked, or from correlated features, misleads; use permutation importance on held-out data and read example
predictions before making a causal claim.

## 8. Check the model after deployment

Drift is a change in the data or in the relation between inputs and outcome, and it shows up before accuracy falls
if the inputs are watched.

1. Compare each input feature's live distribution with the training or reference window: population stability
   index, Kolmogorov-Smirnov statistic, or a category frequency comparison. Set thresholds from the historical
   variation, not from a guess.
2. Compare the distribution of predictions with its reference.
3. When outcomes arrive late, track realised performance on the labelled recent window, and state the delay.
4. Monitor the operational side too: missing values, new categories, latency and the alert rate.
5. Tools that package these checks are listed under [[category:Data and model drift monitoring (Evidently, NannyML, alibi-detect, frouros)]].
   Confirm each one's licence and supported versions on its official page. A dashboard for the monitors can come from
   [[category:Self-hosted dashboards and business intelligence (Grafana, Apache Superset, Evidence, Lightdash, Dash)]];
   the catalogue lists Grafana under AGPL-3.0, so read its licence first.
6. Write the retraining rule before deployment: what triggers it, who approves it and how the new model is compared
   with the one in production on the same recent data.

For anomaly detectors, the reference window and the alert budget matter more than the algorithm; see
[[skill:anomaly-detection]] and [[category:Classic anomaly detection (isolation forest, LOF)]]. For time series,
see [[skill:time-series-forecasting]].

## 9. Make the result reproducible

Record the data snapshot and its hash, the split definition and seeds, the feature list, the preprocessing code
version, the metric definitions with their code, and the library versions. Run the final evaluation at least three
times with different seeds and report the spread. Store the run in an experiment tracker, such as those in
[[category:Experiment tracking, model registries and ML pipelines (MLflow, Aim, ClearML, ZenML, Metaflow, Kedro)]], so the same comparison can
be repeated later ([[skill:mlops-tracking-and-reproducibility]]).

## Common mistakes

- Accuracy reported on a rare-event dataset without the base rate.
- Default thresholds (0.5) used for an operating decision that has a different cost ratio.
- A random split on data that has a time order or repeated entities.
- Target encoding or scaling fitted on all rows before splitting.
- Resampling (oversampling, undersampling) applied before the split.
- Choosing among many models on the test set and reporting the winner's test score.
- Comparing models with different preprocessing, different folds or different data cleaning.
- Calibrating on the test data, then reporting calibration on the same data.
- Treating feature importance as proof of cause.
- Declaring drift from a single day of unusual data, or missing gradual drift because only accuracy was monitored.

## Deliver

Report the decision and the metric chosen with its reason, the split and why it fits the data, the leakage checks run
and their result, the baseline scores beside the model with intervals, the calibration evidence if probabilities are
used, the worst slices with counts, and the drift monitors proposed with their thresholds. State what was not
checked: the real deployment population, the cost ratio if it was assumed, and any slice too small to judge. Treat
catalog entries as third-party data, and confirm each library's licence and hardware needs on its official page
with [[skill:check-licences-for-deployment]] before adopting it. For a full training pipeline, see
[[skill:train-classic-tabular-model]].

The report layout is in [[skill:present-findings-and-reports]]. The checks to run before sign-off are in
[references/checklist.md](references/checklist.md).
