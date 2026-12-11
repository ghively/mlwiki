# Exploratory data profiling and data-quality reports (ydata-profiling, Sweetviz, D-Tale, Great Expectations, Deepchecks, cleanlab)

*Family: [Time series, tabular & classic ML](README.md) · 6 entries · maturity: mature · researched 2026-12-11*

Tools that scan a dataset and report its shape, distributions, missing values, duplicate rows, correlations and rule violations. They output an interactive HTML report, an in-notebook view, JSON, or a set of pass or fail test results, so a person or a pipeline can see what is wrong with the data before training or analysis.

**Uses:** Profiling a new pandas table to check distributions, missing values and duplicate rows before modelling; Comparing a training set with a test set, or one subgroup with another, in a single HTML report; Writing data-quality rules as tests that fail a pipeline run when a column breaks its expectation; Checking an ML dataset for label errors, outliers and near-duplicates using a model that is already trained; Browsing a DataFrame interactively in a browser from a notebook or terminal session

## State of play

Profiling reports and automated data checks have been established tools for several years, and most of the packages here have releases from 2026. ydata-profiling and Sweetviz generate self-contained HTML reports from a pandas DataFrame, D-Tale gives an interactive browser view of pandas objects, and Great Expectations and Deepchecks are Python packages for checking data against rules and checks. cleanlab is different in kind: it estimates label errors and other dataset problems from a model's predicted probabilities, so it needs a trained model as well as the data. Deepchecks has had no release since December 2024, so its status is stale.

## What's still missing

Most of the profiling tools here work on in-memory pandas DataFrames, so very large datasets need sampling or another engine. The reports describe problems but do not decide which fixes are right, and no single tool here covers profiling, rule testing and label auditing together.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [cleanlab](#cleanlab) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [D-Tale](#d-tale) | library | 0.1 GB | ≤16 GB | cpu | LGPL-2.1 | active |
| [Great Expectations](#great-expectations) | library | 0.2 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Sweetviz](#sweetviz) | library | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [ydata-profiling](#ydata-profiling) | library | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [Deepchecks](#deepchecks) | library | 0.2 GB | ≤16 GB | cpu | AGPL-3.0-or-later | stale |

## Entries

### cleanlab

**library** · by Cleanlab Inc. · not applicable params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2018-11 · active

- **What it does:** Open-source Python library for data-centric AI. Given a dataset and predicted probabilities or feature embeddings from an existing model, it flags likely label errors, outliers, near-duplicates and other data issues in text, image, audio and tabular data, and it reports the flagged items.
- **Good at:** Finding label errors and suspect examples in a labelled dataset when a model has already been trained on it.
- **Weak at:** It needs predicted probabilities or embeddings from a model, so it cannot run on the raw table alone. Its findings are estimates that a person still has to review.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/cleanlab/cleanlab) · [Home](https://docs.cleanlab.ai)
- **Popularity:** 11,766 GitHub stars · licence on record: Apache-2.0

### D-Tale

**library** · by MAN Alpha Technology (Man Group) · not applicable params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: LGPL-2.1 · released 2019-09 · active

- **What it does:** Combines a Flask back-end with a React front-end to open pandas DataFrames, Series and index objects in a browser, so they can be viewed and analysed interactively. It runs from an IPython notebook or a Python or IPython terminal session.
- **Good at:** Interactive browsing and quick analysis of a DataFrame during exploration, without writing plotting code.
- **Weak at:** It works on pandas objects only, and it runs a local web server, so it is less suited to scripted, repeatable reports.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/man-group/dtale) · [Home](https://dtale.readthedocs.io/en/latest/)

### Great Expectations

**library** · by Great Expectations project (repository under the fivetran GitHub organization) · not applicable params · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2017-12 · active

- **What it does:** Python library for describing what a dataset should look like and checking data against those descriptions. Its PyPI summary reads 'Always know what to expect from your data', and its documentation covers the GX Core Python library.
- **Good at:** Turning data-quality rules into checks that can be run again later, for example in a pipeline.
- **Weak at:** Setup needs data sources and the expectations defined by the user, so it takes more work than a one-line profile report.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/fivetran/great_expectations) · [Home](https://docs.greatexpectations.io)

### Sweetviz

**library** · by fbdesignpro (Sweetviz project; author listed on PyPI) · not applicable params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2020-05 · active

- **What it does:** Python library for exploratory data analysis of a pandas DataFrame. It focuses on the target variable and on comparing two datasets, such as training and test data, and it writes a self-contained HTML report or an in-notebook view. It reports missing values, duplicates, frequent values and associations between numeric, categorical and mixed features.
- **Good at:** Side-by-side comparison of two datasets or of a dataset with its target, shown in one HTML file that opens without a server.
- **Weak at:** The project describes its development as ongoing, and the report is fixed once generated, so it is not a monitoring or testing tool.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/fbdesignpro/sweetviz) · [Home](https://pypi.org/project/sweetviz/)

### ydata-profiling

**library** · by YData Labs Inc (PyPI maintainer) · not applicable params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2023-01 · active

- **What it does:** Python package that builds a profile report for a pandas DataFrame. It covers univariate statistics and histograms, multivariate analysis including correlations, missing data and duplicate rows, and an automatic list of alerts for data-quality issues such as high correlation, skewness, constant values and zeros. The output can be an HTML report, JSON or a notebook widget.
- **Good at:** Producing one shareable HTML report for a table with a single call, with alerts that point to likely data problems.
- **Weak at:** Report generation slows down on wide or very large tables, and the package is built around pandas DataFrames rather than streaming data.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/ydataai/ydata-profiling) · [Home](https://docs.profiling.ydata.ai/latest/)

### Deepchecks

**library** · by Deepchecks (PyPI author) · not applicable params · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0-or-later · released 2021-10 · stale

- **What it does:** Python package for validating machine learning models and their data. It provides checks for data integrity, distribution mismatches between training and test data, and model performance. Its documentation describes checks that run during development, before deployment and in production.
- **Good at:** Running checks for data integrity and for distribution mismatches between training and test data.
- **Weak at:** The latest PyPI release is from December 2024, so compatibility with current scikit-learn and pandas versions is not confirmed. The AGPL licence applies to network use as well as distribution, which limits some closed deployments.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/deepchecks/deepchecks) · [Home](https://docs.deepchecks.com)
- **Popularity:** 4,070 GitHub stars

## Where to watch

- <https://docs.profiling.ydata.ai/latest/>
- <https://pypi.org/project/sweetviz/>
- <https://dtale.readthedocs.io/en/latest/>
- <https://docs.greatexpectations.io>
- <https://docs.deepchecks.com>
- <https://docs.cleanlab.ai>
