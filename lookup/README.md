# Lookup: ask the catalog from an agent

The catalog is not only for reading. This folder turns it into a search tool any agent that speaks [MCP](https://modelcontextprotocol.io) can use.

## Try it

You need [uv](https://docs.astral.sh/uv/). From the root of the repository:

```bash
claude mcp add mlwiki -- uv run "$PWD/lookup/server.py"
```

Opening this folder in Claude Code also offers the server automatically, through `.mcp.json`. Other clients need the same command: `uv run lookup/server.py`.

The server answers at once with keyword and graph search and builds its embeddings in the background (a few minutes of processor time the first time, and a model download; seconds after a catalog change, since only new entries are embedded). Until then its answers say so. Without network access it carries on without them. `uv run lookup/index.py` builds everything in advance.

Then ask something like: *"What can transcribe a meeting and say who spoke, on a CPU, in under 8 GB?"*

Everything it serves is read-only and local: every tool is marked read-only and closed-world, so clients can run them
without asking each time.

**Models and categories**

| Tool | What it answers |
|---|---|
| `find_models` | Which models or methods do this job, with memory, hardware, licence and kind filters (neural model, classic method, tool, ...) |
| `search_library` | One question across entries, categories, guide sections and skills, the best few of each |
| `related_models` | Everything on one entry, plus others in its category, from its maker, and its lineage |
| `model_lineage` | Base model, fine-tunes, quantizations, adapters, merges and successor, from Hugging Face model cards |
| `compare_models` | Two to eight entries side by side, with licence kinds and the hardware all of them run on |
| `whats_new` | Entries released since a month, optionally in one family |
| `find_categories` | Where a whole area stands and what is still missing |
| `category_map` | Every category by family in one reply: where design questions start |
| `category_entries` | One category, a short row per entry |
| `survey_library` | Every category and entry name, page by page, for an exhaustive review |
| `check_coverage` | Which categories still lack a verdict in such a review |
| `catalog_stats` | Counts by family, kind, status, licence kind and year, and how many fields are still blank |

**Planning**

| Tool | What it answers |
|---|---|
| `estimate_memory` | Rough memory to run (any precision, with KV cache) or train (LoRA, QLoRA, full) a model, with its sources |
| `fit_stack` | One pick per job so that the whole stack fits a memory budget, on chosen hardware and licence kinds |
| `check_licences` | Each entry's licence sorted into permissive, copyleft, non-commercial, custom or gated, not applicable, unknown |

**Diagnose, troubleshoot and present**

| Tool | What it answers |
|---|---|
| `list_playbooks` | The playbooks for whole jobs (find anomalies, troubleshoot a computer, find a root cause, present findings, and more), best match first |
| `recommend_stack` | A problem in plain words: the matching playbook's steps in order, each with why, how to check it, and the best catalog tools for it within your memory, hardware and licence limits |
| `troubleshoot` | A computer or service symptom ("slow", "crashing", "no network"): the steps that tell most for that symptom first, with tools for each |
| `plan_report` | What to show, for whom and in what form: chart types for each thing the question asks (change over time, ranking, anomaly...), what to avoid, an outline per audience and tools to build it |

**Guides and skills**

| Tool | What it answers |
|---|---|
| `list_skills`, `get_skill` | The bundled workflow skills; a skill with its catalog links resolved to ids and next calls |
| `read_skill_file` | A reference file inside a skill (paths cannot leave the skill's folder) |
| `read_guide` | A guide's contents, or one chapter with its subsections |

Resources: `skill://{name}`, `mlwiki://guide/{name}`, `mlwiki://category/{id}` and `mlwiki://playbook/{name}`, with
completion of names, ids, data kinds and audiences.
Prompts: `design_pipeline(job)`, `use_skill(name, task)`, `diagnose(problem, data_kind)` and `present_report(question, audience)`.

## Playbooks: the right stack for the data and the question

[playbooks.json](playbooks.json) holds twelve playbooks: find anomalies, diagnose data quality, troubleshoot a computer,
investigate an incident's root cause, explain a metric change, monitor a model in production, debug a model, detect
security threats, find patterns in events, present findings, audit an AI stack, and forecast and plan. Each is a list of
steps, and each step names the catalog categories that do it, why it comes at that point, and how to check it worked.
Steps can be limited to some kinds of data (tabular, time series, logs, traces, metrics, text, images, network, a whole
system...), so the stack for a log file differs from the stack for a table. The troubleshooting playbook also maps
symptoms to the steps that tell most (a crash starts with logs and hardware; slowness with resources and profiling).

`recommend_stack` turns a playbook into tools: for each step it ranks that step's categories' entries by fit to the step,
memory, hardware and licence, prefers the kind of tool the step needs (a packet capture tool, not a model, for reading
traffic), and says which categories the library lacks. Nothing in a playbook comes from a benchmark: the order of steps
follows common practice ([Google SRE monitoring](https://sre.google/sre-book/monitoring-distributed-systems/),
[RED method](https://grafana.com/blog/2018/08/02/the-red-method-how-to-instrument-your-services/),
[blameless postmortems](https://sre.google/sre-book/postmortem-culture/)), and the chart advice follows
[data-to-viz](https://www.data-to-viz.com/) and the [FT Visual Vocabulary](https://ft-interactive.github.io/visual-vocabulary/).
`tools/check_skills.py` checks that every category, skill and step a playbook names exists.

## Skills

[skills/](skills/) holds 32 workflow skills in the Agent Skills format (a folder with a `SKILL.md`), covering choosing
and sizing models, licences, fine-tuning, distillation, datasets, vision, tabular and time-series training, evaluation of
LLMs, RAG, classic models and agents, serving, local and graph RAG, agents, MCP servers, front ends, back ends,
guardrails, MLOps, speech, documents, media generation, edge deployment, anomaly detection, text mining, data profiling,
troubleshooting systems and logs, incident root cause, and presenting findings. Each has a `references/checklist.md`
to tick off before calling the job done, served by `read_skill_file`.

A skill links to the library with markers such as `[[category:Rerankers]]`, `[[entry:Silero VAD]]`,
`[[guide:building-mcp-servers.md#...]]` and `[[skill:build-local-rag]]`. The server resolves them when it serves the
skill, so an agent goes straight from a step to the right `category_entries` or `read_guide` call. The same markers
become graph edges (`skill uses category`).

They were drafted by AI agents from the catalog and the guides, and checked by
[tools/check_skills.py](../tools/check_skills.py), which CI runs through the tests. It fails a skill whose markers
point nowhere, which names a tool the server does not offer, or which contains benchmark claims, install commands,
first-person text or raw HTML; `--links` also loads every URL. The checks make the links and format hold. They do not
make the advice right: read a skill before relying on it, and report what is wrong.

To add a skill: make `lookup/skills/<name>/SKILL.md` with `name`, `description` and `license: CC-BY-4.0` frontmatter,
link it to the catalog with markers, and run `python3 tools/check_skills.py --links`.

## Design questions start from a map

A search returns only what the asker thought to ask for: on ten multi-step questions ([design_questions.json](design_questions.json)),
one search reached 11 of 33 needed steps. So for questions such as *"what should I combine to fact-check documents?"* the server tells
the agent to read the map of all categories once, choose for each step, read those and verify picks on their official pages. The same
steps are offered as the `design_pipeline` prompt. This is an instruction to the agent, not a guarantee. Reading every entry name
(`survey_library`) is kept for when someone asks for it: it is about thirteen times larger than the map.

## How it works, from broad to detailed

1. Everything goes into one SQLite file, built from `data/catalog.json`, the guides in `docs/guides/`, the skills and
   `research/family.json`. No server, no API key. A change to any of them rebuilds it.
2. **A graph** of four kinds of searchable node (entries, categories, guide sections, skills) and some plain ones
   (families, makers, runtimes, licence kinds). The edges come straight from the data, so no language model has to guess
   them:

   | Edge | From | Count today |
   |---|---|---|
   | `in_category`, `in_family`, `made_by`, `runs_on` | catalog fields | about 45,000 |
   | `licence_kind` | the licence text, sorted into six kinds | one per entry |
   | `finetune_of`, `quantized_of`, `adapter_of`, `merge_of`, `superseded_by` | base-model fields of Hugging Face model cards (`research/family.json`) | about 1,800 |
   | `also_in` | the same name listed in two categories | about 2,700 |
   | `mentions` | a guide section naming a category or entry exactly (distinctive names only, so "static" or "legacy" do not count) | about 100 |
   | `uses` | a skill's `[[...]]` markers | a few hundred |

   `python3 lookup/index.py --no-vectors` prints the current counts.
3. **Two ways of matching words**: keyword search, and small local embeddings (bge-small) that match meaning. Guide
   sections and skills are embedded too.
4. **Using the graph**: first find the likely models, then work out which categories fit the question (from their descriptions and from where those models sit), then favor everything in the best three categories.

## What kind of graph RAG is this?

The precise name is **hybrid retrieval with graph expansion over a schema-derived graph**:

| Part | Here |
|---|---|
| Where the graph comes from | Fields already in the data (category, family, maker, hardware), not extracted from prose by a language model |
| How a question enters the graph | Keyword and embedding search find starting entries and categories |
| What the graph adds | Members of the best-fitting categories are pulled in and ranked up, even if they share no words with the question |
| What it returns | Entries; the agent that asked writes the answer |

It differs from the well-known [Microsoft GraphRAG](https://github.com/microsoft/graphrag) approach, which uses a language model to extract entities and relationships from text, groups them into communities and writes summaries of each. This catalog is already structured and each category already has a written summary, so that extraction would add cost without adding facts. The maker, hardware, licence and lineage links are used for lookups, filters and planning tools (`fit_stack`, `model_lineage`, `check_licences`), not in ranking.

## Does the graph help?

Partly. See [RESULTS.md](RESULTS.md), including where it does worse.
