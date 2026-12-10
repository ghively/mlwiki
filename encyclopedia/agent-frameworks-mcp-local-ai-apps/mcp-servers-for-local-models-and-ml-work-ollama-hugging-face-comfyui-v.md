# MCP servers for local models and ML work (Ollama, Hugging Face, ComfyUI, vector search, model lookup)

*Family: [Agent frameworks, MCP & local AI apps](README.md) · 19 entries · maturity: moving-fast · researched 2026-12-10*

MCP servers that let an AI client (Claude Desktop, Claude Code, Cursor, VS Code and similar) call local model runtimes, image and audio generators, vector databases, notebooks and experiment trackers as tools.

**Uses:** Let a coding assistant list, pull and query Ollama models running on the same machine; Drive a self-hosted ComfyUI graph from a chat client to generate images or video; Give an agent a memory layer by storing and searching embeddings in Qdrant or Chroma; Run Whisper transcription or OCR on local files as a tool call; Read and run Jupyter notebooks or MLflow traces from an assistant

## State of play

Most of this category is a thin adapter around a local tool, and the adapters appear and disappear quickly. The strongest entries are the vendor-run servers: the official Qdrant server exposes two tools (qdrant-store and qdrant-find), the Comfy-Org comfy-mcp package drives a self-hosted ComfyUI, the Datalayer Jupyter server supports both standalone and in-Jupyter modes, and MLflow ships an MCP server with its trace tools inside the mlflow package. Hugging Face publishes an open-source Hub MCP server that can run over STDIO or Streamable HTTP, alongside a hosted endpoint. Ollama itself does not speak MCP, so every Ollama option is a bridge; the most-used bridges are Python or TypeScript wrappers that expose chat, generate, embed and model-management calls as tools. Several vector-store and audio servers last released in 2025, so check dates before adopting one. The MCP specification revision 2026-07-28 deprecates Sampling and Roots, so any server built around delegating to the client's model via sampling should be expected to change.

## What's still missing

