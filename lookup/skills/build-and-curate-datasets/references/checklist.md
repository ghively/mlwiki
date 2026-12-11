# Pre-release checklist: build and curate a dataset

## Specification and sources

- [ ] The unit of an example, the schema and each label definition are written, with borderline cases.
- [ ] Every source has its licence or terms, owner, collection date and personal-data status recorded.
- [ ] Personal identifiers are removed before labelling, and the mapping sits in a restricted store.

## Labelling

- [ ] A pilot with at least two labellers ran on about 100 items, and the guidelines were revised after it.
- [ ] Agreement is reported with its statistic, its item count and the number of labellers.
- [ ] Gold items with known answers were hidden in the work, and each labeller's accuracy is recorded.
- [ ] Disagreements were settled by adjudication, with the reason written down.
- [ ] Model-drafted labels are kept in a separate field and were checked by a person on a sample.

## Cleaning and deduplication

- [ ] The data was profiled before cleaning, and the baseline counts are recorded.
- [ ] Each cleaning step logs the number of rows it removed.
- [ ] Exact duplicates were removed, then near duplicates, inside each split.
- [ ] Near-duplicate thresholds were checked on a sample of pairs on both sides of the threshold.

## Splits and leakage

- [ ] The split was made before any scaler, vocabulary, tokeniser or index was fitted.
- [ ] Rows that share a user, document, device or conversation stay in one split.
- [ ] Time order was respected where the product runs on future data.
- [ ] No near duplicate, shared template or label-revealing identifier crosses a split.
- [ ] The test set is versioned with a checksum and was not used for tuning.

## Synthetic data and release

- [ ] Synthetic rows are tagged with generator, prompt version and seed, and kept out of the real-traffic test set.
- [ ] The release has a tag, a checksum per file and a list of changes since the last release.
- [ ] The dataset card states licences, collection, cleaning counts, split method and known gaps.
- [ ] The run can be repeated from the raw files by one script or notebook.
