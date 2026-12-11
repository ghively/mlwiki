# Association rule mining and frequent patterns (Apriori, FP-Growth, mlxtend)

*Family: [Time series, tabular & classic ML](README.md) · 12 entries · maturity: mature · researched 2026-12-02*

Finds items, events or purchases that occur together frequently and turns them into if-then rules with support, confidence and lift.

**Uses:** market-basket analysis; cross-sell and bundle suggestions; co-occurring alarms or log events; sequential pattern mining on click paths; rule-based interpretable classifiers

## State of play

mlxtend's apriori, fpgrowth and association_rules functions on pandas DataFrames are what most Python users run; the cost is memory, and the tracker has several reports of dense blow-ups on large or sparse data (including a low-memory Apriori issue still open). Efficient-Apriori is a lean pure-Python alternative and apyori is stale. R users rely on arules; Java users on SPMF, which lists hundreds of pattern-mining algorithms under GPL-3 with a GUI and command line; Spark MLlib provides FP-Growth and PrefixSpan at cluster scale. Recent work is less about the algorithms and more about pruning the flood of redundant rules; interpretable rule learners such as RuleFit, skope-rules and imodels build on the same ideas for prediction. Memory scales with the number of frequent itemsets, not model size.

## What's still missing

No maintained GPU or out-of-core Apriori/FP-Growth for pandas exists; large sparse market-basket data still needs custom code or Spark.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Apriori, FP-Growth and Eclat (algorithms)](#apriori-fp-growth-and-eclat-algorithms) | classical-method | 0.2 GB | ≤16 GB | cpu | n/a (algorithms) | active |
| [arules (R)](#arules-r) | library | 1 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [Efficient-Apriori](#efficient-apriori) | library | 0.2 GB | ≤16 GB | cpu | MIT | maintained |
| [imodels](#imodels) | library | 0.5 GB | ≤16 GB | cpu | MIT | active |
| [mlxtend (apriori, fpgrowth, association_rules)](#mlxtend-apriori-fpgrowth-association_rules) | library | 1 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [Spark MLlib FP-Growth and PrefixSpan](#spark-mllib-fp-growth-and-prefixspan) | library | 4 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [SPMF](#spmf) | tool-app | 1 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [Weka Apriori and FP-Growth](#weka-apriori-and-fp-growth) | tool-app | 1 GB | ≤16 GB | cpu | GPL-3.0 | maintained |
| [apyori](#apyori) | library | 0.1 GB | ≤16 GB | cpu | MIT | stale |
| [RuleFit](#rulefit) | library | 0.5 GB | ≤16 GB | cpu | MIT | stale |
| [scikit-mine](#scikit-mine) | library | 0.5 GB | ≤16 GB | cpu | BSD-3-Clause | stale |
| [skope-rules](#skope-rules) | library | 0.2 GB | ≤16 GB | cpu | BSD-3-Clause | stale |

## Entries

### Apriori, FP-Growth and Eclat (algorithms)

**classical-method** · by community (Agrawal and Srikant 1994; Han et al. 2000; Zaki 2000) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: n/a (algorithms) · released 1994 · active

- **What it does:** Apriori counts candidate itemsets level by level, FP-Growth compresses transactions into a prefix tree and avoids candidate generation, Eclat uses vertical item-to-transaction lists.
- **Good at:** Exact, deterministic enumeration of frequent itemsets.
- **Weak at:** Rule explosion on low support thresholds; need one-hot data.
- **What people say:** mlxtend users ask for speed-ups when interested in only one consequent (#658) and for Boolean data frames (#620).
- **Links:** [Repo](https://github.com/rasbt/mlxtend)
- **Discussion:** [1](https://github.com/rasbt/mlxtend/issues/658) · [2](https://github.com/rasbt/mlxtend/issues/620)
- **Popularity:** 5,195 GitHub stars

### arules (R)

**library** · by community (Michael Hahsler) · needs about 1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2015 · active

- **What it does:** The standard R package for mining association rules and frequent itemsets (Apriori, Eclat, FP-Growth via extensions), with arulesViz for plots and sparse transaction storage.
- **Good at:** Compact sparse transactions, many interest measures, strong visualisation.
- **Weak at:** R only.
- **What people say:** A contributor used arules to mine generator itemsets and submitted a fork with changes for that.
- **Links:** [Repo](https://github.com/mhahsler/arules)
- **Discussion:** [1](https://github.com/mhahsler/arules/pull/70)
- **Popularity:** 196 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/mhahsler/arules/issues/16) · [2](https://github.com/mhahsler/arules/issues/60)

### Efficient-Apriori

**library** · by community (Tommy Odland) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2018 · maintained

- **What it does:** A pure-Python Apriori implementation working on lists of transactions, without pandas.
- **Good at:** Quick and dependency-free for small to mid-size data.
- **Weak at:** Apriori is slower than FP-Growth on dense data.
- **What people say:** Slow runs are the main complaint: runs on modest tabular files have taken hours, and a KeyError can be raised while generating rules from itemsets.
- **Links:** [Repo](https://github.com/tommyod/Efficient-Apriori)
- **Discussion:** [1](https://github.com/tommyod/Efficient-Apriori/issues/30) · [2](https://github.com/tommyod/Efficient-Apriori/issues/4)
- **Popularity:** 349 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/tommyod/Efficient-Apriori/pull/58) · [2](https://github.com/tommyod/Efficient-Apriori/issues/7)

### imodels

**library** · by community (Chandan Singh, UC Berkeley) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released 2019 · active

- **What it does:** A scikit-learn-compatible collection of interpretable models including rule lists, RuleFit, Bayesian rule lists, optimal trees and greedy sparse models.
- **Good at:** Concise, transparent predictors for high-stakes tabular data.
- **Weak at:** Accuracy trails boosted trees on hard problems.
- **What people say:** One user who had tried a successor of FIGS, an interpretable tree model in this family, found the theory elegant but the benchmarking incomplete, with a gap between theory and practice.
- **Links:** [Repo](https://github.com/csinva/imodels)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42054686)
- **Popularity:** 1,630 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Python package for concise, transparent, and accurate predictive modeling.” [source](https://github.com/csinva/imodels)
- **Discussions that name it:** [1](https://github.com/csinva/imodels/pull/154) · [2](https://github.com/csinva/imodels/pull/134) · [3](https://github.com/csinva/imodels/issues/89) · [4](https://github.com/csinva/imodels/pull/49)

### mlxtend (apriori, fpgrowth, association_rules)

**library** · by community (Sebastian Raschka) · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2014 · active

- **What it does:** Machine learning extensions for Python including frequent_patterns: Apriori, FP-Growth, FP-Max and rule generation on one-hot pandas DataFrames.
- **Good at:** A friendly way to mine itemsets and rules in a notebook with pandas.
- **Weak at:** Memory heavy on large or sparse data; the low-memory Apriori still materialises large dense blocks.
- **What people say:** Users report 'Association rules blows up memory and fails' (#837), ask for out-of-core processing (#298), and a bug on low-memory Apriori materialising dense blocks from sparse input (#1308).
- **Links:** [Repo](https://github.com/rasbt/mlxtend)
- **Discussion:** [1](https://github.com/rasbt/mlxtend/issues/837) · [2](https://github.com/rasbt/mlxtend/issues/298) · [3](https://github.com/rasbt/mlxtend/issues/1308)
- **Popularity:** 5,195 GitHub stars

### Spark MLlib FP-Growth and PrefixSpan

**library** · by Apache Software Foundation · needs about 4 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2015 · active

- **What it does:** Distributed FP-Growth for frequent itemsets and association rules and PrefixSpan for sequential patterns.
- **Good at:** Mining very large transaction sets in a cluster.
- **Weak at:** Overkill for small data; fewer interest measures.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/apache/spark)
- **Popularity:** 44,711 GitHub stars · licence on record: Apache-2.0

### SPMF

**tool-app** · by community (Philippe Fournier-Viger) · needs about 1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2009 · active

- **What it does:** An open-source Java data-mining library and GUI with 374 algorithms for itemset, association rule, sequential pattern, high-utility and graph mining, also usable from Python, R and C#.
- **Good at:** Widest algorithm catalogue, including sequential rules and high-utility mining that others lack.
- **Weak at:** Java-first workflow with text-file input; GPL.
- **Research note (no link, unverified):** Its homepage reported v2.69 released 22 November 2026, which shows it is actively maintained. (From the project site.).
- **Links:** [Home](https://www.philippe-fournier-viger.com/spmf/)

### Weka Apriori and FP-Growth

**tool-app** · by University of Waikato · needs about 1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 1999 · maintained

- **What it does:** Association rule miners inside the Weka workbench with a click-through interface.
- **Good at:** Exploring rules interactively without code.
- **Weak at:** Whole data in memory; discrete attributes only.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://ml.cms.waikato.ac.nz/weka/)

### apyori

**library** · by community · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2016 · stale

- **What it does:** A simple Apriori implementation in one Python file.
- **Good at:** Short tutorials and quick demos.
- **Weak at:** No updates since 2021; slow on realistic data.
- **Research note (no link, unverified):** Common in older market-basket tutorials. (General view.).
- **Links:** [Repo](https://github.com/ymoch/apyori)
- **Popularity:** 256 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/ymoch/apyori/issues/32) · [2](https://github.com/ymoch/apyori/pull/34)

### RuleFit

**library** · by community (Christoph Molnar) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released 2015 · stale

- **What it does:** Extracts rules from tree ensembles and fits a sparse linear model over them for an interpretable predictor.
- **Good at:** Readable if-then rules with competitive accuracy.
- **Weak at:** No pushes since 2023.
- **What people say:** Users ask how to read the rules and linear terms that RuleFit outputs for a binary classifier, and how to get per-rule interpretations and variable importance from the H2O implementation.
- **Links:** [Repo](https://github.com/christophM/rulefit)
- **Discussion:** [1](https://stackoverflow.com/questions/75089762) · [2](https://stackoverflow.com/questions/79557805)
- **Popularity:** 445 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/christophM/rulefit/pull/15) · [2](https://github.com/christophM/rulefit/pull/36) · [3](https://github.com/christophM/rulefit/pull/51) · [4](https://github.com/christophM/rulefit/issues/19)

### scikit-mine

**library** · by community · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2020 · stale

- **What it does:** A scikit-learn-style pattern-mining library with SLIM and other pattern-set miners that return small, non-redundant pattern sets.
- **Good at:** Compact summaries of frequent patterns.
- **Weak at:** No pushes since mid-2023.
- **Links:** [Repo](https://github.com/scikit-mine/scikit-mine)
- **Popularity:** 77 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/scikit-mine/scikit-mine/issues/27) · [2](https://github.com/scikit-mine/scikit-mine/pull/109) · [3](https://github.com/scikit-mine/scikit-mine/pull/90) · [4](https://github.com/scikit-mine/scikit-mine/issues/84) · [5](https://github.com/scikit-mine/scikit-mine/issues/36)

### skope-rules

**library** · by community (scikit-learn-contrib) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2018 · stale

- **What it does:** Learns logical rules from tree ensembles for a target class with precision and recall thresholds.
- **Good at:** Short rule sets for flagging cases.
- **Weak at:** No updates since early 2024.
- **What people say:** Users report import failures after pip install, including a missing six module and a collections.Iterable error on newer Python versions.
- **Links:** [Repo](https://github.com/scikit-learn-contrib/skope-rules)
- **Discussion:** [1](https://stackoverflow.com/questions/64106195) · [2](https://stackoverflow.com/questions/78334089)
- **Popularity:** 665 GitHub stars
- **Discussions that name it:** [1](https://github.com/scikit-learn-contrib/skope-rules/issues/18) · [2](https://github.com/scikit-learn-contrib/skope-rules/issues/21) · [3](https://github.com/scikit-learn-contrib/skope-rules/issues/41) · [4](https://github.com/scikit-learn-contrib/skope-rules/pull/24)

## Where to watch

- rasbt/mlxtend issues
- SPMF release notes
- arules on CRAN
- r/datascience
- r/MachineLearning
