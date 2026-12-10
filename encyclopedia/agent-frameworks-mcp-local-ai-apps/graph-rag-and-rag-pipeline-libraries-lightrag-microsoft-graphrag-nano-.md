# Graph RAG and RAG pipeline libraries (LightRAG, Microsoft GraphRAG, nano-graphrag, HippoRAG, txtai)

*Family: [Agent frameworks, MCP & local AI apps](README.md) · 12 entries · maturity: moving-fast · researched 2026-12-10*

Libraries that build a retrieval index which adds entities, relations, communities or paths on top of plain text chunks, so that a language model can answer questions that need links across many documents.

**Uses:** Answering questions that connect facts scattered across a large corpus of reports; Building a small private knowledge graph from meeting notes that an agent can query; Adding entity and relation retrieval to an existing vector search pipeline; Keeping long-term agent memory with time-stamped facts that can be revised; Running a compact retrieval pipeline on a laptop with a small local model

## State of play

Graph-based retrieval has moved from research papers into installable packages, with LightRAG, nano-graphrag, fast-graphrag and Microsoft's GraphRAG all offering pip installs. Indexing is the expensive step, because a language model is called many times to extract entities and summaries, so the choice of model and its speed largely sets the cost. Lighter variants such as nano-graphrag and MiniRAG trade some features for simpler code and smaller models. Graph memory projects such as Cognee and Graphiti target agents that need facts with validity dates, and HippoRAG and PathRAG add personalised or path-based ranking on top of a graph. txtai remains a general embeddings and pipeline library that is not graph-first but covers many of the same tasks.

## What's still missing

