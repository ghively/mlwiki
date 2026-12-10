# Local chat-with-your-documents and RAG apps (AnythingLLM, RAGFlow, Kotaemon, PrivateGPT, Khoj, Onyx)

*Family: [Agent frameworks, MCP & local AI apps](README.md) · 14 entries · maturity: moving-fast · researched 2026-12-10*

Ready-made applications that index a user's own files and let them ask questions about them, with answers that cite the source passages, usually backed by a local or self-hosted language model.

**Uses:** Asking questions across a private folder of PDFs, Word files and notes without uploading them to a cloud service; Running a self-hosted team knowledge base over company documents with user accounts; Chatting with a personal archive of notes, web clippings and files from a desktop app; Building a document QA prototype with a visual pipeline editor before writing code; Searching scanned or layout-heavy documents such as tables and figures before a language model answers

## State of play

Many projects now package retrieval over local files as a finished app, either as a desktop installer or as a Docker stack. Desktop options such as AnythingLLM and GPT4All LocalDocs run on a single machine with an embedded vector store, while heavier stacks such as RAGFlow, Onyx and Kotaemon run several containers and are aimed at teams. Several projects have moved from document chat toward wider agent or API features, and PrivateGPT now presents itself mainly as an API layer. Quality depends heavily on the parsing step for PDFs and scans and on the embedding model, so the app choice matters less than how documents are converted. Older projects such as Verba and quivr have lost active maintenance and should be treated as references.

## What's still missing

