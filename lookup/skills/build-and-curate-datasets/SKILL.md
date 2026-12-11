---
name: build-and-curate-datasets
description: Collect, label, clean, deduplicate, split and document a training or evaluation dataset for a small model or a classic ML method, including annotation tools, label quality checks, leakage prevention and the licences of the data. Use when someone needs a dataset for fine-tuning, distillation or evaluation, or asks how to label, deduplicate, split or document one.
license: CC-BY-4.0
---

# Build and curate a dataset

The goal is a dataset whose labels can be trusted, whose splits cannot leak into each other, whose sources can be used
legally, and whose history is written down well enough for someone else to repeat it. Most model failures that look
like modelling problems start here. For what to train on it, see [[skill:fine-tune-small-llm]] or
[[skill:train-classic-tabular-model]]; for how it is evaluated, see [[skill:evaluate-llm-and-rag]] and [[skill:evaluate-classic-ml]].

## 1. Write the data specification before collecting

Write one page, before any collection starts:

- **The unit of an example**: one message, one document, one image, one time window, one customer record.
- **The input and the output schema**, with types and allowed values.
- **Label definitions**, each with two or three positive and negative examples and the borderline cases.
- **Out-of-scope cases**, and what the labeller does with them (skip, flag, or a named "none of these" label).
- **Intended use**: training, validation, or test. A test set has stricter rules than the others (section 7).

Revise the specification after the pilot round in section 3. Record each revision with its date.

## 2. Find the sources and check their licences

1. List every source before collecting from it. For each one, record the licence or terms, the owner, the collection
   date and whether personal data is present.
2. Public catalogues index data but do not grant rights. The catalogue entries for
   [[category:Dataset discovery and open-data repositories (Kaggle Datasets, OpenML, Zenodo, Google Dataset Search)]]
   say that each dataset carries its own licence, and some are embargoed or closed. Read the licence on each dataset's
   own page.
3. Web crawls are not free of rights. The Common Crawl entry notes that the crawled pages keep their third-party rights.
4. Personal data needs a lawful basis, a minimisation step and, where promised, a deletion route. Remove direct
   identifiers before labelling, and keep the mapping in a separate, restricted store.
5. Dataset cards are the standard place for licence and provenance statements. The Hugging Face guide to dataset cards at
   https://huggingface.co/docs/hub/datasets-cards describes the fields to fill in.

## 3. Collect and label

Collection:

1. Sample from the traffic the model will actually see, and stratify by the slices that matter (language, length,
   source, class). Random sampling alone under-represents rare classes.
2. Log, for each item, where it came from and when, so a later problem can be traced back.

Labelling:

1. Run a pilot with two or three labellers on about 100 items. Compare their labels, then revise the guidelines where
   they disagree. Most disagreements come from a missing rule, not from a careless labeller.
2. Measure agreement. For two labellers, Cohen's kappa is a standard choice; for more labellers or missing labels,
   Krippendorff's alpha handles both. Report the number and the item count it was computed on.
3. Hide a set of gold items with known answers inside the work. Their accuracy measures each labeller, separately from
   the agreement between them.
4. Resolve disagreements by adjudication: a senior labeller decides, and the reason is written in the record.
5. Use a model to draft labels only if the draft is then checked by a human, at least on a sample. Keep the model's
   label and the human's label as separate fields, so the gap can be measured later.

Tools for the work are listed under
[[category:Data labelling, annotation and active-learning tools (Label Studio, CVAT, Whombat, Audino)]].
The catalogue gives [[entry:Label Studio]] an Apache-2.0 licence with paid editions, [[entry:Argilla]] Apache-2.0 and
[[entry:doccano]] MIT. The CVAT Community entry notes that some bundled serverless assets carry non-commercial licences,
so check the official licence before a tool is used for commercial work.

## 4. Clean

Profile the data first, with [[skill:explore-and-profile-data]] and the tools in
[[category:Exploratory data profiling and data-quality reports (ydata-profiling, Sweetviz, D-Tale, Great Expectations, Deepchecks, cleanlab)]],
so that every count below has a baseline. Then apply checks in this order, and log the count removed by each one:

1. **Schema.** Reject rows that fail the specification: wrong types, empty fields, values outside the allowed set.
2. **Encoding and format.** Normalise Unicode, strip control characters, and check that text fields are not truncated.
3. **Language and length.** Filter by detected language only if the product needs it, and check the detector on a
   sample first. Bound the length by the model's real context.
4. **Boilerplate and markup.** Remove navigation text, repeated footers and leftover HTML, but keep anything the model must
   handle at serving time.
5. **Personal data.** Detect and redact identifiers. A regular-expression pass finds the easy ones; read a sample
   afterwards, because names and addresses slip through.
6. **Label noise.** Look for items whose label the rest of the data contradicts. [[entry:cleanlab]] (Apache-2.0 in the
   catalogue) is built around this idea; treat its flags as candidates for review, not as corrections.
