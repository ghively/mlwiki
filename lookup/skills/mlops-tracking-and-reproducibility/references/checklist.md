# Checklist for tracking, reproducing and monitoring a model

Work through this list before a model is promoted, or before a result is reported as reproducible.

## Run record and data

- [ ] Each run has a unique identifier, times, the code commit and the full configuration.
- [ ] The dataset version, random seeds, library versions and lockfile hash are stored with the run.
- [ ] Each dataset has a content hash or version tag, and its splits are stored as files with identifiers.
- [ ] Each new data version was profiled and checked against a schema before any run used it.
- [ ] Leakage was checked: duplicate rows across splits, features from the full dataset, and late labels.

## Reproduction

- [ ] One command rebuilds a run from its identifier.
- [ ] The same configuration was run several times, and the spread is reported beside the claimed difference.
- [ ] A clean environment was rebuilt from the lockfile, and the headline metric matched the record within the spread.
- [ ] The model file checksum and the base model revision are recorded.

## Promotion

- [ ] The metric, test set, slices and minimum useful difference were fixed before the runs.
- [ ] A simple baseline was run on the same slices, and the test set was read once.
- [ ] Each registered model has its run identifier, data version, evaluation report and a checked licence kind.
- [ ] Gates, sign-off and rollback were written down before the candidate ran.
- [ ] The previous production model can be deployed without a rebuild.

## Monitoring

- [ ] Input drift, output distribution and validation-failure rates are monitored against a reference window.
- [ ] Performance is measured on the labelled subset, with the label delay defined.
- [ ] Latency percentiles, error rate, queue wait and cost per request are monitored.
- [ ] Alerts use a sustained window and a threshold set from the reference period.

## Report

- [ ] The report lists what was rebuilt, what was not, and what was not checked: real traffic and real labels.
