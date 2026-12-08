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

| Tool | What it answers |
|---|---|
| `find_models` | Which models or methods do this job, with memory, hardware and licence filters |
| `related_models` | Everything on one entry, plus others in its category and from its maker |
| `find_categories` | Where a whole area stands and what is still missing |
| `category_map` | Every category by family in one reply: where design questions start |
| `category_entries` | One category, a short row per entry |
| `survey_library` | Every category and entry name, page by page, for an exhaustive review |
| `check_coverage` | Which categories still lack a verdict in such a review |

## Design questions start from a map

A search returns only what the asker thought to ask for: on ten multi-step questions ([design_questions.json](design_questions.json)),
one search reached 11 of 33 needed steps. So for questions such as *"what should I combine to fact-check documents?"* the server tells
the agent to read the map of all categories once, choose for each step, read those and verify picks on their official pages. The same
steps are offered as the `design_pipeline` prompt. This is an instruction to the agent, not a guarantee. Reading every entry name
(`survey_library`) is kept for when someone asks for it: it is about thirteen times larger than the map.

## How it works, from broad to detailed

1. Everything goes into one SQLite file, built from `data/catalog.json`. No server, no API key.
2. **A graph**: each model is linked to its category, maker and the hardware it runs on, and each category to its family. The links come straight from the data, so no language model has to guess them.
3. **Two ways of matching words**: keyword search, and small local embeddings (bge-small) that match meaning.
4. **Using the graph**: first find the likely models, then work out which categories fit the question (from their descriptions and from where those models sit), then favor everything in the best three categories.

## What kind of graph RAG is this?

The precise name is **hybrid retrieval with graph expansion over a schema-derived graph**:

| Part | Here |
|---|---|
| Where the graph comes from | Fields already in the data (category, family, maker, hardware), not extracted from prose by a language model |
| How a question enters the graph | Keyword and embedding search find starting entries and categories |
| What the graph adds | Members of the best-fitting categories are pulled in and ranked up, even if they share no words with the question |
| What it returns | Entries; the agent that asked writes the answer |

It differs from the well-known [Microsoft GraphRAG](https://github.com/microsoft/graphrag) approach, which uses a language model to extract entities and relationships from text, groups them into communities and writes summaries of each. Our data is already structured and each category already has a written summary, so that extraction would add cost without adding facts. The maker and hardware links are used for lookups and filters, not yet in ranking.

## Does the graph help?

Partly. See [RESULTS.md](RESULTS.md), including where it does worse.
