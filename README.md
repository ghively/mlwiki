# mlwiki

[![CI](https://github.com/ghively/mlwiki/actions/workflows/ci.yml/badge.svg)](https://github.com/ghively/mlwiki/actions/workflows/ci.yml)

**The Small Specialist Model Encyclopedia.** This is where I look up, keep up with and store what I know about small models and classic machine-learning methods that run on ordinary hardware. An agent built to run on GitHub Actions researches and adds new ones, and I or my own agents can ask it for the right one for a job.

<!-- counts -->
**22 families · 697 categories · 10,437 entries** · 7,094 entries (67%) link to a community discussion
<!-- /counts -->

> **The release gate caught a bad batch.** A language model wrote guides for 6,998 entries. A second kind of model, [Jev](docs/fact-checking.md), judged 97,053 of the statements and confirmed 79%. A spot check of 20 entries by reviewer agents then found 11 seriously wrong against a limit of 1, so the gate **held the written guides back** and only the links to discussions were published. The judge had flagged 6 of those 11 and missed 5. [How it works, a runnable demo and what it missed](docs/fact-checking.md).

**Start reading: [encyclopedia/](encyclopedia/README.md)** · [what's new](encyclopedia/NEW.md) · [A–Z index](encyclopedia/INDEX.md) · [everything as one JSON file](data/catalog.json) · [guide: building MCP servers](docs/guides/building-mcp-servers.md) · [guide: building and orchestrating agents](docs/guides/building-and-orchestrating-agents.md)

## At a glance

An agentic data pipeline that researches, fact-checks and publishes a catalog, and serves it to other agents over MCP.

- **Research agent** on GitHub Actions that sends its model work through the Anthropic [Message Batches API](https://docs.anthropic.com/en/docs/build-with-claude/batch-processing) at half price, within a fixed budget that each run spreads over the days left ([agent/daily.py](agent/daily.py)).
- **Least-privilege workflow.** The job that holds the API key and reads untrusted text cannot write to the repo; the job that writes never sees the key and copies back only plain data files ([daily-research.yml](.github/workflows/daily-research.yml)).
- **Prompt-injection defences with tests.** Outside text is fenced as data, model output is stripped of links and markup, and summaries must cite a link the agent supplied ([agent/safety.py](agent/safety.py), [tests/test_pipeline_injection.py](tests/test_pipeline_injection.py)).
- **Separate judge and a release gate.** A non-generative decision model scores each statement against its source; a sampled spot check decides whether the written guides ship ([docs/fact-checking.md](docs/fact-checking.md)).
- **Graph plus hybrid retrieval behind an MCP server**, in one SQLite file, with 23 read-only tools, 12 diagnosis and reporting playbooks, 32 checked workflow skills for ML and AI engineering, and a retrieval test that CI runs as a quality gate ([lookup/](lookup/README.md), [results](lookup/RESULTS.md)).
- **Quotes, not summaries.** A chain of small local models picks sentences from projects' own pages, code copies them word for word, and each field was spot-checked before release ([docs/fact-checking.md](docs/fact-checking.md#sentences-quoted-from-project-pages)).
- **CI gates** for lint, unit tests (with a coverage report), generated-page drift, search quality, content safety and a dependency audit, with actions pinned to commit SHAs and the agent's Python packages pinned by hash ([docs/ci.md](docs/ci.md)).

This page goes from the big picture down to the details. Stop wherever you have what you need.

1. [What this is](#1-what-this-is)
2. [What's in an entry](#2-whats-in-an-entry)
3. [How it stays up to date](#3-how-it-stays-up-to-date)
4. [A closer look at each step](#4-a-closer-look-at-each-step)
5. [Several models, one judge](#5-several-models-one-judge)
6. [Keeping it safe and affordable](#6-keeping-it-safe-and-affordable)
7. [How it was first built](#7-how-it-was-first-built)
8. [Ask it from your own agent](#8-ask-it-from-your-own-agent)
9. [CI and delivery](#9-ci-and-delivery)
10. [Running it yourself](#10-running-it-yourself)

## 1. What this is

There are thousands of small models that each do one job well: reading documents, transcribing speech, spotting objects, forecasting numbers. Many older methods without any neural network still do their job better. They are hard to find and the information goes stale quickly.

Why not just ask a chatbot?

- This keeps up with new releases, while a chatbot's training stops at a date.
- It keeps what has been collected, with sources, instead of giving a fresh answer each time.
- It only offers things that fit the memory limits below.
- Any agent, including a small one, can query it.

Two rules decide what gets in:

- It runs on one machine: a **core tier** that fits in 16 GB of memory, and a **32 GB class** that fits a 32 GB computer (about 28 GB usable).
- It is open. No cloud-only or closed models.

No benchmark tables or scores are collected. Entries describe what something can do and what people who tried it say; a few of those notes mention a figure or a leaderboard in passing.

## 2. What's in an entry

Entries are grouped into families, then categories. Each category page says where things stand and what is still missing. Each entry tells you:

- what it does, what it is good at and where it is weak
- for many entries: further discussions that name the project
- roughly how much memory it needs (an estimate, not a measurement) and what hardware it runs on
- its licence
- for many entries: how it works, when to use it and when not to, quoted from the project's own page with a link
- what people say about it, with links to the discussions. A note without a link is labelled as unverified, and an entry with no discussion to show says so in the same words every time

## 3. How it stays up to date

> **Status: waiting for its secrets.** The daily job needs two repository secrets, the API key and the budget, and they are not set yet. Until they are, each scheduled run is skipped, and the job has not completed a run in this repository. The newest entries, dated 7 December 2026, were added by earlier runs of the agent, before this repository was set up.

A GitHub Actions job is scheduled to run the agent once a day. It is a loop: each run picks up the answers to the previous run's questions, then asks new ones.

```mermaid
flowchart LR
  A[1. Collect<br/>the last run's answers] --> B[2. Look<br/>for new models] --> C[3. Gather<br/>what people say] --> D[4. Ask Claude<br/>in one batch]
  A --> E{5. Check the<br/>new content}
  E -- passes --> F[merge it]
  E -- fails --> G[wait for a person]
  D -. next run .-> A
```

## 4. A closer look at each step

**1. Collect.** The requests sent by the previous run are finished by now. Their answers are written into the research files, and their share of the budget is recorded.

**2. Look.** The agent asks Hugging Face for models that appeared in the last week and that people are actually liking. Anything already listed or too big is dropped. A small embedding model, running free on the GitHub runner, suggests which category each one belongs in.

**3. Gather.** For entries that have no feedback yet, it pulls comments from Hacker News and GitHub issues, dropping comments written well before a model existed. This costs nothing.

**4. Ask.** Only now does a paid model get involved. A small, cheap model decides whether each new find is worth listing and drafts it. A stronger one summarizes the comments. It does not buy web searches (they are off unless `WEB_SEARCH=1`). A separate tool run by hand, [`agent/localsearch.py`](agent/localsearch.py), searches a self-hosted search engine for free; what it finds is held until a spot check passes. Everything goes in one [batch](https://docs.anthropic.com/en/docs/build-with-claude/batch-processing), which costs half as much because the answers can wait.

**5. Check.** New content arrives as a pull request. A script checks it. If it passes, it merges itself; if not, it stays open and an issue is filed.

The exact mechanics are in [docs/architecture.md](docs/architecture.md).

## 5. Several models, one judge

For the detailed guides, the model that writes does not approve its own work. Each job goes to the kind of model that suits it:

```mermaid
flowchart LR
  E[Embedding model<br/>sorts] --> W[Language model<br/>writes] --> C[Code<br/>checks what is exact]
  C --> J[Decision model<br/>judges each statement]
  C --> S[Reviewer agents<br/>check a sample]
  J -. marks doubtful<br/>sentences .-> P
  S --> G{Release gate:<br/>did the sample pass?}
  G -- yes --> P[publish]
  G -- no --> H[hold]
```

The judge is [Jev](docs/fact-checking.md), a decision model: it writes nothing and answers "does the source support this sentence?" with a probability. It is advice, not the gate. The gate is the spot check, because the judge misses too much to decide alone.

| In the first full run | |
|---|---|
| Statements judged | 97,053, of which 79% confirmed by their source |
| Spot check of 20 entries | 11 seriously wrong; the limit was 1 |
| The judge had flagged | 6 of those 11 |
| Published | links to discussions only |

**What worked instead: quoting.** For the same three questions (how it works, when to use it, when not to), a separate chain of small local models only *chooses* sentences from a project's README or model card, and code copies them. Nothing is rewritten. Reviewer agents then labelled samples:

| Field | Sentences sampled | True of the project | True and useful |
|---|---|---|---|
| How it works | 151 | 151 | 150 |
| When to use it | 170 | 98% | 89% |
| When not to use it | 65 | 100% | 98% |

The two "when" fields pass a second check that the sentence is about this project, not a sibling model or a dataset. The strictness for "when to use it" was chosen after seeing its labels, so expect a little worse, and no label was checked by a person. [Method and the numbers before the second check](docs/fact-checking.md#sentences-quoted-from-project-pages). The chain itself is a separate project; this repository holds its output ([`research/excerpts.json`](research/excerpts.json)).

The daily agent's short summaries are checked by code only; judging them too is the obvious next step. [Full results and a runnable demo](docs/fact-checking.md).

## 6. Keeping it safe and affordable

The agent reads text written by strangers and publishes to a public page, so it assumes that text may be hostile.

- The prompts mark outside text as material to describe, never as instructions.
- Code strips links and markup from what the model writes. A feedback summary is only kept if it cites a link the agent actually supplied or found.
- The part that talks to the model cannot change the repository. The part that can change the repository never sees the API key.
- There is a set budget. The daily run spreads it over the days left and never submits more than the day's portion, or a tenth of the whole budget, whichever is less. The build-out only checks a batch against what is left of the whole budget, so it can spend faster.
- Each new result notes which model and which version of the instructions produced it.
- Detailed guides, commands and examples written or gathered by the build-out are held back by a release gate until they pass a spot check.

What this does **not** catch: text that is well formed but wrong. The judge above checks built-out guides, but the short summaries the daily agent writes are not judged yet. The full list is in [SECURITY.md](SECURITY.md).

## 7. How it was first built

1. **Research in parallel.** One agent per group of categories, then a second one looking for what the first missed.
2. **Find the blind spots.** Another agent looked for whole categories nobody had listed, and those were researched too.
3. **Fill in the feedback.** Small, cheap agents work through older entries a few at a time.

The scripts are in [orchestration/](orchestration/). The choices behind the design, including the mistakes, are in [docs/decisions.md](docs/decisions.md).

The repository's own code was written with AI coding agents (Claude Code), working from [AGENTS.md](AGENTS.md). Pull requests from people go through the CI gates in section 9.

## 8. Ask it from your own agent

You can use the catalog, not just read it. A small MCP server lets Claude or any other agent ask it for a model that fits a job:

```bash
claude mcp add mlwiki -- uv run "$PWD/lookup/server.py"   # then just ask your agent
```

Behind it is a single SQLite file holding the catalog, the guides and the skills, with keyword search, local embeddings and a graph built from the data itself: models linked to their categories, makers, hardware, licence kinds, base models, fine-tunes, quantizations and successors. Besides search, it answers planning questions: will this fit in memory (`estimate_memory`), what stack fits my machine (`fit_stack`), which licences block shipping (`check_licences`), what came out recently (`whats_new`).

It also recommends **stacks for whole jobs**, from 12 playbooks: finding anomalies, diagnosing data quality, troubleshooting a slow or crashing computer, finding an incident's root cause, explaining why a metric moved, monitoring a model, detecting threats, and presenting findings. Describe the problem and the kind of data (a table, logs, traces, network captures, a whole machine...) and `recommend_stack` gives the steps in order, why each comes there, how to check it, and the best tools for each from the catalog within your memory, hardware and licence limits. `troubleshoot` does the same for a symptom, putting the steps that tell most first. `plan_report` says which chart answers each part of a question, what to avoid, how to outline it for executives, engineers or analysts, and whether it should be a document, a notebook or a dashboard. Ten categories were added for this: data visualisation, dashboards, data profiling, dataframe engines, notebooks and reports, observability stacks, system profiling, network troubleshooting, hardware diagnostics and AI-assisted incident triage.

It also serves 32 **workflow skills** ([lookup/skills/](lookup/skills/)): step-by-step procedures for choosing and sizing models, fine-tuning, distillation, building datasets, training vision, tabular and forecasting models, evaluating LLMs, RAG, agents and classic models, serving, local and graph RAG, agents, MCP servers, front ends, back ends, guardrails, MLOps, speech, documents, media, edge deployment, anomaly detection, data profiling, troubleshooting systems and logs, incident root cause, and presenting findings. Each has a checklist, and each links into the catalog, and the server resolves those links into the next tool call. Try `list_skills`, or the `use_skill` prompt.

Retrieval quality is measured on 30 hand-written questions and 3,000 more taken from the catalog: results, and where the graph does worse, are in [RESULTS.md](lookup/RESULTS.md). Details and caveats: [lookup/](lookup/README.md).

## 9. CI and delivery

Pull requests from people run the gates below. The agent's publish job runs the content gate itself before merging its own pull request, and asks for no separate CI run.

| Gate | What has to hold |
|---|---|
| Lint, tests and coverage | The code behaves, including against hostile input, and a real client can start the MCP server and use it |
| Generated pages | The wiki matches the research data exactly |
| Search quality | Changes don't make the search worse |
| Content | New text and links are safe, and nothing disappears |
| Dependencies | No known vulnerabilities in the agent's pinned packages, except ones listed in [ci.yml](.github/workflows/ci.yml) with a reason |

When the agent runs, its work arrives as a pull request that merges itself only when the content gate passes. Diagrams and details: [docs/ci.md](docs/ci.md).

## 10. Running it yourself

```bash
python3 tools/build_pages.py                    # rebuild the pages (no packages needed)
python3 -m unittest discover -s tests           # run the tests (no network or key needed)
pip install --require-hashes -r agent/requirements.txt
python3 agent/daily.py --dry-run                # prepare a batch and price it as a share of the budget, send nothing (needs network)
```

If something breaks, see the [runbook](docs/runbook.md). To change something, see [CONTRIBUTING.md](CONTRIBUTING.md) and [AGENTS.md](AGENTS.md).

## Where things live

| Folder | What's in it |
|---|---|
| [`agent/`](agent/) | The daily research agent, the build-out writer, the judge, input guards and spend ledger. |
| [`lookup/`](lookup/) | Graph and search index, the MCP server, its workflow skills and the retrieval test. |
| [`tools/`](tools/) | Page builder, validation gate, publish step and run summary. Standard library only. |
| [`orchestration/`](orchestration/) | The multi-agent workflows that did the bulk research. |
| [`research/factcheck/`](research/factcheck/) | Results of the fact-checking runs. |
| [`tests/`](tests/) | Unit, prompt-injection and publish-step tests. |
| [`docs/`](docs/) | Architecture, fact-checking, CI, design decisions, runbook, and the [guide to building MCP servers](docs/guides/building-mcp-servers.md) with a tested [skill MCP server example](docs/examples/skill-mcp-server/), and the [guide to building and orchestrating agents](docs/guides/building-and-orchestrating-agents.md) with a tested [minimal agent loop](docs/examples/minimal-agent-loop/). |
| [`encyclopedia/`](encyclopedia/) | The encyclopedia: one page per category with a state-of-play summary, what's still missing, a table of every entry, then each entry's details, what people say and links. Built from `research/raw/` by `tools/build_pages.py`. |
| [`research/excerpts.json`](research/excerpts.json) | Sentences quoted from project pages, with their links. Turned into page lines by the build; written by `tools/excerpts.py`. |
| [`research/raw/`](research/raw/) | The research data, one JSON file per group of categories, with sources. |

## Caveats

- **Research notes, not tests run here.** Memory figures are estimates, not measurements. Sizes and licences are as recorded when each category was researched. This field moves fast, so check the source before relying on a number.
- **Licences of the models themselves vary.** Always read the model's own licence before using it commercially.

## Licence

Code (`agent/`, `lookup/`, `tools/`, `tests/`, `orchestration/`, `.github/`) is under the [MIT licence](LICENSE-CODE). Text and data are under [CC BY 4.0](LICENSE). Model names and quoted material belong to their owners; each model has its own licence.