Document parsing of tables, scans and complex layouts is still uneven across apps, and few of them expose a clear way to test retrieval quality on a user's own files. Heavy multi-container stacks need more memory than the 28 GB limit leaves comfortable when a large local model runs alongside them. Several projects mix an open core with enterprise or hosted editions, so licence terms should be read for each feature. Hosted and cloud editions of several names are separate products.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AnythingLLM](#anythingllm) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [GPT4All (LocalDocs)](#gpt4all-localdocs) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT | maintained |
| [h2oGPT](#h2ogpt) | tool-app | ? | ? | cpu, nvidia, amd, apple | Apache-2.0 | maintained |
| [Khoj](#khoj) | tool-app | ? | ? | cpu, nvidia, apple | AGPL-3.0 | active |
| [Kotaemon](#kotaemon) | tool-app | ? | ? | cpu, nvidia, apple | Apache-2.0 | maintained |
| [Onyx (formerly Danswer)](#onyx-formerly-danswer) | tool-app | ? | ? | cpu, nvidia | MIT for the Community Edition; enterprise directories under a separate Onyx Enterprise License | active |
| [PrivateGPT](#privategpt) | tool-app | ? | ? | cpu, nvidia, apple | Apache-2.0 | active |
| [R2R (Reasoning With Retrieval)](#r2r-reasoning-with-retrieval) | library | ? | ? | cpu, nvidia, apple | MIT | active |
| [RAGFlow](#ragflow) | tool-app | ? | ? | cpu, nvidia | unknown (repository LICENSE not opened in this research) | active |
| [SurfSense](#surfsense) | tool-app | ? | ? | cpu, nvidia, apple | Apache-2.0 | active |
| [Vane (formerly Perplexica)](#vane-formerly-perplexica) | tool-app | ? | ? | cpu, nvidia, apple | MIT | active |
| [quivr](#quivr) | library | ? | ? | cpu, nvidia, apple | Apache-2.0 (per a third-party review; not confirmed from the repository) | stale |
| [Reor](#reor) | tool-app | ? | ? | cpu, nvidia, apple | AGPL-3.0 | stale |
| [Verba](#verba) | tool-app | ? | ? | cpu, nvidia, apple | unknown (repository LICENSE not opened in this research) | stale |

## Entries

### AnythingLLM

**tool-app** · by Mintplex Labs · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released unknown · active

- **What it does:** A desktop and self-hostable app that combines document chat, workspaces and agent features, and can use a local model through a built-in runner or an external server. It uses an embedded LanceDB vector store by default, so no separate database server is required for a single user.
- **Good at:** Quick setup on a single machine, separate workspaces per topic, and a choice of local or hosted model providers.
- **Weak at:** Large multi-user deployments need more administration than the desktop build is designed for, and retrieval quality depends on the chosen embedder and chunking settings.
- **What people say:** One commenter who tried AnythingLLM alongside Open WebUI and SillyTavern disliked the large desktop install and the configuration needed before chatting with newer models.
- **Links:** [Repo](https://github.com/Mintplex-Labs/anything-llm) · [Home](https://anythingllm.com)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49717062)
- **Popularity:** 68,868 GitHub stars · licence on record: MIT

### GPT4All (LocalDocs)

**tool-app** · by Nomic AI · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2023 · maintained

- **What it does:** A desktop chat app for running local models that includes LocalDocs, a built-in retrieval feature that indexes chosen folders with an embedding model and feeds relevant passages into the chat.
- **Good at:** Offline desktop use on Windows, macOS and Linux with no account, and a simple folder-based document index.
- **Weak at:** The LocalDocs index is basic compared with dedicated RAG stacks, and some reviews suggest desktop releases have slowed, which could not be confirmed from the vendor's releases page.
- **What people say:** One commenter suggests LM Studio before GPT4All, noting GPT4All's models are quite small. Another says GPT4All was not suitable for them, without giving details.
- **Links:** [Repo](https://github.com/nomic-ai/gpt4all) · [Home](https://docs.gpt4all.io)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47704620) · [2](https://news.ycombinator.com/item?id=47705602)
- **Popularity:** 77,333 GitHub stars · licence on record: MIT

### h2oGPT

**tool-app** · by H2O.ai · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2023-06 · maintained

- **What it does:** A private LLM framework with a chat interface for querying a local document database that accepts PDFs, office files, images, audio transcripts and code, with local or hosted models behind it. It can also expose an OpenAI-compatible server.
- **Good at:** Offline document search across many file types, with a choice of model backends and an OpenAI-compatible API.
- **Weak at:** The feature set is broad, so setup and configuration are more involved than in a single-purpose app, and many forks of the repository exist with diverging features.
- **What people say:** Commenters describe h2oGPT as a feature-complete local RAG option that ingests many file types, though one says its code is messy. One user found it hallucinated when asked questions that required combining several documents, while another found its answers more detailed than PrivateGPT's.
- **Links:** [Repo](https://github.com/h2oai/h2ogpt) · [Paper](https://arxiv.org/abs/2306.08161) · [Home](https://h2o.ai)
- **Discussion:** [1](https://news.ycombinator.com/item?id=38764166) · [2](https://news.ycombinator.com/item?id=38860065) · [3](https://news.ycombinator.com/item?id=38763823)

### Khoj

**tool-app** · by Khoj AI · memory need unknown · runs on cpu, nvidia, apple · licence: AGPL-3.0 · released unknown · active

- **What it does:** A self-hostable personal AI that answers questions from a user's documents and notes and from the web, and runs scheduled automations and custom agents. It can use local models and reaches users through a browser, desktop, Obsidian and Emacs clients.
- **Good at:** Personal note and document search with access from editor plugins such as Obsidian, plus scheduled agent tasks.
- **Weak at:** The AGPL licence applies to modified network deployments, and some features are tied to its hosted service, so the self-hosted feature set should be checked against the docs.
- **What people say:** Commenters like Khoj's Obsidian plugin for fast local search over notes, with one noting the notes stay on the machine. Offline chat with Llama 2 does not handle non-English sources, and one says that needs OpenAI, though search can be configured for many languages.
- **Links:** [Repo](https://github.com/khoj-ai/khoj) · [Home](https://khoj.dev)
- **Discussion:** [1](https://news.ycombinator.com/item?id=34688179) · [2](https://news.ycombinator.com/item?id=36949800) · [3](https://news.ycombinator.com/item?id=36949934)

### Kotaemon

**tool-app** · by Cinnamon · memory need unknown · runs on cpu, nvidia, apple · licence: Apache-2.0 · released unknown · maintained

- **What it does:** An open-source RAG web interface built with Gradio, aimed at both end users and developers who want a customisable document QA pipeline. It supports multiple users, private and public collections, and citations with evidence passages in the chat view.
- **Good at:** A ready interface for document Q&A that developers can extend, with hybrid full-text and vector retrieval and figure and table parsing.
- **Weak at:** The project's docs site was not reachable during this research, and the public figures for its popularity differ across sources, so its activity level should be checked on the repository.
- **What people say:** One commenter finds Kotaemon dead simple to run locally, with decent results on the documents they tried. Another notes that it supports customization, and a third doubts stand-alone document chat tools will stay necessary as chat services add the feature.
- **Links:** [Repo](https://github.com/Cinnamon/kotaemon) · [Home](https://docsearch.algolia.com/mcp/docs/repo/cinnamon/kotaemon)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42574892) · [2](https://news.ycombinator.com/item?id=42572794)

### Onyx (formerly Danswer)

**tool-app** · by Onyx · memory need unknown · runs on cpu, nvidia · licence: MIT for the Community Edition; enterprise directories under a separate Onyx Enterprise License · released unknown · active

- **What it does:** A self-hostable chat and search platform that connects to many workplace sources and indexes them for question answering with citations. It began as the Danswer enterprise search project and runs as a multi-container Docker deployment.
- **Good at:** Connector coverage for shared workplace sources and per-user access control in a team setting.
- **Weak at:** It is a heavy multi-service deployment, not a light single-user tool. The licence is split between an MIT core and enterprise directories, so the terms must be checked for any commercial use.
- **What people say:** One long-term user praises Onyx, used since its Danswer days, for answering questions across connected sources such as Freshdesk, Google Drive and Slack. Another says that on limited use cases they found per-user permissioning hard.
- **Links:** [Repo](https://github.com/onyx-dot-app/onyx) · [Home](https://docs.openwebui.com/alternatives/onyx.md)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46049095) · [2](https://news.ycombinator.com/item?id=45430360)

### PrivateGPT

**tool-app** · by Zylon · memory need unknown · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2023 · active

- **What it does:** An open-source project that began as a private document chat tool and has been rebuilt as an API layer for local models, covering ingestion, retrieval, citations, tools and MCP support. It stores vectors in Qdrant and can run offline against a local model.
- **Good at:** Offline ingestion of common office and text formats with inline citations, and a stable API for building an application on top.
- **Weak at:** The original one-click document chat experience is no longer the project's focus, so users wanting a finished chat UI may need another front end.
- **What people say:** Commenters recommend PrivateGPT as a starting point for local RAG. One says it excels at ingesting many separate documents, while another who used it for internal procedures found text-generation-webui more customizable.
- **Links:** [Repo](https://github.com/zylon-ai/private-gpt) · [Home](https://docs.privategpt.dev)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41117538) · [2](https://news.ycombinator.com/item?id=40529607) · [3](https://news.ycombinator.com/item?id=39925549)

### R2R (Reasoning With Retrieval)

**library** · by SciPhi AI · memory need unknown · runs on cpu, nvidia, apple · licence: MIT · released 2024-02 · active

- **What it does:** A RAG server with ingestion, hybrid search, authentication, observability and a deep research API, run either from a Python package or a Docker Compose stack with Postgres. It also ships a React dashboard.
- **Good at:** Putting a full retrieval service with users, collections and an HTTP API around local or hosted models.
- **Weak at:** The feature set is large, so a single-user setup carries more moving parts than a desktop app, and the package's licence metadata is thin on PyPI.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/SciPhi-AI/R2R) · [Home](https://pypi.org/project/r2r/)

### RAGFlow

**tool-app** · by InfiniFlow · memory need unknown · runs on cpu, nvidia · licence: unknown (repository LICENSE not opened in this research) · released unknown · active

- **What it does:** A RAG engine built around deep document understanding, with a visual chunking step that tries to preserve the layout of complex files. It ships as a Docker Compose stack with a web interface, and its document engine can be Elasticsearch or Infinity.
- **Good at:** Parsing mixed documents such as Word files, slides, spreadsheets and scanned pages, with a visible chunk review step.
- **Weak at:** The Docker stack is heavy, and the default Elasticsearch setup needs host kernel tuning. The fork and version landscape is confusing, so the release tag in use must be pinned.
- **What people say:** One commenter suggests RAGFlow for building a RAG system. Another describes it as building a graph workflow to handle multi-hop question answering, which GraphRAG-style knowledge graphs do not cover on their own.
- **Links:** [Repo](https://github.com/infiniflow/ragflow) · [Home](https://hub.docker.com/r/infiniflow/ragflow)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44307724) · [2](https://news.ycombinator.com/item?id=40936350)

### SurfSense

**tool-app** · by MODSetter · memory need unknown · runs on cpu, nvidia, apple · licence: Apache-2.0 · released unknown · active

- **What it does:** A self-hosted research platform positioned as an alternative to NotebookLM, with a personal knowledge base, chat with citations, report and podcast generation, and connectors to workplace sources. It runs through Docker and can use local models served by Ollama or vLLM.
- **Good at:** Combining a private knowledge base with live connectors and cited chat in one self-hosted stack.
- **Weak at:** Breadth of connectors and features makes it a larger deployment than a simple document chat app, and several forks circulate with unofficial changes.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/MODSetter/SurfSense) · [Home](https://openalternative.co/surfsense)

### Vane (formerly Perplexica)

**tool-app** · by ItzCrazyKns · memory need unknown · runs on cpu, nvidia, apple · licence: MIT · released unknown · active

- **What it does:** A self-hosted answering engine that searches the web through SearXNG, passes the results to a language model and returns a cited answer. It is a web-search tool rather than a document-chat app, so it is listed here for comparison with local RAG setups.
- **Good at:** Cited answers to web questions with a self-hosted search backend and local models through Ollama.
- **Weak at:** It does not index a private document folder by default, and its name change from Perplexica is recent enough that older guides may describe a different version.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/ItzCrazyKns/Vane) · [Home](https://vane.app)

### quivr

**library** · by Quivr · memory need unknown · runs on cpu, nvidia, apple · licence: Apache-2.0 (per a third-party review; not confirmed from the repository) · released 2024-07 · stale

- **What it does:** The original browser-based second-brain app has been replaced in its repository by quivr-core, a Python package for adding RAG to an application.
- **Good at:** A Python library for building document retrieval into an existing project.
- **Weak at:** Repository activity was reported to have stopped in mid-2025, and the company site now markets an unrelated product, so the older browser app described in many guides no longer exists in the main repository.
- **What people say:** One 2023 commenter suggests the open-source Quivr as a fit for searching startup product documentation, if customised with a local open model.
- **Links:** [Home](https://pypi.org/project/quivr-core/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=36753182)

### Reor

**tool-app** · by Reor Project · memory need unknown · runs on cpu, nvidia, apple · licence: AGPL-3.0 · released unknown · stale

- **What it does:** A local-first desktop note app that embeds notes into a vector store, links related notes by similarity and answers questions over the notes with a local model through Ollama or an OpenAI-compatible server.
- **Good at:** Private note linking and question answering over a personal notes folder without a cloud account.
- **Weak at:** Recent activity is unclear, and one listing marks the project as archived, so it should be checked on the repository before adoption.
- **What people say:** Users ask Reor for multiple vaults like Obsidian's, automatic links to related notes, a chat-only minimized view and support for PDFs and other formats. The maintainer replies that several of these are in progress.
- **Links:** [Repo](https://github.com/reorproject/reor) · [Home](https://cdn.jsdelivr.net/gh/reorproject/reor@main/README.md)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39373185) · [2](https://news.ycombinator.com/item?id=39374292)

### Verba

**tool-app** · by Weaviate · memory need unknown · runs on cpu, nvidia, apple · licence: unknown (repository LICENSE not opened in this research) · released 2024-07 · stale

- **What it does:** A RAG chatbot from Weaviate that can run fully local with Ollama for generation and embeddings, and can start an embedded Weaviate instance on the same machine.
- **Good at:** A clear reference implementation of a configurable RAG pipeline with pluggable embedders and retrievers.
- **Weak at:** Weaviate's own blog marks the project as deprecated and no longer maintained, with issues and pull requests closed, so it is a reference rather than a base for new work.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/weaviate/Verba) · [Home](https://weaviate.io/blog/local-llm-with-verba-for-RAG)

## Where to watch

- <https://anythingllm.com>
- <https://docs.useanything.com>
- <https://github.com/Mintplex-Labs/anything-llm/releases>
- <https://docs.privategpt.dev>
- <https://khoj.dev>
- <https://docs.khoj.dev>
- <https://docs.gpt4all.io>
