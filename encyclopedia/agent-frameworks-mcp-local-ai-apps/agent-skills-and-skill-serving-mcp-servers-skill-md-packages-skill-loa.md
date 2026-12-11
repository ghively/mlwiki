# Agent Skills and skill-serving MCP servers (SKILL.md packages, skill loaders, skills over MCP)

*Family: [Agent frameworks, MCP & local AI apps](README.md) · 12 entries · maturity: moving-fast · researched 2026-12-10*

Packages reusable procedures as folders with a SKILL.md file (YAML frontmatter plus Markdown instructions) and optional scripts, references and assets, then loads them into a coding or chat agent on demand, or serves them to any client through an MCP server.

**Uses:** Give a coding agent a repeatable procedure, such as a code review checklist or release steps, without pasting it into every chat; Keep long reference material out of the context window until the agent decides it needs it (progressive disclosure); Ship a team's workflows next to the service they describe, and let any MCP client discover them through the Skills extension; Install and share skill folders across several agent clients that read the same SKILL.md layout; Bundle helper scripts with instructions so the agent runs a tested command instead of re-deriving it

## State of play

Agent Skills is an open format: a skill is a directory whose SKILL.md has a required name and description, and the agentskills.io specification sets limits on name and description length and on folder layout. Clients load only name and description at start, and the full body when a task matches, so the format is built around progressive disclosure. Anthropic's Claude Code and Claude Platform docs describe the same model, and the Codex, Gemini CLI, OpenCode and VS Code docs all read SKILL.md folders. Over MCP, the official Skills extension (io.modelcontextprotocol/skills, SEP-2640 marked Final) defines skills/list, skills/get and skill:// resources, and the MCP client matrix lists it as Partial or unset for most hosts. Several independent Python and Rust servers expose skills as MCP tools, resources or prompts, but their APIs differ, so a server that works with one client may not work with another. For small local models, the spec's guidance to keep SKILL.md short (under 500 lines) matters most; a 2026 arXiv study on small language models in industrial settings reports that routing to the right skill is sensitive to model size. The research did not find evidence that Ollama or llama.cpp load SKILL.md natively; a llama.cpp-based Rust SDK does.

## What's still missing

