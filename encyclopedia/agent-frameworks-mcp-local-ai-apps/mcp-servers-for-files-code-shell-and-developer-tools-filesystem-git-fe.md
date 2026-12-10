# MCP servers for files, code, shell and developer tools (filesystem, git, fetch, memory, Serena)

*Family: [Agent frameworks, MCP & local AI apps](README.md) · 20 entries · maturity: moving-fast · researched 2026-12-10*

Model Context Protocol servers that give a local chat or coding agent controlled access to files, Git repositories, the shell, containers, clusters and code structure.

**Uses:** Let a coding agent read and edit files inside a folder the user allowlists; Let an agent read Git history, diffs and branches for a local repository; Let an agent look up code by symbol through a language server instead of reading whole files; Give a local model a small persistent knowledge graph to keep facts between sessions; Let an agent inspect or restart containers and pods on a local Docker, Podman or kind cluster; Run a fixed set of read-only commands or a sandboxed shell for build and test steps

## State of play

The official modelcontextprotocol/servers repository keeps a small set of reference servers (Filesystem, Git, Fetch, Memory, Sequential Thinking, Time and Everything); the project describes them as examples of MCP features rather than production tools, and several older integrations were moved to an archived repository. Around them, independent projects cover the same ground with more depth: Serena offers symbol-level retrieval and editing through language servers, and tree-sitter and index-based servers offer fast code navigation without a running language server. Container and cluster servers (Docker, Podman, Kubernetes) are common on developer machines, and most of them read the local socket or kubeconfig, so their reach is the same as the user's own. Almost every server here is a thin layer over a tool that already exists (git, kubectl, a shell, a language server), so the quality of results depends mostly on the underlying tool and on how many tools the server exposes to the model. Tool counts and feature lists change every release, so treat any listing that gives a number as a snapshot.

## What's still missing

