---
name: data-mining-and-text-analytics
description: Mine patterns from text and records, covering keyword and entity extraction, topic modelling, clustering, deduplication and record linkage, association rules and classic NLP pipelines. Use when someone wants to find themes, groups, repeats, duplicates or extractable fields in a collection of documents or rows, before or instead of training a model.
license: CC-BY-4.0
---

# Mine patterns from text and records

The goal is a set of patterns (themes, groups, repeated items, duplicates, extracted fields) drawn from a collection of
texts or rows, with the method stated and each pattern shown to be real before anyone acts on it. Most of this work is
classic, cheap and reproducible, so start there and add a neural model only where the classic method fails on a sample.
For a labelled classifier, use [[skill:train-classic-tabular-model]]; for scoring unusual records, use
[[skill:anomaly-detection]]; for the evaluation of a classifier's results, use [[skill:evaluate-classic-ml]].

## 1. Define the unit, the pattern and the decision

1. Name the unit: a document, a paragraph, a sentence, a record, a transaction or a session.
2. Name the pattern wanted: a theme, a group, a repeat, a duplicate, a field value, or a co-occurrence.
3. Write the decision the result will feed. A pattern nobody will act on does not justify the work, and the decision
   sets how precise the pattern must be.
4. Read a sample of 50 units before choosing any method. Note the languages, the lengths, and the noise: boilerplate,
   signatures, markup, OCR errors and template text. For rows and columns rather than text, profile the table first
   with [[skill:explore-and-profile-data]].

## 2. Clean and record every rule

1. Fix encoding and whitespace first. Garbled characters create false distinct terms and false duplicates; the tools in
   [[category:Fuzzy string matching and text clean-up utilities]] cover most cases.
2. Identify the language of each unit with [[category:Language identification]] and run the rest of the pipeline per
   language. Use a tokeniser built for that language: [[category:Morphological analysers and language-specific tokenisers]].
3. Keep the raw text and the cleaned text side by side. Every cleaning rule is a parameter, and it goes into the record of
   the run.
4. Remove personal data before results are shared. Detect it with [[category:PII detection and scrubbing]], and check the
   detector's output on the sample by hand.

## 3. Extract keywords and entities

1. Start with statistical keyword and keyphrase extraction, which needs no model: term weighting and graph ranking
   are listed under [[category:Keyword and keyphrase extraction]]. [[entry:KeyBERT]] is one embedding-based option.
2. For named entities, use a classic pipeline from [[category:Classic NLP pipelines]] such as [[entry:spaCy]], or a
   zero-shot extractor from [[category:Named-entity and relation extraction]] when the entity types are not fixed.
3. For dates, amounts, codes and identifiers with a fixed format, write rules. Rules are exact and easy to audit; see
   [[category:Rule-based entity extraction: dates, quantities and regex/FST]].
4. Evaluate on a labelled sample of about 100 mentions. Report precision and recall as counts. Check the context of each
   name, because the same string can denote different things.

## 4. Find topics

1. Use a topic model. Classic options are latent Dirichlet allocation and non-negative matrix factorisation on term
   weights, both fast and easy to inspect. Embedding-based options, such as [[entry:BERTopic]], need a sentence encoder
   and a clustering step. See [[category:Topic modelling]].
2. Fix the random seed and record the number of topics. Choose the number by reading the top terms of each topic and
   checking coherence, not by one score alone.
3. Label each topic by reading its top terms and about ten example units. Merge topics that read the same, and split a
   topic that mixes two readings.
4. Add stop words and boilerplate terms only after reading the topics that they dominate.
5. Short texts, such as messages or titles, give topic models too little signal. Pool them by thread, author or day
   before modelling.

## 5. Cluster

1. Choose the representation first: term weights, embeddings or numeric features. Methods are described under
   [[category:Clustering and dimensionality reduction]].
2. Reduce dimension before a density-based clustering method, then cluster. Density methods label poorly connected units as
   noise; report the noise share as a count.
3. Use k-means only when the number of groups is known or is chosen by a stated rule. If the data has no real groups,
   say so rather than forcing k.
4. Read a sample from each cluster. A reader should find one theme per cluster.
5. Check stability. Re-run with other seeds and confirm that the same units stay together.

## 6. Deduplicate

1. Remove exact duplicates first by hashing the normalised text. On tables too large for memory, run the hashing in
   [[category:Dataframe and local analytics engines (pandas, Polars, DuckDB, Apache DataFusion, Ibis)]], and choose an
   engine that streams or spills to disk.
