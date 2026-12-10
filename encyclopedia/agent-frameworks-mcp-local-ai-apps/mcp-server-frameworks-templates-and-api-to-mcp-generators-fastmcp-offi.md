# MCP server frameworks, templates and API-to-MCP generators (FastMCP, official SDKs, mcp-go, rmcp, OpenAPI converters)

*Family: [Agent frameworks, MCP & local AI apps](README.md) · 20 entries · maturity: moving-fast · researched 2026-12-10*

Libraries and generators that let a developer write an MCP server in a given language, or turn an existing web API into one.

**Uses:** Expose a Python, TypeScript, Go, Rust, Ruby, C#, Java or PHP service as MCP tools, resources and prompts.; Add an MCP layer to an existing FastAPI, Django or Laravel app without rewriting its routes.; Generate a first server from an OpenAPI description, then edit the tool set by hand.; Return interactive UI from a tool result through MCP Apps or MCP-UI.; Serve reusable Agent Skills (SKILL.md plus files) from a server instead of copying them to each machine.

## State of play

The current MCP specification is revision 2026-07-28. It makes the protocol stateless: the initialize handshake and the Mcp-Session-Id header are removed, each request carries its protocol version and capabilities, and server/discover advertises what a server supports. Multi-round-trip requests replace server-initiated sampling and elicitation calls, and long-running work moves into a Tasks extension with polling. Skills over MCP and MCP Apps are published as official extensions. Roots, sampling, logging and the HTTP+SSE transport are now deprecated, which affects existing framework code. Official SDKs exist in ten languages, of which Python, TypeScript, Go, Rust, Ruby and C# are Tier 1, Java is Tier 2, and the rest are Tier 3. Community frameworks such as FastMCP, mcp-go, xmcp, mcp-framework and the Laravel package add conventions on top, and FastMCP 4 is positioned around sessionless operation, background tasks and skills served from a server. Several third-party packages for FastAPI, Django and OpenAPI conversion were last released in 2025 and need checking against the new revision.

## What's still missing