Nothing here is a sandbox. Shell, command and Desktop Commander style servers run arbitrary commands with the user's permissions, a Docker socket mount is effectively root on the host, and a kubeconfig gives the cluster rights of its owner; a read-only mode exists in some projects but is not the default. Fetch-style servers pull untrusted web text into the model context, which is a prompt-injection path. The official reference servers are labelled as examples, so they lack long-term support guarantees. The GitHub server needs a token or an OAuth login, which makes it non-local for the Git host even though the server runs locally. Language-server bridges depend on a separate language server per language and their maintenance status is hard to confirm. Licence note: the MCP project is moving new code to Apache-2.0 while older code stays MIT.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [code-index-mcp](#code-index-mcp) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [Desktop Commander](#desktop-commander) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [Everything server (MCP protocol test server)](#everything-server-mcp-protocol-test-server) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT (repo transitioning new code to Apache-2.0) | maintained |
| [Fetch server (reference MCP server)](#fetch-server-reference-mcp-server) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT | maintained |
| [Filesystem server (reference MCP server)](#filesystem-server-reference-mcp-server) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT (repo transitioning new code to Apache-2.0) | maintained |
| [Git server (reference MCP server)](#git-server-reference-mcp-server) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT | maintained |
| [GitHub MCP server (official)](#github-mcp-server-official) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [kubectl-mcp-server](#kubectl-mcp-server) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [kubernetes-mcp-server (Go, containers project)](#kubernetes-mcp-server-go-containers-project) | tool-app | ? | ? | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [mcp-server-docker](#mcp-server-docker) | tool-app | ? | ? | cpu, nvidia, amd, apple | GPL-3.0 | active |
| [mcp-server-kubernetes](#mcp-server-kubernetes) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [mcp-server-tree-sitter](#mcp-server-tree-sitter) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT | maintained |
| [mcp-shell-server](#mcp-shell-server) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [Memory server (knowledge graph, reference MCP server)](#memory-server-knowledge-graph-reference-mcp-server) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT (per package licence file; repo moving to Apache-2.0 for new code) | maintained |
| [podman-mcp-server](#podman-mcp-server) | tool-app | ? | ? | cpu, nvidia, amd, apple | Apache-2.0 | maintained |
| [Sequential Thinking server (reference MCP server)](#sequential-thinking-server-reference-mcp-server) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT (repo transitioning new code to Apache-2.0) | maintained |
| [Serena (semantic code retrieval and editing toolkit)](#serena-semantic-code-retrieval-and-editing-toolkit) | tool-app | ? | ? | cpu, nvidia, amd, apple | GPL-3.0-or-later | active |
| [Time server (reference MCP server)](#time-server-reference-mcp-server) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT | maintained |
| [tree-sitter-analyzer](#tree-sitter-analyzer) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [mcp-language-server (LSP bridge)](#mcp-language-server-lsp-bridge) | tool-app | ? | ? | cpu, nvidia, amd, apple | BSD-3-Clause | stale |

## Entries

### code-index-mcp

**tool-app** · by johnhuang316 (community) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2025-04 · active

- **What it does:** Builds a local index of a project's files and symbols so an agent can search and navigate code without reading every file.
- **Good at:** Quick search and symbol lookup across a large local repository.
- **Weak at:** Index must be rebuilt or kept fresh; ranking quality varies by language.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/johnhuang316/code-index-mcp) · [Home](https://pypi.org/project/code-index-mcp/)

### Desktop Commander

**tool-app** · by wonderwhy-er (community) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2025-01 · active

- **What it does:** Runs terminal commands, manages long-running processes and edits files on the local computer, with search and replace on top of a filesystem layer.
- **Good at:** Long-running builds and tests with output streaming; targeted text replacements in large files.
- **Weak at:** Full local command execution: a model mistake or injected instruction can run anything the user can run; needs a strict allowlist and confirmation settings.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/wonderwhy-er/DesktopCommanderMCP) · [Home](https://registry.npmjs.org/@wonderwhy-er/desktop-commander)

### Everything server (MCP protocol test server)

**tool-app** · by Model Context Protocol project · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT (repo transitioning new code to Apache-2.0) · released 2024-11 · maintained

- **What it does:** A test server that implements most MCP features (tools, resources, prompts, sampling) so client developers can check their software.
- **Good at:** Testing an MCP client; checking which protocol features a host supports.
- **Weak at:** Not a useful tool for everyday work; it exists to exercise clients.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/modelcontextprotocol/servers/tree/main/src/everything) · [Home](https://modelcontextprotocol.io/examples)

### Fetch server (reference MCP server)

**tool-app** · by Model Context Protocol project · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2024-11 · maintained

- **What it does:** Fetches a web page and converts it to readable text or Markdown so a local model can read it.
- **Good at:** Converting a page into compact text for a small context window; simple to run with uvx.
- **Weak at:** Reads whatever the page contains, including injected instructions, so the output must be treated as untrusted; no login or JavaScript rendering.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/modelcontextprotocol/servers/tree/main/src/fetch) · [Home](https://pypi.org/project/mcp-server-fetch/)

### Filesystem server (reference MCP server)

**tool-app** · by Model Context Protocol project · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT (repo transitioning new code to Apache-2.0) · released 2024-11 · maintained

- **What it does:** Exposes read, write, list and search operations on folders the user lists when starting it. It is the reference example of a sandboxed file tool for MCP clients.
- **Good at:** Simple, predictable file access with a fixed allowlist of directories; easy to audit because it is small.
- **Weak at:** Only file operations, no semantic code understanding; it trusts whatever folders are listed, so a broad allowlist gives broad access.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/modelcontextprotocol/servers) · [Home](https://modelcontextprotocol.io/examples)

### Git server (reference MCP server)

**tool-app** · by Model Context Protocol project · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2024-11 · maintained

- **What it does:** Lets an MCP client read, search and change a local Git repository through tools for status, diff, log, branches and commits.
- **Good at:** Reviewing history and diffs, searching commits, staging and committing on a local repo without shell access.
- **Weak at:** Write operations such as commit or checkout are only as safe as the agent's permission settings; it does not replace a full Git client for hooks or LFS.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/modelcontextprotocol/servers/tree/main/src/git) · [Home](https://pypi.org/project/mcp-server-git/)

### GitHub MCP server (official)

**tool-app** · by GitHub · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2025-04 · active

- **What it does:** The official GitHub server, written in Go, that gives an MCP client tools for repositories, issues, pull requests and code search on GitHub. It runs locally or from a Docker image.
- **Good at:** Working with issues and pull requests from a local agent; well documented authentication.
- **Weak at:** Needs a GitHub token or an OAuth login, so it is not offline; it reaches a cloud service, and its write tools can change remote repositories.
- **What people say:** One commenter has the GitHub server connected to an assistant with access to a few repos, using it to file summaries of discussions. Another turns off most of its tools, noting it covers everything from gists to team management, when they may only need repository search or issue reading.
- **Links:** [Repo](https://github.com/github/github-mcp-server) · [Home](https://pkg.go.dev/github.com/github/github-mcp-server)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50128580) · [2](https://news.ycombinator.com/item?id=45180841)

### kubectl-mcp-server

**tool-app** · by rohitg00 (community) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2026-01 · active

- **What it does:** A Kubernetes server that wraps kubectl and cluster APIs with a large set of tools, resources and prompts.
- **Good at:** Broad coverage of cluster operations for a local cluster in one package.
- **Weak at:** Large tool surface raises the chance of wrong calls for small models; depends on kubectl and a valid kubeconfig.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/rohitg00/kubectl-mcp-server) · [Home](https://pypi.org/project/kubectl-mcp-server/)

### kubernetes-mcp-server (Go, containers project)

**tool-app** · by containers (manusa) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-02 · active

- **What it does:** A Kubernetes and OpenShift server that talks to the API server directly rather than wrapping kubectl or helm, shipped as a binary, npm package or Docker image.
- **Good at:** Works against a local kind or minikube cluster through kubeconfig; a read-only mode blocks create, update and delete operations.
- **Weak at:** A kubeconfig with write rights lets the agent change the cluster; read-only mode must be turned on deliberately.
- **What people say:** One commenter found the Kubernetes MCP server useful for restricting an LLM's access to tools such as exec and delete, which they say is hard to do with the kubectl CLI. They use it in an IDE chat with write tools disabled.
- **Links:** [Repo](https://github.com/containers/kubernetes-mcp-server) · [Home](https://pypi.org/project/kubernetes-mcp-server/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47209298)

### mcp-server-docker

**tool-app** · by ckreiling (community) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: GPL-3.0 · released 2025-04 · active

- **What it does:** Manages local Docker containers, images, volumes and compose stacks from an MCP client through the Docker socket.
- **Good at:** Start, stop and inspect containers on a developer machine; runs through uvx or Docker.
- **Weak at:** Mounting the Docker socket gives the agent root-equivalent control of the host; copyleft licence.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/ckreiling/mcp-server-docker) · [Home](https://pypi.org/project/mcp-server-docker/)

### mcp-server-kubernetes

**tool-app** · by Flux159 (community) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2024-12 · active

- **What it does:** A Node server that exposes kubectl operations to an MCP client, with an option to disable destructive actions.
- **Good at:** Simple wrapper that works with existing kubectl setups on kind or minikube.
- **Weak at:** Wraps the command-line tool, so output parsing and errors depend on kubectl's version.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/Flux159/mcp-server-kubernetes) · [Home](https://registry.npmjs.org/mcp-server-kubernetes)

### mcp-server-tree-sitter

**tool-app** · by wrale (community) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2025-03 · maintained

- **What it does:** Parses source files with tree-sitter and offers symbol extraction and code queries to an MCP client, without a running language server.
- **Good at:** Fast structural queries across many languages with no build step beyond pip.
- **Weak at:** Syntax only: no type resolution, so references across modules may be missed.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/wrale/mcp-server-tree-sitter) · [Home](https://pypi.org/project/mcp-server-tree-sitter/)

### mcp-shell-server

**tool-app** · by community · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2024-12 · active

- **What it does:** Runs shell commands on the local machine on behalf of an MCP client and returns their output.
- **Good at:** Quick command execution for trusted tasks such as listing files or running a test suite.
- **Weak at:** Arbitrary command execution; needs an allowlist of commands and a sandbox to be safe. No semantic code features.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://pypi.org/project/mcp-shell-server/)

### Memory server (knowledge graph, reference MCP server)

**tool-app** · by Model Context Protocol project · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT (per package licence file; repo moving to Apache-2.0 for new code) · released 2024-11 · maintained

- **What it does:** Stores entities, relations and observations in a local knowledge graph file that persists between sessions.
- **Good at:** Keeping a small set of facts about a project or user between chats without a vector database.
- **Weak at:** Retrieval is simple graph lookup, not semantic search; the file grows without curation and can hold sensitive facts in plain text.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/modelcontextprotocol/servers/tree/main/src/memory) · [Home](https://modelcontextprotocol.io/examples)

### podman-mcp-server

**tool-app** · by containers (manusa) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-05 · maintained

- **What it does:** An MCP server for container runtimes, working with Podman (and Docker) on a local machine.
- **Good at:** Rootless Podman workflows on Linux developer machines.
- **Weak at:** Smaller community than Docker-based servers; the latest release shown is from 2026-02, so check activity before relying on it.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/manusa/podman-mcp-server) · [Home](https://pypi.org/project/podman-mcp-server/)

### Sequential Thinking server (reference MCP server)

**tool-app** · by Model Context Protocol project · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT (repo transitioning new code to Apache-2.0) · released 2024-12 · maintained

- **What it does:** Provides a tool that lets the model write a numbered chain of thoughts, revise earlier steps and branch, without executing anything.
- **Good at:** Making a small model plan in explicit steps before acting; cheap to run.
- **Weak at:** Adds tokens and does not check its own reasoning; benefit varies a lot with the model used.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/modelcontextprotocol/servers/tree/main/src/sequentialthinking) · [Home](https://modelcontextprotocol.io/examples)

### Serena (semantic code retrieval and editing toolkit)

**tool-app** · by oraios · memory need unknown · runs on cpu, nvidia, amd, apple · licence: GPL-3.0-or-later · released 2025-07 · active

- **What it does:** Gives a coding agent IDE-style tools that work on symbols (functions, classes, methods) rather than whole files. It uses open-source language servers by default and can also use a JetBrains IDE backend.
- **Good at:** Symbol lookup, replacing or inserting a symbol body, references, and refactors such as move and rename; the agent reads only what it needs.
- **Weak at:** Quality depends on the language server installed for each language; the strongest refactors are described as JetBrains-only; GPL licence limits embedding in closed products.
- **What people say:** One commenter reports a crash during project indexing and used Claude Code to diagnose it by running Serena on its own codebase, which pointed to a cause other than large files.
- **Links:** [Repo](https://github.com/oraios/Serena) · [Home](https://oraios.github.io/serena/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44634307)

### Time server (reference MCP server)

**tool-app** · by Model Context Protocol project · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2024-11 · maintained

- **What it does:** Returns the current time in a named timezone and converts times between timezones.
- **Good at:** Small, deterministic helper for scheduling questions and timezone conversions that small models often get wrong.
- **Weak at:** Very narrow scope; it is a teaching example more than a production dependency.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/modelcontextprotocol/servers/tree/main/src/time) · [Home](https://pypi.org/project/mcp-server-time/)

### tree-sitter-analyzer

**tool-app** · by aimasteracc (community) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2025-07 · active

- **What it does:** A code-intelligence MCP server built on tree-sitter that describes itself as running fully local, with call-graph and structure analysis.
- **Good at:** Structural analysis and call graphs for agents on a local repository.
- **Weak at:** Project's own claims about accuracy are not independently checked; a large feature list means a large tool surface.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/aimasteracc/tree-sitter-analyzer) · [Home](https://pypi.org/project/tree-sitter-analyzer/)

### mcp-language-server (LSP bridge)

**tool-app** · by isaacphi (community) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: BSD-3-Clause · released 2025-05 · stale

- **What it does:** A Go program that exposes an existing language server (gopls, pyright, rust-analyzer and others) through MCP tools such as definitions, references, rename and diagnostics.
- **Good at:** Gives an agent the same semantic answers an editor gets, for any language with a stdio language server.
- **Weak at:** Needs a separate language server per language; the latest release shown on pkg.go.dev is from May 2025, and upstream activity after that is unclear; several forks exist.
- **What people say:** Commenters use it with Claude Code to give the agent language-server features. One says it works with clojure-lsp, unlike the limited set of available plugins, and another uses it for clangd.
- **Links:** [Repo](https://github.com/isaacphi/mcp-language-server) · [Home](https://pkg.go.dev/github.com/isaacphi/mcp-language-server)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46358109) · [2](https://news.ycombinator.com/item?id=44887981)

## Where to watch

- <https://github.com/modelcontextprotocol/servers>
- <https://modelcontextprotocol.io/examples>
- <https://pypi.org/project/mcp-server-git/>
- <https://oraios.github.io/serena/>
- <https://github.com/github/github-mcp-server/releases>
