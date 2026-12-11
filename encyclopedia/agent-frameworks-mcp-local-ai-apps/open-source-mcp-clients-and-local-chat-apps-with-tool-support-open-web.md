# Open-source MCP clients and local chat apps with tool support (Open WebUI, LibreChat, Cherry Studio, Goose, 5ire, mcphost, oterm)

*Family: [Agent frameworks, MCP & local AI apps](README.md) · 17 entries · maturity: moving-fast · researched 2026-12-10*

Chat applications and command-line clients that act as MCP hosts, letting a local or self-hosted model call tools from the MCP servers the user configures.

**Uses:** Chat with a local model that can read files through a filesystem MCP server; Use one chat UI for several MCP servers, with per-user settings; Run a terminal chat that calls MCP tools against a local Ollama model; Drive a coding agent in which every extension is an MCP server; Connect a desktop assistant to a remote MCP server that needs OAuth; Test a local model's tool calling before building a workflow on it

## State of play

Most MCP hosts now support stdio servers, and several also accept streamable HTTP, which is the transport the current specification favours. Open WebUI added native Streamable HTTP support in its recent releases and points users to mcpo for stdio servers. Desktop apps such as LM Studio, Jan, Msty, Cherry Studio, 5ire and Witsy let a user edit a config file or settings page and run tools against a local model. Goose treats each extension as an MCP server and is the most agent-focused of the set. Terminal clients such as oterm and mcp-cli target Ollama users. Whether a local model actually calls a tool correctly depends more on the model than on the host: an independent evaluation published by Docker found wide differences between local models on tool selection and parameter accuracy.

## What's still missing

