# MCP registries, packaging and distribution (official MCP Registry, MCP Bundles .mcpb, Docker MCP Catalog)

*Family: [Agent frameworks, MCP & local AI apps](README.md) · 13 entries · maturity: moving-fast · researched 2026-12-10*

Covers how MCP servers are published, found, packaged and launched: metadata registries, single-file local bundles, container catalogs, and the launch commands clients use to start a local server.

**Uses:** Publishing a server so clients and aggregators can discover its name, version and install instructions; Shipping a local stdio server as a one-click .mcpb install for Claude Desktop; Running third-party MCP servers in isolated containers from a curated catalog; Launching a Node or Python MCP server from a client config with npx or uvx; Finding servers through community lists and directories before installing them

## State of play

The official MCP Registry is a metadata service, not an artifact host: a server.json names a package in npm, PyPI, NuGet, crates.io or another supported registry, or a public remote URL, and the registry checks ownership through a per-package marker or a namespace login. It is documented as being in preview, so breaking changes and data resets are possible. MCP Bundles (.mcpb, formerly DXT) are zip archives holding a stdio server and a manifest.json, which Claude Desktop installs in one click; the format moved into the MCP project in November 2025 and the mcpb CLI packs them. Docker's MCP Catalog ships servers as signed, versioned container images with SBOM metadata and runs them through the MCP Toolkit, mixing local containers with remote OAuth-based services. For local launch, most client configs still call npx -y PACKAGE or uvx PACKAGE as command and args. Community lists and directories remain the main way people discover servers, and their curation and submission rules vary.

## What's still missing

