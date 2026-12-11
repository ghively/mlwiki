# MCP SDKs, gateways, proxies and inspectors (official SDKs, FastMCP, MCP Inspector, mcpo, Docker MCP Gateway, ToolHive)

*Family: [Agent frameworks, MCP & local AI apps](README.md) · 18 entries · maturity: moving-fast · researched 2026-12-10*

Libraries, servers and proxies that let an AI application expose tools to a model, move MCP traffic between transports, route it through one gateway, and inspect or scan MCP servers.

**Uses:** Write a small MCP server that exposes a Python function as a tool; Bridge a stdio-only MCP server so a remote HTTP client can reach it; Publish MCP tools as OpenAPI endpoints for a chat front end; Run several MCP servers behind one endpoint with access rules; Test a server's tools by hand before wiring it into an app; Scan MCP configs and tool descriptions for injected or poisoned instructions

## State of play

The protocol has official SDKs in Python, TypeScript, Go, Rust, C#, Java and Kotlin, and the Python and TypeScript packages are published on PyPI and npm with MIT licences. FastMCP, a separate Python framework now maintained by Prefect, is the most common way to write Python servers because it builds schemas from type hints. Local users mostly run servers as stdio child processes and use a bridge such as mcp-proxy, mcpo or mcp-remote when a client only speaks one transport. Gateways (Docker MCP Gateway, ToolHive, MetaMCP, IBM ContextForge, LiteLLM) add container isolation, namespaces, auth and a single endpoint, and are heavier than a single process. Security scanning for tool poisoning is a newer layer, and Snyk's scanner is the most visible example. Major version jumps in FastMCP and changing transport defaults have caused breakage, so pin versions.

## What's still missing

