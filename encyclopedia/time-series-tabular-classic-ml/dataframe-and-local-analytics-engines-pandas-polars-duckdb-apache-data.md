# Dataframe and local analytics engines (pandas, Polars, DuckDB, Apache DataFusion, Ibis)

*Family: [Time series, tabular & classic ML](README.md) · 6 entries · maturity: mature · researched 2026-12-11*

Libraries and embedded engines that load, query, join and aggregate tabular data on one machine. They are the first step of most data investigations: reading files, checking columns and types, filtering, grouping and building summaries before any modelling.

**Uses:** Loading CSV, JSON and Parquet files and checking column types, nulls and row counts before analysis; Joining and aggregating tables of several gigabytes on a laptop or workstation; Running SQL over local files without starting a database server; Building one analysis that can move between a local engine and a warehouse backend; Passing tables between tools without copying them, as a shared columnar memory layer

## State of play

Tabular analysis on one machine has several established options that share a columnar memory format. pandas, first released in 2009, is the long-standing dataframe library, and its 3.x line is the current major series. Polars, DuckDB and DataFusion were first released later, and their latest PyPI releases are dated between October and November 2026. Ibis is a portable layer over several of these engines and was last released in February 2026. Apache Arrow provides the columnar format that these engines can share.

## What's still missing

The entries do not share one API or one set of semantics, so an operation written for one engine has to be checked on another. Out-of-core execution is documented for some entries but not as a feature of pandas. Cluster-scale execution across machines is outside this category.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Apache Arrow (pyarrow)](#apache-arrow-pyarrow) | library | 0.2 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Apache DataFusion (Python bindings)](#apache-datafusion-python-bindings) | library | 0.2 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [DuckDB](#duckdb) | library | 0.2 GB | ≤16 GB | cpu | MIT | active |
| [Ibis](#ibis) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [pandas](#pandas) | library | 0.2 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [Polars](#polars) | library | 0.2 GB | ≤16 GB | cpu | MIT | active |

## Entries

### Apache Arrow (pyarrow)

**library** · by Apache Software Foundation (Apache Arrow project) · not applicable params · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2017-03 · active

- **What it does:** Python bindings for Apache Arrow, a language-independent columnar memory format with libraries in many languages. It provides in-memory columnar tables and arrays, supports zero-copy reads, and is used as the basis for many analytic engines. Arrow's libraries implement the format and provide building blocks for analytics.
- **Good at:** Moving columnar tables between Python and other Arrow-based tools without a serialisation step, and giving several engines in this category a shared in-memory layout.
- **Weak at:** The official site describes Arrow as a format and a set of libraries that analytic engines are built on, rather than a query tool with its own SQL or dataframe interface, so it is usually used through an engine.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/apache/arrow) · [Home](https://arrow.apache.org/docs/python/)

### Apache DataFusion (Python bindings)

**library** · by Apache Software Foundation (Apache DataFusion project) · not applicable params · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2020-11 · active

- **What it does:** Python bindings for Apache DataFusion, an extensible query engine written in Rust that uses Apache Arrow as its in-memory format. It builds query plans through SQL or a DataFrame API over in-memory data, Parquet or CSV files, runs them on multiple threads and returns the results to Python. It also supports user-defined functions and aggregates.
- **Good at:** Running SQL and DataFrame queries over Parquet and CSV files from Python on a Rust execution engine, with zero-copy exchange of data between Python and the engine, as the official page describes.
- **Weak at:** The official page says user-defined functions and aggregates lock Python's global interpreter lock while they run, which limits the multi-thread benefit for those operations. The Python package wraps a separate Rust project, so its features follow the core engine.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/apache/datafusion-python) · [Home](https://datafusion.apache.org/python/)

### DuckDB

**library** · by DuckDB Foundation · not applicable params · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2019-05 · active

- **What it does:** Embedded analytical SQL database management system that runs inside the host process, with a PostgreSQL-inspired SQL dialect. It reads and writes CSV, JSON and Parquet, and lists Iceberg among supported formats, locally or in object storage. The official site lists official APIs for all major programming languages.
- **Good at:** Querying local files and tables with SQL on one machine without running a separate server, including joins and aggregations over Parquet and CSV. The official documentation says it is designed for analytical query workloads.
- **Weak at:** The official documentation positions it for analytical query workloads, not as a transactional row store for many small concurrent writes. Its Python API is one of several language clients, so SQL semantics are the common reference rather than a dataframe API.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/duckdb/duckdb) · [Home](https://duckdb.org/docs/stable/clients/python/overview)

### Ibis

**library** · by Ibis project (ibis-project) · not applicable params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2015-07 · maintained

- **What it does:** Portable Python dataframe library: one dataframe API that compiles to many backends. The official site lists more than 20 backends, names embedded DuckDB as the default local engine, and also offers Polars and DataFusion for local dataframes. It can compose SQL and Python dataframe code in one workflow.
- **Good at:** Writing one analysis that runs locally on embedded DuckDB and can then run against another backend through the same expression API, with the official site describing a change of one line to switch.
- **Weak at:** Results and performance depend on the chosen backend, so an analysis needs checking on each engine it runs on. Its latest PyPI release, 12.0.0, is dated February 2026, which is older than the latest releases of the other entries in this category.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/ibis-project/ibis) · [Home](https://ibis-project.org/)

### pandas

**library** · by pandas development team (began at AQR Capital Management, NumFOCUS sponsored project) · not applicable params · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2009-12 · active

- **What it does:** Python library for labelled tabular data. Its two core structures are the Series (one dimension) and the DataFrame (two dimensions), used to load, reshape, clean, join, group and summarise tables and time series. The official overview says it is suited to tabular data with columns of mixed types, such as an SQL table or spreadsheet.
- **Good at:** Interactive exploration of tables that fit in memory, and wide compatibility with plotting, statistics and machine learning libraries that accept DataFrames. The official overview also covers ordered and unordered time series and labelled matrix data.
- **Weak at:** The official overview describes labelled in-memory data structures and does not list out-of-core processing among its features, so tables larger than memory need chunked reading or one of the other engines in this category.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/pandas-dev/pandas) · [Home](https://pandas.pydata.org/docs/)

### Polars

**library** · by Polars project (pola-rs) · not applicable params · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2021-03 · active

- **What it does:** DataFrame library with a Rust core and bindings for Python, R and NodeJS, with an SQL interface. It offers a lazy API that plans a whole query before running it, and a streaming API that processes data without requiring all of it in memory at the same time. The official site describes first-class I/O for local files, cloud storage and databases.
- **Good at:** Transforming large single-machine tables with a lazy query plan, and running the same query through the streaming API when the data does not fit in memory.
- **Weak at:** Its API is not the pandas API, and the user guide has a separate migration section for code that moves from pandas. The official site presents it as a compute engine for Python and SQL, not as a database.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/pola-rs/polars) · [Home](https://docs.pola.rs/)

## Where to watch

- <https://pandas.pydata.org/docs/whatsnew/index.html>
- <https://docs.pola.rs/releases/changelog/>
- <https://duckdb.org/news/>
- <https://datafusion.apache.org/python/>
- <https://ibis-project.org/release_notes>
- <https://arrow.apache.org/blog/>
