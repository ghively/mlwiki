# Done-when checklist: evaluate a classic ML model

## Decision and metric

- [ ] The decision, who makes it and the cost of each kind of wrong call are written down.
- [ ] The metric follows from that cost, and the reason for it is recorded.
- [ ] The threshold was fixed on validation data and reported next to the test metrics.

## Split

- [ ] The split matches the question: random, time-based, group or rolling-origin.
- [ ] Rows that share an entity sit in one fold.
- [ ] The final test set was used once, after all choices were made.

## Leakage

- [ ] Every preprocessing step was fitted inside the training fold only, including resampling.
- [ ] Features known only after the outcome were removed, and identifiers that encode the label were checked.
- [ ] Duplicates and near duplicates across splits were searched for.
- [ ] A shuffled-target run falls to chance, and a single-feature run was read.

## Baselines and uncertainty

- [ ] The majority or mean baseline, the replaced rule and a linear model are scored on the same folds.
- [ ] Each metric has a confidence interval, and paired differences are used for model comparison.
- [ ] The number of positive cases in the test set is reported beside each recall or precision.

## Calibration and slices

- [ ] If probabilities are used, a reliability diagram, Brier score and log loss were computed on separate data.
- [ ] Each slice reports its count, and slices below the minimum count are marked unreliable.
- [ ] At least ten errors were read for each slice where the model is worse than the baseline.

## Monitoring and record

- [ ] Input and prediction distributions are compared with a reference window, and thresholds come from history.
- [ ] Realised performance is tracked with the stated label delay.
- [ ] The retraining rule, its approver and the comparison method were written before deployment.
- [ ] The data hash, seeds, library versions and metric code are stored with the run.