No single maintained server covers local model management, image generation, vector search and experiment tracking together. Licences are not uniform: rawveg/ollama-mcp is AGPL-3.0, which is a network-copyleft trap if you wrap it in a service. The official Hugging Face and comfy-mcp package pages did not expose a licence in the metadata that was checked, so confirm the LICENSE file before depending on them. ComfyUI Cloud and the hosted Hugging Face endpoint are SaaS and are excluded from this catalog. Milvus MCP options need Docker or Zilliz Cloud because there is no embedded mode. There is no dedicated pgvector MCP server; the nearest options are general PostgreSQL servers. Sampling-based delegation servers depend on a feature the 2026-07-28 spec deprecates.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [comfy-mcp](#comfy-mcp) | tool-app | ? | ? | cpu, nvidia, apple | not confirmed (PyPI metadata has no licence field; the repository was not opened) | maintained |
| [comfyui-mcp (artokun)](#comfyui-mcp-artokun) | tool-app | ? | ? | cpu, nvidia, apple | MIT | maintained |
| [DiffuGen](#diffugen) | tool-app | ? | ? | cpu, nvidia, apple | not confirmed (the README was opened; no licence section was checked) | maintained |
| [Hugging Face MCP server (hf-mcp-server)](#hugging-face-mcp-server-hf-mcp-server) | tool-app | ? | ? | cpu | not confirmed (a third-party listing says MIT; the LICENSE file was not opened) | maintained |
| [jupyter-mcp-server](#jupyter-mcp-server) | tool-app | ? | ? | cpu | BSD-3-Clause | maintained |
| [mcp-ollama-python](#mcp-ollama-python) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT | maintained |
| [mcp-qdrant](#mcp-qdrant) | tool-app | ? | ? | cpu | MIT | maintained |
| [mcp-server-qdrant](#mcp-server-qdrant) | tool-app | ? | ? | cpu, nvidia | Apache-2.0 (stated in the official docs summary; the PyPI licence field is empty) | maintained |
| [MLflow MCP server (bundled with MLflow)](#mlflow-mcp-server-bundled-with-mlflow) | tool-app | ? | ? | cpu | Apache-2.0 (PyPI classifier for the mlflow package) | maintained |
| [PaddleOCR MCP server](#paddleocr-mcp-server) | tool-app | ? | ? | cpu, nvidia | not confirmed (the PaddleOCR licence was not checked) | maintained |
| [PocketMCP](#pocketmcp) | tool-app | ? | ? | cpu | not confirmed (not checked) | active |
| [whisper-telegram-mcp](#whisper-telegram-mcp) | tool-app | ? | ? | cpu, nvidia, apple | MIT | maintained |
| [whisper-transcribe-mcp](#whisper-transcribe-mcp) | tool-app | ? | ? | cpu, nvidia, apple | MIT | maintained |
| [chroma-mcp](#chroma-mcp) | tool-app | ? | ? | cpu | Apache-2.0 | stale |
| [mcp-ollama](#mcp-ollama) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT | stale |
| [mcp-server-duckdb](#mcp-server-duckdb) | tool-app | ? | ? | cpu | MIT | stale |
| [mcp-server-milvus](#mcp-server-milvus) | tool-app | ? | ? | cpu, nvidia | Apache-2.0 | stale |
| [ollama-mcp](#ollama-mcp) | tool-app | ? | ? | cpu, nvidia, amd, apple | AGPL-3.0 | stale |
| [polars-mcp (r-brink)](#polars-mcp-r-brink) | tool-app | ? | ? | cpu | not confirmed (PyPI metadata has no licence field) | stale |

## Entries

### comfy-mcp

**tool-app** · by Comfy-Org · memory need unknown · runs on cpu, nvidia, apple · licence: not confirmed (PyPI metadata has no licence field; the repository was not opened) · released 2026-08 · maintained

- **What it does:** Official Python MCP server, built on comfy-cli, that lets Claude Code, Claude Desktop or Cursor drive a self-hosted ComfyUI instance.
- **Good at:** Vendor-maintained and aligned with ComfyUI's own CLI, so it tracks ComfyUI conventions.
- **Weak at:** Requires a running ComfyUI server; the official cloud MCP at cloud.comfy.org is SaaS and excluded.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/Comfy-Org/comfy-mcp) · [Home](https://docs.comfy.org/agent-tools/mcp)

### comfyui-mcp (artokun)

**tool-app** · by artokun · memory need unknown · runs on cpu, nvidia, apple · licence: MIT · released 2026-02 · maintained

- **What it does:** MCP server and Claude Code plugin that controls a local ComfyUI instance, installable through npx.
- **Good at:** Works both as an MCP server and as a Claude Code plugin; npm package was updated in December 2026.
- **Weak at:** Single-maintainer project; behaviour was checked only through package metadata and search summaries.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/artokun/comfyui-mcp) · [Home](https://registry.npmjs.org/comfyui-mcp)

### DiffuGen

**tool-app** · by CLOUDWERX-DEV · memory need unknown · runs on cpu, nvidia, apple · licence: not confirmed (the README was opened; no licence section was checked) · released unknown · maintained

- **What it does:** Local image generator MCP server built on stable-diffusion.cpp, exposing Stable Diffusion and Flux generation tools with an installer that downloads models.
- **Good at:** Runs without ComfyUI or Automatic1111 and includes an OpenAPI REST option alongside MCP.
- **Weak at:** Large model downloads; hardware support was not checked beyond the README; activity was not verified.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/cloudwerx-dev/diffugen) · [Home](https://cdn.jsdelivr.net/gh/cloudwerx-dev/diffugen@main/README.md)

### Hugging Face MCP server (hf-mcp-server)

**tool-app** · by Hugging Face · memory need unknown · runs on cpu · licence: not confirmed (a third-party listing says MIT; the LICENSE file was not opened) · released unknown · maintained

- **What it does:** Official Hugging Face MCP server that lets an assistant search Hub models, datasets and docs; the source is published and it can run locally over STDIO or as a Streamable HTTP endpoint.
- **Good at:** First-party, follows Hub changes, and self-hostable without a SaaS dependency for the STDIO mode.
- **Weak at:** Uses a Hugging Face account token for Hub access; it looks up models rather than running them, and the hosted endpoint is outside this catalog.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/huggingface/hf-mcp-server) · [Home](https://huggingface.co/docs/hub/hf-mcp-server)

### jupyter-mcp-server

**tool-app** · by Datalayer · memory need unknown · runs on cpu · licence: BSD-3-Clause · released 2025-02 · maintained

- **What it does:** MCP server that lets an agent read, edit and execute notebook cells on a remote Jupyter server over HTTP or WebSockets; runs standalone or as an extension inside Jupyter Server.
- **Good at:** Live notebook control with a documented dual-mode design; actively released in late 2026.
- **Weak at:** The extension mode supports only Streamable HTTP; it pairs with a separate code-sandboxes package for execution.
- **What people say:** One commenter says that once Claude is connected, it can run code on a live notebook kernel, and they let it write, run and debug notebooks end to end. Another used it in a Docker port of a code-runner project.
- **Links:** [Repo](https://github.com/datalayer/jupyter-mcp-server) · [Home](https://pypi.org/project/jupyter-mcp-server/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47985755) · [2](https://news.ycombinator.com/item?id=44845323)

### mcp-ollama-python

**tool-app** · by pblagoje · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2026-02 · maintained

- **What it does:** MCP server that exposes a local Ollama daemon to MCP clients as tools for chat, generate, embed and model management.
- **Good at:** Covers more of the Ollama API than the minimal bridges, including embeddings; has a companion VS Code extension.
- **Weak at:** Needs a running Ollama daemon; tool-calling quality depends on the open model chosen, which is less reliable than frontier cloud models.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/pblagoje/mcp-ollama-python) · [Home](https://pypi.org/project/mcp-ollama-python/)

### mcp-qdrant

**tool-app** · by avaazquezz · memory need unknown · runs on cpu · licence: MIT · released 2026-08 · maintained

- **What it does:** Community MCP server that exposes much of the Qdrant API as individual tools, in contrast to the official two-tool server.
- **Good at:** Broader API coverage for collection and point operations.
- **Weak at:** Not the official Qdrant server; a larger tool surface uses more of the client's context window.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/avaazquezz/Qdrant-MCP) · [Home](https://pypi.org/project/mcp-qdrant/)

### mcp-server-qdrant

**tool-app** · by Qdrant · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 (stated in the official docs summary; the PyPI licence field is empty) · released 2024-12 · maintained

- **What it does:** Official Qdrant MCP server that works as a memory layer, exposing qdrant-store and qdrant-find tools; runs through uvx or Docker and supports a remote transport.
- **Good at:** Small, two-tool surface that is easy to reason about; vendor docs cover Claude Code and Claude Desktop setup.
- **Weak at:** Only stores and finds; no collection management. Qdrant docs distinguish it from the Qdrant Cloud management server.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/qdrant/mcp-server-qdrant) · [Home](https://qdrant.tech/documentation/qdrant-mcp/oss/)

### MLflow MCP server (bundled with MLflow)

**tool-app** · by Databricks / MLflow project · memory need unknown · runs on cpu · licence: Apache-2.0 (PyPI classifier for the mlflow package) · released unknown · maintained

- **What it does:** MCP server included in the mlflow package (installed with the mcp extra, MLflow 3.5.1 or later) that exposes trace search, performance analysis and feedback logging to coding assistants.
- **Good at:** Official and shipped with MLflow, so it follows the tracking API; covers trace management end to end.
- **Weak at:** Focused on traces rather than the model registry; community mlflow-mcp projects with different scope share the name.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/mlflow/mlflow) · [Home](https://mlflow.org/docs/latest)

### PaddleOCR MCP server

**tool-app** · by PaddlePaddle · memory need unknown · runs on cpu, nvidia · licence: not confirmed (the PaddleOCR licence was not checked) · released unknown · maintained

- **What it does:** MCP server from PaddleOCR that runs PP-OCRv5 text detection and recognition locally on images and PDFs, with a lighter mobile model option.
- **Good at:** Specialist OCR model exposed as one tool; suits offline or privacy-sensitive documents.
- **Weak at:** Local mode needs a suitable environment and hardware; licence and install footprint were not verified here.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://www.paddleocr.ai/main/en/version3.x/integrations/mcp_server.html)

### PocketMCP

**tool-app** · by ksankar · memory need unknown · runs on cpu · licence: not confirmed (not checked) · released unknown · active

- **What it does:** Local-first MCP server that embeds personal document segments with MiniLM and stores vectors in SQLite using sqlite-vec for similarity search.
- **Good at:** Fully local retrieval over personal documents with no cloud service.
- **Weak at:** Text-based PDFs only (no OCR); small community project with limited evidence of maintenance.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://dev.to/ksankar/pocketmcp-running-a-local-first-mcp-server-3eao)

### whisper-telegram-mcp

**tool-app** · by abid-mahdi · memory need unknown · runs on cpu, nvidia, apple · licence: MIT · released 2026-03 · maintained

- **What it does:** MCP server that transcribes Telegram voice notes with local faster-whisper and can reply with speech via Kokoro, OpenAI or macOS say.
- **Good at:** One of the few entries that combines local transcription with local text-to-speech.
- **Weak at:** Built around Telegram voice messages; one release so far; OpenAI transcription needs an API key.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/abid-mahdi/whisper-telegram-mcp) · [Home](https://pypi.org/pypi/whisper-telegram-mcp/json)

### whisper-transcribe-mcp

**tool-app** · by ZahiriNatZuke · memory need unknown · runs on cpu, nvidia, apple · licence: MIT · released 2026-05 · maintained

- **What it does:** MCP server that transcribes audio with local faster-whisper, with an optional OpenAI API backend.
- **Good at:** Local-first by default; works on macOS, Windows and Linux with Claude Desktop and Claude Code according to its description.
- **Weak at:** Transcription only; no text-to-speech and no diarisation mentioned in the sources checked.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/ZahiriNatZuke/whisper-transcribe-mcp) · [Home](https://pypi.org/project/whisper-transcribe-mcp/)

### chroma-mcp

**tool-app** · by Chroma (chroma-core) · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2025-02 · stale

- **What it does:** Chroma's MCP server, with around 13 tools and an ephemeral mode started by uvx plus a persistent mode that keeps data in a local directory.
- **Good at:** Quickest local vector store to try, with several embedding providers.
- **Weak at:** Last PyPI release was in August 2025; one review reports it lags the core Chroma library.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/chroma-core/chroma-mcp) · [Home](https://pypi.org/project/chroma-mcp/)

### mcp-ollama

**tool-app** · by emgeee · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2025-02 · stale

- **What it does:** Small MCP server exposing list_models, show_model and ask_model tools for a local Ollama instance.
- **Good at:** Minimal surface that is easy to read and audit.
- **Weak at:** Last PyPI release was in February 2025; no embedding or model-pull tools.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/emgeee/mcp-ollama) · [Home](https://pypi.org/project/mcp-ollama/)

### mcp-server-duckdb

**tool-app** · by ktanaka101 · memory need unknown · runs on cpu · licence: MIT · released 2024-11 · stale

- **What it does:** MCP server giving an assistant SQL access to DuckDB databases and files.
- **Good at:** Simple, embedded analytics store with no server process needed.
- **Weak at:** Last PyPI release was in May 2025.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/ktanaka101/mcp-server-duckdb) · [Home](https://pypi.org/project/mcp-server-duckdb/)

### mcp-server-milvus

**tool-app** · by danchev · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 · released 2025-05 · stale

- **What it does:** Community Milvus MCP server offering vector collection and search tools over stdio or SSE transports; one of several Milvus MCP projects.
- **Good at:** Multiple search modes according to a third-party review.
- **Weak at:** No embedded mode, so it needs a Milvus instance in Docker or Zilliz Cloud; last PyPI release was in November 2025.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/danchev/mcp-server-milvus) · [Home](https://pypi.org/project/mcp-server-milvus/)

### ollama-mcp

**tool-app** · by rawveg · memory need unknown · runs on cpu, nvidia, amd, apple · licence: AGPL-3.0 · released 2025-11 · stale

- **What it does:** TypeScript MCP server that wraps the Ollama SDK as MCP tools for clients such as Claude Desktop and Cline.
- **Good at:** Broad wrapper over the Ollama SDK surface; can also reach cloud models when an API key is supplied.
- **Weak at:** AGPL-3.0 network-copyleft licence; last npm publish activity was in November 2025.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/rawveg/ollama-mcp) · [Home](https://registry.npmjs.org/ollama-mcp)

### polars-mcp (r-brink)

**tool-app** · by r-brink · memory need unknown · runs on cpu · licence: not confirmed (PyPI metadata has no licence field) · released 2025-11 · stale

- **What it does:** MCP server that serves Polars API reference and conceptual guides, introspected from the installed Polars package, to coding assistants.
- **Good at:** Helps an assistant write correct Polars code against the installed version.
- **Weak at:** Documentation helper, not a data-manipulation tool; last PyPI release was January 2026. Other Polars servers (CSV and SQL analysts) are community projects of unclear maintenance.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/r-brink/polars-mcp) · [Home](https://pypi.org/project/polars-mcp/)

## Where to watch

- <https://modelcontextprotocol.io/specification/2026-07-28/changelog.md>
- <https://qdrant.tech/documentation/qdrant-mcp/oss/>
- <https://docs.comfy.org/agent-tools/mcp>
- <https://huggingface.co/docs/hub/hf-mcp-server>
- <https://huggingface.co/blog/building-hf-mcp>
- <https://mlflow.org/docs/latest>
