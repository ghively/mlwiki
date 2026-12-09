# Text-to-regex and spreadsheet formula generation

*Family: [Documents & text](README.md) · 8 entries · maturity: early · researched 2026-12-02*

Turns a plain-language description (and for formulas, a sheet schema) into a regular expression or a spreadsheet formula, or infers a regex from example strings.

**Uses:** writing regexes from a description in a browser tool; Excel or Sheets formula suggestion offline; deriving a regex from sample strings; data-cleaning scripts without a cloud API

## State of play

This is a thin niche. The classic non-neural answer is grex, which builds a regex from example strings. On the neural side there is a scatter of tiny hobby fine-tunes of small LLMs (Qwen3 0.6B to 1.7B, Llama 3.2 1B, T5, Granite 350M) with very low download counts, most from 2025 and 2026 hackathon-style projects. Research systems from Microsoft (FLAME, a 60M spreadsheet-formula model) and the 2016 DeepRegex paper established the task, but no ready-to-run weights from them were found. Authors of the better small models say plainly that they are good on simple requests and often wrong on hard ones (lookarounds, backreferences, numeric ranges), so output must always be tested; a general small coding LLM is the usual fallback.

## What's still missing

No well-documented open spreadsheet-formula model: Microsoft's FLAME (60M) is described in a paper (`https://arxiv.org/abs/2301.13779`) but open weights were not found. No mature open text-to-regex model with a published, reproducible evaluation; best results come from general small coding LLMs plus a test-string loop.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [FormulaLM (Qwen3-1.7B GGUF)](#formulalm-qwen3-17b-gguf) | neural-model | 1.2 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [grex](#grex) | classical-method | 50 MB | ≤16 GB | cpu, browser | Apache-2.0 | maintained |
| [Qwen3-Coder-30B-A3B-Instruct (Q4_K_M)](#qwen3-coder-30b-a3b-instruct-q4_k_m) | neural-model | 20 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [regex-sft Qwen3 ONNX (0.6B, 0.8B, 1.7B)](#regex-sft-qwen3-onnx-06b-08b-17b) | neural-model | 0.65 GB | ≤16 GB | browser, nvidia, amd, apple | Apache-2.0 | active |
| [excel-formula-t5](#excel-formula-t5) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | not stated | stale |
| [granite-excel-formula-qlora](#granite-excel-formula-qlora) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple | not stated (base: IBM Granite 4.0 H 350M) | stale |
| [Regex-AI-Llama-3.2-1B](#regex-ai-llama-32-1b) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia, amd, apple | Llama 3.2 community licence | stale |
| [t5-small-finetuned-en-to-regex](#t5-small-finetuned-en-to-regex) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, browser | Apache-2.0 | stale |

## Entries

### FormulaLM (Qwen3-1.7B GGUF)

**neural-model** · by abubakar56 (community) · 1.7B params · needs about 1.2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** QLoRA fine-tune of Qwen3-1.7B that, given a spreadsheet schema and a plain-English request, outputs a single Excel formula starting with an equals sign; GGUF files and Ollama Modelfiles included for CPU-only laptops.
- **Good at:** Offline Excel formula drafting on a laptop; the author evaluates by actually executing formulas against pandas ground truth rather than string match.
- **Weak at:** Hackathon-era single-author project; the author's own results are much weaker on an independent spreadsheet benchmark than on their own test set.
- **Research note (no link, unverified):** No outside discussion found; the card is candid about the gap between in-house and independent tests.
- **Links:** [Hugging Face](https://huggingface.co/abubakar56/formulalm-qwen3-1.7b-gguf)
- **Family** (as declared on Hugging Face): quantized from [Qwen3-1.7B](../tiny-tinyml-on-device/tiny-language-models-100-600m.md#qwen3-17b)
- **Popularity:** 450 recent downloads · licence on record: apache-2.0

### grex

**classical-method** · by Peter M. Stahl (pemistahl) · needs about 50 MB of memory (estimate) · runs on cpu, browser · licence: Apache-2.0 · released 2019-10 · maintained

- **What it does:** Rust library, command-line tool, Python package and web demo that generate a regular expression automatically from a set of example strings, no neural network.
- **Good at:** Deterministic, fast regex derivation from sample data; no GPU or model download.
- **Weak at:** Needs example strings rather than a description; produces generalizations that you still have to review.
- **What people say:** Very popular on GitHub; the maintainer said in a thread that he is busy and prefers pull requests to handing over maintenance, so releases are slow.
- **Links:** [Repo](https://github.com/pemistahl/grex) · [Home](https://pemistahl.github.io/grex-js/)
- **Discussion:** [1](https://github.com/pemistahl/grex/issues/312)
- **Popularity:** 8,319 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/pemistahl/grex/issues/35) · [2](https://github.com/pemistahl/grex/issues/147)

### Qwen3-Coder-30B-A3B-Instruct (Q4_K_M)

**neural-model** · by Alibaba Qwen · 30B (3B active) params · needs about 20 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-07 · active

- **What it does:** MoE code model that also writes SQL and regex/spreadsheet formulas.
- **Good at:** Fast SQL, regex and formula generation.
- **Weak at:** General-purpose coder, not SQL-specialised.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen3-Coder-30B-A3B-Instruct](../mid-size-single-job-llms/fill-in-the-middle-code-completion.md#qwen3-coder-30b-a3b-instruct)
- **Popularity:** 1,214 Hugging Face likes · 1,225,804 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49918498) · [2](https://news.ycombinator.com/item?id=50178271) · [3](https://news.ycombinator.com/item?id=48522459) · [4](https://news.ycombinator.com/item?id=50181243)

### regex-sft Qwen3 ONNX (0.6B, 0.8B, 1.7B)

**neural-model** · by maximedubourg (community) · 0.6B, 0.8B, 1.7B params · needs about 0.65 GB of memory (estimate) · runs on browser, nvidia, amd, apple · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** Qwen3 LoRA fine-tunes that answer an English description with a single JavaScript regex literal, exported to ONNX for Transformers.js on WebGPU, with a 4-bit variant of about 0.65 GB for the 0.6B model.
- **Good at:** Simple and intermediate regex requests running fully in the browser with no server.
- **Weak at:** The card says nearly always wrong on hard requests (lookarounds, backreferences, numeric ranges); 4-bit loses some on the hardest ones; JavaScript regex dialect only.
- **Research note (no link, unverified):** No forum discussion found; the card itself urges testing every result because mistakes are often almost-right regexes.
- **Links:** [Hugging Face](https://huggingface.co/maximedubourg/regex-sft-qwen3-0.6b-onnx)
- **Family** (as declared on Hugging Face): quantized from [Qwen3 0.6B and 1.7B](../how-people-use-them-app-level-categories/background-task-models-for-chat-apps.md#qwen3-06b-and-17b)
- **Popularity:** 291 recent downloads · licence on record: apache-2.0

### excel-formula-t5

**neural-model** · by leonfromwork (community) · 223M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: not stated · released 2025-09 · stale

- **What it does:** T5 fine-tune for generating Excel formulas from descriptions; GGUF conversion available from mradermacher.
- **Good at:** Small enough for CPU.
- **Weak at:** Almost no documentation or licence; negligible usage.
- **Research note (no link, unverified):** No discussion found.
- **Links:** [Hugging Face](https://huggingface.co/leonfromwork/excel-formula-t5)
- **Popularity:** 6 recent downloads

### granite-excel-formula-qlora

**neural-model** · by benkemp (community) · 350M base (adapter) params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: not stated (base: IBM Granite 4.0 H 350M) · released 2025-11 · stale

- **What it does:** LoRA adapter on IBM Granite 4.0 H 350M for Excel formula generation.
- **Good at:** Shows a sub-400M route to formula generation.
- **Weak at:** Model card is an unfilled template; no evaluation or licence.
- **Research note (no link, unverified):** No discussion found.
- **Links:** [Hugging Face](https://huggingface.co/benkemp/granite-excel-formula-qlora)
- **Family** (as declared on Hugging Face): adapter on [ibm-granite/granite-4.0-h-350m](https://huggingface.co/ibm-granite/granite-4.0-h-350m)
- **Popularity:** 7 recent downloads

### Regex-AI-Llama-3.2-1B

**neural-model** · by mishl (community) · 1B params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Llama 3.2 community licence · released 2024-10 · stale

- **What it does:** Llama-3.2-1B-Instruct fine-tuned with Unsloth on the phongo/RegEx dataset to emit regexes from natural-language descriptions; GGUF quantizations exist.
- **Good at:** Quick local regex drafts via llama.cpp or Ollama.
- **Weak at:** Small base model; Llama licence terms; little evidence of quality testing.
- **Research note (no link, unverified):** Very few downloads and no discussion found.
- **Links:** [Hugging Face](https://huggingface.co/mishl/Regex-AI-Llama-3.2-1B)
- **Family** (as declared on Hugging Face): quantized from [Llama 3.2 1B Instruct](../how-people-use-them-app-level-categories/background-task-models-for-chat-apps.md#llama-32-1b-instruct)
- **Popularity:** 1 Hugging Face likes · 98 recent downloads · licence on record: llama3.2
- **When to use it, from the project's page** (picked by a model, not rewritten): “Intended Use: This model is intended to assist users in generating regular expressions.” [source](https://huggingface.co/mishl/Regex-AI-Llama-3.2-1B)

### t5-small-finetuned-en-to-regex

**neural-model** · by rymaju (community) · about 60M (T5-small) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: Apache-2.0 · released 2022-11 · stale

- **What it does:** A T5-small fine-tuned to translate English descriptions to regexes, in the line of the 2016 DeepRegex task.
- **Good at:** Tiny demonstration model.
- **Weak at:** Not documented, 2022-era, and likely limited to simple patterns.
- **Research note (no link, unverified):** No discussion found.
- **Links:** [Hugging Face](https://huggingface.co/rymaju/t5-small-finetuned-en-to-regex) · [Paper](https://arxiv.org/abs/1608.03000)
- **Popularity:** 154 recent downloads · licence on record: apache-2.0

## Where to watch

- huggingface.co/datasets/s2e-lab/RegexEval (regex evaluation set from real user descriptions with ReDoS focus)
- huggingface.co/datasets/qgallouedec/guess-the-regex
- arXiv for spreadsheet-formula models (FLAME, 2301.13779)
- r/excel and r/regex for what users actually ask
