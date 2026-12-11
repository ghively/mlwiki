# Pre-report checklist for a tabular model

Work through this list before a tabular model is handed over or its score is reported.

## Framing and table

- [ ] The target, the unit of one row and the prediction moment are written down.
- [ ] Every column is known at the prediction moment, and none is filled in after the outcome.
- [ ] The table was profiled, and identifier columns and outcome-encoding timestamps were removed.
- [ ] Columns that nearly copy the target were checked and removed.

## Split and baselines

- [ ] The split method matches the data: random stratified, group or time.
- [ ] The test set was held out at the start and not read until the final report.
- [ ] The majority or mean baseline, a regularised linear model and a shallow tree were run on the same folds.

## Features and folds

- [ ] Every fitted transform sits inside a pipeline fitted on the training folds only.
- [ ] Target encodings are computed out-of-fold and smoothed.
- [ ] Rolling features end before the prediction moment.
- [ ] The spread across folds is reported, and the feature selection was rechecked on a separate fold.

## Model, threshold and calibration

- [ ] Hyperparameters were tuned on folds, never on the test set.
- [ ] Precision-recall curves and per-class recall are reported.
- [ ] The operating threshold was chosen on validation data, using the cost of each error.
- [ ] A reliability diagram and the Brier score were computed on held-out data, with the calibrator fitted on a separate fold.

## Evaluation and hand-over

- [ ] The locked test set was scored once, and errors were sliced by group, time and prediction size.
- [ ] Explanation method and limits are stated, and proxy features were checked where policy requires it.
- [ ] Pipeline, seeds, library versions and data snapshot are recorded with the run.
- [ ] Any licence limit on a foundation model was checked before product use.
- [ ] The report states what was not checked, such as future conditions and live data.
