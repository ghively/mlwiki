---
name: train-classic-tabular-model
description: Train a model on tabular data (rows and columns of business, sensor or survey records), covering baselines, gradient boosting, feature engineering, cross-validation, class imbalance, calibration and explainability. Use when someone has a spreadsheet, database extract or CSV with a target column to predict, or asks which classic method to use for a table.
license: CC-BY-4.0
---

# Train a classic model on tabular data

The goal is a model that predicts a named target from table columns, whose reported score can be trusted because the
split, the baseline and the features were handled correctly. On tables, a well-tuned gradient-boosted tree or a linear
model is often the strongest choice, and most reported gains come from leakage or from a weak baseline rather than from
the algorithm. Work through the steps in order. For time-indexed targets, use [[skill:time-series-forecasting]]
instead; for a fixed-size model that must run on a microcontroller, see [[skill:edge-and-tinyml-deploy]].

## 1. Frame the prediction

- Name the target, the unit of one row (a customer, a transaction, a machine on a day) and the moment the prediction
  is made. Every column must be known at that moment. A column filled in after the outcome, such as a refund flag
  for a fraud model, is leakage.
- Name the group keys: rows that share a customer, device, patient or site must stay in the same split.
- Decide the decision the score feeds and the cost of each kind of error. That sets the metric and the threshold later.
- Check the task type: binary, multi-class, multi-label, regression, ranking, or time-to-event
  ([[category:Survival analysis and time-to-event models (lifelines, scikit-survival)]]).

## 2. Check the table before modelling

- Profile the table first with [[skill:explore-and-profile-data]], or with a tool from
  [[category:Exploratory data profiling and data-quality reports (ydata-profiling, Sweetviz, D-Tale, Great Expectations, Deepchecks, cleanlab)]].
  Then count rows and columns, the target's class balance, the missing rate per column, duplicate rows and constant columns.
- Look for identifier columns (row numbers, free-text keys, timestamps that encode the outcome) and drop them.
- Look for target leakage: a column that is nearly a copy of the target, or whose values differ systematically between
  the two outcome classes only because they were recorded later.
- Validate the schema and value ranges in code so that a future extract that breaks them fails loudly. See
  [[category:Dataset versioning and data validation (DVC, lakeFS, Great Expectations, Pandera)]] and [[entry:Pandera]].

## 3. Split once, and keep the test set locked

1. Choose the split from the framing in step 1:
   - **Random** stratified split only when rows are independent and identically distributed.
   - **Group** split when several rows share a key.
   - **Time** split (train on the past, test on the later period) when the data has a timestamp that the model will
     be used beyond.
2. Hold out a test set at the start. Do not look at its rows, its summary statistics or its scores until the final
   report.
3. Use the remaining data for cross-validation (step 6).

## 4. Build baselines first

Run each baseline with the same folds and report it next to the real model:

- the majority class (classification) or the mean (regression), which sets the floor;
- a regularised linear or logistic model on standardised features, which is fast and hard to beat on small data;
- a single shallow decision tree, which shows whether interactions matter.

Libraries for these are in [[category:General-purpose classic ML libraries (scikit-learn, mlpack, Weka, Vowpal Wabbit, LIBSVM/LIBLINEAR, Spark MLlib)]]
(see [[entry:scikit-learn]]). If a model cannot clear the linear baseline by more than the spread across folds, the
features, the target definition or the data are the more likely limit, not the algorithm.

## 5. Engineer the features inside the folds

- Put every fitted transform (imputation, scaling, encoding, target encoding, selection) inside a pipeline that is fitted
  on each training fold only. Fitting them on the full table before splitting leaks information.
- Encode categories by one-hot for low cardinality. For high cardinality, use target encoding computed out-of-fold,
  with smoothing, or a count encoding. Gradient-boosted libraries that accept categorical columns natively can be
  tried against this.
- Add missing-value indicators, because the fact that a value is missing often carries signal.
- Derive domain features that a person would check: ratios, rates per unit time, days since the last event, rolling
  counts over a window that ends before the prediction moment. A dataframe engine from
  [[category:Dataframe and local analytics engines (pandas, Polars, DuckDB, Apache DataFusion, Ibis)]] can compute the
  joins and rolling counts, and the same code should run at training and at scoring time.
- Generate features automatically only as a candidate pool: [[category:Automated feature engineering (featuretools, tsfresh)]].
  Keep the features that survive cross-validation, not the ones that look best on the test set.
- Select features by permutation importance or regularisation on the training folds. Recheck the selection on a
  separate fold, because a selection made on the same data inflates the score.

## 6. Cross-validate with the right folds

- Use stratified k-fold for classification, group k-fold when keys repeat, and a forward-chaining (expanding window)
  scheme when the split is by time.
- Use five folds as a common starting point, and repeat the whole procedure with different seeds to see the variance.
- When the same folds select the hyperparameters and also report the score, the score is optimistic. Use nested
  cross-validation, or select on folds and then report once on the held-out test set.
- Report the mean and the spread across folds. A gain smaller than the spread is not a gain.

## 7. Gradient boosting and other strong learners

- Gradient-boosted trees are the usual first choice for tables. The three common libraries are described in
  [[category:Gradient-boosted trees for tables]]: [[entry:XGBoost]], [[entry:LightGBM]] and [[entry:CatBoost]].
  Random forests from [[entry:scikit-learn]] are a robust second opinion.
