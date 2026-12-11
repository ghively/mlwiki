# Agent memory and context-engineering frameworks (Letta, mem0, Zep Graphiti, Cognee, LangMem, A-MEM)

*Family: [Agent frameworks, MCP & local AI apps](README.md) · 15 entries · maturity: moving-fast · researched 2026-12-10*

Gives LLM agents persistent memory across sessions by storing, summarising, linking and retrieving past interactions and facts, and by managing what is placed in the model context window.

**Uses:** Long-term recall of user preferences and facts across chat sessions; Keeping a long-running agent within a fixed context window by paging and summarising; Building a temporal knowledge graph of facts that change over time; Extracting and updating user profiles from conversations; Running background memory consolidation while the agent is idle

## State of play

Agent memory has moved from research prototypes to packaged libraries and servers in about two years. Letta, which grew out of the MemGPT paper, runs as a stateful agent server and can use local model servers such as Ollama. Cognee and Zep Graphiti both build knowledge graphs from text, and Cognee's official documentation describes a fully local setup with Ollama for generation and embeddings. mem0 and Memobase focus on extracting user facts and profiles from chats and expose them through an API. LangMem offers memory tools for LangGraph-style agents, while A-MEM and MIRIX are research systems whose code is published alongside papers. The field changes quickly: several projects renamed, split or added hosted tiers during 2025 and 2026, so version and licence checks have to be redone at each use.

## What's still missing

