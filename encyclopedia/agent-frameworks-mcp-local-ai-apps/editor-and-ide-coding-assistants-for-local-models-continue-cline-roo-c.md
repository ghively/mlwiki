# Editor and IDE coding assistants for local models (Continue, Cline, Roo Code, Kilo Code, Tabby, llama.vscode, Zed)

*Family: [Agent frameworks, MCP & local AI apps](README.md) · 13 entries · maturity: moving-fast · researched 2026-12-10*

Editor plugins and editors that send code context to a model running on your own machine, for completion, chat, inline edits or agent-style multi-step changes.

**Uses:** Inline fill-in-the-middle completion while typing in VS Code or Vim; Chat about the open file or selected code using a local Ollama model; Agent-style multi-file edits with approval prompts in VS Code; Self-hosted completion shared by several developers on one LAN server; Local edit prediction inside a native editor such as Zed

## State of play

Several projects now let an editor talk to a local Ollama or llama.cpp server, usually through an OpenAI-compatible or native HTTP endpoint. Completion (fill-in-the-middle) tools need a small base code model and are the lightest option, while agent extensions such as Cline and Kilo Code need a much larger context window and a model that handles tool calls reliably. Roo Code was shut down in May 2026 and its repository archived, which shows how quickly this area changes. Many extensions ship new releases every few weeks, and their settings names change between versions. Local use works best when the context length on the server is set to match what the editor expects, because a server default that is too small truncates repository context without an error.

## What's still missing