Small models (roughly 8B parameters and below) are often unreliable at multi-step tool calls, and the hosts cannot fix that. Several popular hosts are closed source or source-available (LM Studio and Msty are proprietary freeware), and some open source ones have unclear or split licences (5ire, Cherry Studio's commercial licence). MCP support in several apps is marked experimental or documented inconsistently between versions. Context-window use grows with every tool schema, so many enabled tools can slow or confuse a local model.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [5ire](#5ire) | tool-app | ? | ? | cpu, nvidia, amd, apple | unclear: sources conflict (GPL-3.0 or a modified Apache-2.0 with non-commercial terms) | maintained |
| [AnythingLLM](#anythingllm) | tool-app | ? | ? | cpu, nvidia, amd, apple | unknown | active |
| [Chatbox](#chatbox) | tool-app | ? | ? | cpu, nvidia, amd, apple | GPL-3.0 for the Community Edition (per the repository listing on awesome.ecosyste.ms); the official build is not open source | active |
| [Cherry Studio](#cherry-studio) | tool-app | ? | ? | cpu, nvidia, amd, apple | AGPL-3.0 (community edition; a commercial licence is sold separately) | active |
| [fast-agent](#fast-agent) | library | ? | ? | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Goose](#goose) | tool-app | ? | ? | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Jan](#jan) | tool-app | ? | ? | cpu, nvidia, amd, apple | Apache-2.0 (per the official site; one fork lists AGPL-3.0) | active |
| [LibreChat](#librechat) | tool-app | ? | ? | cpu, nvidia, amd, apple | unknown | active |
| [LM Studio](#lm-studio) | tool-app | ? | ? | cpu, nvidia, amd, apple | proprietary freeware (closed source) | active |
| [LobeChat](#lobechat) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT (per the npm package metadata; the repository licence was not read) | active |
| [mcp-cli (chrishayuk)](#mcp-cli-chrishayuk) | tool-app | ? | ? | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Msty Studio](#msty-studio) | tool-app | ? | ? | cpu, nvidia, amd, apple | proprietary freeware (closed source) | active |
| [Open WebUI](#open-webui) | tool-app | ? | ? | cpu, nvidia, amd, apple | Open WebUI License (custom licence; read the licence text) | active |
| [oterm](#oterm) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [Page Assist](#page-assist) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT License (Mozilla Add-ons listing) | active |
| [Witsy](#witsy) | tool-app | ? | ? | cpu, nvidia, amd, apple | Apache-2.0 | maintained |
| [mcphost](#mcphost) | tool-app | ? | ? | cpu, nvidia, amd, apple | unknown | stale |

## Entries

### 5ire

**tool-app** · by nanbingxyz (community) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: unclear: sources conflict (GPL-3.0 or a modified Apache-2.0 with non-commercial terms) · released unknown · maintained

- **What it does:** Cross-platform desktop AI assistant and MCP client with a local knowledge base and support for several model providers.
- **Good at:** Simple desktop client with MCP tools and a knowledge base in one window.
- **Weak at:** Several forks exist with different feature sets; the licence needs checking in the main repository.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/nanbingxyz/5ire) · [Home](https://5ire.app/)

### AnythingLLM

**tool-app** · by Mintplex Labs · memory need unknown · runs on cpu, nvidia, amd, apple · licence: unknown · released unknown · active

- **What it does:** Document chat and agent app that can be self-hosted; in Docker deployments MCP servers are defined in a config file or the UI and started on demand.
- **Good at:** Combines document chat with agents and MCP tools in one app.
- **Weak at:** Desktop MCP support is documented inconsistently between pages; check the release notes for the version you run.
- **What people say:** One commenter who tried AnythingLLM alongside Open WebUI and SillyTavern disliked the large desktop install and the configuration needed before chatting with newer models.
- **Links:** [Repo](https://github.com/Mintplex-Labs/anything-llm) · [Home](https://docs.anythingllm.com/mcp-compatibility/overview)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49717062)
- **Popularity:** 68,868 GitHub stars · licence on record: MIT

### Chatbox

**tool-app** · by Chatbox AI · memory need unknown · runs on cpu, nvidia, amd, apple · licence: GPL-3.0 for the Community Edition (per the repository listing on awesome.ecosyste.ms); the official build is not open source · released unknown · active

- **What it does:** Desktop chat client for Windows, macOS and Linux that can connect to a local Ollama server as well as to hosted model APIs.
- **Good at:** A native desktop app, with a published guide for connecting it to an Ollama server on another machine.
- **Weak at:** Only the Community Edition is open source. The official GitHub repository could not be opened from the session used for this check, so the licence comes from a listing.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/chatboxai/chatbox) · [Home](https://chatboxai.app)

### Cherry Studio

**tool-app** · by CherryHQ · memory need unknown · runs on cpu, nvidia, amd, apple · licence: AGPL-3.0 (community edition; a commercial licence is sold separately) · released unknown · active

- **What it does:** Desktop multi-provider chat client with MCP server support and connections to local model servers.
- **Good at:** Single desktop app covering many providers and MCP servers.
- **Weak at:** Commercial use needs the licence terms checked; much of the documentation is in Chinese.
- **What people say:** Commenters describe Cherry Studio as a nice desktop GUI for local and cloud models, and one uses it as their daily app. Another notes it has no reranking for document questions, and another says it works well with a fast cloud API for everyday tasks.
- **Links:** [Repo](https://github.com/CherryHQ/cherry-studio) · [Home](https://cherryai.com.cn/docs/zh-cn/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47795866) · [2](https://news.ycombinator.com/item?id=47531569) · [3](https://news.ycombinator.com/item?id=46053347) · [4](https://news.ycombinator.com/item?id=45442636)

### fast-agent

**library** · by fast-agent project · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-02 · active

- **What it does:** Python framework for defining and evaluating agents that use MCP servers, with a command-line workflow and agent-to-agent support.
- **Good at:** Scriptable agents with MCP tools and built-in evaluation helpers.
- **Weak at:** The MCP behaviour is only as reliable as the chosen model's tool calling.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://pypi.org/project/fast-agent-mcp/)

### Goose

**tool-app** · by Block · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released unknown · active

- **What it does:** Local agent app and CLI that drives an LLM through tool calls; every extension, built-in ones included, is an MCP server, and a directory lists installable extensions.
- **Good at:** Coding and file tasks through MCP extensions, with a desktop app and a command line.
- **Weak at:** Its own docs advise keeping fewer than 25 tools enabled across all extensions for best results.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/block/goose) · [Home](https://goose-docs.ai/)

### Jan

**tool-app** · by janhq · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 (per the official site; one fork lists AGPL-3.0) · released unknown · active

- **What it does:** Offline desktop chat app that runs local models, can also connect to hosted providers, runs a local OpenAI-compatible server, and acts as an MCP host.
- **Good at:** Local-first desktop app with a built-in model runner and a local API.
- **Weak at:** MCP support has been described as experimental and may need enabling in the settings.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/janhq/jan) · [Home](https://docs.jan.ai/desktop)
- **Popularity:** 46,354 GitHub stars

### LibreChat

**tool-app** · by danny-avila (community) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: unknown · released unknown · active

- **What it does:** Self-hosted multi-provider chat platform in which MCP servers are configured in librechat.yaml or the UI, including per-user connections and OAuth.
- **Good at:** Agents and MCP servers in one multi-user interface.
- **Weak at:** Built for server deployment rather than a single desktop install.
- **What people say:** Commenters run LibreChat as a self-hosted front end, often with search tools such as SearXNG or Tavily attached. One praises its UI but says they reach for another tool more often, and another uses it as the chat layer for a work team.
- **Links:** [Home](https://www.librechat.ai/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50402954) · [2](https://news.ycombinator.com/item?id=50019131) · [3](https://news.ycombinator.com/item?id=49866766) · [4](https://news.ycombinator.com/item?id=49561074)

### LM Studio

**tool-app** · by LM Studio · memory need unknown · runs on cpu, nvidia, amd, apple · licence: proprietary freeware (closed source) · released unknown · active

- **What it does:** Desktop app for running local models with a chat UI and a developer API; acts as an MCP host through an mcp.json file, and remote servers can be added by URL.
- **Good at:** Polished local model runner with a documented MCP host and per-request server options in its API.
- **Weak at:** Closed source; MCP servers run as local processes with access to files and the network, and the docs warn to install only trusted servers.
- **What people say:** Commenters are split on LM Studio. Two urge readers to move to newer stacks, and one suggests Unsloth Desktop for finding better settings, then copying them into LM Studio. An AMD user reports slow generation with full GPU offload and asks why.
- **Links:** [Home](https://lmstudio.ai/docs/app/mcp)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50821670) · [2](https://news.ycombinator.com/item?id=50821659) · [3](https://news.ycombinator.com/item?id=50760997) · [4](https://news.ycombinator.com/item?id=50759426)

### LobeChat

**tool-app** · by LobeHub · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT (per the npm package metadata; the repository licence was not read) · released unknown · active

- **What it does:** Self-hosted chat workspace that can connect many model providers, MCP tools, memory and a knowledge base, according to the project site.
- **Good at:** Broad feature set in one app, covering model providers, MCP tool connections, memory and a knowledge base.
- **Weak at:** A large application with many features, so it is heavier to run than a single-purpose desktop chat client. The licence conflicts across comparison pages, so the repository LICENSE file should be read before redistributing.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/lobehub/lobe-chat) · [Home](https://lobehub.com)

### mcp-cli (chrishayuk)

**tool-app** · by chrishayuk (community) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2024-12 · active

- **What it does:** Command-line MCP client with an interactive shell that defaults to a local Ollama model and can also use other providers.
- **Good at:** Quick tool testing from a terminal without a chat front end.
- **Weak at:** Terminal-only; its defaults favour one local model family.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://pypi.org/project/mcp-cli/)

### Msty Studio

**tool-app** · by Msty (msty.ai) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: proprietary freeware (closed source) · released unknown · active

- **What it does:** Desktop local-AI app with a Toolbox for MCP and live-context tools, and a sidecar that serves local models through an Ollama-compatible API.
- **Good at:** Local model management and MCP tools in one desktop app that is free to use.
- **Weak at:** Closed source; the public docs say little about tool calling for local models specifically.
- **What people say:** One commenter says the Msty desktop app is pretty good but lacked MCP tool support, and that the newer Msty Studio was then only available with a license.
- **Links:** [Home](https://msty.ai/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44744183)

### Open WebUI

**tool-app** · by Open WebUI project · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Open WebUI License (custom licence; read the licence text) · released 2024-05 · active

- **What it does:** Self-hosted web chat front end for local and API models; since v0.6.31 it can connect directly to Streamable HTTP MCP servers, and stdio servers go through mcpo.
- **Good at:** Multi-user accounts, model management and a broad set of front-end features in one web app.
- **Weak at:** Native MCP support is Streamable HTTP only; stdio servers need a bridge.
- **What people say:** Commenters run Open WebUI as the front end for local models, often as a Docker container on a home server with llama.cpp or LiteLLM behind it. One calls a customized setup pretty great, and another says it has replaced most of their conversational cloud use.
- **Links:** [Home](https://openwebui.com/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50698593) · [2](https://news.ycombinator.com/item?id=50604665) · [3](https://news.ycombinator.com/item?id=50594364) · [4](https://news.ycombinator.com/item?id=50562661)

### oterm

**tool-app** · by ggozad (community) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2023-10 · active

- **What it does:** Terminal chat client for Ollama and other pydantic-ai-supported providers, with MCP tool and prompt support.
- **Good at:** Keyboard-driven chat in a terminal with tools and prompts from MCP servers.
- **Weak at:** Terminal interface only; tool use still depends on the model's function-calling ability.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/ggozad/oterm) · [Home](https://pypi.org/project/oterm/)

### Page Assist

**tool-app** · by n4ze3m · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT License (Mozilla Add-ons listing) · released unknown · active

- **What it does:** Browser extension that uses locally running AI models to assist with web browsing, with a web UI for chatting with those models.
- **Good at:** Installs as a browser add-on, with no separate server application to set up for basic use.
- **Weak at:** Built around the browser session, so it is not a general agent or tool host. The listing was last updated on 2026-12-07.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/n4ze3m/page-assist) · [Home](https://addons.mozilla.org/firefox/addon/page-assist)

### Witsy

**tool-app** · by nbonamy · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2024-11 · maintained

- **What it does:** Cross-platform desktop AI assistant that acts as an MCP client, connecting several servers at once and running local models through Ollama.
- **Good at:** Multiple MCP servers and several providers in one desktop app.
- **Weak at:** Setup happens through the settings UI; no separately documented, hand-editable config file was confirmed.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/nbonamy/witsy) · [Home](https://registry.npmjs.org/witsy)

### mcphost

**tool-app** · by mark3labs · memory need unknown · runs on cpu, nvidia, amd, apple · licence: unknown · released unknown · stale

- **What it does:** Go command-line host that connects Ollama and other providers to MCP servers, configured through a YAML or JSON file.
- **Good at:** Single binary that bridges a local Ollama model to MCP servers.
- **Weak at:** The repository was archived by its owner in April 2026, so it is read-only; tool calling depends on the chosen model.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/mark3labs/mcphost) · [Home](https://pkg.go.dev/github.com/mark3labs/mcphost)

## Where to watch

- <https://www.docker.com/blog/local-llm-tool-calling-a-practical-evaluation/>
- <https://openwebui.com/>
- <https://www.librechat.ai/docs/features/mcp>
- <https://goose-docs.ai/>
- <https://lmstudio.ai/docs/app/mcp>
- <https://docs.jan.ai/desktop>
- <https://docs.anythingllm.com/mcp-compatibility/overview>
