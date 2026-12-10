# Local coding-agent harnesses and chat-template compatibility (OpenHands, aider, OpenCode, Qwen Code)

*Family: [Agents & safety](README.md) · 18 entries · maturity: moving-fast · researched 2026-12-02*

Terminal, IDE and web agents that run a model-driven code-edit loop against a local model server, plus the template and parser layer that makes a model's tool calls round-trip correctly.

**Uses:** Local-only coding assistants over Ollama, LM Studio, llama.cpp or vLLM; Issue-fixing agents in a sandbox; Pairing a small local model with an edit-format tuned harness; Debugging why a model's tool calls fail to parse

## State of play

Harnesses are plentiful (OpenHands, aider, OpenCode, Qwen Code, Codex CLI, Cline, Goose, Continue, Kilo Code, mini-swe-agent, SWE-agent) and nearly all can talk to any OpenAI-compatible endpoint. The pain is almost always in the model-server-harness seam: context windows (Ollama defaults too small), tool-call formats and chat templates (Jinja templates, reasoning tags, XML versus JSON calls), server-side parsers in llama.cpp, vLLM and LM Studio that disagree, and long system prompts that defeat prompt caching on hybrid models. Local models that fit 16 GB (Devstral Small at 24B in Q4, gpt-oss-20b, Qwen3.5 9B-class) work for supervised edits; bigger mixture-of-experts coding models usually exceed 16 GB. Harness vendors increasingly document local setups, but community issues show that agent loops often return text instead of tool calls on small models. Treat tool-call round-trip testing as part of model selection.

## What's still missing

