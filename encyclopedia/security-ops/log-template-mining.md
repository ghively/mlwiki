# Log template mining

*Family: [Security & ops](README.md) · 12 entries · maturity: mature · researched 2026-12-02*

Groups millions of raw log lines into a few hundred or thousand message templates (the constant text with the variable bits masked) so new kinds of message stand out.

**Uses:** Daily 'never seen before' log digests; Cutting log volume before indexing or before sending logs to an LLM; Turning free-text logs into structured events for anomaly detection; Finding the noisiest message types in a service

## State of play

The workhorse is still Drain, a no-model fixed-depth prefix tree from 2017, and its maintained streaming port Drain3; Grafana Loki now ships a Drain-based pattern ingester so the idea is built into a mainstream log store. The LogPAI group's Loghub and Loghub-2.0 datasets are the common yardstick, and the logparser toolkit bundles about eighteen older and newer parsers for research and benchmarking, with its own README saying it is far from ready for production. Since 2023 a wave of LLM-assisted parsers (LILAC, LibreLog, DivLog, LogPPT) has appeared; they call an LLM only for templates the cache has not seen, so they are cheap per line but still need an 8B-class model or an API for the first pass. Open problems are over-merging when numbers and IDs are masked badly, templates drifting as software changes, and the fact that the LLM parsers are research code with no licence file. For a home or small-fleet setup nothing beats Drain3 for effort versus result.

## What's still missing