No single framework yet covers every 2026-07-28 feature in every language; extension support (Tasks, Skills, Apps) is still being added by SDKs and hosts. Licence and release information is missing for several official SDKs when checked (Java, Kotlin, Spring AI, Rust, Go, C#). Cloudflare's hosted agents MCP tooling is not local and was left out; Stainless-style generators were not verified as open. Several OpenAPI and Django packages are stale. The skills-over-MCP extension is new, so client support is thin.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [C# SDK (ModelContextProtocol NuGet)](#c-sdk-modelcontextprotocol-nuget) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 (NuGet page) | active |
| [FastMCP](#fastmcp) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 (PyPI classifier) | active |
| [Java SDK](#java-sdk) | library | 0.1 GB | ≤16 GB | cpu | unknown (not read) | maintained |
| [Laravel MCP](#laravel-mcp) | library | 0.1 GB | ≤16 GB | cpu | MIT (Packagist metadata) | active |
| [MCP Apps SDK (@modelcontextprotocol/ext-apps)](#mcp-apps-sdk-modelcontextprotocolext-apps) | library | 0.1 GB | ≤16 GB | cpu, browser | MIT | active |
| [mcp-framework](#mcp-framework) | library | 0.1 GB | ≤16 GB | cpu | unknown (npm metadata lists no licence) | maintained |
| [mcp-go](#mcp-go) | library | 0.1 GB | ≤16 GB | cpu | MIT (pkg.go.dev) | active |
| [MCP-UI server SDK (@mcp-ui/server)](#mcp-ui-server-sdk-mcp-uiserver) | library | 0.1 GB | ≤16 GB | cpu, browser | Apache-2.0 | maintained |
| [Official Go SDK (go-sdk)](#official-go-sdk-go-sdk) | library | 0.1 GB | ≤16 GB | cpu | MIT License (SDK site) | active |
| [Official MCP Python SDK (mcp)](#official-mcp-python-sdk-mcp) | library | 0.1 GB | ≤16 GB | cpu | MIT (PyPI classifier) | active |
| [openapi-mcp-generator](#openapi-mcp-generator) | tool-app | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [PHP SDK (mcp/sdk)](#php-sdk-mcpsdk) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 (Packagist metadata) | active |
| [rmcp (Rust SDK)](#rmcp-rust-sdk) | library | 0.1 GB | ≤16 GB | cpu | unknown (docs.rs points to the repository LICENSE; not read) | active |
| [Ruby SDK (mcp gem)](#ruby-sdk-mcp-gem) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Spring AI MCP server starters](#spring-ai-mcp-server-starters) | library | 0.3 GB | ≤16 GB | cpu | unknown (not read) | active |
| [TypeScript SDK (@modelcontextprotocol/sdk)](#typescript-sdk-modelcontextprotocolsdk) | library | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [xmcp](#xmcp) | library | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [create-server (@modelcontextprotocol/create-server)](#create-server-modelcontextprotocolcreate-server) | tool-app | 0.1 GB | ≤16 GB | cpu | MIT | stale |
| [django-mcp-server](#django-mcp-server) | library | 0.1 GB | ≤16 GB | cpu | MIT | stale |
| [FastAPI-MCP](#fastapi-mcp) | library | 0.1 GB | ≤16 GB | cpu | MIT | stale |

## Entries

### C# SDK (ModelContextProtocol NuGet)

**library** · by Model Context Protocol · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 (NuGet page) · released unknown · active

- **What it does:** Official C# and .NET SDK for MCP servers and clients, Tier 1; NuGet lists version 2.4.1.
- **Good at:** Official .NET path; the NuGet package is the install point for .NET servers.
- **Weak at:** Release date was not read.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/modelcontextprotocol/csharp-sdk) · [Home](https://csharp.sdk.modelcontextprotocol.io/)

### FastMCP

**library** · by Prefect (PrefectHQ) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 (PyPI classifier) · released 2026-12 · active

- **What it does:** Python framework for writing MCP servers and clients with decorators; the current major line is version 4, which the project describes as sessionless-protocol aware.
- **Good at:** Decorator API for tools, resources and prompts; an OpenAPI provider; Skills served from a server through a skill catalog provider (FastMCP 4.2 release notes); background tasks through a tasks extension package.
- **Weak at:** Moves quickly: version 4 changed the protocol handling underneath its APIs and ships separate upgrade guides from version 3 and 4.1; durable background tasks need an extra backend such as Redis or Valkey.
- **What people say:** Users ask how to test a FastMCP server with a REST call from Postman or curl instead of an MCP client. Other threads report 'SSE connection not established' errors in MCP Inspector and a client timing out during session initialization.
- **Links:** [Repo](https://github.com/PrefectHQ/fastmcp) · [Home](https://gofastmcp.com)
- **Discussion:** [1](https://stackoverflow.com/questions/79713188) · [2](https://stackoverflow.com/questions/79582846) · [3](https://stackoverflow.com/questions/79692462)

### Java SDK

**library** · by Model Context Protocol · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: unknown (not read) · released unknown · maintained

- **What it does:** Official Java SDK for MCP servers and clients, Tier 2 on the SDK tiering list.
- **Good at:** Official Java option aimed at JVM servers; the Spring AI integration below builds on the Java stack.
- **Weak at:** Tier 2 rather than Tier 1; licence and release date were not read from its docs.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/modelcontextprotocol/java-sdk) · [Home](https://java.sdk.modelcontextprotocol.io/latest/)

### Laravel MCP

**library** · by Laravel · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT (Packagist metadata) · released 2026-11 · active

- **What it does:** Laravel package for building MCP servers inside a Laravel application, with tools, resources and prompts.
- **Good at:** Uses Laravel's routing and service container, so existing app code can be exposed as tools; the Laravel docs have a dedicated MCP section.
- **Weak at:** Tied to the Laravel release line; the package is young compared with the official PHP SDK.
- **What people say:** Commenters who use Laravel MCP say it makes running an MCP server inside an existing app very easy, and one uses it in place of a CMS for some projects. Another says it makes adding MCP tools to an existing CRUD app trivial.
- **Links:** [Repo](https://github.com/laravel/mcp) · [Home](https://laravel.com/docs/13.x/mcp)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49561540) · [2](https://news.ycombinator.com/item?id=49254942)

### MCP Apps SDK (@modelcontextprotocol/ext-apps)

**library** · by Model Context Protocol · needs about 0.1 GB of memory (estimate) · runs on cpu, browser · licence: MIT · released 2026-10 · active

- **What it does:** Official SDK for MCP Apps, the extension that lets a server return interactive HTML interfaces that render inside a conversation.
- **Good at:** Official path for interactive UI resources with bidirectional tool calls; the specification extension page describes the model.
- **Weak at:** Hosts must support the extension; the npm package moves at major-version speed (2.0.4 on the index).
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/modelcontextprotocol/ext-apps) · [Home](https://modelcontextprotocol.io/extensions/apps/overview.md)

### mcp-framework

**library** · by QuantGeekDev · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: unknown (npm metadata lists no licence) · released 2026-04 · maintained

- **What it does:** TypeScript framework for MCP servers with a CLI and class-based tool definitions; npm lists version 0.2.22.
- **Good at:** Quick scaffolding for TypeScript tools; project site documents its CLI.
- **Weak at:** No licence in package metadata, so commercial use needs checking before adoption; last release 2026-04.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/QuantGeekDev/mcp-framework) · [Home](https://mcp-framework.com)

### mcp-go

**library** · by Mark3labs (community) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT (pkg.go.dev) · released 2026-12 · active

- **What it does:** Community Go library for building MCP servers and clients, including a Streamable HTTP server type.
- **Good at:** Long-running community option for Go with a Streamable HTTP server; the indexed v1.8.0 release is dated 2026-12-07.
- **Weak at:** Separate from the official Go SDK, so picking between them is a maintenance decision; protocol-revision coverage was not checked.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/mark3labs/mcp-go) · [Home](https://pkg.go.dev/github.com/mark3labs/mcp-go)

### MCP-UI server SDK (@mcp-ui/server)

**library** · by MCP-UI project · needs about 0.1 GB of memory (estimate) · runs on cpu, browser · licence: Apache-2.0 · released 2026-02 · maintained

- **What it does:** Server-side SDK for returning interactive UI resources from an MCP server, rendered in a host that supports them.
- **Good at:** Lets a tool return a rendered panel or form instead of plain text; npm lists version 6.1.0.
- **Weak at:** Host support varies, and the latest npm release is from February 2026.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://mcpui.dev)

### Official Go SDK (go-sdk)

**library** · by Model Context Protocol · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT License (SDK site) · released unknown · active

- **What it does:** Official Go SDK for MCP servers and clients, Tier 1.
- **Good at:** Official Go option with the same tier as the other first-party SDKs.
- **Weak at:** Release date and protocol revision support were not read from the package index.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/modelcontextprotocol/go-sdk) · [Home](https://go.sdk.modelcontextprotocol.io)

### Official MCP Python SDK (mcp)

**library** · by Model Context Protocol · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT (PyPI classifier) · released 2026-10 · active

- **What it does:** Official Python SDK for building MCP servers and clients, classed as Tier 1 on the MCP SDK list.
- **Good at:** Tracks the specification directly; the reference implementation people compare other Python frameworks against.
- **Weak at:** Its high-level server ergonomics were not compared against FastMCP.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/modelcontextprotocol/python-sdk) · [Home](https://py.sdk.modelcontextprotocol.io/)

### openapi-mcp-generator

**tool-app** · by harsha-iiiv · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2026-10 · active

- **What it does:** Command-line generator that turns an OpenAPI specification into MCP server code.
- **Good at:** Turns an existing REST description into a starting MCP server without hand-writing each tool.
- **Weak at:** Generated tools correspond one-to-one with operations, so descriptions and tool count need review; the project's home page is a generator site rather than a spec document.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/harsha-iiiv/openapi-mcp-generator) · [Home](https://mcp.pidata.tech)

### PHP SDK (mcp/sdk)

**library** · by Model Context Protocol · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 (Packagist metadata) · released 2026-11 · active

- **What it does:** Official PHP SDK for MCP servers and clients, Tier 3; Packagist lists version 0.10.0.
- **Good at:** Official PHP path that plugs into PHP applications without a framework.
- **Weak at:** Tier 3 and pre-1.0 version numbering, so expect breaking changes between releases.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/modelcontextprotocol/php-sdk) · [Home](https://php.sdk.modelcontextprotocol.io)

### rmcp (Rust SDK)

**library** · by Model Context Protocol · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: unknown (docs.rs points to the repository LICENSE; not read) · released 2025-03 · active

- **What it does:** Official Rust SDK for MCP servers and clients, Tier 1; indexed on docs.rs as version 3.13.0.
- **Good at:** Official Rust path with generated documentation on docs.rs and a macros crate for tool definitions.
- **Weak at:** Licence not confirmed from the crate metadata; crates.io itself was blocked.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/modelcontextprotocol/rust-sdk) · [Home](https://docs.rs/rmcp)

### Ruby SDK (mcp gem)

**library** · by Model Context Protocol · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2026-12 · active

- **What it does:** Official Ruby SDK for MCP servers and clients, Tier 1, published on RubyGems as version 1.13.1.
- **Good at:** Official Ruby option with a published gem and its own documentation site.
- **Weak at:** Fewer independent Ruby projects were surveyed here, so ecosystem depth is not measured.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/modelcontextprotocol/ruby-sdk) · [Home](https://ruby.sdk.modelcontextprotocol.io)

### Spring AI MCP server starters

**library** · by Spring AI project · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: unknown (not read) · released unknown · active

- **What it does:** Spring Boot starters that expose Spring beans as MCP servers over stdio, WebMVC or WebFlux; Maven Central metadata lists version 2.1.0.
- **Good at:** Fits teams already on Spring Boot; the starters cover both servlet and reactive stacks.
- **Weak at:** Licence and first release date were not read from the project pages.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-overview.html)

### TypeScript SDK (@modelcontextprotocol/sdk)

**library** · by Model Context Protocol · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2026-10 · active

- **What it does:** Official TypeScript and JavaScript SDK for MCP servers and clients, Tier 1.
- **Good at:** Its SDK docs page covers elicitation, sampling and tasks; the npm package is the reference for Node-based servers.
- **Weak at:** Some newer protocol pieces are documented as extensions rather than core, so check the version you pin.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/modelcontextprotocol/typescript-sdk) · [Home](https://ts.sdk.modelcontextprotocol.io)

### xmcp

**library** · by basementstudio · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2026-12 · active

- **What it does:** TypeScript framework for MCP servers, with its own site and an npm release dated 2026-12-08 at version 1.15.0.
- **Good at:** File-based or convention-based TypeScript layout for servers; quick to start for web developers.
- **Weak at:** Narrower spec-coverage claims than the official TypeScript SDK; check which protocol revision each release targets.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/basementstudio/xmcp) · [Home](https://xmcp.dev)

### create-server (@modelcontextprotocol/create-server)

**tool-app** · by Model Context Protocol · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2024-11 · stale

- **What it does:** Scaffolding command that generates a starter MCP server project.
- **Good at:** One-command starter for a new server, from the official organisation.
- **Weak at:** Last indexed release is from November 2024, so the template may not reflect the 2026 revision; use the SDK docs instead for current patterns.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://modelcontextprotocol.io)

### django-mcp-server

**library** · by Community (PyPI) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2025-10 · stale

- **What it does:** Django extension that exposes Django applications to AI agents through MCP over both WSGI and ASGI.
- **Good at:** The Django-native option in this list, with ASGI and WSGI support.
- **Weak at:** Last indexed release is 2025-10 and the PyPI page lists no project repository, so maintenance needs checking.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://pypi.org/project/django-mcp-server/)

### FastAPI-MCP

**library** · by Tadata · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2025-07 · stale

- **What it does:** Exposes an existing FastAPI application's endpoints as MCP tools, using the app's own routes and schemas.
- **Good at:** Minimal change to an existing FastAPI app; reuses request and response models.
- **Weak at:** Last release on the index is 2025-07, so check compatibility with current MCP revisions before relying on it.
- **What people say:** One thread reports that n8n's MCP Client node cannot connect to a FastAPI-MCP server, although the server works in MCP Inspector and Cursor.
- **Links:** [Home](https://fastapi-mcp.tadata.com)
- **Discussion:** [1](https://stackoverflow.com/questions/79641296)

## Where to watch

- <https://modelcontextprotocol.io/specification/2026-07-28/changelog.md>
- <https://modelcontextprotocol.io/extensions/skills/overview.md>
- <https://modelcontextprotocol.io/llms.txt>
- <https://gofastmcp.com/docs/getting-started/whats-new.md>
