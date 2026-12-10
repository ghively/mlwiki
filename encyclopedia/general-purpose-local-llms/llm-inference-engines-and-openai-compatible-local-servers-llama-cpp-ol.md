# LLM inference engines and OpenAI-compatible local servers (llama.cpp, Ollama, vLLM, SGLang, MLX-LM, ExLlamaV3, mistral.rs)

*Family: [General-purpose local LLMs](README.md) · 1 entries · maturity: ? · researched 2026-12-10*

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Llama Stack (Meta, OpenAI-compatible API server)](#llama-stack-meta-openai-compatible-api-server) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT | maintained |

## Entries

### Llama Stack (Meta, OpenAI-compatible API server)

**tool-app** · by Meta · n/a (server, not a model) params · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released unknown · maintained

- **What it does:** Open-source Python server with an OpenAI-compatible API and pluggable providers for models and infrastructure, as described in its PyPI metadata. The latest release on PyPI is 0.7.3, uploaded in July 2026.
- **Good at:** One API in front of several local or self-hosted inference back ends, so client code can stay the same when the serving stack changes.
- **Weak at:** It is a serving layer and needs a model provider behind it. The provider list changes between releases, so pinning a version is advisable.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/llamastack/llama-stack) · [Home](https://pypi.org/project/llama-stack/)