Gateways are mostly built for servers and teams rather than one laptop, and several need Docker or Kubernetes. Some projects are open source with the enterprise tier kept separate, and some licences are not clearly stated on the project pages. Tool-poisoning defences are heuristic; no scanner catches every injected instruction. Resource and prompt support differs between bridges, so check which MCP features each one forwards.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Docker MCP Gateway](#docker-mcp-gateway) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [FastMCP](#fastmcp) | library | ? | ? | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [IBM ContextForge MCP Gateway](#ibm-contextforge-mcp-gateway) | tool-app | ? | ? | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [LiteLLM MCP gateway](#litellm-mcp-gateway) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [MCP C# SDK (ModelContextProtocol)](#mcp-c-sdk-modelcontextprotocol) | library | ? | ? | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [MCP Go SDK (go-sdk)](#mcp-go-sdk-go-sdk) | library | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [MCP Inspector](#mcp-inspector) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT and Apache-2.0 (licensing transition, see LICENSE) | active |
| [MCP Java SDK](#mcp-java-sdk) | library | ? | ? | cpu, nvidia, amd, apple | unknown | active |
| [MCP Kotlin SDK](#mcp-kotlin-sdk) | library | ? | ? | cpu, nvidia, amd, apple | unknown | active |
| [MCP Python SDK (mcp)](#mcp-python-sdk-mcp) | library | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [MCP Rust SDK (rmcp)](#mcp-rust-sdk-rmcp) | library | ? | ? | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [MCP TypeScript SDK (@modelcontextprotocol/sdk)](#mcp-typescript-sdk-modelcontextprotocolsdk) | library | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [mcp-proxy (sparfenyuk)](#mcp-proxy-sparfenyuk) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [mcp-remote](#mcp-remote) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [mcp-use](#mcp-use) | library | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [mcpo (MCP-to-OpenAPI proxy)](#mcpo-mcp-to-openapi-proxy) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [Snyk Agent Scan (formerly mcp-scan)](#snyk-agent-scan-formerly-mcp-scan) | tool-app | ? | ? | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [ToolHive](#toolhive) | tool-app | ? | ? | cpu, nvidia, amd, apple | unknown | active |

## Entries

### Docker MCP Gateway

**tool-app** · by Docker · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2025-07 · active

- **What it does:** Docker CLI plugin and gateway that runs MCP servers as containers, centralises their configuration and credentials, and exposes them to clients through one endpoint.
- **Good at:** Container isolation per server with a catalog of ready-made servers.
- **Weak at:** Needs Docker; the enterprise governance layer is a separate invite-only offering.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/docker/mcp-gateway) · [Home](https://docs.docker.com/ai/mcp-catalog-and-toolkit/mcp-gateway/)

### FastMCP

**library** · by Prefect (standalone project) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2024 · active

- **What it does:** Python framework that turns decorated functions into MCP tools, resources and prompts, generating schemas from type hints, with client and testing helpers.
- **Good at:** Very short server code; widely used for quick local tool servers.
- **Weak at:** Major version changes have broken pinned code, so pin the version.
- **What people say:** Users ask how to test a FastMCP server with a REST call from Postman or curl instead of an MCP client. Other threads report 'SSE connection not established' errors in MCP Inspector and a client timing out during session initialization.
- **Links:** [Repo](https://github.com/PrefectHQ/fastmcp) · [Home](https://pypi.org/project/fastmcp/)
- **Discussion:** [1](https://stackoverflow.com/questions/79713188) · [2](https://stackoverflow.com/questions/79582846) · [3](https://stackoverflow.com/questions/79692462)

### IBM ContextForge MCP Gateway

**tool-app** · by IBM (open source, no official IBM support per its README) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-06 · active

- **What it does:** Open source registry and proxy that federates MCP servers, A2A agents and REST or gRPC APIs under one gateway with governance, discovery and observability.
- **Good at:** Broadest scope of the gateways here; one place for several kinds of tool endpoints.
- **Weak at:** Heavy for a single machine; the README states it has no official IBM support.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/IBM/mcp-context-forge) · [Home](https://ibm.github.io/mcp-context-forge/)

### LiteLLM MCP gateway

**tool-app** · by BerriAI (LiteLLM) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2023-07 · active

- **What it does:** Part of the LiteLLM proxy that exposes MCP tools through one endpoint, with access controlled per virtual key and per team.
- **Good at:** Useful when the same proxy already routes model traffic.
- **Weak at:** Only worth it if you already run the LiteLLM proxy; the configuration surface is large.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://pypi.org/project/litellm/)

### MCP C# SDK (ModelContextProtocol)

**library** · by Model Context Protocol project with Microsoft · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released unknown · active

- **What it does:** The official .NET SDK for MCP servers and clients, distributed as a NuGet package.
- **Good at:** Attribute-based tool declarations for .NET developers.
- **Weak at:** Mostly used inside .NET tooling; Python or TypeScript are more common for quick local servers.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://www.nuget.org/packages/ModelContextProtocol)

### MCP Go SDK (go-sdk)

**library** · by Model Context Protocol project with Google · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released unknown · active

- **What it does:** The official Go SDK for building MCP clients and servers as Go packages.
- **Good at:** Compiles to a single static binary, which suits small local servers.
- **Weak at:** Smaller ecosystem of examples than Python or TypeScript.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://pkg.go.dev/github.com/modelcontextprotocol/go-sdk)

### MCP Inspector

**tool-app** · by Model Context Protocol project · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT and Apache-2.0 (licensing transition, see LICENSE) · released 2024-11 · active

- **What it does:** Browser UI and command-line tool that connects to an MCP server, lists its tools, prompts and resources, and calls them by hand.
- **Good at:** Quick manual testing of a server before it is used by a model.
- **Weak at:** Its local proxy can start processes, so it should not be exposed to untrusted networks.
- **What people say:** Commenters point to MCP Inspector as a useful interactive and command-line tool for probing servers. One says it is handy for seeing how a client discovers and calls capabilities, and another says few developers actually use it.
- **Links:** [Repo](https://github.com/modelcontextprotocol/inspector) · [Home](https://registry.npmjs.org/@modelcontextprotocol/inspector)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49178388) · [2](https://news.ycombinator.com/item?id=48767873) · [3](https://news.ycombinator.com/item?id=49183047)

### MCP Java SDK

**library** · by Model Context Protocol project with Spring AI · memory need unknown · runs on cpu, nvidia, amd, apple · licence: unknown · released unknown · active

- **What it does:** The official Java SDK for MCP clients and servers, aimed at JVM applications.
- **Good at:** Fits existing Java and Spring services that need to expose tools.
- **Weak at:** Tier and maturity labels differ between sources, so check the official SDK page.
- **What people say:** One project reports using the official Java SDK to run an MCP server inside a single process, without a separate Python bridge.
- **Links:** [Home](https://central.sonatype.com/artifact/io.modelcontextprotocol.sdk/mcp)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44544520)

### MCP Kotlin SDK

**library** · by Model Context Protocol project with JetBrains · memory need unknown · runs on cpu, nvidia, amd, apple · licence: unknown · released unknown · active

- **What it does:** The official Kotlin SDK for MCP on the JVM and Kotlin multiplatform targets.
- **Good at:** Natural choice for Kotlin apps and Android-side tooling.
- **Weak at:** Smaller community than the Python and TypeScript SDKs.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://central.sonatype.com/artifact/io.modelcontextprotocol.kotlin/kotlin-sdk)

### MCP Python SDK (mcp)

**library** · by Model Context Protocol project · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2024-11 · active

- **What it does:** The official Python SDK for writing MCP clients and servers, with the protocol types and the stdio, SSE and streamable HTTP transports from the specification.
- **Good at:** Closest to the reference protocol; the base that many other Python tools build on.
- **Weak at:** Lower level than FastMCP, so a simple server takes more code.
- **What people say:** One thread asks how to check a bearer token on an SSE server built with the MCP Python SDK and FastMCP.
- **Links:** [Repo](https://github.com/modelcontextprotocol/python-sdk) · [Home](https://pypi.org/project/mcp/)
- **Discussion:** [1](https://stackoverflow.com/questions/79556268)

### MCP Rust SDK (rmcp)

**library** · by Model Context Protocol project · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-03 · active

- **What it does:** The official Rust SDK for MCP clients and servers, with async transports.
- **Good at:** Good fit for low-overhead local servers that need predictable memory use.
- **Weak at:** Fewer tutorials than the Python and TypeScript SDKs.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://docs.rs/rmcp/latest/rmcp/)

### MCP TypeScript SDK (@modelcontextprotocol/sdk)

**library** · by Model Context Protocol project · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2024-11 · active

- **What it does:** The official TypeScript and JavaScript SDK for MCP clients and servers on Node and other runtimes.
- **Good at:** Same protocol surface as the Python SDK; the usual choice for Node-based servers.
- **Weak at:** Requires writing schemas and wiring by hand compared with higher-level wrappers.
- **What people say:** One commenter reports building a product-design MCP server on the TypeScript SDK, with SQLite storage.
- **Links:** [Home](https://registry.npmjs.org/@modelcontextprotocol/sdk)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50220420)

### mcp-proxy (sparfenyuk)

**tool-app** · by community · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2024-12 · active

- **What it does:** Bridge that runs a stdio MCP server behind a streamable HTTP or SSE endpoint, and lets stdio clients reach remote MCP servers.
- **Good at:** Simple transport bridge that fits into existing client configs.
- **Weak at:** Only moves protocol traffic; it adds no auth or access control.
- **What people say:** One commenter suggests mcp-proxy as a way to expose a local stdio MCP server over HTTP, so a phone client can reach it through a tailnet.
- **Links:** [Repo](https://github.com/sparfenyuk/mcp-proxy) · [Home](https://pypi.org/project/mcp-proxy/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49759114)

### mcp-remote

**tool-app** · by community (punkpeye) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2025-03 · active

- **What it does:** Local proxy that lets clients which only support local stdio servers connect to remote MCP servers, including ones that require OAuth.
- **Good at:** Covers the OAuth flow for remote servers in clients that lack it.
- **Weak at:** Adds a local process per connection; credentials are handled by the proxy and its cache.
- **What people say:** Commenters use mcp-remote to connect stdio-only clients to remote servers. One calls bearer tokens through it the pragmatic route past early OAuth hurdles. Setup trips people up: a common fix is adding the /mcp path to the server URL when a client shows it is not connected.
- **Links:** [Repo](https://github.com/punkpeye/mcp-remote) · [Home](https://registry.npmjs.org/mcp-remote)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48169879) · [2](https://news.ycombinator.com/item?id=45148779) · [3](https://news.ycombinator.com/item?id=45148770)

### mcp-use

**library** · by mcp-use · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2025-03 · active

- **What it does:** Python library for connecting any language model to MCP servers and building MCP agents and clients. The same project also publishes a TypeScript version.
- **Good at:** Giving a local model tool access to several MCP servers in one agent loop.
- **Weak at:** The sandboxed execution of MCP servers described in its docs uses E2B cloud infrastructure, so that feature is not local. Requires Python 3.11 or newer.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/mcp-use/mcp-use) · [Home](https://docs.mcp-use.com/)

### mcpo (MCP-to-OpenAPI proxy)

**tool-app** · by Open WebUI project · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2025-03 · active

- **What it does:** Exposes MCP tools as REST endpoints with generated OpenAPI documentation, so tools that expect OpenAPI tool servers can call stdio MCP servers.
- **Good at:** Lets stdio MCP servers plug into Open WebUI and other OpenAPI-based clients.
- **Weak at:** Third-party FAQs report partial coverage of the MCP resources API; check the upstream docs for the feature you need.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/open-webui/mcpo) · [Home](https://pypi.org/project/mcpo/)

### Snyk Agent Scan (formerly mcp-scan)

**tool-app** · by Snyk (Invariant Labs origin) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** Scanner for MCP configs, agent skills and tool descriptions that checks for prompt injection, tool poisoning, tool shadowing and risky data flows between tools.
- **Good at:** Specifically targets tool-description attacks that do not appear in the server code.
- **Weak at:** Scanning starts the stdio servers named in a config, so scan only trusted configs; the README says tool names and descriptions are sent to Snyk.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/snyk/agent-scan) · [Home](https://pypi.org/project/snyk-agent-scan/)
- **Popularity:** 3,307 GitHub stars · licence on record: Apache-2.0

### ToolHive

**tool-app** · by Stacklok · memory need unknown · runs on cpu, nvidia, amd, apple · licence: unknown · released unknown · active

- **What it does:** Manager that runs each MCP server in its own locked-down container, with a CLI (thv), a desktop app, a Kubernetes operator and a registry of curated servers.
- **Good at:** Per-server isolation and secret handling; can configure several desktop clients automatically.
- **Weak at:** Needs a container runtime; the Kubernetes and enterprise features are separate from the core CLI.
- **What people say:** Commenters see ToolHive as a practical way to sandbox MCP servers in containers. One calls it handy after discovering it, and another says enforcing permissions through an authorization proxy, as ToolHive does, is the right approach.
- **Links:** [Repo](https://github.com/stacklok/toolhive) · [Home](https://pkg.go.dev/github.com/stacklok/toolhive)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44220416) · [2](https://news.ycombinator.com/item?id=44186616) · [3](https://news.ycombinator.com/item?id=44142455)

## Where to watch

- <https://modelcontextprotocol.io/docs/2026-07-28/sdk>
- <https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector>
- <https://pypi.org/project/fastmcp/>
- <https://docs.docker.com/ai/mcp-catalog-and-toolkit/mcp-gateway/>
- <https://pkg.go.dev/github.com/stacklok/toolhive>
- <https://pypi.org/project/snyk-agent-scan/>