Most libraries default to a hosted LLM or hosted embedding API, and local operation has to be configured by hand. Graphiti's default path calls OpenAI-style APIs, and its Ollama route comes from a community package rather than the main project. Licence statements are inconsistent across package indexes and repositories, and several entries here could not be confirmed from the project licence file. Evaluation claims in papers are self-reported and differ between sources, so no ranking is given. Memory quality depends heavily on the model that does extraction; small local models often fail at graph extraction or structured output.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [A-MEM](#a-mem) | library | ? | ? | cpu, nvidia, apple | not confirmed | maintained |
| [Cognee](#cognee) | library | ? | ? | cpu, nvidia, apple | Apache-2.0 (PyPI classifier) | active |
| [Graphiti](#graphiti) | library | ? | ? | cpu, nvidia, apple | Apache-2.0 (from secondary listings; the project LICENSE file was not opened) | active |
| [LangMem](#langmem) | library | ? | ? | cpu, nvidia, apple | MIT | maintained |
| [Letta (formerly MemGPT)](#letta-formerly-memgpt) | library | ? | ? | cpu, nvidia, apple | not confirmed (check the project LICENSE file) | active |
| [mem0](#mem0) | library | ? | ? | cpu, nvidia, apple | not confirmed (a search listing says Apache-2.0; the PyPI record shows no licence field) | active |
| [Memobase](#memobase) | library | ? | ? | cpu | Apache-2.0 (PyPI record) | maintained |
| [MemOS](#memos) | library | ? | ? | cpu, nvidia, apple | Apache-2.0 (PyPI record for the MemoryOS package) | active |
| [MIRIX](#mirix) | tool-app | ? | ? | cpu, nvidia, apple | Apache-2.0 (PyPI client record) | maintained |
| [Retrieval over chat history (RAG for memory)](#retrieval-over-chat-history-rag-for-memory) | classical-method | ? | ? | cpu, nvidia, apple | n/a (technique) | active |
| [Rolling summary buffer and recursive summarisation](#rolling-summary-buffer-and-recursive-summarisation) | classical-method | ? | ? | cpu, nvidia, apple | n/a (technique) | active |
| [Second Me](#second-me) | tool-app | ? | ? | apple, nvidia | Apache-2.0 (from a search listing; the project LICENSE file was not opened) | active |
| [Sleep-time compute](#sleep-time-compute) | classical-method | ? | ? | cpu, nvidia, apple | n/a (method described in a paper) | active |
| [Memary](#memary) | library | ? | ? | cpu | MIT (PyPI classifier) | stale |
| [Memoripy](#memoripy) | library | ? | ? | cpu | MIT (PyPI classifier) | stale |

## Entries

### A-MEM

**library** · by agiresearch (paper by Xu, Liang, Mei, Gao, Tan and Zhang) · memory need unknown · runs on cpu, nvidia, apple · licence: not confirmed · released 2025-02 · maintained

- **What it does:** Research memory system in which each new memory becomes a linked note, and new notes can update older notes, following a Zettelkasten-style organisation.
- **Good at:** Self-organising memory without predefined storage schema; the method is clearly described in the paper.
- **Weak at:** Research code rather than a packaged library; licence and model-compatibility details were not confirmed from the repository, which could not be opened here.
- **What people say:** No community discussion linked yet.
- **Links:** [Paper](https://arxiv.org/abs/2502.12110) · [Home](https://arxiv.org/abs/2502.12110)

### Cognee

**library** · by topoteretes · memory need unknown · runs on cpu, nvidia, apple · licence: Apache-2.0 (PyPI classifier) · released 2024-03 · active

- **What it does:** Builds a semantic knowledge graph and vector index from documents and conversations, then answers queries by combining graph and vector retrieval.
- **Good at:** Official local guide for running generation and embeddings through Ollama with no API key; works with a local embedding model.
- **Weak at:** The docs warn that results depend heavily on the chosen local model, and some models produce compounding errors during graph construction; the API names changed between versions.
- **What people say:** One commenter reports that in a test of a dozen memory systems used by coding agents, Cognee was among the most accurate and cheaper to run than a wiki-style baseline, but was the slowest tested. A competing tool's creator argues that Cognee, like other memory systems, sends text to an LLM for extraction, which gets costly at scale.
- **Links:** [Home](https://docs.cognee.ai/guides/local-ollama)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49753998) · [2](https://news.ycombinator.com/item?id=47143873)

### Graphiti

**library** · by Zep · memory need unknown · runs on cpu, nvidia, apple · licence: Apache-2.0 (from secondary listings; the project LICENSE file was not opened) · released 2024-08 · active

- **What it does:** Temporal knowledge graph library that builds an evolving graph of entities and facts from episodes of text, keeping validity times on each fact.
- **Good at:** Facts that change over time, with history kept rather than overwritten; the underlying paper describes the temporal design.
- **Weak at:** Default configuration calls hosted LLM and embedding APIs; a local Ollama route exists only through a community package, so it needs manual configuration.
- **What people say:** One commenter describes building agent memory with Graphiti and FalkorDB, and comparing markdown-first with graph-first approaches. Another analyses Graphiti as the richest-structured option among several memory tools, with bi-temporal edges and contradiction detection. A third runs it in a homegrown setup.
- **Links:** [Paper](https://arxiv.org/abs/2501.13956) · [Home](https://help.getzep.com/graphiti/graphiti/overview)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49710039) · [2](https://news.ycombinator.com/item?id=47064586) · [3](https://news.ycombinator.com/item?id=47576124)

### LangMem

**library** · by LangChain · memory need unknown · runs on cpu, nvidia, apple · licence: MIT · released 2025 · maintained

- **What it does:** Prebuilt utilities for memory management: tools for an agent to write and search semantic and episodic memories, extraction of user profiles, and background memory processing.
- **Good at:** Fits agents built with the LangGraph ecosystem and separates hot-path memory writes from background consolidation.
- **Weak at:** Tied to the LangChain stack; the local-model path was not confirmed from the docs read, so it depends on which chat model the user wires in.
- **What people say:** One commenter, who built a TypeScript memory library, says it avoids the Python-heavy overhead of LangMem.
- **Links:** [Home](https://langchain-ai.github.io/langmem/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47856945)

### Letta (formerly MemGPT)

**library** · by Letta · memory need unknown · runs on cpu, nvidia, apple · licence: not confirmed (check the project LICENSE file) · released 2024-08 · active

- **What it does:** Stateful agent framework and server that gives an agent editable core memory, archival memory and recall of its message history, with tools for the agent to manage its own memory.
- **Good at:** Persistent agents that remember across sessions and manage their own context window; a documented local mode and Ollama provider integration.
- **Weak at:** Setup has changed across versions (the memgpt command and the letta command differ), and the agent runtime is heavier than a plain memory library.
- **What people say:** One commenter, from the Letta team, says the platform now supports Anthropic's memory tool and works well. Another finds Letta-style memory complementary to other tools, though an agent can get confused about which store to use. A third is evaluating a fork of a personal-assistant bot by Letta and expects to move their own agent to it.
- **Links:** [Paper](https://arxiv.org/abs/2310.08560) · [Home](https://docs.letta.com)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45431327) · [2](https://news.ycombinator.com/item?id=46297734) · [3](https://news.ycombinator.com/item?id=46829777)

### mem0

**library** · by mem0ai · memory need unknown · runs on cpu, nvidia, apple · licence: not confirmed (a search listing says Apache-2.0; the PyPI record shows no licence field) · released 2024-05 · active

- **What it does:** Memory layer that extracts facts from conversations, stores them in a vector store and optionally a graph store, and returns relevant memories on later queries.
- **Good at:** Simple add and search API for user memories, with a self-hosted open-source option documented by the project.
- **Weak at:** Graph features need LLMs with solid tool-calling; the official docs were not confirmed to cover Ollama, and third-party wrappers fill that gap.
- **What people say:** One commenter, who built a competing memory tool, reports it leaked less context than Mem0 in a head-to-head test. Another finds memory systems, Mem0 included, hard to use because models tend to over-generalize when writing memories.
- **Links:** [Home](https://docs.mem0.ai)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50592014) · [2](https://news.ycombinator.com/item?id=50408349)

### Memobase

**library** · by memodb-io · memory need unknown · runs on cpu · licence: Apache-2.0 (PyPI record) · released 2024-09 · maintained

- **What it does:** Backend for per-user memory that keeps a structured profile and an event timeline for each user, updated from batched chat buffers.
- **Good at:** Per-user profile and timeline design, with a client library and a self-hostable server.
- **Weak at:** Server-side setup is needed; local model support for profile extraction was not confirmed.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://pypi.org/project/memobase/)

### MemOS

**library** · by MemTensor · memory need unknown · runs on cpu, nvidia, apple · licence: Apache-2.0 (PyPI record for the MemoryOS package) · released 2025-05 · active

- **What it does:** Memory operating system for LLMs that treats plaintext, activation and parametric memory as schedulable resources behind one API.
- **Good at:** Broad scope covering several memory types, with the project stating compatibility with Ollama and Hugging Face models.
- **Weak at:** Wide scope makes it heavier to adopt; the performance claims in the paper are self-reported and were not independently checked.
- **What people say:** No community discussion linked yet.
- **Links:** [Paper](https://arxiv.org/abs/2507.03724) · [Home](https://memos.openmem.net)

### MIRIX

**tool-app** · by Mirix-AI · memory need unknown · runs on cpu, nvidia, apple · licence: Apache-2.0 (PyPI client record) · released 2025-07 · maintained

- **What it does:** Multi-agent memory system with six memory types and a manager agent per type, plus a chat agent for querying the stored memories.
- **Good at:** Explicit split of memory into core, episodic, semantic, procedural, resource and knowledge-vault stores.
- **Weak at:** Several agents means several model calls per memory update; local-model operation was not confirmed.
- **What people say:** No community discussion linked yet.
- **Links:** [Paper](https://arxiv.org/abs/2507.07957) · [Home](https://docs.mirix.io)

### Retrieval over chat history (RAG for memory)

**classical-method** · by classical technique (Lewis et al. retrieval-augmented generation) · memory need unknown · runs on cpu, nvidia, apple · licence: n/a (technique) · released 2020 · active

- **What it does:** Stores past messages or notes as chunks with embeddings and retrieves the most similar ones into the prompt when needed.
- **Good at:** Scales to large histories and works with any local embedding model served by Ollama or llama.cpp.
- **Weak at:** Retrieval misses facts that are phrased differently or spread across many chunks, and it does not update stored facts on its own.
- **What people say:** No community discussion linked yet.
- **Links:** [Paper](https://arxiv.org/abs/2005.11401) · [Home](https://arxiv.org/abs/2005.11401)

### Rolling summary buffer and recursive summarisation

**classical-method** · by classical technique (MemGPT paper describes recursive summaries) · memory need unknown · runs on cpu, nvidia, apple · licence: n/a (technique) · released 2023-10 · active

- **What it does:** Keeps the newest messages verbatim and replaces older turns with a running summary so the conversation fits a fixed context window.
- **Good at:** Simple, model-agnostic and cheap; works with any local chat model.
- **Weak at:** Lossy: details dropped from the summary cannot be recovered, and summary quality depends on the model.
- **What people say:** No community discussion linked yet.
- **Links:** [Paper](https://arxiv.org/abs/2310.08560) · [Home](https://arxiv.org/abs/2310.08560)

### Second Me

**tool-app** · by Mindverse · memory need unknown · runs on apple, nvidia · licence: Apache-2.0 (from a search listing; the project LICENSE file was not opened) · released 2025-03 · active

- **What it does:** Personal memory system that builds a model of a user's knowledge and style from their data, run as a local app.
- **Good at:** Designed to run on the user's own machine with local model deployment; the paper describes the memory design.
- **Weak at:** Some features are described as being integrated into the open-source code gradually, so the public code may lag the paper; hardware needs were not confirmed.
- **What people say:** No community discussion linked yet.
- **Links:** [Paper](https://arxiv.org/abs/2503.08102) · [Home](https://arxiv.org/abs/2503.08102)

### Sleep-time compute

**classical-method** · by Letta and UC Berkeley researchers · memory need unknown · runs on cpu, nvidia, apple · licence: n/a (method described in a paper) · released 2025-04 · active

- **What it does:** Technique in which an agent reasons over its stored context while idle, so less reasoning is needed at query time.
- **Good at:** Lowers per-query compute when user queries are predictable from stored context; Letta ships it as sleep-time agents.
- **Weak at:** Benefit depends on how predictable queries are; secondary write-ups give differing figures, so the paper should be read directly.
- **What people say:** One commenter finds the idea interesting and credits Letta with pushing the space forward. Another says sleep-time compute architectures are changing the problem.
- **Links:** [Paper](https://arxiv.org/abs/2504.13171) · [Home](https://arxiv.org/abs/2504.13171)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44510568) · [2](https://news.ycombinator.com/item?id=46258290)

### Memary

**library** · by kingjulio8238 · memory need unknown · runs on cpu · licence: MIT (PyPI classifier) · released 2024-05 · stale

- **What it does:** Long-term memory layer for autonomous agents, storing past interactions and entity relations for later retrieval.
- **Good at:** Simple MIT-licensed design aimed at agents that accumulate knowledge over time.
- **Weak at:** Last PyPI release is from May 2024 and no local-model integration was confirmed.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://pypi.org/project/memary/)

### Memoripy

**library** · by caspianmoon · memory need unknown · runs on cpu · licence: MIT (PyPI classifier) · released 2024-11 · stale

- **What it does:** Context-aware memory manager with short-term and long-term memory stores for interactive applications.
- **Good at:** Small, MIT-licensed library whose package description names both OpenAI and Ollama APIs.
- **Weak at:** Last PyPI release is from late 2024, so compatibility with current Python and model servers is uncertain.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://pypi.org/project/memoripy/)

## Where to watch

- Letta release notes
- mem0 changelog
- Graphiti releases
- Cognee releases
- LangMem releases
- A-MEM paper revisions