No small open model that parses unseen log formats well without either hand tuning (Drain masks) or an 8B-class LLM; the LLM parsers are research code without licences, and Loghub covers mostly older systems.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [CLP (Compressed Log Processor)](#clp-compressed-log-processor) | tool-app | ? | ? | cpu | Apache-2.0 | active |
| [Drain (original, in logparser)](#drain-original-in-logparser) | classical-method | 0.1 GB | ≤16 GB | cpu | No clear licence detected by GitHub (research code) | maintained |
| [Drain ports (Go, Java, Rust)](#drain-ports-go-java-rust) | library | 50 MB | ≤16 GB | cpu | MIT or MPL-2.0 depending on the port | active |
| [Drain3](#drain3) | library | 0.1 GB | ≤16 GB | cpu | MIT (LICENSE.txt, IBM copyright; GitHub reports NOASSERTION) | maintained |
| [Grok patterns and dissect (Logstash, vjeantet/grok)](#grok-patterns-and-dissect-logstash-vjeantetgrok) | classical-method | 0.1 GB | ≤16 GB | cpu | Apache-2.0 (vjeantet/grok); Logstash is dual-licensed | active |
| [LibreLog](#librelog) | neural-model | 6 GB | ≤16 GB | nvidia, apple, cpu | No licence detected by GitHub (the Llama 3 model has its own licence) | maintained |
| [Loghub and Loghub-2.0 (datasets)](#loghub-and-loghub-20-datasets) | library | ? | ? | cpu | Freely available for research or academic use (see repo; not an open licence) | active |
| [logpare](#logpare) | library | 50 MB | ≤16 GB | cpu | MIT | active |
| [logparser toolkit (AEL, IPLoM, LenMa, Spell, LogMine, Logram, Brain and more)](#logparser-toolkit-ael-iplom-lenma-spell-logmine-logram-brain-and-more) | library | 0.1 GB | ≤16 GB | cpu | No clear licence detected by GitHub (research code) | maintained |
| [LogPPT](#logppt) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [Loki pattern ingester](#loki-pattern-ingester) | tool-app | ? | ? | cpu | AGPL-3.0 (part of Loki) | active |
| [LILAC](#lilac) | neural-model | ? | ? | cpu | No licence detected by GitHub | stale |

## Entries

### CLP (Compressed Log Processor)

**tool-app** · by YScope · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2021-05 · active

- **What it does:** A log management tool that compresses unstructured and JSON logs and lets you search them without decompressing; its compression separates repeating message structure from variable values, which is the template-mining idea applied to storage.
- **Good at:** Keeping very large log archives small while still searchable; has logging-library integrations and web interfaces for searching and viewing.
- **Weak at:** It is a storage and search system, not a drop-in template miner you call from a script; setup needs a database and several services.
- **What people say:** The most-discussed issues are setup problems: a compression failure on an invalid input path, database credential errors and a general 'CLP setup issue' thread; no complaints about the idea itself.
- **Links:** [Repo](https://github.com/y-scope/clp)
- **Discussion:** [1](https://github.com/y-scope/clp/issues/736) · [2](https://github.com/y-scope/clp/issues/191)
- **Popularity:** 1,097 GitHub stars · licence on record: Apache-2.0

### Drain (original, in logparser)

**classical-method** · by LogPAI / CUHK (Pinjia He et al.) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: No clear licence detected by GitHub (research code) · released 2017 · maintained

- **What it does:** The 2017 fixed-depth parse tree algorithm that nearly every later template miner copies; the reference implementation lives in the logparser toolkit.
- **Good at:** Fast and simple, the common baseline every newer parser is compared against.
- **Weak at:** Batch-oriented reference code; the toolkit README says it is far from ready for production use.
- **What people say:** Issues on the logparser repo are mostly people unable to reproduce the published benchmark numbers or running times, and questions about how the tree depth works; the Python 3 port to logparser3 only landed recently.
- **Links:** [Repo](https://github.com/logpai/logparser)
- **Discussion:** [1](https://github.com/logpai/logparser/issues/10) · [2](https://github.com/logpai/logparser/issues/46) · [3](https://github.com/logpai/logparser/issues/43)
- **Popularity:** 2,001 GitHub stars
- **Discussions that name it:** [1](https://github.com/logpai/logparser/issues/34)

### Drain ports (Go, Java, Rust)

**library** · by community · needs about 50 MB of memory (estimate) · runs on cpu · licence: MIT or MPL-2.0 depending on the port · released 2022 · active

- **What it does:** Re-implementations of the Drain algorithm in other languages, such as bric3/drain-java (MPL-2.0), faceair/drain (Go, MIT) and Rust ports of Drain3, for embedding in non-Python log pipelines.
- **Good at:** Dropping template mining into a Go, JVM or Rust service without Python.
- **Weak at:** Small hobby projects with a handful of stars each; feature parity with Drain3 (persistence, masking) varies.
- **Research note (no link, unverified):** They are small single-maintainer projects.
- **Links:** [Repo](https://github.com/bric3/drain-java)
- **Popularity:** 35 GitHub stars · licence on record: MPL-2.0
- **Discussions that name it:** [1](https://github.com/bric3/drain-java/pull/5) · [2](https://github.com/bric3/drain-java/pull/16) · [3](https://github.com/bric3/drain-java/pull/4) · [4](https://github.com/bric3/drain-java/issues/6)

### Drain3

**library** · by IBM (now in the LogPAI org) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT (LICENSE.txt, IBM copyright; GitHub reports NOASSERTION) · released 2020-02 · maintained

- **What it does:** A streaming log template miner based on the Drain algorithm: feed it one line at a time and it learns templates on the fly, with persistence to file, Kafka or Redis and built-in masking of IPs, hex and numbers.
- **Good at:** Online use on a live stream, tiny memory, no training data, no GPU, easy to embed in a Python pipeline.
- **Weak at:** Quality depends on your masking rules; overlapping masks and spaces inside mask values hurt similarity matching; templates can end up all-wildcard when numeric tokens dominate.
- **What people say:** A user parsing about 25 million lines found some templates that were all wildcards with no extractable parameters; a maintainer explained the similarity calculation counts already-masked tokens, pointed to a Jaccard variant as a workaround, and the user later found his own overlapping regexes were part of the cause. Other threads ask about the full_search_strategy option and why earlier-trained messages do not always match afterwards.
- **Links:** [Repo](https://github.com/logpai/Drain3)
- **Discussion:** [1](https://github.com/logpai/Drain3/issues/80) · [2](https://github.com/logpai/Drain3/issues/68) · [3](https://github.com/logpai/Drain3/issues/48)
- **Popularity:** 914 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Drain3 continuously learns on-the-fly and extracts log templates from raw log entries.” [source](https://github.com/logpai/Drain3)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47304598) · [2](https://github.com/logpai/Drain3/pull/52) · [3](https://github.com/logpai/Drain3/pull/21) · [4](https://github.com/logpai/Drain3/pull/67) · [5](https://github.com/logpai/Drain3/pull/20)

### Grok patterns and dissect (Logstash, vjeantet/grok)

**classical-method** · by Elastic / community · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 (vjeantet/grok); Logstash is dual-licensed · released 2010 · active

- **What it does:** Hand-written regex-style patterns that turn known log formats (sshd, postfix, apache) into structured fields; the rule-based opposite of learning templates.
- **Good at:** Exact, predictable parsing of formats you control; huge libraries of ready-made patterns exist.
- **Weak at:** Needs one pattern per message type and breaks when the software changes wording; cannot discover unknown message types.
- **Research note (no link, unverified):** General practice rather than a single project.
- **Links:** [Repo](https://github.com/vjeantet/grok)
- **Popularity:** 323 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/vjeantet/grok/issues/10) · [2](https://github.com/vjeantet/grok/pull/4)

### LibreLog

**neural-model** · by academic (zeyang919) · 8B (Llama 3 8B) params · needs about 6 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: No licence detected by GitHub (the Llama 3 model has its own licence) · released 2024-08 · maintained

- **What it does:** An unsupervised log parser that groups lines first and then uses an open-source LLM (Llama 3 8B) with retrieval of similar examples to write templates, so private logs never leave your machine.
- **Good at:** LLM-quality templates without sending logs to a cloud API; keeps the cost down by calling the LLM per group, not per line.
- **Weak at:** Research code (ICSE 2025 paper) that needs an 8B model; footprint here is an estimate for a 4-bit build.
- **What people say:** One user hit a KeyError in the benchmark settings when running the parsing script, because the 'depth' field was missing. Another asked for the FGA and FTA metrics, which were not reported for the tool.
- **Links:** [Repo](https://github.com/zeyang919/LibreLog) · [Paper](https://arxiv.org/abs/2408.01585)
- **Discussion:** [1](https://github.com/zeyang919/LibreLog/issues/4) · [2](https://github.com/zeyang919/LibreLog/issues/2)
- **Popularity:** 22 GitHub stars

### Loghub and Loghub-2.0 (datasets)

**library** · by LogPAI · memory need unknown · runs on cpu · licence: Freely available for research or academic use (see repo; not an open licence) · released 2016 · active

- **What it does:** The standard collection of real system logs (HDFS, BGL, Hadoop, Spark, OpenStack and more) with annotated templates; Loghub-2.0 adds large annotated sets for parser evaluation.
- **Good at:** Testing or training any parser or anomaly detector on realistic public logs; the repo was still updated this week.
- **Weak at:** Mostly older systems and research-only terms; logs are not sanitised.
- **Research note (no link, unverified):** The repo says more than 450 organisations from industry and academia have downloaded it; it is the common ground of nearly every paper in this category.
- **Links:** [Repo](https://github.com/logpai/loghub)
- **Popularity:** 2,932 GitHub stars
- **Discussions that name it:** [1](https://github.com/logpai/loghub/issues/4) · [2](https://github.com/logpai/loghub/issues/58) · [3](https://github.com/logpai/loghub/issues/50) · [4](https://github.com/logpai/loghub/issues/36) · [5](https://github.com/logpai/loghub/issues/35)

### logpare

**library** · by community · needs about 50 MB of memory (estimate) · runs on cpu · licence: MIT · released 2026-09 · active

- **What it does:** A small new library that uses the Drain algorithm to compress logs semantically so they take far fewer tokens when pasted into an LLM context window.
- **Good at:** Shrinking noisy logs before an LLM looks at them, which is a fast-growing use of template mining.
- **Weak at:** Very new, a handful of stars, no track record.
- **Research note (no link, unverified):** It shows that 'Drain before the LLM' is becoming a pattern, as in the hobby repos that pair Drain with isolation forests.
- **Links:** [Repo](https://github.com/logpare/logpare)
- **Popularity:** 5 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “LogPare uses the Drain algorithm to identify log templates, then outputs a compressed format showing each template once with occurrence counts.” [source](https://github.com/logpare/logpare)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Compress an array of log lines.” [source](https://github.com/logpare/logpare)

### logparser toolkit (AEL, IPLoM, LenMa, Spell, LogMine, Logram, Brain and more)

**library** · by LogPAI · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: No clear licence detected by GitHub (research code) · released 2015 · maintained

- **What it does:** A research toolkit and benchmark harness bundling about eighteen log parsers from SLCT (2003) through Drain, Logram, NuLog, Brain and the LLM-based DivLog, installable as logparser3 from PyPI.
- **Good at:** Comparing several parsing approaches on the same logs; a quick way to try an older algorithm such as Spell or IPLoM.
- **Weak at:** Not meant for production; each parser is a script run against the loghub_2k sample datasets rather than a service.
- **What people say:** Maintainers describe it as research and benchmarking code; users report install and escape-character errors on newer Python versions and difficulty reproducing the published results.
- **Links:** [Repo](https://github.com/logpai/logparser)
- **Discussion:** [1](https://github.com/logpai/logparser/issues/50) · [2](https://github.com/logpai/logparser/issues/84)
- **Popularity:** 2,001 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Logparser provides a machine learning toolkit and benchmarks for automated log parsing, which is a crucial step for structured log analytics.” “By applying logparser, users can automatically extract event templates from unstructured logs and convert raw log messages into a sequence of structured events.” [source](https://github.com/logpai/logparser)
- **Discussions that name it:** [1](https://github.com/logpai/logparser/issues/43) · [2](https://github.com/logpai/logparser/issues/46) · [3](https://github.com/logpai/logparser/issues/34) · [4](https://github.com/logpai/logparser/issues/10)

### LogPPT

**neural-model** · by LogIntelligence · 125M (RoBERTa-base) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2023 · maintained

- **What it does:** Prompt-tunes a small pre-trained RoBERTa with a handful of labelled logs so it can mark which tokens are variables, plus an online cache so repeated lines are parsed instantly.
- **Good at:** Needs only a few dozen labelled examples and a small encoder model, so it runs without any LLM.
- **Weak at:** You must hand-label the few-shot samples and fine-tune per system.
- **What people say:** Users find the workflow unclear: it was not obvious whether the tool runs on raw logs or how to run it on the example log. Setup steps failed with a missing test.json file and a sample-size error on the Hadoop log.
- **Links:** [Repo](https://github.com/LogIntelligence/LogPPT)
- **Discussion:** [1](https://github.com/LogIntelligence/LogPPT/issues/1) · [2](https://github.com/LogIntelligence/LogPPT/issues/13) · [3](https://github.com/LogIntelligence/LogPPT/issues/4) · [4](https://github.com/LogIntelligence/LogPPT/issues/3)
- **Popularity:** 72 GitHub stars · licence on record: Apache-2.0

### Loki pattern ingester

**tool-app** · by Grafana Labs · memory need unknown · runs on cpu · licence: AGPL-3.0 (part of Loki) · released 2024 · active

- **What it does:** A component inside Grafana Loki (the pkg/pattern code includes a drain package) that clusters log lines into patterns as they arrive; enable it with pattern_ingester.enabled and query GET /loki/api/v1/patterns to get each pattern with counts over time.
- **Good at:** Zero extra tooling if you already run Loki; gives pattern counts you can alert on or chart.
- **Weak at:** Only works on logs inside Loki and is not a standalone library; the licence is AGPL so embedding it in other software has strings attached.
- **What people say:** Users trying it hit setup problems: in Simple Scalable (Helm) mode enabling the pattern ingester produced thousands of 'empty ring' errors a minute and a dead patterns tab in Explore Logs until a newer Helm chart was used, and on Loki 3.2 another user got a flood of 'unknown log level' messages from syslog streams.
- **Links:** [Repo](https://github.com/grafana/loki) · [Home](https://grafana.com/docs/loki/latest/reference/loki-http-api/)
- **Discussion:** [1](https://github.com/grafana/loki/issues/13048) · [2](https://github.com/grafana/loki/issues/14213)
- **Popularity:** 29,326 GitHub stars · licence on record: AGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “It does not index the contents of the logs, but rather a set of labels for each log stream.” [source](https://github.com/grafana/loki)

### LILAC

**neural-model** · by LogPAI (CUHK) · n/a (calls an external LLM) params · memory need unknown · runs on cpu · licence: No licence detected by GitHub · released 2023-10 · stale

- **What it does:** An LLM log parser with in-context examples and an adaptive parsing cache so the model is only called for templates the cache has not seen.
- **Good at:** Handles messy formats where Drain over-merges; the cache keeps repeat cost low.
- **Weak at:** The replication package expects an OpenAI-style address and key in a text file; last pushed early 2024 and no licence, so a local-LLM setup is your own work.
- **Research note (no link, unverified):** It is cited as the first practical LLM parser and is the main comparison point for LibreLog.
- **Links:** [Repo](https://github.com/logpai/LILAC) · [Paper](https://arxiv.org/abs/2310.01796)
- **Popularity:** 75 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “LILAC consists of two main components: the ICL-enhanced Parser and the adaptive parsing cache.” [source](https://github.com/logpai/LILAC)

## Where to watch

- github.com/logpai (Drain3, logparser, loghub, LILAC)
- grafana/loki releases (pattern ingester)
- y-scope/clp
- arXiv cs.SE log parsing papers (ICSE, FSE, ISSTA)
- r/devops and r/selfhosted for Loki and Graylog setups