Licence traps: the Claude Code npm package is proprietary (licence points to its README), so it is not listed as an entry; Cursor and similar hosted editors are excluded for the same reason. The anthropics/skills example repository and the ext-skills spec repository could not be opened from here (GitHub blocked), so their licences are unverified. Several PyPI packages state no licence at all. Nothing here measures how well skills work on small local models; treat that as untested. Skill registries such as skills.sh are discovery sites, and they install code from third parties, so each skill needs a review before it runs.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Agent Skills MCP Server (agentskills-mcp-server)](#agent-skills-mcp-server-agentskills-mcp-server) | tool-app | 0.2 GB | ≤16 GB | cpu | MIT | active |
| [Gemini CLI](#gemini-cli) | tool-app | 0.2 GB | ≤16 GB | cpu, apple | Apache-2.0 | active |
| [llama-cpp-v3-agent-sdk (skills module)](#llama-cpp-v3-agent-sdk-skills-module) | library | ? | ? | cpu, nvidia, apple | MIT | maintained |
| [OpenAI Codex CLI](#openai-codex-cli) | tool-app | 0.2 GB | ≤16 GB | cpu, apple | Apache-2.0 | active |
| [OpenCode](#opencode) | tool-app | 0.2 GB | ≤16 GB | cpu, apple | MIT | active |
| [skill-mcp (Rust crate)](#skill-mcp-rust-crate) | library | 0.1 GB | ≤16 GB | cpu | unknown (not stated on the docs.rs page checked) | maintained |
| [skills-mcp (leezhuuuuu)](#skills-mcp-leezhuuuuu) | tool-app | 0.1 GB | ≤16 GB | cpu | MIT | maintained |
| [skills-ref (Agent Skills reference library)](#skills-ref-agent-skills-reference-library) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [agentskills-modelcontextprotocol](#agentskills-modelcontextprotocol) | library | 0.1 GB | ≤16 GB | cpu | MIT | superseded |
| [openskills](#openskills) | tool-app | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | stale |
| [skill-mcp-server](#skill-mcp-server) | tool-app | 0.1 GB | ≤16 GB | cpu | MIT | stale |
| [Skillz](#skillz) | tool-app | 0.1 GB | ≤16 GB | cpu | MIT | stale |

## Entries

### Agent Skills MCP Server (agentskills-mcp-server)

**tool-app** · by Pratik Panda (individual maintainer) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2026-10 · active

- **What it does:** Python MCP server that serves the official Skills extension (io.modelcontextprotocol/skills) on protocol revision 2026-07-28 with skills/list, skills/get and skill:// resources.
- **Good at:** Follows the official extension methods, so a client that supports the extension gets discovery and full file retrieval.
- **Weak at:** Clients on older protocol revisions see skill:// files only as ordinary resources and cannot call the Skills methods; needs MCP SDK 2.x and Python 3.12 or newer.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://pypi.org/project/agentskills-mcp-server/)

### Gemini CLI

**tool-app** · by Google · needs about 0.2 GB of memory (estimate) · runs on cpu, apple · licence: Apache-2.0 · released 2026-12 · active

- **What it does:** Google's open-source terminal agent that discovers skills from several locations in a fixed precedence order and activates them with user approval.
- **Good at:** Documents its discovery tiers and approval step, so you can see which skill is loaded and why.
- **Weak at:** Model backend is Google-hosted by default; local-model configuration was not checked here.
- **What people say:** One commenter says their account began getting an ineligibility error after a free-tier change, and they now use Gemini only as a second opinion. Another says ACP support was not carried over in a migration, which led them to stop using Gemini models.
- **Links:** [Home](https://geminicli.com/docs/cli/skills/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50730484) · [2](https://news.ycombinator.com/item?id=50694078)

### llama-cpp-v3-agent-sdk (skills module)

**library** · by unknown (crate page does not name an organisation in the fields checked) · memory need unknown · runs on cpu, nvidia, apple · licence: MIT · released unknown · maintained

- **What it does:** Rust SDK for building agents on llama.cpp that loads skills from directories containing a SKILL.md with frontmatter and Markdown instructions, searching project-local and user-global paths.
- **Good at:** Keeps the agent loop on a local llama.cpp model, which fits small-model setups.
- **Weak at:** Footprint depends on the model loaded; the skills module is one part of a larger SDK; the crate page does not state a release date.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://docs.rs/crate/llama-cpp-v3-agent-sdk/latest)

### OpenAI Codex CLI

**tool-app** · by OpenAI · needs about 0.2 GB of memory (estimate) · runs on cpu, apple · licence: Apache-2.0 · released 2026-12 · active

- **What it does:** Local coding agent CLI that loads SKILL.md skills and reads each skill's name, description and file path at start, then loads the full instructions when it decides to use a skill.
- **Good at:** Clear documented skill loading, including a context budget that limits how many skills are listed.
- **Weak at:** Its default model is hosted by OpenAI; local-model configuration was not checked here.
- **What people say:** One commenter reports that Codex CLI uploads websites created in it to ChatGPT Sites by default, which surprised them. Another describes a setup where Claude Code acts as project manager and Codex as a second engineer that cross-reviews code. A third notes Codex can be pointed at an alternative API.
- **Links:** [Home](https://developers.openai.com/codex/skills)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50673176) · [2](https://news.ycombinator.com/item?id=47466998) · [3](https://news.ycombinator.com/item?id=47367648)

### OpenCode

**tool-app** · by OpenCode project (npm package opencode-ai) · needs about 0.2 GB of memory (estimate) · runs on cpu, apple · licence: MIT · released 2026-11 · active

- **What it does:** Open-source terminal coding agent that reads SKILL.md folders from .opencode/skills and similar locations, with name and description in frontmatter.
- **Good at:** Open licence and a simple folder convention; skills can bundle scripts and references.
- **Weak at:** The npm package has no homepage field; model provider configuration was not checked here.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://opencode.ai/docs/skills)

### skill-mcp (Rust crate)

**library** · by unknown (crate page does not name an organisation) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: unknown (not stated on the docs.rs page checked) · released unknown · maintained

- **What it does:** MCP server implementation for skills, written in Rust, that exposes installed skills as MCP tools and supports stdio transport for use with Claude Code.
- **Good at:** Native binary with a small footprint, suitable for stdio-launched servers.
- **Weak at:** Licence and release date are not stated on the docs.rs page checked; documentation coverage is partial.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://docs.rs/crate/skill-mcp/latest)

### skills-mcp (leezhuuuuu)

**tool-app** · by leezhuuuuu (individual maintainer) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2025-12 · maintained

- **What it does:** MCP server for managing AI agent skills, with a documentation site at skills.leezhu.cn.
- **Good at:** Management focus (install and organise skills through MCP), with documentation linked from PyPI.
- **Weak at:** Only one release (0.1.2) on PyPI; read the code before using it with skills you did not write.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://pypi.org/project/skills-mcp/)

### skills-ref (Agent Skills reference library)

**library** · by Anthropic (PyPI maintainer listed with an Anthropic address) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2026-01 · maintained

- **What it does:** Reference Python library for the Agent Skills format, published on PyPI with the agentskills.io site as its homepage.
- **Good at:** Official-looking baseline for reading and checking SKILL.md folders against the published format.
- **Weak at:** The PyPI page gives no licence and little usage detail; check the repository before relying on it.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://pypi.org/project/skills-ref/)

### agentskills-modelcontextprotocol

**library** · by Pratik Panda (individual maintainer) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2026-02 · superseded

- **What it does:** Early MCP integration for the Agent Skills format that exposes skills as MCP tools and resources.
- **Good at:** Small package for the tools-and-resources style of skill serving.
- **Weak at:** Superseded by the newer agentskills-mcp-server, which targets the official extension; do not start new work on it.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://pypi.org/project/agentskills-modelcontextprotocol/)

### openskills

**tool-app** · by numman-ali (individual maintainer) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2026-01 · stale

- **What it does:** Universal skills loader for AI coding agents that installs and loads Anthropic SKILL.md format skills in other agents, published on npm.
- **Good at:** Brings the SKILL.md format to agents that do not load it natively.
- **Weak at:** Latest npm release 1.5.0 dates from January 2026; check which agent clients it currently supports before adopting it.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://registry.npmjs.org/openskills)

### skill-mcp-server

**tool-app** · by ephemeraldew (individual maintainer) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2026-01 · stale

- **What it does:** MCP server for modular skills, described on PyPI as turning any AI agent into a specialist; the search summary lists tools skill, list_skills and skill_resource.
- **Good at:** Very small tool surface (load a skill, list skills, read one resource), easy to reason about.
- **Weak at:** Single 0.1.0 release from January 2026 and no licence on the package page.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://pypi.org/project/skill-mcp-server/)

### Skillz

**tool-app** · by Eleanor Berger (intellectronica) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2025-11 · stale

- **What it does:** MCP server that exposes Claude-style skills to any MCP client; per its listing, each skill is registered as an MCP tool and other files in the skill folder become downloadable resources.
- **Good at:** Simple one-tool-per-skill model that any MCP client can call without special support.
- **Weak at:** Last PyPI release is 0.1.14 from November 2025; its listing describes the project as experimental and recommends running skills in a sandbox.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://pypi.org/project/skillz/)

## Where to watch

- <https://agentskills.io/specification>
- <https://modelcontextprotocol.io/extensions/skills/overview>
- <https://modelcontextprotocol.io/community/working-groups/skills-over-mcp>
- <https://www.anthropic.com/news/skills>
- <https://skills.sh>