There is no shared, automated compatibility matrix of model x server x harness for tool-call round trips; each project documents its own recommended local models and breaks when templates change.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [aider](#aider) | tool-app | ? | ? | cpu, nvidia, apple, amd | Apache-2.0 | maintained |
| [Cline](#cline) | tool-app | ? | ? | cpu, nvidia, apple, amd | Apache-2.0 | active |
| [Codex CLI (open-source mode)](#codex-cli-open-source-mode) | tool-app | ? | ? | cpu, nvidia, apple, amd | Apache-2.0 | active |
| [Continue](#continue) | tool-app | ? | ? | cpu, nvidia, apple, amd | Apache-2.0 | active |
| [Devstral Small (24B) as a 16 GB coding model](#devstral-small-24b-as-a-16-gb-coding-model) | neural-model | 14 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 | maintained |
| [Devstral-Small-2-24B-Instruct-2512 (Q8_0)](#devstral-small-2-24b-instruct-2512-q8_0) | neural-model | 26.5 GB | 32 GB class | nvidia, apple, amd, cpu | see model card (listed as other) | active |
| [Goose](#goose) | tool-app | ? | ? | cpu, nvidia, apple, amd | Apache-2.0 | active |
| [gpt-oss-20b as a local agent model](#gpt-oss-20b-as-a-local-agent-model) | neural-model | 13 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 | active |
| [Kilo Code](#kilo-code) | tool-app | ? | ? | cpu, nvidia, apple, amd | MIT | active |
| [llama.cpp server tool-call parsing (--jinja and the peg-native parser)](#llamacpp-server-tool-call-parsing---jinja-and-the-peg-native-parser) | library | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [mini-swe-agent](#mini-swe-agent) | tool-app | ? | ? | cpu, nvidia, apple, amd | MIT | active |
| [OpenCode](#opencode) | tool-app | ? | ? | cpu, nvidia, apple, amd | MIT | active |
| [OpenHands](#openhands) | tool-app | ? | ? | cpu, nvidia, apple, amd | MIT | active |
| [Qwen Code](#qwen-code) | tool-app | ? | ? | cpu, nvidia, apple, amd | Apache-2.0 | active |
| [SWE-agent](#swe-agent) | tool-app | ? | ? | cpu, nvidia, apple, amd | MIT | maintained |
| [Tess-4.5-26B-A3B](#tess-45-26b-a3b) | neural-model | 17.6 GB | 32 GB class | apple, nvidia | Apache 2.0 | active |
| [Roo Code (archived)](#roo-code-archived) | tool-app | ? | ? | cpu, nvidia, apple, amd | Apache-2.0 | stale |
| [SWE-agent-LM-32B (Q4, approx)](#swe-agent-lm-32b-q4-approx) | neural-model | 21 GB | 32 GB class | nvidia, apple, amd, cpu | see model card | superseded |

## Entries

### aider

**tool-app** · by Aider-AI (Paul Gauthier) · n/a (harness) params · memory need unknown · runs on cpu, nvidia, apple, amd · licence: Apache-2.0 · released 2023-05 · maintained

- **What it does:** Terminal pair-programming tool that edits files via diff-style edit formats and commits to git; works with Ollama, LM Studio and any OpenAI-compatible server.
- **Good at:** Simple edit loop that works well with weaker models; repo map; git integration.
- **Weak at:** Needs num_ctx set for Ollama or contexts reload repeatedly; release cadence has slowed (last push May 2026).
- **What people say:** An open issue says Ollama contexts reload because num_ctx is not forwarded, and users answer that setting it in .aider.model.settings.yml extra_params fixes it.
- **Links:** [Repo](https://github.com/Aider-AI/aider)
- **Discussion:** [1](https://github.com/Aider-AI/aider/issues/4764)
- **Popularity:** 50,342 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Aider lets you pair program with LLMs to start a new project or build on your existing codebase.” “Aider automatically commits changes with sensible commit messages.” [source](https://github.com/Aider-AI/aider)
- **Discussions that name it:** [1](https://github.com/Aider-AI/aider/issues/2227) · [2](https://github.com/Aider-AI/aider/issues/172)

### Cline

**tool-app** · by Cline · n/a (harness) params · memory need unknown · runs on cpu, nvidia, apple, amd · licence: Apache-2.0 · released 2024-07 · active

- **What it does:** VS Code extension, CLI and SDK for an autonomous coding agent with approval gates; supports Ollama and LM Studio.
- **Good at:** Very popular (72k stars); clear permission model.
- **Weak at:** Large system prompt is heavy for small local models.
- **Research note (no link, unverified):** Generally the baseline others compare to.
- **Links:** [Repo](https://github.com/cline/cline)
- **Popularity:** 72,038 GitHub stars · licence on record: Apache-2.0

### Codex CLI (open-source mode)

**tool-app** · by OpenAI · n/a (harness) params · memory need unknown · runs on cpu, nvidia, apple, amd · licence: Apache-2.0 · released 2025-04 · active

- **What it does:** OpenAI's open-source terminal agent (Rust) with a local-model path for Ollama and gpt-oss; includes the sandbox and execpolicy described elsewhere.
- **Good at:** Best-documented sandbox and approval model; gpt-oss-20b fits 16 GB.
- **Weak at:** Model metadata lookups failed for local model names in some versions; Ollama CPU/GPU split issues on very long inputs.
- **What people say:** An issue reports 'Model metadata for gpt-oss:20b not found' with an Ollama provider on Codex 0.114; other threads discuss Ollama switching to CPU after long prompts.
- **Links:** [Repo](https://github.com/openai/codex)
- **Discussion:** [1](https://github.com/openai/codex/issues/14757)
- **Popularity:** 137,152 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50673176) · [2](https://news.ycombinator.com/item?id=50653640) · [3](https://github.com/openai/codex/issues/28756) · [4](https://github.com/openai/codex/issues/14593)

### Continue

**tool-app** · by Continue · n/a (harness) params · memory need unknown · runs on cpu, nvidia, apple, amd · licence: Apache-2.0 · released 2023-05 · active

- **What it does:** IDE assistant (chat, edit, autocomplete) with strong local support through Ollama and llama.cpp.
- **Good at:** Autocomplete with small local models.
- **Weak at:** Agent mode needs a model with reliable tool calls.
- **Research note (no link, unverified):** Long-time default for local autocomplete setups.
- **Links:** [Repo](https://github.com/continuedev/continue)
- **Popularity:** 36,610 GitHub stars · licence on record: Apache-2.0

### Devstral Small (24B) as a 16 GB coding model

**neural-model** · by Mistral AI · 24B params · needs about 14 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 · released 2025-07 · maintained

- **What it does:** Mistral's agentic coding model tuned for OpenHands-style tool use; fits 16 GB with a 4-bit quant.
- **Good at:** Trained for agent harnesses; Apache licence.
- **Weak at:** Tight at 16 GB with long contexts; reported to answer in text when a harness fails to expose tools.
- **What people say:** Appears in the OpenCode report above as one of the local models that behaved correctly in direct mode but not in subagents.
- **Links:** [Hugging Face](https://huggingface.co/mistralai/Devstral-Small-2507)
- **Family** (as declared on Hugging Face): fine-tuned from [Mistral Small 3.1 24B Instruct (vision)](../mid-size-single-job-llms/mid-size-vision-language-models.md#mistral-small-31-24b-instruct-vision)
- **Discussion:** [1](https://github.com/anomalyco/opencode/issues/51268)
- **Popularity:** 368 Hugging Face likes · 4,769 recent downloads · licence on record: apache-2.0

### Devstral-Small-2-24B-Instruct-2512 (Q8_0)

**neural-model** · by Mistral · 24B params · needs about 26.5 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: see model card (listed as other) · released 2025-12 · active

- **What it does:** Coding-agent model for OpenHands-style harnesses; Q8_0 is 25.1 GB, Q6_K 19.3 GB (Q4_K_M 14.3 GB is under band).
- **Good at:** Strong agent behaviour at Q6/Q8 for 24B.
- **Weak at:** Q8 leaves little room for context on 32 GB.
- **What people say:** One commenter on a 32 GB MacBook Air calls a 4-bit build the best local model they have used within opencode. Another is impressed by it behind the Cline extension but finds it slow on a DGX Spark.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Devstral-Small-2-24B-Instruct-2512-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Devstral Small 2 (24B)](../mid-size-single-job-llms/small-coding-agents.md#devstral-small-2-24b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47780829) · [2](https://news.ycombinator.com/item?id=46353514)
- **Popularity:** 205 Hugging Face likes · 162,482 recent downloads · licence on record: other

### Goose

**tool-app** · by Agentic AI Foundation (originally Block) · n/a (harness) params · memory need unknown · runs on cpu, nvidia, apple, amd · licence: Apache-2.0 · released 2024-08 · active

- **What it does:** Extensible desktop and CLI agent built around MCP extensions, usable with Ollama and other local servers.
- **Good at:** MCP-first design; runs commands and tests.
- **Weak at:** Quality depends on the model's tool-call reliability.
- **Research note (no link, unverified):** Popular (57k stars) in the MCP community.
- **Links:** [Repo](https://github.com/aaif-goose/goose)
- **Popularity:** 57,263 GitHub stars · licence on record: Apache-2.0

### gpt-oss-20b as a local agent model

**neural-model** · by OpenAI · 20.9B MoE (3.6B active) params · needs about 13 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 · released 2025-08 · active

- **What it does:** OpenAI's open-weight MoE reasoning model that fits 16 GB; uses Harmony chat format, which many harnesses and parsers must special-case.
- **Good at:** Fast on consumer GPUs; native tool calling; 5M+ downloads.
- **Weak at:** Harmony tokens leak into arguments in some parsers; reasoning field naming varies by server.
- **What people say:** Appears in multiple llama.cpp and Codex issues as the model most often exposing template and parser edge cases.
- **Links:** [Hugging Face](https://huggingface.co/openai/gpt-oss-20b)
- **Family** (as declared on Hugging Face): others here built on it: [gpt-oss-safeguard-20b](../agents-safety/safety-and-content-moderation-guards.md#gpt-oss-safeguard-20b)
- **Discussion:** [1](https://github.com/ggml-org/llama.cpp/issues/32964) · [2](https://github.com/openai/codex/issues/14757)
- **Popularity:** 5,270 Hugging Face likes · 5,330,788 recent downloads · licence on record: apache-2.0

### Kilo Code

**tool-app** · by Kilo-Org · n/a (harness) params · memory need unknown · runs on cpu, nvidia, apple, amd · licence: MIT · released 2025-03 · active

- **What it does:** Fork-based agentic coding platform in VS Code and CLI with local provider support.
- **Good at:** Active; broad model support.
- **Weak at:** Commercial platform alongside the MIT repo.
- **What people say:** One commenter removed Kilo Code, along with OpenCode, after concluding that the security situation was poor. Another observes that Kilo Code gets little discussion on HN compared with similar tools.
- **Links:** [Repo](https://github.com/Kilo-Org/kilocode)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50528739) · [2](https://news.ycombinator.com/item?id=50537994)
- **Popularity:** 28,189 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50388891) · [2](https://news.ycombinator.com/item?id=50411076)

### llama.cpp server tool-call parsing (--jinja and the peg-native parser)

**library** · by ggml-org (llama.cpp) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2025 · active

- **What it does:** The server's chat-template engine and tool-call parsers that turn a model's output (XML, JSON or Harmony format) into OpenAI-style tool_calls and reasoning_content fields.
- **Good at:** Single place that adapts dozens of model formats; fixes land weekly.
- **Weak at:** Parsers and templates still fail on edge cases: tool-call ids rejected by a model's own template, Harmony tokens leaking into arguments, trailing think tags discarding a finished generation, and named tool_choice not enforced.
- **What people say:** Several open issues show gpt-oss and Qwen tool-call parse failures; a maintainer replied to one that LM Studio uses llama.cpp as backend but not its API and parsing, so the bug lived in LM Studio. Fara's own tracker notes --reasoning-format none is needed for its tool calls.
- **Links:** [Repo](https://github.com/ggml-org/llama.cpp)
- **Discussion:** [1](https://github.com/ggml-org/llama.cpp/issues/32964) · [2](https://github.com/ggml-org/llama.cpp/issues/26359) · [3](https://github.com/microsoft/fara/issues/82)
- **Popularity:** 137,067 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49249338) · [2](https://github.com/ggml-org/llama.cpp/pull/18675)

### mini-swe-agent

**tool-app** · by SWE-agent team (Princeton/Stanford) · n/a (harness) params · memory need unknown · runs on cpu, nvidia, apple, amd · licence: MIT · released 2025-06 · active

- **What it does:** A roughly 100-line agent that only uses a bash tool, designed to be simple and model-agnostic, with a guide for local models.
- **Good at:** Easy to understand and hack; no tool-call format needed, so small models do better.
- **Weak at:** No fancy editing tools; cost calculator assumed known models until a registry override was added.
- **What people say:** A user shared a working Qwen config and the maintainers added a local-model guide and a cost registry in response.
- **Links:** [Repo](https://github.com/SWE-agent/mini-swe-agent)
- **Discussion:** [1](https://github.com/SWE-agent/mini-swe-agent/issues/303)
- **Popularity:** 10,267 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50224572) · [2](https://news.ycombinator.com/item?id=49755993) · [3](https://news.ycombinator.com/item?id=50537618)

### OpenCode

**tool-app** · by Anomaly (SST) · n/a (harness) params · memory need unknown · runs on cpu, nvidia, apple, amd · licence: MIT · released 2025-04 · active

- **What it does:** Open-source terminal coding agent (about 230k stars) with provider-agnostic configuration, including local Ollama and llama.cpp servers.
- **Good at:** Very active; many providers; TUI and subagents.
- **Weak at:** Local small models sometimes get no tool definitions in subagents and answer in text; tracker is crowded with duplicates.
- **What people say:** A recent report found subagents spawned on local Ollama models (devstral 24B, qwen2.5-coder 14B, gpt-oss 20B) finished in one text-only turn with zero tool calls, though the same models used tools in direct mode; maintainers could not reproduce it at first.
- **Links:** [Repo](https://github.com/anomalyco/opencode)
- **Discussion:** [1](https://github.com/anomalyco/opencode/issues/51268)
- **Popularity:** 230,719 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/anomalyco/opencode/issues/59387) · [2](https://github.com/anomalyco/opencode/issues/7410) · [3](https://github.com/anomalyco/opencode/issues/8030) · [4](https://github.com/anomalyco/opencode/issues/631) · [5](https://github.com/anomalyco/opencode/issues/4283)

### OpenHands

**tool-app** · by OpenHands (All Hands AI) · n/a (harness) params · memory need unknown · runs on cpu, nvidia, apple, amd · licence: MIT · released 2024-03 · active

- **What it does:** Open-source software-engineering agent platform with web UI, CLI, SDK and Docker sandbox; supports local models via LM Studio, Ollama, vLLM and SGLang through LiteLLM.
- **Good at:** Sandboxed runs, large community (95k stars), SDK and critic models.
- **Weak at:** The docs warn that local models need large context (at least 22k tokens, ideally 32k) and capable models; Ollama's 4096 default is too small; recommended local model is a 35B-A3B mixture-of-experts needing 24 GB VRAM.
- **What people say:** Users of local models hit the 600 second request timeout when serving from slow RAM (the fix is LLM_TIMEOUT); the docs advise switching models first if tools fail.
- **Links:** [Repo](https://github.com/OpenHands/OpenHands) · [Home](https://docs.openhands.dev/openhands/usage/llms/local-llms)
- **Discussion:** [1](https://github.com/OpenHands/OpenHands/issues/7716) · [2](https://docs.openhands.dev/openhands/usage/llms/local-llms)
- **Popularity:** 94,783 GitHub stars · licence on record: MIT
- **When to use it, from the project's page** (picked by a model, not rewritten): “It's a developer control center for starting conversations and automating everyday tasks — like generating reports that publish to Slack or automatically decomposing GitHub issues into tasks.” [source](https://github.com/OpenHands/OpenHands)
- **Discussions that name it:** [1](https://github.com/OpenHands/OpenHands/issues/17546)

### Qwen Code

**tool-app** · by Alibaba Qwen · n/a (harness) params · memory need unknown · runs on cpu, nvidia, apple, amd · licence: Apache-2.0 · released 2025-06 · active

- **What it does:** Terminal coding agent (Gemini CLI lineage) tuned for Qwen models and usable with any OpenAI-compatible base URL, including llama.cpp and Ollama.
- **Good at:** Optimised prompts for Qwen coder models; fast release pace.
- **Weak at:** Request-tail prompt changes (memory catalogue) force full prompt re-processing on hybrid models in llama.cpp and Ollama; long sessions have hit Node out-of-memory.
- **What people say:** Local users filed an issue that since 0.25.1 each request differs near its tail, so hybrid/recurrent Qwen models cannot reuse the llama.cpp cache; the maintainers confirmed the root cause. Another reported repeated out-of-memory crashes with a local llama.cpp server.
- **Links:** [Repo](https://github.com/QwenLM/qwen-code)
- **Discussion:** [1](https://github.com/QwenLM/qwen-code/issues/14203) · [2](https://github.com/QwenLM/qwen-code/issues/4351)
- **Popularity:** 31,102 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50645781) · [2](https://news.ycombinator.com/item?id=50637061)

### SWE-agent

**tool-app** · by SWE-agent team (Princeton/Stanford) · n/a (harness) params · memory need unknown · runs on cpu, nvidia, apple, amd · licence: MIT · released 2024-04 · maintained

- **What it does:** Research agent that fixes GitHub issues using an agent-computer interface; the team now points people to mini-swe-agent.
- **Good at:** Original reference harness for SWE-bench.
- **Weak at:** Heavier than its successor.
- **Research note (no link, unverified):** Mostly a research baseline.
- **Links:** [Repo](https://github.com/SWE-agent/SWE-agent)
- **Popularity:** 20,912 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/SWE-agent/SWE-agent/issues/66) · [2](https://github.com/SWE-agent/SWE-agent/pull/17) · [3](https://github.com/SWE-agent/SWE-agent/issues/717)

### Tess-4.5-26B-A3B

**neural-model** · by Continuity Research (migtissera) · 26.4B total, 3.4B active (MoE) params · needs about 17.6 GB of memory (estimate) · runs on apple, nvidia · licence: Apache 2.0 · released November 2026 · active

- **What it does:** Agentic coding model that reads the working directory, uses the tools it is given, reasons before acting, keeps reasoning across agent-loop turns, and answers plainly when no tools are needed. Built as a looped mixture-of-experts with a million-token context window.
- **Good at:** Multi-step software engineering tasks, tool calling in agent loops, and very long context reading.
- **Weak at:** Its own card reports weaker results on some sandboxed multi-turn CLI and agent packs than on core tool-calling tests. Independent testing is not yet available.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/migtissera/Tess-4.5-26B-A3B)
- **Family** (as declared on Hugging Face): fine-tuned from [Inkling 2 Mini](../ecosystems-hubs-catalogs/hugging-face-hub.md#inkling-2-mini); others here built on it: [Tess-4.5-26B-A3B-GGUF](../runtimes-tooling-serving/model-quantisation-formats-and-toolkits-gguf-awq-nncf-autoround-amd-qu.md#tess-45-26b-a3b-gguf)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Tess-4.5-26B-A3B is built for software engineering and agentic work in English.” [source](https://huggingface.co/migtissera/Tess-4.5-26B-A3B)

### Roo Code (archived)

**tool-app** · by RooCode Inc · n/a (harness) params · memory need unknown · runs on cpu, nvidia, apple, amd · licence: Apache-2.0 · released 2024-10 · stale

- **What it does:** A Cline fork with multiple modes; the repository is now archived.
- **Good at:** Historical; many forks.
- **Weak at:** Archived since 2026.
- **Research note (no link, unverified):** Users moved to Cline or Kilo Code.
- **Links:** [Repo](https://github.com/RooCodeInc/Roo-Code)
- **Popularity:** 24,232 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49877208) · [2](https://news.ycombinator.com/item?id=48232860)

### SWE-agent-LM-32B (Q4, approx)

**neural-model** · by SWE-bench / Princeton · 32B params · needs about 21 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: see model card · released 2025-04 · superseded

- **What it does:** Model trained on SWE-agent trajectories for repository issue fixing; Mungert GGUFs exist (size estimated).
- **Good at:** Purpose-built for SWE-agent.
- **Weak at:** Older Qwen2.5-based; superseded by newer coder models.
- **What people say:** One commenter says they could not find an MLX quantisation of this model that was not badly broken. The same thread presents it as an open alternative to paid coding-agent APIs.
- **Links:** [Hugging Face](https://huggingface.co/SWE-bench/SWE-agent-LM-32B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen2.5-Coder-32B (Q4_K_M)](../mid-size-single-job-llms/fill-in-the-middle-code-completion.md#qwen25-coder-32b-q4_k_m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44002582)
- **Popularity:** 86 Hugging Face likes · 1,024 recent downloads · licence on record: apache-2.0

## Where to watch

- github.com/OpenHands, Aider-AI/aider, anomalyco/opencode, QwenLM/qwen-code
- llama.cpp issues labelled tool-call and chat-template
- r/LocalLLaMA agent threads
- Unsloth and bartowski chat-template fix notes
