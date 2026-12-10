# MCP testing, debugging, evaluation and observability tools (MCP Inspector, MCPJam, mcp-evals)

*Family: [Agent frameworks, MCP & local AI apps](README.md) · 16 entries · maturity: moving-fast · researched 2026-12-10*

Tools for testing, debugging, recording, conformance-checking and tracing Model Context Protocol servers and the tool calls that clients make to them.

**Uses:** Interactively call an MCP server's tools, resources and prompts while you build it, and watch the raw JSON-RPC exchange; Run the same checks headless in CI or from a shell script, so a server's behaviour can be gated before release; Check a server against the protocol specification and its declared spec version (conformance); Record real traffic once, replay it as deterministic fixtures in unit tests, and catch regressions in tool schemas or results; Score whether an LLM picks the right tool with the right arguments (LLM-judged or task-suite evals); Trace client and server work end to end with OpenTelemetry trace context carried in the _meta field

## State of play

The reference inspector from the MCP project is now a single package with a browser UI, a scriptable CLI and a terminal UI, and its documentation already covers the new 2026-07-28 protocol revision, including protocol-era negotiation, OAuth flows and load testing. The 2026-07-28 specification removes the initialize handshake, protocol-level sessions, ping and logging/setLevel, makes requests stateless with version and capabilities carried in _meta, adds server/discover, and moves tasks into an official extension, so older test harnesses that assume a session will need updating. Several independent projects cover the rest of the space: a Go command-line client (mcptools), MCPJam, and small pytest and npm helpers, but most are young and few are widely used. Conformance checking has an official but still unstable npm package from the MCP project, plus third-party harnesses that target specific spec versions. Record-and-replay tools exist in several forms (npm, PyPI, Rust) and most are alpha or beta. LLM-judged evaluation is common, but several popular packages call a hosted model by default, so they are not fully local.

## What's still missing

