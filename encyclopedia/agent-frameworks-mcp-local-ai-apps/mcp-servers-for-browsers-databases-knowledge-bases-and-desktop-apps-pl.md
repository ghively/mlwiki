# MCP servers for browsers, databases, knowledge bases and desktop apps (Playwright MCP, Chrome DevTools MCP, SQLite, Obsidian, Blender)

*Family: [Agent frameworks, MCP & local AI apps](README.md) · 21 entries · maturity: moving-fast · researched 2026-12-10*

Model Context Protocol servers that let a local AI client drive a browser, query a database, read or write a notes vault or reference library, or operate a desktop application such as Blender, FreeCAD, KiCad or Anki.

**Uses:** Filling in and checking a web form in a local browser with Playwright MCP; Inspecting a running local web page's console, network and performance with Chrome DevTools MCP; Asking natural-language questions of a local DuckDB or SQLite file; Searching and editing an Obsidian vault kept on disk; Looking up references in a local Zotero library; Building a scene in Blender or a part in FreeCAD from text instructions; Creating Anki cards from notes while Anki runs on the same machine

## State of play

Most of these servers are thin wrappers around an existing tool: a browser automation library, a database driver, a file system, or an add-on API that the application already exposes. The browser and database servers are the most mature, with official or widely used projects that have a stable tool surface, and the desktop-app servers are newer and change often. Many projects are published on PyPI or npm and launched with uvx or npx, so setup is usually one command plus a config entry. People mostly run them locally with read-only defaults, enabling writes deliberately. Several desktop-control servers need OS-level permissions such as macOS Accessibility, and several app servers need the application already running with a helper add-on. Name collisions and forks are common, so the publisher and package name should be checked before installing.

## What's still missing

