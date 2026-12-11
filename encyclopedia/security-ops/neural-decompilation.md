# Neural decompilation

*Family: [Security & ops](README.md) · 13 entries · maturity: moving-fast · researched 2026-12-02*

Uses a language model to turn assembly or decompiler pseudo-code back into readable, ideally recompilable source code, often by refining the output of a classical decompiler such as Ghidra.

**Uses:** Refine Ghidra pseudo-code into cleaner C; Recover function and variable names; Explain functions inside a reverse-engineering session; Drive Ghidra from a local model through MCP

## State of play

LLM4Decompile is the reference open family: End models decompile objdump assembly directly, Ref models refine Ghidra pseudo-code, with sizes from 1.3B to 22B plus a 9B on Yi-Coder, all MIT. Follow-ups include SK2Decompile (structure first, then names), ReF-Decompile, Nova, and small community fine-tunes on Qwen. The models target Linux x86-64 C, so C++, other architectures and heavily optimised or stripped code remain weak. In practice reverse engineers still use Ghidra, IDA or RetDec and add an LLM through plugins such as GhidrAssist or MCP servers, often with a local model for confidentiality. Evaluation by recompiling and running tests is the accepted standard in the research, but real-world code is much harder than benchmark functions.

## What's still missing

No open model handles C++, ARM or stripped real-world binaries well; open weights beyond the LLM4Decompile family are few and mostly x86 C at specific optimisation levels.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Ghidra decompiler](#ghidra-decompiler) | tool-app | 4 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [GhidraMCP and ReVa](#ghidramcp-and-reva) | tool-app | 6 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [GhidrAssist](#ghidrassist) | tool-app | 6 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [LLM4Decompile-22B-v2](#llm4decompile-22b-v2) | neural-model | 15 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [LLM4Decompile-Ref v2 (1.3B, 6.7B, 9B)](#llm4decompile-ref-v2-13b-67b-9b) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | maintained |
| [Nova (decompilation mode)](#nova-decompilation-mode) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | BSD-3-Clause-Clear | maintained |
| [Qwen3.5-4B-SFT-decompiler-O0 (community fine-tune)](#qwen35-4b-sft-decompiler-o0-community-fine-tune) | neural-model | 3.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [ReF-Decompile](#ref-decompile) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [RetDec](#retdec) | tool-app | 2 GB | ≤16 GB | cpu | MIT | maintained |
| [SK2Decompile (struct and ident, 6.7B)](#sk2decompile-struct-and-ident-67b) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [BinT5](#bint5) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |
| [LLM4Decompile-33B (Q4_K_M)](#llm4decompile-33b-q4_k_m) | neural-model | 22 GB | 32 GB class | nvidia, apple, amd, cpu | mit | stale |
| [LLM4Decompile-End v1.5 and v1.6](#llm4decompile-end-v15-and-v16) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | superseded |

## Entries

### Ghidra decompiler

**tool-app** · by NSA · needs about 4 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2019-03 · active

- **What it does:** The free, rule-based decompiler that produces pseudo-C for many architectures; it is the input that LLM4Decompile-Ref refines.
- **Good at:** Broad architecture support and a scripting and plugin ecosystem; free.
- **Weak at:** Pseudo-C is hard to read and often not recompilable; no meaningful names.
- **Research note (no link, unverified):** Everyone in this space builds on it.
- **Links:** [Repo](https://github.com/NationalSecurityAgency/ghidra)
- **Popularity:** 101,995 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50595318) · [2](https://news.ycombinator.com/item?id=50560884)

### GhidraMCP and ReVa

**tool-app** · by community (LaurieWired; cyberkaida) · needs about 6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-03 · active

- **What it does:** MCP servers that let a local or cloud agent read and rename things in a Ghidra project.
- **Good at:** Let any MCP-capable local model drive Ghidra; very widely starred.
- **Weak at:** Agent quality, not the server, limits results; small local models misname things.
- **Research note (no link, unverified):** Large star counts show strong interest.
- **Links:** [Repo](https://github.com/LaurieWired/GhidraMCP)
- **Popularity:** 12,137 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46980147) · [2](https://news.ycombinator.com/item?id=46883860) · [3](https://github.com/LaurieWired/GhidraMCP/issues/54)

### GhidrAssist

**tool-app** · by symgraph (Jason Tang) · n/a (uses any OpenAI-compatible model) params · needs about 6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2024-09 · active

- **What it does:** Ghidra plugin that explains functions, chats about the binary and builds a local knowledge graph of summaries, using any OpenAI-compatible endpoint including Ollama and LM Studio.
- **Good at:** Keeps analysis local with a local model; semantic graph of module summaries.
- **Weak at:** Result quality depends entirely on the model you point it at.
- **Research note (no link, unverified):** Popular in the Ghidra community by stars.
- **Links:** [Repo](https://github.com/symgraph/GhidrAssist)
- **Popularity:** 787 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “GhidrAssist integrates Large Language Models (LLMs) into Ghidra to provide intelligent assistance for binary exploration and reverse engineering.” “GhidrAssistMCP provides MCP tools that allow the LLM to interact directly with Ghidra's analysis capabilities.” [source](https://github.com/symgraph/GhidrAssist)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47036172) · [2](https://github.com/symgraph/GhidrAssist/issues/19) · [3](https://github.com/symgraph/GhidrAssist/issues/70)

### LLM4Decompile-22B-v2

**neural-model** · by LLM4Binary · 22B params · needs about 15 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2024-06 · maintained

- **What it does:** Largest Ref model of the family, for the highest-quality refinement; only fits in 16 GB with a 4-bit quantized build.
- **Good at:** Best quality in the family for refining Ghidra output.
- **Weak at:** Borderline for 16 GB even quantized; slow on CPU. The 33B v1 variant is out of scope here.
- **What people say:** Users trying the demo hit setup friction, including Ghidra script import errors and questions about running the model without demo.py. Others asked for ExeBench splits, O0 to O3 assembly and DWARF symbol names to reproduce the evaluation, and a Dockerfile was added for a ready-to-run environment.
- **Links:** [Hugging Face](https://huggingface.co/LLM4Binary/llm4decompile-22b-v2) · [Repo](https://github.com/albertan017/LLM4Decompile)
- **Discussion:** [1](https://github.com/albertan017/LLM4Decompile/issues/31) · [2](https://github.com/albertan017/LLM4Decompile/issues/38) · [3](https://github.com/albertan017/LLM4Decompile/pull/61) · [4](https://github.com/albertan017/LLM4Decompile/issues/62) · [5](https://github.com/albertan017/LLM4Decompile/issues/37) · [6](https://github.com/albertan017/LLM4Decompile/issues/28)
- **Popularity:** 7,327 GitHub stars · 35 Hugging Face likes · 307 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “LLM4Decompile aims to decompile x86 assembly instructions into C.” [source](https://huggingface.co/LLM4Binary/llm4decompile-22b-v2)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47042590)

### LLM4Decompile-Ref v2 (1.3B, 6.7B, 9B)

**neural-model** · by LLM4Binary (SUSTech and HKU) · 1.3B, 6.7B, 9B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2024-06 · maintained

- **What it does:** Refines Ghidra pseudo-code into cleaner, more compilable C; the 9B variant is built on Yi-Coder. Quantized GGUF builds from the community run in llama.cpp.
- **Good at:** Taking Ghidra output as input makes it practical on a laptop; the 1.3B version is tiny.
- **Weak at:** Linux x86-64 C focus; no real C++ support yet; needs Ghidra to produce the input; may emit code that does not compile.
- **What people say:** In the issues the authors say larger models are better and that chat models help when data is small; users report fine-tunes failing mostly from a wrong prompt template, and ask for C++ and strip-only support.
- **Links:** [Hugging Face](https://huggingface.co/LLM4Binary/llm4decompile-9b-v2) · [Repo](https://github.com/albertan017/LLM4Decompile) · [Paper](https://arxiv.org/abs/2403.05286)
- **Discussion:** [1](https://github.com/albertan017/LLM4Decompile/issues/49) · [2](https://github.com/albertan017/LLM4Decompile/issues/46) · [3](https://github.com/albertan017/LLM4Decompile/issues/32)
- **Popularity:** 7,327 GitHub stars · 28 Hugging Face likes · 254 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/albertan017/LLM4Decompile/issues/62) · [2](https://github.com/albertan017/LLM4Decompile/issues/31) · [3](https://github.com/albertan017/LLM4Decompile/issues/28) · [4](https://github.com/albertan017/LLM4Decompile/issues/37) · [5](https://github.com/albertan017/LLM4Decompile/issues/38)

### Nova (decompilation mode)

**neural-model** · by lt-asset (Purdue) · 1.3B and 6.7B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-3-Clause-Clear · released 2024-07 · maintained

- **What it does:** Assembly LLM with BCR (binary code recovery) variants that decompile optimised assembly to source.
- **Good at:** Designed explicitly for optimised assembly.
- **Weak at:** Less tooling than LLM4Decompile; low download counts.
- **What people say:** One thread reports that the bundled utility code stopped working with a newer transformers release, and that the maintainers added a requirements file with pinned versions.
- **Links:** [Hugging Face](https://huggingface.co/lt-asset/nova-1.3b-bcr) · [Repo](https://github.com/lt-asset/nova)
- **Discussion:** [1](https://huggingface.co/lt-asset/nova-1.3b-bcr/discussions/1)
- **Popularity:** 4 GitHub stars · 7 Hugging Face likes · 77 recent downloads · licence on record: bsd-3-clause-clear

### Qwen3.5-4B-SFT-decompiler-O0 (community fine-tune)

**neural-model** · by community (Divij) · 4.7B params · needs about 3.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** A Qwen3.5-4B instruction fine-tune for O0 decompilation, with Q4 GGUF quants from another uploader.
- **Good at:** Small enough for a phone-class GPU or laptop.
- **Weak at:** O0 only per its name; unverified outside its author's tests.
- **Research note (no link, unverified):** A few hundred downloads and some likes.
- **Links:** [Hugging Face](https://huggingface.co/Divij/Qwen3.5-4B-SFT-decompiler-O0-full)
- **Family** (as declared on Hugging Face): fine-tuned from [Small instruct LLM with constrained decoding (Qwen3.5, Gemma 4 E2B/E4B)](../documents-text/zero-shot-and-few-shot-text-classification.md#small-instruct-llm-with-constrained-decoding-qwen35-gemma-4-e2be4b)
- **Popularity:** 11 Hugging Face likes · 282 recent downloads · licence on record: apache-2.0

### ReF-Decompile

**neural-model** · by ylfeng · 6.7B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2025-11 · active

- **What it does:** Fine-tune of LLM4Decompile-6.7B-v1.5 using relabelled data and a function-call-aware format.
- **Good at:** Tuned for better readability and call handling than its base.
- **Weak at:** Small community project, same x86 C focus as its base model.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/ylfeng/ReF-Decompile)
- **Popularity:** 3 Hugging Face likes · 101 recent downloads · licence on record: mit

### RetDec

**tool-app** · by Avast · needs about 2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2017-12 · maintained

- **What it does:** Retargetable LLVM-based machine-code decompiler, usable offline.
- **Good at:** Standalone and scriptable; handy as a second opinion to Ghidra.
- **Weak at:** Output quality trails Ghidra and IDA on complex code.
- **What people say:** Commenters say RetDec is well regarded. One who tried it was impressed that it recovered an early return in deeply nested code, while still calling Ghidra more mature. Another notes that it had no tagged release for a couple of years, though its repository is still active. One commenter says it can be used alongside Ghidra and r2dec inside Cutter.
- **Links:** [Repo](https://github.com/avast/retdec)
- **Discussion:** [1](https://news.ycombinator.com/item?id=31123455) · [2](https://news.ycombinator.com/item?id=25120940) · [3](https://news.ycombinator.com/item?id=31125271) · [4](https://news.ycombinator.com/item?id=25120892)
- **Popularity:** 8,675 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “RetDec is a retargetable machine-code decompiler based on LLVM.” [source](https://github.com/avast/retdec)
- **Discussions that name it:** [1](https://github.com/avast/retdec/issues/439) · [2](https://github.com/avast/retdec/issues/13)

### SK2Decompile (struct and ident, 6.7B)

**neural-model** · by LLM4Binary · 6.7B (two models) params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2025-10 · active

- **What it does:** Two-phase decompiler: first recover structure into an obfuscated intermediate form, then a second model names identifiers to make the code readable.
- **Good at:** Separates structure from naming, which suits the naming problem people complain about.
- **Weak at:** Two models to run; very new with little outside testing.
- **Links:** [Hugging Face](https://huggingface.co/LLM4Binary/sk2decompile-struct-6.7b) · [Repo](https://github.com/albertan017/LLM4Decompile)
- **Popularity:** 7,327 GitHub stars · 11 Hugging Face likes · 216 recent downloads · licence on record: mit
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Training was done on C language Linux-x64 code with IDA pseudocode; performance may degrade for other languages or architectures.” [source](https://huggingface.co/LLM4Binary/sk2decompile-struct-6.7b)
- **Discussions that name it:** [1](https://github.com/albertan017/LLM4Decompile/issues/62) · [2](https://github.com/albertan017/LLM4Decompile/issues/28) · [3](https://github.com/albertan017/LLM4Decompile/issues/37)

### BinT5

**neural-model** · by TU Delft AISE · CodeT5-sized (not stated) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2023-07 · stale

- **What it does:** CodeT5 fine-tunes that summarise decompiled binary functions in natural language, shipped in several variants (stripped, no function name, and so on).
- **Good at:** Small model that adds a plain-English description to decompiler output.
- **Weak at:** Summaries, not source recovery; little uptake.
- **Research note (no link, unverified):** Single-digit downloads per variant.
- **Links:** [Hugging Face](https://huggingface.co/AISE-TUDelft/BinT5-Decom)
- **Popularity:** 2 Hugging Face likes · 10 recent downloads · licence on record: apache-2.0

### LLM4Decompile-33B (Q4_K_M)

**neural-model** · by LLM4Binary · 33B params · needs about 22 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: mit · released 2024-11 · stale

- **What it does:** DeepSeek-Coder-33B based assembly-to-C decompiler; Q4_K_M GGUF is 19.9 GB.
- **Good at:** Turning disassembly into readable C.
- **Weak at:** Older v1 generation; the v2 22B/9B models are smaller and newer.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/mradermacher/llm4decompile-33b-GGUF)
- **Family** (as declared on Hugging Face): quantized from [arise-sustech/llm4decompile-33b](https://huggingface.co/arise-sustech/llm4decompile-33b)
- **Popularity:** 376 recent downloads · licence on record: mit

### LLM4Decompile-End v1.5 and v1.6

**neural-model** · by LLM4Binary · 1.3B and 6.7B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2024-05 · superseded

- **What it does:** End-to-end models that decompile objdump assembly straight to C with a 4096-token window, without Ghidra in the loop.
- **Good at:** No dependency on Ghidra; small enough for CPU.
- **Weak at:** Lower fidelity than the Ref models that start from Ghidra output; 4096-token limit cuts long functions.
- **What people say:** Issue answers recommend combining decompilation with other tools for name recovery; the 1.3B v1.6 build is the most downloaded from the org.
- **Links:** [Hugging Face](https://huggingface.co/LLM4Binary/llm4decompile-1.3b-v1.6) · [Repo](https://github.com/albertan017/LLM4Decompile)
- **Discussion:** [1](https://github.com/albertan017/LLM4Decompile/issues/54)
- **Popularity:** 7,327 GitHub stars · 5 Hugging Face likes · 3,584 recent downloads · licence on record: mit

## Where to watch

- albertan017/LLM4Decompile and the LLM4Binary Hub org
- lt-asset (Nova)
- r/ReverseEngineering
- Ghidra GitHub discussions
- llm4decompile-22b-v2 Q8 (23.6 GB)