No single agreed test suite or scoring standard exists for MCP servers, so results from different tools are not comparable. Fixture redaction is inconsistent across record-and-replay tools, and recorded traces can contain secrets. Licence traps: @buildwithlayer/mcp-evals is marked UNLICENSED, the MCP Inspector's npm licence field only says SEE LICENSE IN LICENSE (unconfirmed here), and several small packages publish no licence classifier at all. Many LLM-judge evaluators default to a hosted model, which conflicts with a fully local workflow; a local judge needs to be confirmed per tool. Coverage of the 2026-07-28 revision (stateless requests, tasks extension, MRTR) is still catching up in third-party tools.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [@modelcontextprotocol/conformance](#modelcontextprotocolconformance) | tool-app | 0.2 GB | ≤16 GB | cpu, apple | MIT | active |
| [FastMCP in-memory Client (testing)](#fastmcp-in-memory-client-testing) | library | 0.1 GB | ≤16 GB | cpu, apple | Apache-2.0 | active |
| [Langfuse MCP tracing](#langfuse-mcp-tracing) | tool-app | ? | ? | cpu | unknown (open-source core, licence not checked) | active |
| [MCP Inspector](#mcp-inspector) | tool-app | 0.5 GB | ≤16 GB | cpu, apple | unconfirmed (npm field reads 'SEE LICENSE IN LICENSE'; check the repository LICENSE file) | active |
| [mcp-protocol-conformance](#mcp-protocol-conformance) | tool-app | 0.2 GB | ≤16 GB | cpu, apple | MIT | maintained |
| [mcp-rec](#mcp-rec) | library | 0.1 GB | ≤16 GB | cpu, apple | MIT | active |
| [mcp-tester (Rust crate)](#mcp-tester-rust-crate) | tool-app | 0.1 GB | ≤16 GB | cpu, apple | MIT | maintained |
| [MCP-Universe](#mcp-universe) | library | 0.5 GB | ≤16 GB | cpu, apple | unknown (repository licence not checked) | maintained |
| [MCPJam Inspector](#mcpjam-inspector) | tool-app | 0.5 GB | ≤16 GB | cpu, apple | Apache-2.0 | active |
| [mcptools (f/mcptools)](#mcptools-fmcptools) | tool-app | 0.1 GB | ≤16 GB | cpu, apple | MIT | maintained |
| [Promptfoo (MCP provider and MCP server)](#promptfoo-mcp-provider-and-mcp-server) | tool-app | 0.5 GB | ≤16 GB | cpu, apple | MIT | active |
| [pytest-mcp-plugin](#pytest-mcp-plugin) | library | 0.1 GB | ≤16 GB | cpu, apple | MIT | active |
| [@buildwithlayer/mcp-evals](#buildwithlayermcp-evals) | tool-app | 0.1 GB | ≤16 GB | cpu, apple | UNLICENSED | stale |
| [mcp-evals](#mcp-evals) | library | 0.5 GB | ≤16 GB | cpu, apple | MIT | stale |
| [mcp-replay](#mcp-replay) | library | 0.1 GB | ≤16 GB | cpu, apple | MIT | stale |
| [mcp-test-framework](#mcp-test-framework) | library | 0.1 GB | ≤16 GB | cpu, apple | MIT | stale |

## Entries

### @modelcontextprotocol/conformance

**tool-app** · by Model Context Protocol project · needs about 0.2 GB of memory (estimate) · runs on cpu, apple · licence: MIT · released 2025-11 · active

- **What it does:** Official framework for checking MCP client and server implementations against the specification, run from npx with a server URL and optional scenario filter.
- **Good at:** It comes from the protocol project itself, so its scenarios follow the specification directly. It can target a local HTTP server for a full check, or a single scenario such as initialization.
- **Weak at:** The README warns that the repository is a work in progress and unstable. Published versions disagree across sources (0.1.15 and 0.1.16 appear, with 0.2.0 alpha builds mentioned), so pin an exact version after checking npm.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/modelcontextprotocol/conformance) · [Home](https://registry.npmjs.org/@modelcontextprotocol/conformance)

### FastMCP in-memory Client (testing)

**library** · by Prefect (PrefectHQ) · needs about 0.1 GB of memory (estimate) · runs on cpu, apple · licence: Apache-2.0 · released 2024-11 · active

- **What it does:** Python test client that connects straight to a FastMCP server object in the same process through an in-memory transport, so tests run the real protocol without a subprocess or open port.
- **Good at:** Fast, deterministic unit tests of tools, resources and prompts with normal pytest fixtures; the docs recommend in-memory tests as the default and network tests only occasionally.
- **Weak at:** Covers servers built with FastMCP. Testing a server built on the bare MCP SDK needs that SDK's own in-memory session helper instead. Does not test real transports unless a separate network test is written.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/PrefectHQ/fastmcp) · [Home](https://gofastmcp.com/docs/development/tests)

### Langfuse MCP tracing

**tool-app** · by Langfuse · memory need unknown · runs on cpu · licence: unknown (open-source core, licence not checked) · released unknown · active

- **What it does:** Tracing for MCP calls: the client injects W3C trace context into the tool call's _meta field, and the server restores it so its operations join the same trace.
- **Good at:** Joins client and server work into one trace tree, with the documented pattern using the MCP _meta field defined in the OpenTelemetry-compatible convention.
- **Weak at:** Self-hosting the trace store is heavy, so footprint is left unknown. The licence of the open-source core was not confirmed here. Also listed under LLM observability in this catalog.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://langfuse.com/docs/observability/features/mcp-tracing)

### MCP Inspector

**tool-app** · by Model Context Protocol project · needs about 0.5 GB of memory (estimate) · runs on cpu, apple · licence: unconfirmed (npm field reads 'SEE LICENSE IN LICENSE'; check the repository LICENSE file) · released 2024-11 · active

- **What it does:** Reference developer tool for testing and debugging MCP servers, shipped as one package with a browser UI, a scriptable CLI for CI and coding agents, and a terminal UI.
- **Good at:** Covers the 2026-07-28 protocol revision with protocol-era negotiation, OAuth flows, a monitoring sidebar that shows the JSON-RPC exchange, and load testing; the CLI gives the same connection behaviour as the UI.
- **Weak at:** Needs Node.js 22.23.4 or newer, 24.22.1 or newer, or 26.12.1 or newer. Its docs warn that the proxy must not be exposed to untrusted networks, and an earlier version had a remote code execution flaw (CVE-2025-49596). It is a debugging tool, not an evaluation suite.
- **What people say:** Commenters point to MCP Inspector as a useful interactive and command-line tool for probing servers. One says it is handy for seeing how a client discovers and calls capabilities, and another says few developers actually use it.
- **Links:** [Repo](https://github.com/modelcontextprotocol/inspector) · [Home](https://modelcontextprotocol.io/docs/tools/inspector.md)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49178388) · [2](https://news.ycombinator.com/item?id=48767873) · [3](https://news.ycombinator.com/item?id=49183047)

### mcp-protocol-conformance

**tool-app** · by studiomeyer-io · needs about 0.2 GB of memory (estimate) · runs on cpu, apple · licence: MIT · released 2026-04 · maintained

- **What it does:** Third-party conformance harness that checks an MCP server's JSON-RPC 2.0 behaviour, spec-version handshake and transport against a chosen spec version over stdio or HTTP.
- **Good at:** Clear exit codes (0 clean, 1 failures, 2 invocation error) for CI, a --spec flag for version targeting, and coverage of both transports.
- **Weak at:** Third party, not the official suite, and the spec-version handshake it checks is one that the 2026-07-28 revision removes, so results against new servers need a careful read. Young project with few users to compare against.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/studiomeyer-io/mcp-protocol-conformance) · [Home](https://registry.npmjs.org/mcp-protocol-conformance)

### mcp-rec

**library** · by yubinkim444 (independent) · needs about 0.1 GB of memory (estimate) · runs on cpu, apple · licence: MIT · released 2026-05 · active

- **What it does:** Records an MCP server's JSON-RPC traffic to a JSONL file and replays it offline for deterministic tests.
- **Good at:** Offline replay with no server needed. Methods that were not recorded return a JSON-RPC -32601 error, so a test can tell that the recording does not cover them.
- **Weak at:** Classified Alpha on PyPI, and the licence was taken from the classifier only. No redaction features were confirmed.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/yubinkim444/mcp-rec) · [Home](https://pypi.org/project/mcp-rec/)

### mcp-tester (Rust crate)

**tool-app** · by unknown · needs about 0.1 GB of memory (estimate) · runs on cpu, apple · licence: MIT · released 2026-02 · maintained

- **What it does:** Rust command-line tester for MCP servers with a conformance module that checks core, tools, resources, prompts and tasks against the 2025-11-25 specification, with a strict mode that fails on warnings.
- **Good at:** Single binary for servers written in any language, and a strict mode for CI gating.
- **Weak at:** Targets the 2025-11-25 revision, not the 2026-07-28 revision. Licence and maintainer were not confirmed here. Maintenance status was not checked, so "maintained" is provisional.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://docs.rs/crate/mcp-tester/latest)

### MCP-Universe

**library** · by Salesforce AI Research · needs about 0.5 GB of memory (estimate) · runs on cpu, apple · licence: unknown (repository licence not checked) · released 2025-08 · maintained

- **What it does:** Evaluation framework and task suite for LLM agents run against real MCP servers, across six domains and 11 servers, with format, static and dynamic (live ground truth) evaluators.
- **Good at:** Execution-based evaluation: tasks are checked against live server results, not only the wording of an answer, which covers time-sensitive tasks.
- **Weak at:** Needs a model provider to run the agent, so it is not fully local. Describes the task set only; no scores are recorded here. Maintenance and licence were not checked.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/SalesforceAIResearch/MCP-Universe) · [Paper](https://arxiv.org/abs/2508.14704) · [Home](https://mcp-universe.github.io)

### MCPJam Inspector

**tool-app** · by MCPJam · needs about 0.5 GB of memory (estimate) · runs on cpu, apple · licence: Apache-2.0 · released 2025-05 · active

- **What it does:** Open-source visual inspector for testing and debugging MCP servers across stdio, SSE and streamable HTTP, with a test-and-evaluation layer for tools, prompts, resources and authorization.
- **Good at:** Runs locally with npx or Docker. Its project description says it covers many client configurations and an LLM playground, which suits checking how different models call the same tools.
- **Weak at:** Its LLM playground targets hosted providers as well as Ollama, so a fully offline run needs a local model set up by hand. Feature claims come from the project's own listings and were not checked against the code.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/MCPJam/inspector) · [Home](https://registry.npmjs.org/@mcpjam/inspector)

### mcptools (f/mcptools)

**tool-app** · by f (independent maintainer) · needs about 0.1 GB of memory (estimate) · runs on cpu, apple · licence: MIT · released unknown · maintained

- **What it does:** Command-line client for MCP servers that lists and calls tools, prompts and resources, with an interactive shell, a proxy mode and a mock server mode.
- **Good at:** Quick manual checks from a terminal, a --server-logs flag that shows the server's own output for a request, and table, JSON or pretty output for piping into other tools. Logs for proxy and mock modes go to a folder under the home directory.
- **Weak at:** Release date and current version were not confirmed here. A community guide notes that header values use = rather than the : of HTTP syntax, an easy mistake. Its browser UI comes from a community guide and was not checked.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/f/mcptools) · [Home](https://pkg.go.dev/github.com/f/mcptools@v0.5.0)

### Promptfoo (MCP provider and MCP server)

**tool-app** · by Promptfoo · needs about 0.5 GB of memory (estimate) · runs on cpu, apple · licence: MIT · released 2023-05 · active

- **What it does:** LLM evaluation toolkit with an mcp provider that connects a test config directly to one or more MCP servers, so tools can be called and checked from YAML-based test cases; it can also run as an MCP server that exposes its own validation and red-team generation tools.
- **Good at:** Declarative test configs for MCP tools, with tool allowlists and denylists, local and remote server setup, adjustable per-call timeouts, and a red-team plugin for MCP. Its docs show the config shape directly.
- **Weak at:** Its model-driven evals call whichever provider the config names, so a local run needs a local model configured. The provider calls tools directly, so it does not emulate a full agent loop. Config key names differ between doc versions, so check the current page. Also listed in the red-teaming category of this catalog.
- **What people say:** One thread asks how to escape double curly braces so that Promptfoo passes them to the prompt verbatim instead of substituting variables.
- **Links:** [Repo](https://github.com/promptfoo/promptfoo) · [Home](https://www.promptfoo.dev/docs/providers/mcp/)
- **Discussion:** [1](https://stackoverflow.com/questions/79599765)
- **Popularity:** 27,947 GitHub stars · licence on record: MIT

### pytest-mcp-plugin

**library** · by yagna-1 (independent) · needs about 0.1 GB of memory (estimate) · runs on cpu, apple · licence: MIT · released 2026-05 · active

- **What it does:** pytest plugin that starts an MCP server as a subprocess over stdio or HTTP and gives tests a session-scoped client, a fresh per-test client and a snapshot helper.
- **Good at:** Fixtures for subprocess and HTTP transport testing, which in-memory tests skip, and snapshot checks for tool output.
- **Weak at:** Marked Beta on PyPI. Last upload 2026-05. Its feature list comes from its description and was not checked against the code.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/yagna-1/mcp-test) · [Home](https://pypi.org/project/pytest-mcp-plugin/)

### @buildwithlayer/mcp-evals

**tool-app** · by Layer (buildwithlayer) · needs about 0.1 GB of memory (estimate) · runs on cpu, apple · licence: UNLICENSED · released 2025-05 · stale

- **What it does:** Command-line tool that lists and tests an MCP server's connection, tools, resources and prompts.
- **Good at:** Quick connection and inventory checks from the command line.
- **Weak at:** Marked UNLICENSED on npm, so no reuse rights are granted by default. Last npm release was 2025-06. Named similarly to mcp-evals, which is a different project.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/buildwithlayer/mcp-evals) · [Home](https://registry.npmjs.org/@buildwithlayer/mcp-evals)

### mcp-evals

**library** · by Matt Lenhard (mclenhard) · needs about 0.5 GB of memory (estimate) · runs on cpu, apple · licence: MIT · released 2025-04 · stale

- **What it does:** Node.js package and GitHub Action that runs an evals file against an MCP server, with an LLM scoring each tool call against the expected behaviour.
- **Good at:** Simple evals-file format, a CLI taking an evals file and a server file, and a GitHub Action for CI.
- **Weak at:** The default judge in its README is a hosted OpenAI model (gpt-4), so it is not fully local. Last npm release was 2025-06, so it may lag current MCP versions. Several unrelated packages share the name, so check the package before installing.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/mclenhard/mcp-evals) · [Home](https://registry.npmjs.org/mcp-evals)

### mcp-replay

**library** · by unknown (npm package) · needs about 0.1 GB of memory (estimate) · runs on cpu, apple · licence: MIT · released 2026-02 · stale

- **What it does:** Record and replay of MCP server interactions for deterministic CI tests, storing fixtures as JSON keyed by a SHA-256 hash of each request.
- **Good at:** Describes field scrubbing for sensitive values before fixtures are saved, which matters when fixtures are committed to a repository.
- **Weak at:** Version 0.1.0 is the only one shown, and last modified 2026-02. The maintainer and repository were not identified here. Status is stale because the last upload was about ten months before this research date.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://registry.npmjs.org/mcp-replay)

### mcp-test-framework

**library** · by aryanjp1 (independent) · needs about 0.1 GB of memory (estimate) · runs on cpu, apple · licence: MIT · released 2026-02 · stale

- **What it does:** Python test framework with an in-process mock client and assertion helpers such as checking that a tool exists.
- **Good at:** Small surface for in-process tests of tool presence and basic calls.
- **Weak at:** Version 0.1.1 is the only release shown, last uploaded 2026-02. Feature claims were not checked against the code.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/aryanjp1/mcp-test-framework) · [Home](https://pypi.org/pypi/mcp-test-framework/json)

## Where to watch

- <https://modelcontextprotocol.io/specification/2026-07-28/changelog.md>
- <https://modelcontextprotocol.io/docs/tools/inspector.md>
- <https://registry.npmjs.org/@modelcontextprotocol/conformance>
- <https://registry.npmjs.org/@mcpjam/inspector>
- <https://pkg.go.dev/github.com/f/mcptools@v0.5.0>
