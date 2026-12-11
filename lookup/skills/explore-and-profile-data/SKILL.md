---
name: explore-and-profile-data
description: Explore a new dataset and profile its quality: load it with declared types, profile every column, write validation rules, find duplicates, keys, join problems and label errors, compare periods for drift, and record the findings. Use when a new table, file or feed arrives, or when someone asks what is wrong with data before it is modelled, reported or alerted on.
license: CC-BY-4.0
---

# Explore a new dataset and profile its quality

The goal is a written, checked picture of a dataset before anyone trusts a number from it: what each column holds, where
it is missing or wrong, which rules the next batch must pass, and what was decided about each problem. Many anomalies and
model failures that look like modelling problems are data errors, and most of them show up in the first hour of profiling.

The steps below follow the diagnose-data-quality playbook in the lookup index, in the same order. The find-anomalies
playbook adds a baseline and detection stage after profiling; once the data is checked, continue with
[[skill:anomaly-detection]] for that stage. To get the live stack with candidate tools for each step, call
`list_playbooks` with a query such as "new dataset quality", then `recommend_stack` with the dataset's `data_kind` and
the `playbook` argument set to diagnose-data-quality. The result lists each step with real candidates from the catalog.

## 1. Load the data with types declared

1. Record the source, its owner, when it was produced and the period it covers, before any analysis starts.
2. Declare each column's type on load. Do not let the loader guess: numbers stored as text, dates in two formats and
   codes with leading zeros are all lost by guessing.
3. Check the row count against the source system or the file's manifest, then check the date range and the units. A
   change from thousands to units is a common silent error.
4. Use a dataframe engine or an embedded SQL engine that can read the file without loading all of it at once when the
   file is large: [[category:Dataframe and local analytics engines (pandas, Polars, DuckDB, Apache DataFusion, Ibis)]].
5. Record each column that needed a cast, and the number of rows that failed the cast.

## 2. Profile every column

For each column, compute and read:

1. **Type and format**: the share of values that parse as the declared type, and the formats seen.
2. **Nulls**: the count and share of missing values. Also count placeholders that mean missing, such as an empty string,
   zero, minus one, "N/A" or "unknown".
3. **Range**: minimum, maximum and the most extreme values. Negative ages, timestamps in the future and prices of zero
   are common findings.
4. **Distribution**: quantiles, not only the mean. Note skew, spikes at round numbers and default values, and any single
   value that takes a large share of the rows.
5. **Cardinality**: the number of distinct values. An identifier with too few values, or a category with many spellings
   of one value, needs a closer look.
6. **Constant columns**: a column with one value carries no information and often marks a failed upstream step.
7. **Duplicated or derived columns**: two columns that are identical or perfectly related may be a copied field, or a
   derived field that leaks the answer.

Profiling reports cover most of this in one pass:
[[category:Exploratory data profiling and data-quality reports (ydata-profiling, Sweetviz, D-Tale, Great Expectations, Deepchecks, cleanlab)]].
Check each warning by hand. A report that nobody reads is not a check. Plot the distributions that matter with
[[category:Data visualisation and plotting libraries (Matplotlib, seaborn, Plotly, Vega-Altair, Bokeh, Apache ECharts)]]:
a histogram on a log scale for skewed values, and a line of row counts per day to expose gaps.

## 3. Write validation rules

1. Turn each expectation from step 2 into a test: allowed ranges, allowed category values, non-null columns, uniqueness,
   date order (start before end) and freshness (the newest record is no older than the agreed delay).
2. Keep the rules in version control, next to the code that loads the data, so the same tests run on every new batch.
3. Run each rule on the current batch, then on a deliberately broken copy. A rule that never fails has not been tested.
4. Record the reason for every threshold, such as a business limit, a physical limit or the owner's agreement.

Tools for writing and running these tests are in
[[category:Dataset versioning and data validation (DVC, lakeFS, Great Expectations, Pandera)]].

## 4. Check duplicates, keys and joins

1. Declare the primary key and test that it is unique. A repeated key is the first thing to report.
2. Look for near-duplicates: the same entity with different spacing, case, punctuation or spelling. Normalise the text
   first, then compare.
3. Before a join, count the rows on each side and the keys that match. Check that the key types agree, such as text
   "007" against the number 7, and that whitespace and case match.
4. After a join, compare the row count with the left side. Growth means one side has repeated keys. Shrinkage means keys
   were lost.