- Start with a modest learning rate and a large number of trees, and use early stopping on an inner validation split
  taken from the training folds. Then tune tree depth or leaf size, row and column subsampling, and the regularisation
  terms. Tune on folds, never on the test set.
- Tabular deep learning and pretrained tabular foundation models exist, see
  [[category:Tabular deep learning trained per dataset (TabM, RealMLP, FT-Transformer, pytorch-frame)]] and
  [[category:Tabular foundation models]]. Compare them on the same folds, and expect a gain only if it is measured.
  Several foundation models are limited to non-commercial use, so read the licence before any product use with
  [[skill:check-licences-for-deployment]].
- For a fast first pass over many candidates, an automated search can help. Use [[category:AutoML]] and
  [[entry:AutoGluon (Tabular, TimeSeries, Multimodal)]], then check the winner by hand: AutoML output must still pass the
  leakage checks of steps 2 and 5.

## 8. Handle class imbalance honestly

- Prefer class weights or a chosen decision threshold over synthetic oversampling. Both change the probability scale,
  so the threshold has to be chosen again.
- If you resample, do it inside the training folds only. Resampling before the split duplicates rows across folds.
- Synthetic rows from [[category:Synthetic tabular data generation (SDV, CTGAN)]] are for privacy testing or stress
  tests. Do not let them inflate the minority class in the evaluation set.
- Report precision-recall curves and per-class recall. Accuracy on a 95-to-5 table can look excellent while the rare
  class is never found. Plot the curves with a tool from
  [[category:Data visualisation and plotting libraries (Matplotlib, seaborn, Plotly, Vega-Altair, Bokeh, Apache ECharts)]].
- Choose the operating threshold on validation data, using the cost of each error from step 1, and report it.

## 9. Calibrate the probabilities

- Check a reliability diagram and the Brier score on held-out data. Gradient-boosted models often rank well but give
  poorly scaled probabilities. Draw the reliability diagram with the plotting tools above.
- Fit a calibrator (Platt scaling for small data, isotonic regression for larger data) on a fold that the model was
  not trained on. Calibrating on the training rows reproduces the overfit.
- For intervals with a guaranteed coverage level, use conformal prediction, see
  [[category:Conformal prediction and calibrated uncertainty (MAPIE, crepes)]] and [[entry:MAPIE]].
- Check calibration within the important groups as well as overall.

## 10. Explain the model

- Use global importance (permutation importance on held-out data, or mean absolute attribution) and partial dependence
  or accumulated local effects to see the direction of each feature. Tools are listed under
  [[category:Model explanation and interpretable models (SHAP, EBM, imodels, pyGAM)]]; [[entry:SHAP]] is a common choice.
- If the decision is regulated or must be justified to a person, compare against an interpretable model such as a
  generalised additive model or an explainable boosting machine, see [[entry:InterpretML Explainable Boosting Machine (EBM)]].
  If it performs about the same, prefer it.
- Check proxy features: a postcode, a device model or a first name can stand in for a protected attribute. Measure
  error rates by group where the law or policy requires it.
- Explanations describe what the model uses, not what causes the outcome. For causal questions, use
  [[category:Causal inference and uplift modelling (EconML, DoWhy, CausalML)]] with an explicit design.

## 11. Evaluate, analyse errors and hand over

1. Score the locked test set once, with the metric chosen in step 1 and the threshold chosen on validation.
2. Slice the errors by the important groups, by time period and by the size of the prediction. Read the worst 50
   cases by hand and tag each with a cause.
3. Use [[skill:evaluate-classic-ml]] for the full evaluation checklist.
4. Freeze the pipeline, the seeds, the library versions and the data snapshot. Record them with the run. See
   [[skill:mlops-tracking-and-reproducibility]].
5. Plan drift checks on the inputs and the score distribution. See
   [[category:Data and model drift monitoring (Evidently, NannyML, alibi-detect, frouros)]].
6. For rows that look unlike the training data, use [[skill:anomaly-detection]] and
   [[category:Classic anomaly detection (isolation forest, LOF)]] rather than trusting the score.

## Common mistakes

- A feature computed over the whole table, including future rows, is a common source of an impossibly good score.
- Random splits on repeated-measure data, such as several rows per customer, put the same customer in train and test.
- Target encoding fitted before the split, or with no smoothing for rare categories.
- Reporting the best of many folds or many seeds without saying so.
- Tuning a threshold on the test set, then reporting the test set score as final.
- Calibration fitted on training rows, which makes probabilities look well calibrated when they are not.
- A tree ensemble that memorises an identifier column. Remove identifiers in step 2.
- Explanation tools that rank correlated features arbitrarily; group correlated features before reading importance.

## Deliver

Report the framing (target, row unit, prediction moment, group keys), the split method and its counts, the baselines
and the final model with the spread across folds, the features used and those dropped for leakage, the threshold and why
it was chosen, the calibration check, the explanation method and its limits, the error analysis, and what was not
checked: for example, whether the data reflects future conditions, whether the test set was ever read early, and
whether the model was run on a real pipeline with live data. Lay the report out as in
[[skill:present-findings-and-reports]].

Work through [references/checklist.md](references/checklist.md) before reporting.
