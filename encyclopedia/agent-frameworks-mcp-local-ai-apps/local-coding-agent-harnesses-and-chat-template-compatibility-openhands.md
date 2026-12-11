# Local coding-agent harnesses and chat-template compatibility (OpenHands, aider, OpenCode, Qwen Code)

*Family: [Agent frameworks, MCP & local AI apps](README.md) · 1 entries · maturity: ? · researched 2026-12-10*

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [gptme](#gptme) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT (PyPI licence_expression field) | active |

## Entries

### gptme

**tool-app** · by gptme project · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT (PyPI licence_expression field) · released unknown · active

- **What it does:** Terminal AI agent that runs shell commands and Python, browses the web, edits files and can use a local model through Ollama or any OpenAI-compatible server.
- **Good at:** Works in plain terminals, over SSH and in CI jobs. Recent releases add sandboxed Python and shell execution through Docker or Wasmtime.
- **Weak at:** Local quality depends entirely on the model behind the server, and a small local model may struggle with multi-step tool use. Requires Python 3.11.5 or newer and below 3.16.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/gptme/gptme) · [Home](https://gptme.org)