5. List the unmatched keys on each side and find out why they are unmatched. The owner decides whether a missing
   reference is an error or a legitimate gap.
6. For people, companies or places, link records with
   [[category:Record linkage and entity resolution (Splink, dedupe, recordlinkage)]]. Spelling variants use
   [[category:Fuzzy string matching and text clean-up utilities]]. Check a labelled sample of matched pairs before
   trusting any merge.

## 5. Find label errors

Apply this step when the dataset has labels, classes or human-assigned tags.

1. Check the label distribution by source, period and annotator. A class that appears in only one period or one source
   often marks a change in how labels were made.
2. Look for conflicts: the same input carrying two labels, or a label that breaks the written labelling rule.
3. Rank examples whose label a cross-validated model disagrees with, using the data-quality tools in step 2. Treat
   the ranking as a list of candidates, not proof of error.
4. Have a person who knows the domain relabel a sample of the flagged examples. Annotation and relabelling tools are in
   [[category:Data labelling, annotation and active-learning tools (Label Studio, CVAT, Whombat, Audino)]].
5. Report the error rate of that sample with its size. Do not extend it to the whole set without saying so.

## 6. Compare periods for drift

1. Fix the two periods, such as this month against the month before, or the training window against the newest batch.
   Use identical column definitions for both.
2. Compare each column's distribution, and the share of each category, by period and by segment such as region or
   product. A shift inside one segment can hide behind a stable total.
3. Track the null rate of each column over time. A rising null rate often means a broken upstream feed.
4. Read every drift score next to the change that might explain it: a price change, a new form, a release or a holiday.
   A score with no known cause is a question for the owner.
5. For a model already in use, watch its inputs after release with
   [[category:Data and model drift monitoring (Evidently, NannyML, alibi-detect, frouros)]].

## 7. Check the specifics of the data kind

- **Tabular**: the steps above are the core. Check that every row has one meaning, such as one order or one sensor-hour.
- **Time series**: check the time column for gaps, duplicate timestamps, mixed time zones, daylight-saving jumps and clock
  resets. Check that the sampling interval is regular, or record that it is not. Late-arriving records change past
  totals, so note the lag between event time and load time.
- **Text**: check the encoding, the language mix, empty and very short records and personal data. Scraped corpora often
  repeat boilerplate; see [[category:Text corpus deduplication and quality filtering pipelines (datatrove, text-dedup, Data-Juicer)]]
  and [[category:PII detection and scrubbing]]. For scanned documents, check the text output with
  [[category:OCR quality estimation and post-correction]]. Read a sample in full.
- **Images**: check that every file opens and that sizes and formats are consistent. Find exact and near duplicates with
  [[category:Near-duplicate image detection and perceptual hashing]]. Look at a random sample by eye for wrong crops,
  wrong orientation and blank frames.

## 8. Record the findings

Write one entry per issue, with:

- the dataset, its version and its period;
- the column or key, and the rule or check that found the issue;
- the number of rows affected and their share of the total;
- the impact on the intended use: which figure, model or alert it changes;
- the decision: fix, exclude, accept with a note, or escalate to the owner;
- the test that now guards it, or the reason no test exists.

Present the record as a short report with a table and a few plots. Make the analysis rerunnable with
[[category:Notebooks and reproducible report generation (Jupyter, Quarto, Papermill, nbconvert, Pandoc)]], so the next
batch can be checked the same way. For the layout and wording of the report, see [[skill:present-findings-and-reports]].

## Common mistakes

- Reading a summary of the data and skipping the column-by-column profile.
- Letting the loader guess types, so a number with a stray letter becomes a text category.
- Dropping rows with missing values without checking whether they are missing for a reason.
- Joining without counting the rows before and after.
- Comparing two periods whose column definitions changed in between.
- Calling a data error an anomaly. Profile first, then decide.
- Writing validation rules that have never been made to fail.
- Deduplicating after the train and test split, which lets the same record appear on both sides.
- Accepting a list of suspected label errors without relabelling a sample.
- Reporting a drift score with no business context to explain it.
- Fixing data by hand with no record of the change.

## Related skills

- [[skill:anomaly-detection]] for finding unusual points once the data is trusted.
- [[skill:build-and-curate-datasets]] for labelling, splitting and documenting a dataset.
- [[skill:evaluate-classic-ml]] for checking whether data problems change model results.
- [[skill:present-findings-and-reports]] for turning the findings into a report people will act on.

Before calling the profile done, tick off [references/checklist.md](references/checklist.md).