Agent modes need more memory for context than most single-model setups can comfortably give on a laptop, and small local models often fail at reliable tool calls. Fill-in-the-middle templates differ between models, so a wrong template gives poor completions. Some tools have optional cloud features with separate data paths, so an offline setup needs checking. Licence statements are missing from some extension listings, so the licence of each editor plugin should be confirmed in its repository before use.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [avante.nvim](#avantenvim) | tool-app | ? | ? | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Cline](#cline) | tool-app | ? | ? | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [CodeCompanion.nvim](#codecompanionnvim) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [Continue](#continue) | tool-app | ? | ? | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [gptel](#gptel) | tool-app | ? | ? | cpu, nvidia, amd, apple | GPL (per the GNU ELPA listing; version not confirmed) | active |
| [Kilo Code](#kilo-code) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [llama.vim](#llamavim) | tool-app | ? | ? | cpu, nvidia, amd, apple | unknown | active |
| [llama.vscode](#llamavscode) | tool-app | ? | ? | cpu, nvidia, amd, apple | unknown | active |
| [ProxyAI](#proxyai) | tool-app | ? | ? | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Tabby](#tabby) | tool-app | ? | ? | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Twinny](#twinny) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [Zed](#zed) | tool-app | ? | ? | cpu, nvidia, amd, apple | GPL-3.0 | active |
| [Roo Code](#roo-code) | tool-app | ? | ? | cpu, nvidia, amd, apple | unknown | superseded |

## Entries

### avante.nvim

**tool-app** · by yetone · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released unknown · active

- **What it does:** Neovim plugin that imitates the Cursor editor's chat and edit flow, with providers that include Ollama.
- **Good at:** Familiar edit-by-prompt workflow inside Neovim; provider list is configurable.
- **Weak at:** Local-model quality reported as uneven by commenters on Hacker News; check the repository's current provider notes before relying on it.
- **What people say:** One user forked avante.nvim to add Claude Code ACP support and calls it the best workflow for them. Another says it is very well integrated, though they moved back to VS Code with Copilot.
- **Links:** [Repo](https://github.com/yetone/avante.nvim) · [Home](https://www.sourcepulse.org/projects/993007)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46396005) · [2](https://news.ycombinator.com/item?id=44814852)

### Cline

**tool-app** · by Cline (cline.bot) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released unknown · active

- **What it does:** Agentic coding extension for VS Code that plans, edits files and runs terminal commands, asking for approval at each step, and can use Ollama or LM Studio as its model provider.
- **Good at:** Multi-step agent loops with approval prompts; Ollama and LM Studio providers are documented by the project.
- **Weak at:** Agent mode needs a large context window, so the server's context setting must be raised to match the extension; small local models often struggle with reliable tool calls.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/cline/cline) · [Home](https://docs.cline.bot)
- **Popularity:** 72,038 GitHub stars · licence on record: Apache-2.0

### CodeCompanion.nvim

**tool-app** · by olimorris · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released unknown · active

- **What it does:** Neovim plugin that adds a chat buffer, inline edits and slash commands, with adapters for model providers.
- **Good at:** Has a built-in Ollama adapter and a flexible adapter system for other providers.
- **Weak at:** No llama.cpp adapter is confirmed in the project's current materials; a custom HTTP adapter is needed for other local servers.
- **What people say:** Commenters call CodeCompanion.nvim a pretty nice plugin for quick tasks and common chores. One says it works well for interactive chat but falls short for agentic coding, because it is limited to predefined workflows.
- **Links:** [Repo](https://github.com/olimorris/codecompanion.nvim) · [Home](https://codecompanion.olimorris.dev)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47567719) · [2](https://news.ycombinator.com/item?id=44839464) · [3](https://news.ycombinator.com/item?id=45114296)

### Continue

**tool-app** · by Continue (continuedev) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released unknown · active

- **What it does:** Open-source assistant extension for VS Code and JetBrains that assigns separate model roles to chat, edit and tab autocomplete, so each role can point at a different local server.
- **Good at:** Clear split between chat, edit and autocomplete roles; works with local Ollama and llama.cpp servers; the autocomplete role is the usual way to use a small fill-in-the-middle model.
- **Weak at:** Autocomplete quality depends on choosing a base (not instruct) model and the right template; the default context length for local providers is not stated clearly in the official docs; configuration format has changed across versions.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/continuedev/continue) · [Home](https://docs.continue.dev)
- **Popularity:** 36,610 GitHub stars · licence on record: Apache-2.0

### gptel

**tool-app** · by karthink · memory need unknown · runs on cpu, nvidia, amd, apple · licence: GPL (per the GNU ELPA listing; version not confirmed) · released unknown · active

- **What it does:** General-purpose LLM chat client for Emacs that talks to Ollama through a dedicated constructor and to llama.cpp through its OpenAI-compatible server.
- **Good at:** Works in any buffer; supports several backends at once; the Ollama and OpenAI-style constructors are documented.
- **Weak at:** Emacs-only; no built-in code-completion mode; setup is by Emacs Lisp configuration.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/karthink/gptel) · [Home](https://elpa.nongnu.org/nongnu/gptel.html)

### Kilo Code

**tool-app** · by Kilo (Kilo-Org) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2025-09 · active

- **What it does:** Open-source coding agent for VS Code, JetBrains and the terminal, with inline autocomplete and a provider list that includes Ollama and LM Studio.
- **Good at:** Works with local Ollama and LM Studio providers across its VS Code, JetBrains and CLI clients; includes inline autocomplete and custom modes.
- **Weak at:** Local setup needs manual provider settings and timeouts that suit slow local inference; the project's docs say other enabled integrations have their own data paths, so an offline setup needs review.
- **What people say:** One commenter removed Kilo Code, along with OpenCode, after concluding that the security situation was poor. Another observes that Kilo Code gets little discussion on HN compared with similar tools.
- **Links:** [Repo](https://github.com/Kilo-Org/kilocode) · [Home](https://kilo.ai)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50528739) · [2](https://news.ycombinator.com/item?id=50537994)
- **Popularity:** 28,189 GitHub stars · licence on record: MIT

### llama.vim

**tool-app** · by ggml-org · memory need unknown · runs on cpu, nvidia, amd, apple · licence: unknown · released unknown · active

- **What it does:** Vim and Neovim plugin that asks a local llama.cpp server for fill-in-the-middle completions as you type.
- **Good at:** Minimal setup through a plugin manager; configured through one settings table; packaged in some Linux distributions.
- **Weak at:** Needs Vim 9.1 or newer, or Neovim, plus a running llama.cpp server; config keys have changed between versions, so check the installed release.
- **What people say:** One commenter runs llama.vim against llama.cpp with a 7B Qwen2.5-Coder model, calling it fast enough on a small GPU and good enough for completions. Others pair it with Qwen3 Coder and a separate chat model.
- **Links:** [Repo](https://github.com/ggml-org/llama.vim) · [Home](https://ggml.ai)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46716481) · [2](https://news.ycombinator.com/item?id=47376554) · [3](https://news.ycombinator.com/item?id=46718426)
- **Popularity:** 2,210 GitHub stars · licence on record: MIT

### llama.vscode

**tool-app** · by ggml-org · memory need unknown · runs on cpu, nvidia, amd, apple · licence: unknown · released unknown · active

- **What it does:** VS Code extension from the llama.cpp organisation that requests fill-in-the-middle completions and instruct-style help from a local llama.cpp server.
- **Good at:** Designed around llama.cpp endpoints; completion latency is kept low by using a small code model on the local server.
- **Weak at:** Needs a running llama-server with a fill-in-the-middle model; the extension's Open VSX listing does not state a licence, so confirm it in the repository.
- **What people say:** One commenter says the vim sibling, llama.vim, with Qwen3 Coder 30B feels better than Copilot for completions. Another notes that llama-vscode lacked Qwen3 support at the time, and a third says it is built for code completion rather than agent mode.
- **Links:** [Repo](https://github.com/ggml-org/llama.vscode) · [Home](https://marketplace.visualstudio.com/items?itemName=ggml-org.llama-vscode)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46362434) · [2](https://news.ycombinator.com/item?id=45775753) · [3](https://news.ycombinator.com/item?id=44693651)
- **Popularity:** 1,565 GitHub stars · licence on record: MIT

### ProxyAI

**tool-app** · by carlrobertoh · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released unknown · active

- **What it does:** Open-source AI assistant plugin for JetBrains IDEs that detects models managed by Ollama and can load GGUF files through llama.cpp.
- **Good at:** Works offline with a local Ollama server and needs no account; chat, selection edits and completion are offered in the IDE.
- **Weak at:** Not the same project as the JetBrains AI Assistant; behaviour for local completion depends on the chosen backend.
- **What people say:** One commenter has used ProxyAI for a while and likes that it ships a few built-in models while letting them add any model with their own keys.
- **Links:** [Repo](https://github.com/carlrobertoh/ProxyAI) · [Home](https://plugins.jetbrains.com/plugin/21056-proxyai)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44491349)

### Tabby

**tool-app** · by TabbyML · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released unknown · active

- **What it does:** Self-hosted completion and chat server that runs its own model runtime on a machine or LAN and serves editor plugins for VS Code, Vim and Neovim.
- **Good at:** Keeps the model server separate from the editor so several developers can share one machine; runs without a required database.
- **Weak at:** Editor plugin release metadata on Open VSX is older than the server releases, so plugin and server versions must be matched; hardware sizing depends on the chosen model.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/TabbyML/tabby) · [Home](https://tabby.tabbyml.com)
- **Popularity:** 33,942 GitHub stars

### Twinny

**tool-app** · by twinnydotdev · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released unknown · active

- **What it does:** VS Code extension for code completion, chat, inline edit and code review against models you run, with Ollama as the default backend and llama.cpp as an option.
- **Good at:** Covers several editor tasks in one extension; Ollama works without much configuration.
- **Weak at:** The llama.cpp path needs separate endpoints for chat and completion according to the project's notes on a fork; settings differ from the Ollama path.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/twinnydotdev/twinny) · [Home](https://marketplace.visualstudio.com/items?itemName=rjmacarthy.twinny)

### Zed

**tool-app** · by Zed Industries · memory need unknown · runs on cpu, nvidia, amd, apple · licence: GPL-3.0 · released unknown · active

- **What it does:** Native, GPU-accelerated code editor with a built-in agent panel and edit prediction; it can use Ollama, LM Studio and llama.cpp-style servers for its assistant features.
- **Good at:** Editor itself is fast and open source; Ollama and LM Studio are documented as local providers; edit prediction can use Ollama or any OpenAI-compatible completion server.
- **Weak at:** Local edit prediction has a different setup from cloud providers, and the docs do not list LM Studio as a dedicated edit-prediction provider; quality depends on the chosen model.
- **What people say:** One user calls Zed's AI coding experience the best so far but wishes it had local or cheap fill-in-the-middle completion and a better Git interface. Another says they have lost faith in Zed as it has leaned further into AI features.
- **Links:** [Repo](https://github.com/zed-industries/zed) · [Home](https://zed.dev)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41751003) · [2](https://news.ycombinator.com/item?id=49754583)
- **Popularity:** 96,298 GitHub stars

### Roo Code

**tool-app** · by Roo Code Inc. · memory need unknown · runs on cpu, nvidia, amd, apple · licence: unknown · released unknown · superseded

- **What it does:** Former VS Code agent extension forked from Cline that added custom modes; it was shut down in May 2026 and its repository is archived.
- **Good at:** Custom modes for planning, coding and debugging; was usable with local Ollama and LM Studio providers before shutdown.
- **Weak at:** Read-only archive: no new model, provider or tool-calling format support. Users are pointed to Cline or the community fork Zoo Code.
- **What people say:** One commenter notes that Roo Code is no longer actively developed and that a fork has taken over. Another says a newer Roo-Code-based extension still gives the best results in VS Code, and that a local Qwen 3.5 9B model works well when tasks and context stay small.
- **Links:** [Repo](https://github.com/RooCodeInc/Roo-Code) · [Home](https://docs.roocode.com)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49877208) · [2](https://news.ycombinator.com/item?id=48232860)
- **Popularity:** 24,232 GitHub stars · licence on record: Apache-2.0

## Where to watch

- <https://docs.continue.dev>
- <https://docs.cline.bot>
- <https://kilo.ai>
- <https://tabby.tabbyml.com/docs/>
- <https://zed.dev/docs/ai/use-a-local-model.html>
- <https://github.com/ggml-org/llama.vscode>
- <https://github.com/ggml-org/llama.vim>