2. For near duplicates in text, use shingling with MinHash and locality-sensitive hashing. The corpus tools in
   [[category:Text corpus deduplication and quality filtering pipelines (datatrove, text-dedup, Data-Juicer)]] implement this,
   and [[entry:datasketch]] provides the building blocks. For whole files, fuzzy and similarity hashes are listed under
   [[category:Fuzzy and similarity hashing]].
3. Choose the similarity threshold on a labelled sample of pairs: about 50 pairs just above the threshold and 50 just
   below. Set it where the merged pairs are nearly all true duplicates.
4. Keep one representative per group, and record every removed unit with the identifier of the one kept.
5. For the same person or organisation appearing across records with different spellings, use record linkage, not text
   deduplication. [[category:Record linkage and entity resolution (Splink, dedupe, recordlinkage)]] covers it, and
   [[entry:Splink]] is one probabilistic option.
6. Use blocking: compare only pairs that share a key, such as a postcode prefix or the first letters of a surname.
   Without blocking, the number of comparisons grows with the square of the records, and the false matches multiply.

## 7. Find associations and sequences

1. For baskets, tag sets or event sets, find frequent itemsets and rules with the methods in
   [[category:Association rule mining and frequent patterns (Apriori, FP-Growth, mlxtend)]].
2. Set minimum support and confidence, then read the lift. A rule with high confidence but lift near one only restates
   common items.
3. Many rules appear by chance when thousands are tested. Confirm the rules on a later period or on a held-out part of
   the data before reporting them.
4. For ordered events, when the question is about the order of steps, use process mining:
   [[category:Process mining (pm4py)]].
5. State in every report that an association is not a cause.

## 8. Validate every pattern type

1. Hand-label a sample for each pattern type: topic labels, cluster coherence, duplicate pairs, extracted entities.
   Report agreement as counts.
2. Compare against a simple baseline: a keyword list, a regular expression, or plain term matching. The chosen method
   must add something the baseline cannot.
3. Test persistence. Split by time or by source, and check that the patterns appear in both parts. A pattern found in
   one period only is a lead, not a finding.
4. Watch for leakage when a mined pattern feeds a later model. A feature mined from all the data and then used to test
   that model inflates its results. Mine inside the training split only.

## 9. Keep the run reproducible

1. Record the corpus version (file hashes or row counts), the cleaning rules, the tokeniser, the model names and their
   versions, the seeds, every threshold and the output counts.
2. Store each output next to the parameters that produced it.
3. Pin the package versions in the project's lock file, since text tools change their defaults between releases.
4. Keep the run in a notebook or script that reruns from the raw corpus. The tools for that are in
   [[category:Notebooks and reproducible report generation (Jupyter, Quarto, Papermill, nbconvert, Pandoc)]]. For many
   parameter settings, log each run with
   [[category:Experiment tracking, model registries and ML pipelines (MLflow, Aim, ClearML, ZenML, Metaflow, Kedro)]].

## Common mistakes

- Reading a topic label into the data. Labels are a human summary of the top terms, not a property of the documents.
- Boilerplate, signatures and template text that form their own topic or cluster. Remove them before modelling.
- Mixed languages in one run. Term statistics for one language mislead for another.
- Deduplication that removes content repeated on purpose, such as legal boilerplate or templates. Keep those as a labelled
  class.
- A similarity threshold tuned on the same pairs that are then reported as the result.
- Missing blocking, which makes the comparisons explode and produces false matches.
- Association rules reported without a held-out check, and read as causes.
- Forcing a number of clusters onto data with no structure.
- Using a neural model before the classic baseline has been measured. It is slower to run and harder to check.

## Answer

Report the question, the unit and the decision. For each step give the method, its parameters and the reason for the
choice. For each pattern type give the sample size, the agreement or precision as counts, and the baseline it was
compared with. Give examples of the patterns themselves, with the source units they came from. State what was checked (the
samples, the persistence split, the baseline) and what was not (the full corpus, other languages, the licence of each
library). Say where the catalog does not cover the need, and give the cheapest next test: a hand-labelled sample of 100
units from the real data, scored by the chosen method and by the baseline.

Draw topic sizes, cluster sizes and duplicate counts with a library from
[[category:Data visualisation and plotting libraries (Matplotlib, seaborn, Plotly, Vega-Altair, Bokeh, Apache ECharts)]],
and check each chart against the table behind it. The report layout is in [[skill:present-findings-and-reports]], and
the checks to run before sign-off are in [references/checklist.md](references/checklist.md).