No single registry is authoritative in practice: the official registry is in preview, Docker's catalog is partly Beta and includes SaaS remote servers, and directories have uneven curation. Licence traps: the Docker catalog mixes local containers with hosted SaaS connectors, so a local-only filter is needed; registry entries point to packages whose licences are set by each author; directory services such as Glama and Smithery are hosted and their own terms apply. Signing and provenance are only uniform inside Docker's catalog; the official registry's ownership check proves namespace control, not that a package is safe. Checked on 2026-12-10: the Claude plugin directory no longer accepts MCPB submissions, per Anthropic's docs.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [awesome-mcp-servers](#awesome-mcp-servers) | tool-app | ? | ? | cpu | not verified (source repository on GitHub, not reachable) | active |
| [Claude plugins (packaging local MCP servers)](#claude-plugins-packaging-local-mcp-servers) | tool-app | ? | ? | cpu, apple | not applicable (platform documentation) | active |
| [Docker MCP Catalog](#docker-mcp-catalog) | tool-app | ? | ? | cpu, apple, nvidia, amd | mixed: catalog metadata and each server carry their own licence; Docker Desktop terms apply (not checked here) | active |
| [Docker MCP Toolkit and Gateway (Dynamic MCP)](#docker-mcp-toolkit-and-gateway-dynamic-mcp) | tool-app | ? | ? | cpu, apple, nvidia, amd | mixed; Docker Desktop terms apply (not checked here) | active |
| [Glama MCP directory](#glama-mcp-directory) | tool-app | ? | ? | cpu | not applicable (hosted directory service) | active |
| [MCP Bundles (.mcpb) and the mcpb CLI](#mcp-bundles-mcpb-and-the-mcpb-cli) | tool-app | ? | ? | cpu, apple | MIT for the @anthropic-ai/mcpb npm package (npm metadata); format specification licence not checked | active |
| [mcp-publisher CLI](#mcp-publisher-cli) | tool-app | ? | ? | cpu, apple | not verified (source repository on GitHub, not reachable) | active |
| [mcp.so directory](#mcpso-directory) | tool-app | ? | ? | cpu | not applicable (hosted directory) | active |
| [npx (npm launcher)](#npx-npm-launcher) | tool-app | ? | ? | cpu, apple | Artistic-2.0 (npm CLI package metadata) | active |
| [Official MCP Registry](#official-mcp-registry) | tool-app | ? | ? | cpu | not verified (source repository on GitHub, not reachable) | active |
| [server.json schema (MCP Registry)](#serverjson-schema-mcp-registry) | library | ? | ? | cpu | not verified | active |
| [Smithery (registry, CLI and hosting)](#smithery-registry-cli-and-hosting) | tool-app | ? | ? | cpu | not stated in npm metadata for @smithery/cli; hosted service terms apply | active |
| [uv and uvx (Python launcher)](#uv-and-uvx-python-launcher) | tool-app | ? | ? | cpu, apple | not stated in PyPI metadata; check the project page | active |

## Entries

### awesome-mcp-servers

**tool-app** · by punkpeye (community list) · memory need unknown · runs on cpu · licence: not verified (source repository on GitHub, not reachable) · released unknown · active

- **What it does:** Community-curated Markdown list of MCP server implementations, grouped by category, that points to each server's own repository.
- **Good at:** Broad coverage of experimental and production servers; a common first stop for discovery.
- **Weak at:** A list, not a registry: no install metadata, no ownership or signing checks; entries can be stale. Recent maintenance was not checked directly.
- **What people say:** A commenter says the list gets 10-20 pull requests a day for remote servers, which prompted a separate list just for remote servers. Another, promoting a rating service, calls the list basically just links, with no ratings or quality context.
- **Links:** [Repo](https://github.com/punkpeye/awesome-mcp-servers) · [Home](https://mcp.so/server/awesome-mcp-servers/punkpeye)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49611201) · [2](https://news.ycombinator.com/item?id=46916522)

### Claude plugins (packaging local MCP servers)

**tool-app** · by Anthropic · memory need unknown · runs on cpu, apple · licence: not applicable (platform documentation) · released unknown · active

- **What it does:** Anthropic's plugin format for distributing skills, commands and MCP servers together; Anthropic's MCPB docs say a local server can reach the plugin directory this way.
- **Good at:** Distribution through the Claude plugin directory instead of a standalone bundle file.
- **Weak at:** Tied to the Claude ecosystem; plugin contents and review rules were not checked in detail.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://claude.com/docs/plugins/overview.md)

### Docker MCP Catalog

**tool-app** · by Docker · memory need unknown · runs on cpu, apple, nvidia, amd · licence: mixed: catalog metadata and each server carry their own licence; Docker Desktop terms apply (not checked here) · released unknown · active

- **What it does:** Curated collection of MCP servers packaged as Docker images and distributed through Docker Hub. Docker builds and signs its local servers; partner and remote servers are listed too.
- **Good at:** Isolated containers with versioned images and SBOM metadata; 300+ servers according to Docker's docs; a custom-catalog option lets teams restrict which servers are available.
- **Weak at:** Still Beta according to Docker's docs; the catalog includes hosted SaaS connectors, which fall outside a local-only filter; the default container memory limit is 2 GB.
- **What people say:** One commenter says they use Docker MCP Catalog as a single MCP server that gives access to many tools.
- **Links:** [Hugging Face](https://hub.docker.com/mcp) · [Home](https://docs.docker.com/ai/mcp-catalog-and-toolkit/catalog/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44185978)

### Docker MCP Toolkit and Gateway (Dynamic MCP)

**tool-app** · by Docker · memory need unknown · runs on cpu, apple, nvidia, amd · licence: mixed; Docker Desktop terms apply (not checked here) · released unknown · active

- **What it does:** Desktop management layer for containerised MCP servers: profiles group servers, and a gateway connects them to clients such as Claude and Cursor. Dynamic MCP lets an agent search the catalog and enable servers during a conversation.
- **Good at:** Keeps server configuration out of each client's config file; search-and-enable on demand reduces how many tools are loaded at once.
- **Weak at:** Tied to Docker Desktop; dynamic discovery depends on the catalog contents; governance of the gateway's own auth is not covered in the pages read.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://docs.docker.com/ai/mcp-catalog-and-toolkit/toolkit/) · [Home](https://docs.docker.com/ai/mcp-catalog-and-toolkit/dynamic-mcp/)

### Glama MCP directory

**tool-app** · by Glama · memory need unknown · runs on cpu · licence: not applicable (hosted directory service) · released unknown · active

- **What it does:** Searchable directory of open-source and remote MCP servers with per-server pages, and an API for directory data.
- **Good at:** Broad coverage and per-server checks reported by third-party comparisons (scans for licence, known vulnerabilities and maintenance).
- **Weak at:** Hosted service; scoring criteria are not documented in the pages read; listing counts differ across sources and were not verified directly.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://glama.ai/mcp)

### MCP Bundles (.mcpb) and the mcpb CLI

**tool-app** · by Model Context Protocol project (format adopted from Anthropic's DXT, November 2025) · memory need unknown · runs on cpu, apple · licence: MIT for the @anthropic-ai/mcpb npm package (npm metadata); format specification licence not checked · released 2025-11 · active

- **What it does:** Packages a local stdio MCP server and a manifest.json into one .mcpb zip that Claude Desktop installs with one click, bundling its own Node runtime. The mcpb CLI runs init, validate, pack and unpack.
- **Good at:** One-click install for non-developers, access to local files and internal networks without cloud hosting, no OAuth needed for local-only servers.
- **Weak at:** Desktop-only installs (Claude Desktop); the Claude directory no longer takes MCPB submissions, so distribution is by file or through a plugin; each bundle must be tested per platform.
- **What people say:** No community discussion linked yet.
- **Links:** [Paper](https://blog.modelcontextprotocol.io/posts/2025-11-20-adopting-mcpb/) · [Home](https://claude.com/docs/connectors/building/mcpb.md)

### mcp-publisher CLI

**tool-app** · by Model Context Protocol project · memory need unknown · runs on cpu, apple · licence: not verified (source repository on GitHub, not reachable) · released unknown · active

- **What it does:** Command-line tool for the official MCP Registry: mcp-publisher init writes a server.json template, mcp-publisher login github authenticates, and mcp-publisher publish submits the metadata.
- **Good at:** Scaffolding server.json from a project and a single publish step; installable by Homebrew or a release binary.
- **Weak at:** Needs the package to be published to its registry first (for example npm) and an mcpName or mcp-name marker in the package; the quickstart is written for TypeScript npm packages.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/modelcontextprotocol/registry) · [Home](https://modelcontextprotocol.io/registry/quickstart)

### mcp.so directory

**tool-app** · by mcp.so (independent) · memory need unknown · runs on cpu · licence: not applicable (hosted directory) · released unknown · active

- **What it does:** Community directory of MCP servers with per-server pages, including mirrored listings of community lists such as awesome-mcp-servers.
- **Good at:** Quick browsing of many servers in one place.
- **Weak at:** Independent curation; listings are not verified by the registry; ownership and licence must be checked on each source repository.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://mcp.so)

### npx (npm launcher)

**tool-app** · by npm, Inc. · memory need unknown · runs on cpu, apple · licence: Artistic-2.0 (npm CLI package metadata) · released unknown · active

- **What it does:** Runs an npm package binary without a manual install; client configs commonly use command npx with args -y and the package name to launch a local MCP server.
- **Good at:** Zero-setup launch of most npm-published servers; -y avoids interactive prompts.
- **Weak at:** Downloads on first run, so pinned versions and offline use need extra steps; spawn ENOENT errors appear when Node is not on the client's PATH.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://docs.npmjs.com/)

### Official MCP Registry

**tool-app** · by Model Context Protocol project (contributors include Anthropic, GitHub, PulseMCP and Microsoft per the registry docs) · memory need unknown · runs on cpu · licence: not verified (source repository on GitHub, not reachable) · released unknown · active

- **What it does:** Central metadata registry for publicly accessible MCP servers. Publishers submit a server.json describing the server name, version, packages or remote endpoints, and environment variables; clients and aggregators query it through a REST API.
- **Good at:** Namespace control via GitHub login or DNS, per-package ownership checks for npm, PyPI, NuGet, Cargo and other types, and a standard server.json schema.
- **Weak at:** Preview status with possible resets; the registry stores metadata only, so artifacts must be published elsewhere first; the remote-URL ownership check is not performed.
- **What people say:** One commenter built an index that screens each new server version from the official registry for enterprise use. Another says the registry is essentially a flat list with no verification or attestation metadata.
- **Links:** [Repo](https://github.com/modelcontextprotocol/registry) · [Home](https://modelcontextprotocol.io/registry/about)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48885595) · [2](https://news.ycombinator.com/item?id=47677209)

### server.json schema (MCP Registry)

**library** · by Model Context Protocol project · memory need unknown · runs on cpu · licence: not verified · released unknown · active

- **What it does:** The JSON Schema that defines the metadata format for MCP registry entries, including name, packages, remotes, transport and environment-variable fields.
- **Good at:** Validates metadata before publishing; a single format for both package-based and remote-only servers.
- **Weak at:** Schema version is tied to dated paths (for example 2025-12-11), and the registry notes its API is unstable; the schema's licence was not checked.
- **What people say:** No community discussion linked yet.
- **Links:** [Paper](https://modelcontextprotocol.io/registry/package-types.md) · [Home](https://static.modelcontextprotocol.io/schemas/2025-12-11/server.schema.json)

### Smithery (registry, CLI and hosting)

**tool-app** · by Smithery · memory need unknown · runs on cpu · licence: not stated in npm metadata for @smithery/cli; hosted service terms apply · released 2024-12 · active

- **What it does:** Hosted MCP server directory with a CLI to search servers, add them to a client, and publish a server URL. Hosting and deployment are offered as services.
- **Good at:** Single command to add a server to Claude or Cursor; large searchable index.
- **Weak at:** Service dependency: the CLI and search need the hosted registry; older install syntax appears in third-party guides and may be out of date; hosted tokens need review before use; deployment-hosting details were not verified.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/smithery-ai/cli) · [Home](https://smithery.ai)

### uv and uvx (Python launcher)

**tool-app** · by Astral · memory need unknown · runs on cpu, apple · licence: not stated in PyPI metadata; check the project page · released 2024-02 · active

- **What it does:** Python package and project manager; uvx runs a PyPI package in an isolated environment, which is how client configs commonly launch Python MCP servers.
- **Good at:** Isolated, fast environments per tool without manual venv setup; works with the PyPI package names that servers publish.
- **Weak at:** Client PATH issues are common (spawn uvx ENOENT); the launcher does not verify package signatures beyond the index.
- **What people say:** Commenters describe uv and uvx as major improvements for distributing and running Python tools, and uvx runs Python CLIs without touching the system Python. One commenter notes a drawback: by default uv builds an isolated environment per project and re-downloads large dependencies such as PyTorch on each clone, which they find annoying.
- **Links:** [Home](https://pypi.org/project/uv/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46090631) · [2](https://news.ycombinator.com/item?id=45036556) · [3](https://news.ycombinator.com/item?id=41498163)

## Where to watch

- <https://modelcontextprotocol.io/registry/about>
- <https://modelcontextprotocol.io/registry/quickstart>
- <https://blog.modelcontextprotocol.io/>
- <https://docs.docker.com/ai/mcp-catalog-and-toolkit/>
- <https://claude.com/docs/connectors/building/mcpb.md>