7. **Outliers.** Read the extremes by hand. An outlier can be a bug in collection or a case the model must handle.

## 5. Deduplicate

Duplicates inflate scores and leak answers between splits.

1. **Exact duplicates** first, with a hash of the normalised text.
2. **Near duplicates** next, with MinHash and locality-sensitive hashing, which find pairs that share most of their
   shingles without comparing every pair. The method is in the catalogue as
   [[entry:MinHash with locality-sensitive hashing (MinHash-LSH)]]; a library is [[entry:datasketch]] (MIT in the catalogue). On corpora too large for memory, run the hashing in an engine
   from [[category:Dataframe and local analytics engines (pandas, Polars, DuckDB, Apache DataFusion, Ibis)]] that streams
   or spills to disk.
3. **Paraphrases** are not caught by hashing. Use an embedding similarity threshold, and review a sample of the pairs
   it flags before setting the threshold.
4. **Structured records** that describe the same entity in different ways need record linkage rather than text
   hashing. See [[category:Record linkage and entity resolution (Splink, dedupe, recordlinkage)]].
5. Pipelines that combine these steps for large corpora are listed under
   [[category:Text corpus deduplication and quality filtering pipelines (datatrove, text-dedup, Data-Juicer)]].

Deduplicate inside each split, then across splits, and check across splits after every later change.

## 6. Split without leakage

1. **Split before any statistic or model is fitted.** Scalers, vocabularies, tokenisers, imputation values and retrieval
   indexes built on the whole dataset leak the test set into training.
2. **Split by group.** All rows from one user, document, patient, conversation or device go to the same split.
   Random row splits of grouped data flatter the score.
3. **Split by time** when the product is used on future data. Train on earlier data and test on later data.
4. **Stratify** the split on the label and the key slices, so the rare classes appear in each split.
5. **Check for leakage**: near duplicates across splits, shared templates, synthetic items generated from test items,
   and features that encode the label (an ID that reveals the outcome, for example).
6. **Freeze the test set.** Store it under a version, with a checksum, and do not look at it while tuning.

## 7. Create the evaluation set with extra care

- Label the test set with the adjudicated process from section 3, not with a faster single-labeller process.
- Size it for the decision it supports. A difference of a few points on a few dozen items is noise; compute an
  interval before deciding anything.
- Keep the failing examples from every review. They are the most useful future test cases.
- Refresh it on a schedule, and record each refresh, so old results can be compared on the same items.

## 8. Use synthetic data with a label

Generated data is useful for coverage and for distillation, but it inherits the biases and the licence limits of the
generator. The toolkits are listed under
[[category:Synthetic training data generation for language models (distilabel, DataDreamer, Bonito)]] and, for tables,
[[category:Synthetic tabular data generation (SDV, CTGAN)]].

- Tag every synthetic row with its generator, prompt version and seed.
- Keep synthetic rows out of the test set that measures real traffic.
- Check the generator's terms before using its outputs for training, as some terms restrict that use.

## 9. Version and document the result

Version every release of the dataset: a tag, a checksum for each file, and the list of changes since the last one.
Data version control tools are listed under [[category:Dataset versioning and data validation (DVC, lakeFS, Great Expectations, Pandera)]];
[[entry:DVC (Data Version Control)]] is the entry for a version-control tool that tracks data files alongside code.

Keep the cleaning, deduplication and split code in one script or notebook that reruns from the raw files. The tools
that turn such a run into a report are in
[[category:Notebooks and reproducible report generation (Jupyter, Quarto, Papermill, nbconvert, Pandoc)]].

Write a dataset card that states:

- source, licence and terms for each source, and the personal data handling
- collection dates, sampling method and the strata used
- the labelling protocol, the number of labellers, the agreement figure and its item count, the gold-item accuracy
- every cleaning and deduplication step with its counts
- the split method, the group and time keys, and the leakage checks run
- known gaps, slices with few items, and uses the dataset should not be used for

## Common mistakes

- Labelling before the guidelines are settled. The labels then encode whoever was in the room.
- Reporting agreement without saying how many items it covers. A figure on twenty items means little.
- Splitting randomly when rows share a user or a document.
- Deduplicating after splitting, so the duplicates sit in both splits.
- Fitting preprocessing on the full dataset, then splitting.
- Treating a catalogue listing as a licence. Each dataset carries its own terms.
- Letting a model's labels stand in for human labels without a measured check.
- Building a test set from the same generator as the training set. It measures the generator, not the task.

## Deliver

Report the specification, the sources with their licences, the counts at each cleaning and deduplication step, the split
method with its leakage checks, the agreement figures with their item counts, and the dataset card. State what was
checked (schema, duplicates across splits, agreement on the pilot) and what was not (other annotators, other languages,
legal review of personal data). Link the official dataset-card guide and the catalogue entries for the tools used. Say
that the catalogue text is third-party data, and that the licence of each dataset and tool must be confirmed on its
official page before the dataset is shared or used commercially.

The checks to pass before a release are in [references/checklist.md](references/checklist.md).