Typical memory use of the server processes was not measured or published in the sources checked, so footprint is left unknown for most entries. Desktop-control servers are fragile when UI layouts change, and some are Windows-only or macOS-only. Licence traps: AGPL-3.0 and GPL-3.0 apply to KiCad and some other entries, and some PyPI metadata conflicts with third-party listings. Writing to databases and vaults through an agent carries real risk, so the safer read-only modes are the default.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Anki MCP Server (ankimcp)](#anki-mcp-server-ankimcp) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [chroma-mcp](#chroma-mcp) | tool-app | ? | ? | cpu, nvidia, apple | Apache-2.0 | maintained |
| [Chrome DevTools MCP](#chrome-devtools-mcp) | tool-app | ? | ? | cpu, apple | Apache-2.0 | active |
| [FreeCAD MCP (neka-nat)](#freecad-mcp-neka-nat) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [ha-mcp (homeassistant-ai)](#ha-mcp-homeassistant-ai) | tool-app | ? | ? | cpu, apple | MIT | active |
| [Home Assistant MCP Server (built-in integration)](#home-assistant-mcp-server-built-in-integration) | tool-app | ? | ? | cpu | Apache-2.0 (Home Assistant core; licence not checked on the docs page) | active |
| [kicad-mcp-pro](#kicad-mcp-pro) | tool-app | ? | ? | cpu, nvidia, amd, apple | AGPL-3.0-only | active |
| [macOS-MCP (jeomon)](#macos-mcp-jeomon) | tool-app | ? | ? | apple | MIT | active |
| [markdown-vault-mcp](#markdown-vault-mcp) | tool-app | ? | ? | cpu, apple | MIT | active |
| [mcp-for-blender (formerly blender-mcp)](#mcp-for-blender-formerly-blender-mcp) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [mcp-server-kicad](#mcp-server-kicad) | tool-app | ? | ? | cpu, nvidia, amd, apple | GPL-3.0-or-later | active |
| [mcp-server-motherduck (local DuckDB mode)](#mcp-server-motherduck-local-duckdb-mode) | tool-app | ? | ? | cpu, apple | MIT | active |
| [mcp-sqlite-tools](#mcp-sqlite-tools) | tool-app | ? | ? | cpu, apple | MIT | maintained |
| [obsidian-mcp (StevenStavrakis)](#obsidian-mcp-stevenstavrakis) | tool-app | ? | ? | cpu, apple | MIT | maintained |
| [obsidian-mcp-server (bbdaniels)](#obsidian-mcp-server-bbdaniels) | tool-app | ? | ? | cpu, apple | MIT | active |
| [Playwright MCP](#playwright-mcp) | tool-app | ? | ? | cpu, apple | Apache-2.0 | active |
| [Postgres MCP Pro (crystaldba postgres-mcp)](#postgres-mcp-pro-crystaldba-postgres-mcp) | tool-app | ? | ? | cpu, apple | MIT | maintained |
| [Qdrant MCP server (mcp-server-qdrant)](#qdrant-mcp-server-mcp-server-qdrant) | tool-app | ? | ? | cpu, nvidia, apple | Apache-2.0 | maintained |
| [Windows-MCP (CursorTouch)](#windows-mcp-cursortouch) | tool-app | ? | ? | cpu | MIT | active |
| [zotero-mcp (kujenga)](#zotero-mcp-kujenga) | tool-app | ? | ? | cpu, apple | MIT | active |
| [zotero-mcp-local](#zotero-mcp-local) | tool-app | ? | ? | cpu, apple | MIT | maintained |

## Entries

### Anki MCP Server (ankimcp)

**tool-app** · by ankimcp (community) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2025-11 · active

- **What it does:** MCP server for Anki flashcards that talks to the desktop app through the AnkiConnect add-on, covering decks, notes and some GUI actions.
- **Good at:** Creating and reviewing flashcards from an agent while Anki stays on the same machine.
- **Weak at:** Labelled beta by its authors; Anki must run in the background with AnkiConnect installed.
- **What people say:** One commenter uses it with Claude to turn a tutor's assignment into cloze-style flashcards, which they say takes a couple of minutes instead of a slog.
- **Links:** [Repo](https://github.com/ankimcp/anki-mcp-server) · [Home](https://ankimcp.ai)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46876826)

### chroma-mcp

**tool-app** · by Chroma · memory need unknown · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-02 · maintained

- **What it does:** Official MCP server for the Chroma embedding database with a persistent local client that stores data in a directory on disk.
- **Good at:** Local document collections with metadata; add and query with semantic search from an MCP client.
- **Weak at:** Several client modes (ephemeral, persistent, HTTP, cloud) need careful configuration; the last PyPI upload seen is from August 2025.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/chroma-core/chroma-mcp) · [Home](https://docs.trychroma.com/integrations/frameworks/anthropic-mcp)

### Chrome DevTools MCP

**tool-app** · by Google (ChromeDevTools team) · memory need unknown · runs on cpu, apple · licence: Apache-2.0 · released 2025-09 · active

- **What it does:** Gives a coding agent access to a Chrome instance through DevTools: performance traces, network and console inspection, DOM snapshots and page actions.
- **Good at:** Debugging a running web page, performance and network analysis, checking what a local dev server renders.
- **Weak at:** Built around Chrome specifically; it starts or attaches to a browser on the same machine, so remote or headless-server setups need extra configuration.
- **What people say:** One commenter reports that an open model driving chrome-devtools-mcp hallucinated tool calls, which they call a blocker, while a closed model made valid calls.
- **Links:** [Repo](https://github.com/ChromeDevTools/chrome-devtools-mcp) · [Home](https://developer.chrome.com/blog/chrome-devtools-mcp)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49936051)

### FreeCAD MCP (neka-nat)

**tool-app** · by neka-nat (community) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2025-03 · active

- **What it does:** Two-part setup: a FreeCAD add-on that runs a local RPC server, and an MCP server that lets an agent create documents and objects in FreeCAD.
- **Good at:** Parametric part modelling driven by text instructions inside FreeCAD.
- **Weak at:** RPC server listens on localhost by default; FreeCAD must be running with the add-on started. Not the same project as freecad-robust-mcp.
- **What people say:** Commenters say freecad-mcp works well with careful prompting. One reports it built a parametric jig part, while noting that with little guidance the model tends to hard-code dimensions as constants.
- **Links:** [Repo](https://github.com/neka-nat/freecad-mcp) · [Home](https://pypi.org/project/freecad-mcp/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50792958) · [2](https://news.ycombinator.com/item?id=50792682)

### ha-mcp (homeassistant-ai)

**tool-app** · by homeassistant-ai (community) · memory need unknown · runs on cpu, apple · licence: MIT · released 2025-11 · active

- **What it does:** Community MCP server for Home Assistant that runs as a local process, an add-on or a custom integration, and exposes a broader set of home-control tools.
- **Good at:** Broader Home Assistant automation tooling than the built-in server, with setup guidance for many clients.
- **Weak at:** Project advises one install method per client to avoid connection hangs; licence was not confirmed from the sources checked.
- **Links:** [Repo](https://github.com/homeassistant-ai/ha-mcp) · [Home](https://pypi.org/project/ha-mcp/)
- **Discussion:** [1](https://community.home-assistant.io/t/home-assistant-ai-helper-secure-mcp-server-lightweight-add-on-with-visual-dashboard-previews-auto-snapshots/1023403)

### Home Assistant MCP Server (built-in integration)

**tool-app** · by Home Assistant (Open Home Foundation) · memory need unknown · runs on cpu · licence: Apache-2.0 (Home Assistant core; licence not checked on the docs page) · released unknown · active

- **What it does:** Built-in Home Assistant integration that exposes the home's entities and LLM APIs to an external AI client over MCP.
- **Good at:** Reading device state and controlling entities through the existing Home Assistant setup, with no extra server to run.
- **Weak at:** Supports a subset of MCP features; by default it needs an administrator account, and tool exposure depends on the chosen LLM API.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://www.home-assistant.io/integrations/mcp_server/)

### kicad-mcp-pro

**tool-app** · by oaslananka (community) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: AGPL-3.0-only · released 2026-06 · active

- **What it does:** MCP server for KiCad schematic and PCB work, including checks and manufacturing exports, installed from PyPI and run with uvx.
- **Good at:** Schematic and PCB automation across several KiCad versions, with the project's own design-rule and export tooling.
- **Weak at:** AGPL-3.0 obligations apply if the server is offered over a network; a third-party listing describes it as MIT, but the PyPI metadata says AGPL-3.0-only, so the PyPI metadata was used here.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/oaslananka/kicad-mcp-pro) · [Home](https://pypi.org/project/kicad-mcp-pro/)

### macOS-MCP (jeomon)

**tool-app** · by jeomon (community) · memory need unknown · runs on apple · licence: MIT · released 2026-03 · active

- **What it does:** MCP server for the macOS desktop: keyboard and mouse input, window management, accessibility-tree element extraction and AppleScript execution.
- **Good at:** Native app automation where the accessibility tree exposes controls.
- **Weak at:** Needs Accessibility and Screen Recording permissions granted to the launching app; GUI automation is fragile when layouts change.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/jeomon/MacOS-MCP) · [Home](https://pypi.org/project/macos-mcp/)

### markdown-vault-mcp

**tool-app** · by pvliesdonk (community) · memory need unknown · runs on cpu, apple · licence: MIT · released 2026-03 · active

- **What it does:** Generic Markdown vault server (not Obsidian-specific) with full-text search over SQLite FTS5 and optional semantic search.
- **Good at:** Searching large folders of Markdown notes; read-only by default, which suits a first trial.
- **Weak at:** Not aware of Obsidian-specific features such as links panels or plugins; semantic search adds model setup.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/pvliesdonk/markdown-vault-mcp) · [Home](https://pypi.org/project/markdown-vault-mcp/)

### mcp-for-blender (formerly blender-mcp)

**tool-app** · by Siddharth Ahuja (community, not affiliated with Blender Foundation) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2026-09 · active

- **What it does:** Connects an AI client to a running Blender session through an add-on, so the agent can create and modify scenes with Blender's Python API.
- **Good at:** Scripted scene building, object creation and edits on a local Blender instance.
- **Weak at:** Blender must be open with the add-on running; the optional telemetry setting described in the project terms should be checked before use. The PyPI package was renamed, so older install commands still point to it.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/ahujasid/mcp-for-blender) · [Home](https://pypi.org/project/mcp-for-blender/)

### mcp-server-kicad

**tool-app** · by ProductOfAmerica (community) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: GPL-3.0-or-later · released 2026-03 · active

- **What it does:** Set of MCP servers for KiCad split into schematic, PCB, symbol, footprint and project parts, with ERC, DRC and export functions.
- **Good at:** Byte-preserving edits to KiCad files and manufacturing exports from an agent.
- **Weak at:** GPL-3.0 licence applies to derived work; the tool count is split across several servers, so configuration is more involved.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/ProductOfAmerica/mcp-server-kicad) · [Home](https://pypi.org/project/mcp-server-kicad/)

### mcp-server-motherduck (local DuckDB mode)

**tool-app** · by MotherDuck · memory need unknown · runs on cpu, apple · licence: MIT · released 2024-11 · active

- **What it does:** Runs SQL against local DuckDB files or in-memory databases through MCP, and also against MotherDuck when configured.
- **Good at:** Analytical queries over local Parquet and CSV-style data with DuckDB; list tables and columns for schema discovery.
- **Weak at:** Write access needs an explicit flag; the project says read-only mode alone is not enough when third parties can reach a self-hosted server.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://pypi.org/project/mcp-server-motherduck/)

### mcp-sqlite-tools

**tool-app** · by spences10 (community) · memory need unknown · runs on cpu, apple · licence: MIT · released 2025-07 · maintained

- **What it does:** MCP server for local SQLite files that splits write, schema, transaction and destructive actions into separate tools so a client can ask for approval per action.
- **Good at:** Careful local SQLite work with backup and CSV export; approval gating for writes.
- **Weak at:** Small community project; the separate-tool design means more tool calls per task.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/spences10/mcp-sqlite-tools) · [Home](https://registry.npmjs.org/mcp-sqlite-tools)

### obsidian-mcp (StevenStavrakis)

**tool-app** · by StevenStavrakis (community) · memory need unknown · runs on cpu, apple · licence: MIT · released 2024-12 · maintained

- **What it does:** Reads and writes Markdown notes in an Obsidian vault directly on disk, so Obsidian itself does not need to be open.
- **Good at:** Vault search, note creation and editing with a path-safety focus; works headless.
- **Weak at:** Needs Node.js 22 or newer; does not use Obsidian's live UI state such as the active note.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/StevenStavrakis/obsidian-mcp) · [Home](https://registry.npmjs.org/obsidian-mcp)

### obsidian-mcp-server (bbdaniels)

**tool-app** · by bbdaniels (community) · memory need unknown · runs on cpu, apple · licence: MIT · released 2026-01 · active

- **What it does:** Python MCP server that gives an agent read and write access to one configured Obsidian vault directory, set up mainly for Claude Code.
- **Good at:** Quick setup with pip or pipx; access is limited to the configured vault directory.
- **Weak at:** Built with one client in mind; feature list is narrower than general vault tools.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/bbdaniels/obsidian-mcp) · [Home](https://pypi.org/project/obsidian-mcp-server/)

### Playwright MCP

**tool-app** · by Microsoft · memory need unknown · runs on cpu, apple · licence: Apache-2.0 · released 2025-03 · active

- **What it does:** Lets an AI client drive a real browser through Playwright, using the page's accessibility tree as structured text instead of screenshots.
- **Good at:** Form filling, navigation, extracting text from pages, repeatable test-style browser steps; works without a vision model.
- **Weak at:** Heavy pages and canvas-only apps are harder to read than a DOM tree; the server can run arbitrary JavaScript in the browser context, so it should only be given to trusted clients.
- **What people say:** Two commenters are fans of the Playwright MCP server: one has Claude use it to verify that its work functions, and the other says they use it a lot.
- **Links:** [Repo](https://github.com/microsoft/playwright-mcp) · [Home](https://playwright.dev/mcp/introduction)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50538971) · [2](https://news.ycombinator.com/item?id=50528744)

### Postgres MCP Pro (crystaldba postgres-mcp)

**tool-app** · by Crystal DBA · memory need unknown · runs on cpu, apple · licence: MIT · released 2025-03 · maintained

- **What it does:** Connects an AI client to a PostgreSQL server for query execution, EXPLAIN plans, health checks and index tuning suggestions.
- **Good at:** Diagnosing slow queries, testing hypothetical indexes before creating them, safe execution of SQL.
- **Weak at:** Full index-tuning features depend on extensions such as pg_stat_statements and hypopg being installed.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/crystaldba/postgres-mcp) · [Home](https://pypi.org/project/postgres-mcp/)

### Qdrant MCP server (mcp-server-qdrant)

**tool-app** · by Qdrant · memory need unknown · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-12 · maintained

- **What it does:** Official MCP server that stores and semantically searches text in a Qdrant vector database, used as a memory layer for an agent.
- **Good at:** Storing notes and retrieving them by meaning; creates the collection if missing and generates embeddings with FastEmbed.
- **Weak at:** Needs a Qdrant server running locally; the basic server exposes only find and store style tools. The latest PyPI upload seen is from late 2025.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/qdrant/mcp-server-qdrant) · [Home](https://qdrant.tech/documentation/qdrant-mcp/oss/)

### Windows-MCP (CursorTouch)

**tool-app** · by CursorTouch (community) · memory need unknown · runs on cpu · licence: MIT · released 2026-02 · active

- **What it does:** MCP server that lets an agent operate the Windows desktop: mouse and keyboard input and capturing window and UI state.
- **Good at:** Driving native Windows applications that have no API.
- **Weak at:** Acts directly on the operating system; the project warns about this, so run it only under an account and session you control.
- **What people say:** One commenter reports a Windows MCP setup in a sandbox ran overnight against a Windows app they were building, moving from mostly not working to mostly working through a test, predict, compare and bug-filing loop.
- **Links:** [Repo](https://github.com/CursorTouch/Windows-MCP) · [Home](https://pypi.org/project/windows-mcp/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47330644)

### zotero-mcp (kujenga)

**tool-app** · by Aaron Taylor (community) · memory need unknown · runs on cpu, apple · licence: MIT · released 2025-02 · active

- **What it does:** MCP server for a Zotero reference library, giving an agent search and item lookup over the user's bibliography.
- **Good at:** Finding references and metadata in a personal library from a chat or coding agent.
- **Weak at:** Which access path it uses (local Zotero API or web API) changes what works offline; check the README for the chosen mode.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/kujenga/zotero-mcp) · [Home](https://pypi.org/project/zotero-mcp/)

### zotero-mcp-local

**tool-app** · by community · memory need unknown · runs on cpu, apple · licence: MIT · released 2026-03 · maintained

- **What it does:** Zotero MCP server that reads the local zotero.sqlite database directly, with no account sync or internet connection needed.
- **Good at:** Fully offline library search on one machine.
- **Weak at:** Write support was not confirmed in the sources checked; reading the database file directly depends on its schema, which can change between Zotero releases.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://pypi.org/project/zotero-mcp-local/)

## Where to watch

- <https://github.com/microsoft/playwright-mcp>
- <https://github.com/ChromeDevTools/chrome-devtools-mcp>
- <https://github.com/qdrant/mcp-server-qdrant>
- <https://github.com/chroma-core/chroma-mcp>
- <https://github.com/ahujasid/mcp-for-blender>
- <https://github.com/neka-nat/freecad-mcp>
- <https://github.com/homeassistant-ai/ha-mcp>
- <https://www.home-assistant.io/integrations/mcp_server/>
- <https://github.com/crystaldba/postgres-mcp>