Indexing large corpora with a local model is slow, and several projects were written against hosted APIs, so local model support needs checking per release. Graph databases such as Neo4j or FalkorDB add memory and operational cost. Several projects have few independent reports on quality outside their own papers, and some licence details could not be confirmed from primary repository files in this research.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Cognee](#cognee) | library | ? | ? | cpu, nvidia, apple | Apache-2.0 | active |
| [fast-graphrag](#fast-graphrag) | library | ? | ? | cpu, nvidia, apple | MIT | maintained |
| [Graphiti](#graphiti) | library | ? | ? | cpu, nvidia, apple | permissive open source (Zep's page links the LICENSE file; SPDX identifier not checked) | active |
| [HippoRAG 2](#hipporag-2) | library | ? | ? | cpu, nvidia, apple | unknown (repository LICENSE not opened in this research) | active |
| [KAG (Knowledge Augmented Generation)](#kag-knowledge-augmented-generation) | library | ? | ? | cpu, nvidia | unknown (repository LICENSE not opened in this research) | active |
| [LightRAG](#lightrag) | library | ? | ? | cpu, nvidia, apple | MIT | active |
| [Microsoft GraphRAG](#microsoft-graphrag) | library | ? | ? | cpu, nvidia, apple | MIT | active |
| [MiniRAG](#minirag) | library | ? | ? | cpu, nvidia, apple | MIT | maintained |
| [nano-graphrag](#nano-graphrag) | library | ? | ? | cpu, nvidia, apple | MIT | maintained |
| [PathRAG](#pathrag) | library | ? | ? | cpu, nvidia, apple | unknown (repository LICENSE not opened in this research) | maintained |
| [RAPTOR](#raptor) | library | ? | ? | cpu, nvidia, apple | unknown (repository LICENSE not opened in this research) | maintained |
| [txtai](#txtai) | library | ? | ? | cpu, nvidia, apple | Apache-2.0 | active |

## Entries

### Cognee

**library** · by topoteretes · memory need unknown · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-03 · active

- **What it does:** An open-source memory layer for AI agents that turns documents, code and conversations into a self-hosted knowledge graph with remember, recall, forget and improve operations. It has an MCP server and a Claude Code plugin in its integrations repository.
- **Good at:** Agent memory that persists across sessions, with a single Postgres option for the whole memory layer in recent releases.
- **Weak at:** Its many recent pre-release versions make the stable API harder to track, and some GitHub copies are unofficial forks.
- **What people say:** One commenter reports that in a test of a dozen memory systems used by coding agents, Cognee was among the most accurate and cheaper to run than a wiki-style baseline, but was the slowest tested. A competing tool's creator argues that Cognee, like other memory systems, sends text to an LLM for extraction, which gets costly at scale.
- **Links:** [Repo](https://github.com/topoteretes/cognee) · [Home](https://pypi.org/project/cognee/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49753998) · [2](https://news.ycombinator.com/item?id=47143873)
- **Popularity:** 33,823 GitHub stars · licence on record: Apache-2.0

### fast-graphrag

**library** · by Circlemind · memory need unknown · runs on cpu, nvidia, apple · licence: MIT · released 2024-10 · maintained

- **What it does:** A GraphRAG framework that uses PageRank-based graph exploration to retrieve context, and adapts its graph to the data and queries. It is published on PyPI with a source distribution for version 0.0.5.
- **Good at:** Quick graph retrieval setup with a small API surface.
- **Weak at:** The quickstart expects a hosted model key by default, and the release history is short, so its long-term maintenance is unclear.
- **What people say:** One commenter cites a cost comparison the project published against Microsoft GraphRAG on one test. Its maintainers reply that the README should explain their design choices, such as using PageRank for exploration, in more detail.
- **Links:** [Repo](https://github.com/circlemind-ai/fast-graphrag) · [Home](https://pypi.org/project/fast-graphrag/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42212270) · [2](https://news.ycombinator.com/item?id=42177640)

### Graphiti

**library** · by Zep · memory need unknown · runs on cpu, nvidia, apple · licence: permissive open source (Zep's page links the LICENSE file; SPDX identifier not checked) · released 2024-08 · active

- **What it does:** A temporal graph library that stores facts with validity windows, so that a fact can be superseded and queried as of a past time. It is the open-source core behind Zep's managed memory service and needs a graph database backend such as FalkorDB, Kuzu or Neptune.
- **Good at:** Keeping agent memory current when facts change, with point-in-time queries.
- **Weak at:** It needs a separate graph database and a language model for extraction, so setup is heavier than a single-file library, and the managed Zep service is outside the scope of this catalog.
- **What people say:** One commenter describes building agent memory with Graphiti and FalkorDB, and comparing markdown-first with graph-first approaches. Another analyses Graphiti as the richest-structured option among several memory tools, with bi-temporal edges and contradiction detection. A third runs it in a homegrown setup.
- **Links:** [Repo](https://github.com/getzep/graphiti) · [Home](https://help.getzep.com/graphiti/graphiti/overview)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49710039) · [2](https://news.ycombinator.com/item?id=47064586) · [3](https://news.ycombinator.com/item?id=47576124)
- **Popularity:** 33,271 GitHub stars · licence on record: Apache-2.0

### HippoRAG 2

**library** · by OSU NLP Group · memory need unknown · runs on cpu, nvidia, apple · licence: unknown (repository LICENSE not opened in this research) · released 2025-02 · active

- **What it does:** A memory framework that extracts knowledge-graph triples from passages offline, then ranks passages online with Personalized PageRank over the graph seeded by query entities. The code supports local models served through vLLM and hosted APIs.
- **Good at:** Connecting facts across passages and supporting continual addition of new documents to the memory.
- **Weak at:** Offline indexing still needs a capable language model, and the PyPI pre-release labelling suggests the API may still change.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/OSU-NLP-Group/HippoRAG) · [Paper](https://arxiv.org/abs/2502.14802) · [Home](https://pypi.org/project/hipporag/)

### KAG (Knowledge Augmented Generation)

**library** · by OpenSPG (Ant Group) · memory need unknown · runs on cpu, nvidia · licence: unknown (repository LICENSE not opened in this research) · released 2024-09 · active

- **What it does:** A knowledge-graph-based generation framework built on the OpenSPG engine that uses logical forms to guide retrieval and a hybrid reasoning solver for professional-domain questions.
- **Good at:** Structured question answering over a domain schema, where the knowledge graph has defined types and relations.
- **Weak at:** The framework depends on the OpenSPG engine and a schema, which adds setup work, and parts of its model component were announced as not yet released.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/OpenSPG/KAG) · [Paper](https://arxiv.org/abs/2409.13731) · [Home](https://openspg.yuque.com)

### LightRAG

**library** · by HKUDS (University of Hong Kong) · memory need unknown · runs on cpu, nvidia, apple · licence: MIT · released 2024-10 · active

- **What it does:** A graph-based RAG library that extracts entities and relations into a knowledge graph and retrieves with both low-level entity queries and high-level theme queries. It ships with a server and web interface for indexing and graph exploration.
- **Good at:** Relatively simple graph indexing with a server and UI, and support for several graph and vector storage backends.
- **Weak at:** Indexing calls a language model repeatedly, so local runs are slow on large corpora, and the graph quality depends on the extraction model.
- **What people say:** One commenter has used LightRAG with OpenWebUI for structured documents with cross-references. Another shares a tutorial for running it on a self-hosted GPU server with Docker Compose, and a third reports wiring it to a UI through MCP.
- **Links:** [Repo](https://github.com/HKUDS/LightRAG) · [Paper](https://arxiv.org/abs/2410.05779) · [Home](https://pypi.org/project/lightrag-hku/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45447128) · [2](https://news.ycombinator.com/item?id=43762631) · [3](https://news.ycombinator.com/item?id=46618327)

### Microsoft GraphRAG

**library** · by Microsoft Research · memory need unknown · runs on cpu, nvidia, apple · licence: MIT · released 2024-07 · active

- **What it does:** A pipeline that extracts a knowledge graph from text, detects communities and writes summaries for them, then answers global and local questions over that structure. Its documentation covers both indexing and query modes.
- **Good at:** Questions that need a summary across a whole corpus, such as themes across many documents.
- **Weak at:** Indexing is costly in model calls, and the default configuration assumes a capable hosted model. The companion solution accelerator is archived, and LazyGraphRAG was not confirmed as an open-source release.
- **What people say:** Commenters find Microsoft GraphRAG functional but heavy to hack on, so one built a simpler reimplementation for study. Another built a visualizer to browse the parquet output of its indexing pipeline without extra software.
- **Links:** [Home](https://microsoft.github.io/graphrag)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42257103) · [2](https://news.ycombinator.com/item?id=41228042)

### MiniRAG

**library** · by HKUDS (University of Hong Kong) · memory need unknown · runs on cpu, nvidia, apple · licence: MIT · released 2025-01 · maintained

- **What it does:** A lightweight graph-based RAG system designed for small language models, which merges text chunks and named entities into one index and uses a simple graph retrieval step.
- **Good at:** Running graph-style retrieval with small local models where the model is weak at open-ended semantic extraction.
- **Weak at:** The paper's results are the authors' own, and the PyPI package is still at an early 0.0 version.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/HKUDS/MiniRAG) · [Paper](https://arxiv.org/abs/2501.06713) · [Home](https://pypi.org/project/minirag-hku/)

### nano-graphrag

**library** · by gusye1234 (community) · memory need unknown · runs on cpu, nvidia, apple · licence: MIT · released 2024-07 · maintained

- **What it does:** A small, hackable reimplementation of the GraphRAG pipeline in roughly a thousand lines of Python, with swappable storage backends such as FAISS and Neo4j. It simplifies global search by using only the top central communities.
- **Good at:** Reading and modifying the pipeline, and swapping storage or model components without a large framework.
- **Weak at:** It omits some features of Microsoft's GraphRAG, such as covariates, and its simplified global search changes answer behaviour on broad questions.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/gusye1234/nano-graphrag) · [Home](https://pypi.org/project/nano-graphrag/)

### PathRAG

**library** · by BUPT GAMMA Lab · memory need unknown · runs on cpu, nvidia, apple · licence: unknown (repository LICENSE not opened in this research) · released 2025-02 · maintained

- **What it does:** A graph-based RAG method that retrieves nodes for the query and then prunes the graph with a flow-based algorithm to keep relational paths, which it converts to text for the prompt.
- **Good at:** Keeping multi-hop relation chains compact in the prompt without training a model.
- **Weak at:** The reported comparisons come from the authors' own evaluations, and the paper notes that the graph construction step was not explored.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/BUPT-GAMMA/PathRAG) · [Paper](https://arxiv.org/abs/2502.14902)

### RAPTOR

**library** · by Stanford NLP · memory need unknown · runs on cpu, nvidia, apple · licence: unknown (repository LICENSE not opened in this research) · released 2024-01 · maintained

- **What it does:** A retrieval method that clusters text chunks, summarises each cluster, repeats the process to build a summary tree, and retrieves across the tree levels at query time. The reference implementation is a Python repository.
- **Good at:** Questions that need both the detail of a passage and a high-level view of a long document.
- **Weak at:** Building the tree calls a language model for each cluster, so indexing is slow, and the repository README marks parts of its documentation as work in progress.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/parthsarthi03/raptor) · [Paper](https://arxiv.org/abs/2401.18059)

### txtai

**library** · by NeuML · memory need unknown · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2020-08 · active

- **What it does:** An all-in-one embeddings database and pipeline library that combines vector, sparse and graph indexes with relational storage, and runs workflows for semantic search and LLM orchestration.
- **Good at:** Semantic search and simple retrieval pipelines in one Python package, with a local embedding model and no separate server.
- **Weak at:** Its graph features are a supporting part of a general toolkit rather than a dedicated GraphRAG pipeline, and the Python version requirement differs between older and newer release pages.
- **What people say:** One commenter finds txtai's feature set broad and its many examples helpful, though the Python idioms are dense.
- **Links:** [Repo](https://github.com/neuml/txtai) · [Home](https://pypi.org/project/txtai/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41983606)
- **Popularity:** 13,768 GitHub stars · licence on record: Apache-2.0

## Where to watch

- <https://arxiv.org/abs/2410.05779>
- <https://microsoft.github.io/graphrag>
- <https://pypi.org/project/graphrag/>
- <https://github.com/gusye1234/nano-graphrag>
- <https://github.com/OSU-NLP-Group/HippoRAG>
- <https://pypi.org/project/txtai/>
- <https://docs.cognee.ai>
- <https://help.getzep.com/graphiti/graphiti/overview>
