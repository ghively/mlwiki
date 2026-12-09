# Tool and skill retrieval for agents

*Family: [Retrieval & embeddings](README.md) · 17 entries · maturity: early · researched 2026-12-02*

Pick the few tools, MCP servers or skills relevant to a request out of a large catalogue, so the agent loads only those into context.

**Uses:** MCP servers with dozens or hundreds of tools; Hermes and Claude Code skill libraries; function-calling routers; multi-agent routing

## State of play

Most working setups embed tool or skill descriptions with a small local embedder, search by cosine similarity, and return the top three to five; that is also what the vLLM semantic router, semantic-router and .NET MCP routers do. A benchmark paper (ToolRet) argues that models strong on ordinary retrieval do poorly on tool retrieval, and released a large training set; a few retrievers trained on it now exist, along with one 33M MCP-specific encoder and an 0.6B skill embedder. Skill libraries have their own tools: SkillFinder indexes tens of thousands of public skills with FAISS and Ollama, hermes-skill-search uses a 45 MB model, and Graph of Skills adds dependency structure. A research finding repeated by the projects is that description quality, and indexing more than just the front matter, matters more than the embedder. Flat search is said to degrade beyond about a thousand tools, and hierarchical retrieval is future work.

## What's still missing

No widely adopted open tool or skill retriever with a stable licence, wide tool coverage and a simple local install; the best choices are small fine-tunes with few users. Public evidence that retrieval beats a good BM25 baseline is thin.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AgentSkillSearch](#agentskillsearch) | tool-app | 0.2 GB | ≤16 GB | cpu | none stated | active |
| [ElBruno.ModelContextProtocol (MCPToolRouter)](#elbrunomodelcontextprotocol-mcptoolrouter) | library | 0.2 GB | ≤16 GB | cpu | MIT | active |
| [Gorilla and BFCL tooling](#gorilla-and-bfcl-tooling) | library | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [Graph of Skills](#graph-of-skills) | library | 1 GB | ≤16 GB | cpu | MIT | active |
| [hermes-skill-search](#hermes-skill-search) | tool-app | 0.2 GB | ≤16 GB | cpu | MIT | active |
| [INF-Retriever-v1-1.5B-Tool](#inf-retriever-v1-15b-tool) | neural-model | 3.1 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [k3-agentic-skills (EmbeddingGemma skill indexer)](#k3-agentic-skills-embeddinggemma-skill-indexer) | tool-app | 0.4 GB | ≤16 GB | cpu | Apache-2.0 (per README) | maintained |
| [Keyword or BM25 tool selection](#keyword-or-bm25-tool-selection) | classical-method | <1 MB | ≤16 GB | cpu, phone, browser, mcu | n/a (pattern) | active |
| [MCP ToolRank 33M](#mcp-toolrank-33m) | neural-model | 0.15 GB | ≤16 GB | cpu, phone, browser | Apache-2.0 | active |
| [semantic-router](#semantic-router) | library | 0.3 GB | ≤16 GB | cpu, apple | MIT | maintained |
| [Skill-Venus-Embedding-0.6B](#skill-venus-embedding-06b) | neural-model | 1.3 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [SkillFinder](#skillfinder) | tool-app | 1.5 GB | ≤16 GB | cpu, apple, nvidia | MIT | active |
| [SkillFlow](#skillflow) | classical-method | 0.5 GB | ≤16 GB | cpu | paper | active |
| [ToolGen](#toolgen) | neural-model | 2.5 GB | ≤16 GB | nvidia, apple | not stated in the repository page | maintained |
| [ToolRet benchmark, ToolRet-train and trained retrievers](#toolret-benchmark-toolret-train-and-trained-retrievers) | library | 0.7 GB | ≤16 GB | cpu, nvidia | Apache-2.0 (code) | maintained |
| [vLLM Semantic Router (semantic tool selection)](#vllm-semantic-router-semantic-tool-selection) | tool-app | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [ToolBench dense retriever (ToolBench_IR_bert_based_uncased)](#toolbench-dense-retriever-toolbench_ir_bert_based_uncased) | neural-model | 0.25 GB | ≤16 GB | cpu, nvidia | not stated on the model page (ToolBench code is Apache-2.0) | stale |

## Entries

### AgentSkillSearch

**tool-app** · by MaxLogic · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: none stated · released 2026-03 · active

- **What it does:** Windows desktop app that scans local SKILL.md files, indexes them with SQLite FTS5, and optionally reranks with Ollama embeddings (mxbai-embed-large by default).
- **Good at:** Lexical-first search over your own skills with a semantic option and graceful fallback.
- **Weak at:** Windows only, no licence stated, and a very small project.
- **Research note (no link, unverified):** Three stars.
- **Links:** [Repo](https://github.com/MaxLogic/AgentSkillSearch)
- **Popularity:** 3 GitHub stars

### ElBruno.ModelContextProtocol (MCPToolRouter)

**library** · by Bruno Capuano (elbruno) · n/a (about 90 MB local ONNX embedder) params · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2026-03 · active

- **What it does:** .NET library that indexes MCP tool definitions and routes prompts to the relevant tools with local ONNX embeddings, optionally splitting the prompt into action phrases with a small local LLM.
- **Good at:** No external API calls and low milliseconds per query in embeddings-only mode.
- **Weak at:** .NET only, young, and several samples need Azure OpenAI credentials.
- **Research note (no link, unverified):** Eight stars; the claimed token savings come from the README, not independent measurement.
- **Links:** [Repo](https://github.com/elbruno/ElBruno.ModelContextProtocol)
- **Popularity:** 8 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “ElBruno.ModelContextProtocol is a .NET library that makes it easy to find the right tools from Model Context Protocol (MCP) tool definitions.” “It uses semantic search powered by local embeddings to route prompts to the most relevant tools, enabling intelligent tool selection without external API calls.” [source](https://github.com/elbruno/ElBruno.ModelContextProtocol)

### Gorilla and BFCL tooling

**library** · by UC Berkeley (Shishir Patil et al.) · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2023-05 · maintained

- **What it does:** Project for training and evaluating LLMs on function and tool calls, including retriever-aware API selection.
- **Good at:** Reference datasets and models for API selection.
- **Weak at:** Mostly an evaluation and model project rather than a drop-in retriever; the research did not open its documentation.
- **Research note (no link, unverified):** Common citation in tool-calling work.
- **Links:** [Repo](https://github.com/ShishirPatil/gorilla)
- **Popularity:** 13,091 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/ShishirPatil/gorilla/pull/928) · [2](https://github.com/ShishirPatil/gorilla/pull/977) · [3](https://github.com/ShishirPatil/gorilla/pull/1056)

### Graph of Skills

**library** · by David Liu (davidliuk), EMNLP 2026 · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2026-04 · active

- **What it does:** Builds a skill graph offline from SKILL.md files, seeds candidates by embeddings and lexical match, reranks by dependencies and co-occurrence, and returns a capped bundle through a CLI or an MCP server.
- **Good at:** Returning prerequisites and related skills, not only the nearest ones, for massive skill libraries.
- **Weak at:** Graph building calls an LLM and an embedding API, and the documented embedding providers are hosted services.
- **Research note (no link, unverified):** The README says documentation quality is the main limit and that dropping descriptions hurts retrieval more than dropping I/O fields.
- **Links:** [Repo](https://github.com/davidliuk/graph-of-skills)
- **Popularity:** 231 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Graph of Skills builds a skill graph offline from a library of SKILL.md documents, then retrieves a small, ranked set of relevant skills at task time.” [source](https://github.com/davidliuk/graph-of-skills)
- **Discussions that name it:** [1](https://github.com/davidliuk/graph-of-skills/issues/1)

### hermes-skill-search

**tool-app** · by aldow3n-a11y · n/a (45 MB all-minilm:l6-v2) params · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2026-08 · active

- **What it does:** Hermes Agent plugin that gives the agent a skill_search tool backed by a small Ollama embedding model and a SQLite index, so the skill catalogue need not sit in every system prompt.
- **Good at:** Cutting the roughly 8 to 12 thousand tokens per session that a 200-skill catalogue costs, with query times around 130 ms.
- **Weak at:** Hermes-specific, tiny user base, and the author's model comparison used only nine queries.
- **Research note (no link, unverified):** The README says all-minilm-l6 tied for best score with a 30M granite embedder on its small test.
- **Links:** [Repo](https://github.com/aldow3n-a11y/hermes-skill-search)
- **Popularity:** 1 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Semantic skill discovery for Hermes Agent: find the right skill by intent, not exact name, using a tiny local embedding model.” [source](https://github.com/aldow3n-a11y/hermes-skill-search)

### INF-Retriever-v1-1.5B-Tool

**neural-model** · by INF TECH (infly) · 1.5B params · needs about 3.1 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** LLM-based dense retriever fine-tuned from inf-retriever-v1-1.5b on about 34,700 ToolRet training pairs plus about 87,700 synthesised scene-style queries with mined hard negatives.
- **Good at:** Tool retrieval from long, scenario-style queries.
- **Weak at:** Needs an instruction prefix on queries; new, with little community use.
- **Research note (no link, unverified):** Only a few downloads so far.
- **Links:** [Hugging Face](https://huggingface.co/infly/inf-retriever-v1-1.5b-tool)
- **Family** (as declared on Hugging Face): fine-tuned from [infly/inf-retriever-v1-1.5b](https://huggingface.co/infly/inf-retriever-v1-1.5b)
- **Popularity:** 2 Hugging Face likes · 111 recent downloads · licence on record: apache-2.0

### k3-agentic-skills (EmbeddingGemma skill indexer)

**tool-app** · by Fandry96 · n/a (EmbeddingGemma-300M) params · needs about 0.4 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 (per README) · released 2026-04 · maintained

- **What it does:** A skill pack with an optional local indexer that embeds skill files with EmbeddingGemma-300M using Matryoshka truncation and searches them by task description on CPU.
- **Good at:** Tiny, offline skill search using a general-purpose embedder.
- **Weak at:** Small project, inconsistent skill counts, and the speed and RAM figures are unbacked author claims.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/Fandry96/k3-agentic-skills)
- **Popularity:** 27 GitHub stars

### Keyword or BM25 tool selection

**classical-method** · by community · needs about <1 MB of memory (estimate) · runs on cpu, phone, browser, mcu · licence: n/a (pattern) · released unknown · active

- **What it does:** Index tool names and descriptions with BM25 or an inverted index and inject only the top-K per turn, with no embeddings.
- **Good at:** Free, deterministic, works when tool names are distinctive; one skill-pack repo uses a plain stdlib inverted index this way.
- **Weak at:** Misses paraphrases and relies on descriptions sharing words with the request.
- **Research note (no link, unverified):** A Towards Data Science article is titled as showing keyword search tying an 8B embedding model at picking agent tools, but the research could not read its body to verify that claim.
- **Links:** [Repo](https://github.com/moonlight-lupin/agent-skills) · [Home](https://towardsdatascience.com/keyword-search-tied-an-8b-embedding-model-at-picking-agent-tools/)
- **Popularity:** 137 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/moonlight-lupin/agent-skills/pull/27) · [2](https://github.com/moonlight-lupin/agent-skills/issues/8) · [3](https://github.com/moonlight-lupin/agent-skills/issues/39)

### MCP ToolRank 33M

**neural-model** · by Christian Engel · 33M params · needs about 0.15 GB of memory (estimate) · runs on cpu, phone, browser · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** bge-small fine-tuned on tool name-and-description text to retrieve MCP tools, with a 34 MB int8 ONNX file and a gateway CLI that offers BM25 plus an optional ToolRank hybrid.
- **Good at:** Millisecond-level routing on CPU for MCP tool catalogues.
- **Weak at:** Trained on a limited set of tool families, evaluated on answerable queries only, and its own card says gains on some sets are within noise.
- **Research note (no link, unverified):** Very new with a few hundred downloads.
- **Links:** [Hugging Face](https://huggingface.co/christianengel/mcp-toolrank-33m)
- **Family** (as declared on Hugging Face): quantized from [bge-small-en-v1.5](../ecosystems-hubs-catalogs/hugging-face-hub.md#bge-small-en-v15)
- **Popularity:** 1 Hugging Face likes · 411 recent downloads · licence on record: apache-2.0

### semantic-router

**library** · by Aurelio Labs · needs about 0.3 GB of memory (estimate) · runs on cpu, apple · licence: MIT · released 2023-10 · maintained

- **What it does:** Routing layer that matches a request to routes by semantic similarity, using local FastEmbed or Hugging Face encoders, with saved routers and optional production indexes.
- **Good at:** Fast intent and tool routing with a fully local mode.
- **Weak at:** Two release lines (the 0.x line is bug-fix only), and its page does not state whether the default index is in memory.
- **Research note (no link, unverified):** Widely used as the reference semantic router.
- **Links:** [Repo](https://github.com/aurelio-labs/semantic-router)
- **Popularity:** 4,060 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Rather than waiting for slow LLM generations to make tool-use decisions, it decides in milliseconds: it compares the _semantic_ meaning of a request against your routes in vector space, or asks a small decision model in a single fast call.” [source](https://github.com/aurelio-labs/semantic-router)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49298435) · [2](https://news.ycombinator.com/item?id=48691497)

### Skill-Venus-Embedding-0.6B

**neural-model** · by inclusionAI · 0.6B params · needs about 1.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** Qwen3-Embedding-0.6B fine-tuned on queries from agent execution traces paired with skills, labelled by relevance, use in next actions and observed task progress; targets mid-task skill search as well as whole-request matching.
- **Good at:** Skill retrieval while an agent is working, with skills formatted as name, description and body.
- **Weak at:** Needs transformers 5.3 or newer and a query instruction prefix from its config; no hosted provider.
- **Research note (no link, unverified):** GGUF builds appeared within weeks of release.
- **Links:** [Hugging Face](https://huggingface.co/inclusionAI/Skill-Venus-Embedding-0.6B)
- **Family** (as declared on Hugging Face): fine-tuned from [Embedding model plus logistic regression (linear probe)](../documents-text/zero-shot-and-few-shot-text-classification.md#embedding-model-plus-logistic-regression-linear-probe)
- **Popularity:** 16 Hugging Face likes · 1,885 recent downloads · licence on record: apache-2.0

### SkillFinder

**tool-app** · by yya007 · n/a (uses qwen3-embedding 0.6B) params · needs about 1.5 GB of memory (estimate) · runs on cpu, apple, nvidia · licence: MIT · released 2026-03 · active

- **What it does:** Local semantic search over about 42,000 deduplicated agent skills from several public sources, using FAISS and Ollama with qwen3-embedding:0.6b, packaged as a Claude Code plugin or npm tool.
- **Good at:** Finding skills to install by describing the task, with no API calls.
- **Weak at:** Only indexes public skills with a description and at least ten stars, and needs Ollama.
- **Research note (no link, unverified):** Small project with few stars; the README claims searches take under 200 ms on CPU.
- **Links:** [Repo](https://github.com/yya007/SkillFinder)
- **Popularity:** 6 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “SkillFinder searches 42,000+ curated agent skills from all major registries using natural language.” [source](https://github.com/yya007/SkillFinder)

### SkillFlow

**classical-method** · by research paper · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: paper · released 2025 · active

- **What it does:** Frames skill acquisition as information retrieval over roughly 35,000 SKILL.md files indexed from GitHub, arguing that loading many irrelevant skills hurts agents.
- **Good at:** A clear case for retrieval over a skill corpus.
- **Weak at:** The research only saw the search listing, not the paper body, so details are limited.
- **Research note (no link, unverified):** Cited by skill-search projects; a separate paper reports that hiding a skill's body and exposing only name and description degrades routing.
- **Links:** [Paper](https://arxiv.org/pdf/2504.06188)

### ToolGen

**neural-model** · by Reason-Wang (ICLR 2025) · 3B to 8B (LLMs with tool tokens) params · needs about 2.5 GB of memory (estimate) · runs on nvidia, apple · licence: not stated in the repository page · released 2024-07 · maintained

- **What it does:** Adds about 47,000 tool tokens to an LLM vocabulary so the model retrieves and calls tools by generating them, trained in memorisation, retrieval and agent-tuning stages; Llama 3 8B and Qwen2.5 1.5B and 3B checkpoints.
- **Good at:** A single model that both finds and invokes tools, without an external index.
- **Weak at:** The tool set is baked into the vocabulary, so adding tools means retraining, and running it needs ToolBench keys and a StableToolBench deployment.
- **What people say:** One user hit a KeyError for 'llama-3' in fastchat's conversation.py when running the ToolGen code with the provided requirements. The ToolGen issue tracker is where that setup problem was raised.
- **Links:** [Hugging Face](https://huggingface.co/reasonwang/ToolGen-Llama-3-8B-Tool-Retriever) · [Repo](https://github.com/Reason-Wang/ToolGen)
- **Discussion:** [1](https://github.com/Reason-Wang/ToolGen/issues/4)
- **Popularity:** 186 GitHub stars · 1 Hugging Face likes · 18 recent downloads
- **Discussions that name it:** [1](https://github.com/Reason-Wang/ToolGen/issues/12) · [2](https://github.com/Reason-Wang/ToolGen/issues/5) · [3](https://github.com/Reason-Wang/ToolGen/issues/6) · [4](https://github.com/Reason-Wang/ToolGen/issues/11)

### ToolRet benchmark, ToolRet-train and trained retrievers

**library** · by Shi et al. (mangopy) · n/a (bge and e5 base and large fine-tunes) params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 (code) · released 2025-03 · maintained

- **What it does:** Benchmark for tool retrieval (ACL Findings 2025), plus a roughly 200k-example training set and BGE and E5 models fine-tuned on it; training uses FlagEmbedding.
- **Good at:** Measuring and improving a retriever on heterogeneous tools; shows that general retrievers need tool-specific training.
- **Weak at:** Evaluation harness, not a drop-in service; the trained checkpoints have very few downloads.
- **Research note (no link, unverified):** The paper's headline is that retrieval models are not tool-savvy; there is no strong community thread yet.
- **Links:** [Hugging Face](https://huggingface.co/mangopy/ToolRet-trained-bge-large-en-v1.5) · [Repo](https://github.com/mangopy/tool-retrieval-benchmark) · [Paper](https://arxiv.org/abs/2503.01763) · [Home](https://mangopy.github.io/tool-retrieval-benchmark)
- **Family** (as declared on Hugging Face): fine-tuned from [BAAI/bge-large-en-v1.5](https://huggingface.co/BAAI/bge-large-en-v1.5)
- **Popularity:** 230 GitHub stars · 44 recent downloads · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/mangopy/tool-retrieval-benchmark/issues/6) · [2](https://github.com/mangopy/tool-retrieval-benchmark/issues/16) · [3](https://github.com/mangopy/tool-retrieval-benchmark/issues/17) · [4](https://github.com/mangopy/tool-retrieval-benchmark/issues/19)

### vLLM Semantic Router (semantic tool selection)

**tool-app** · by vLLM project · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2025-08 · active

- **What it does:** Decision layer that embeds each tool description, compares it with the query by cosine similarity, and adds only the top few tools above a threshold to the request.
- **Good at:** Filtering hundreds of tools to a handful before the LLM sees them.
- **Weak at:** Flat similarity search degrades past roughly a thousand tools, K and the threshold need tuning, and its blog gives no measured filtering ratio of its own.
- **Research note (no link, unverified):** The blog recommends starting with 10 to 20 tools and monitoring metrics.
- **Links:** [Repo](https://github.com/vllm-project/semantic-router) · [Home](https://vllm-sr.ai/blog/semantic-tool-selection/)
- **Popularity:** 6,616 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48692260)

### ToolBench dense retriever (ToolBench_IR_bert_based_uncased)

**neural-model** · by ToolBench / OpenBMB · about 110M (BERT base) params · needs about 0.25 GB of memory (estimate) · runs on cpu, nvidia · licence: not stated on the model page (ToolBench code is Apache-2.0) · released 2023-07 · stale

- **What it does:** BERT-based sentence encoder trained with in-batch negatives for the ToolBench API retrieval step.
- **Good at:** Historic baseline for API retrieval in ToolBench and StableToolBench experiments.
- **Weak at:** Older, 256-token limit, and the card lacks dataset and licence detail.
- **Research note (no link, unverified):** Superseded by stronger general embedders and ToolRet-trained models.
- **Links:** [Hugging Face](https://huggingface.co/ToolBench/ToolBench_IR_bert_based_uncased) · [Repo](https://github.com/OpenBMB/ToolBench)
- **Popularity:** 5,777 GitHub stars · 19 Hugging Face likes · 425 recent downloads · licence on record: Apache-2.0

## Where to watch

- github.com/mangopy/tool-retrieval-benchmark
- huggingface.co/inclusionAI
- github.com/vllm-project/semantic-router
- github.com/aurelio-labs/semantic-router
- MCP and agent-skills community repos
- arXiv cs.IR and cs.AI tool-retrieval papers
