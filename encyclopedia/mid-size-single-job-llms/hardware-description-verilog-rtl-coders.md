# Hardware description (Verilog/RTL) coders

*Family: [Mid-size single-job LLMs](README.md) · 18 entries · maturity: moving-fast · researched 2026-12-02*

Language models fine-tuned to write, repair and test hardware description code (Verilog, SystemVerilog, VHDL, Chisel) from a plain-English spec.

**Uses:** Draft a Verilog module from a written spec and check it in a simulator; Fix syntax or lint errors in existing RTL; Write SystemVerilog assertions or testbenches from a spec; Translate between HDLs (Verilog to Chisel, C to Verilog)

## State of play

Almost every open model here is an academic fine-tune of a 7B-class coder (Qwen2.5-Coder, DeepSeek-Coder, CodeLlama, now Qwen3 and Gemma 4) and all of them fit in 16 GB once quantized. The recipe changed fast: 2023-24 work (VGen, RTLCoder, CodeV, OriGen) was plain supervised tuning on scraped Verilog, while 2025-26 work (CodeV-R1, VeriReason, VeriPrefer, ChipSeek, SiliconMind) uses simulator or synthesis feedback as a reward, usually with open EDA tools (Icarus Verilog, Yosys, Verilator). Quantized GGUF builds of the popular ones are mostly made by third parties, and the original repos see little discussion beyond requests for training data. Community voices stress that getting code that passes simulation is only a fraction of real FPGA/ASIC work (timing, board bring-up). Open problems are large multi-module designs, timing and power-aware output, and datasets that are actually clean (one RTLCoder issue reports a wrong ground-truth answer in the training set).

## What's still missing

No open model that handles whole multi-module designs, timing-aware or power-aware RTL, or analog/mixed-signal; most cards lack licences or data details, and independent practitioner reviews are almost absent.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ChipSeek-R1](#chipseek-r1) | neural-model | 5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [ChiseLLM (7B, 32B)](#chisellm-7b-32b) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [CodeT5+ 770M VHDL](#codet5-770m-vhdl) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple, browser | GPL-3.0 | active |
| [CodeV-R1 (Distill and RL 7B)](#codev-r1-distill-and-rl-7b) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, apple | RL model card states no licence; the Distill sibling is Apache-2.0 | maintained |
| [CodeV-SVA (8B, 14B)](#codev-sva-8b-14b) | neural-model | 6 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [HeliosLM HDL E4B](#helioslm-hdl-e4b) | neural-model | 6 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Open EDA verification loop (Icarus Verilog, Yosys, Verilator)](#open-eda-verification-loop-icarus-verilog-yosys-verilator) | library | 1 GB | ≤16 GB | cpu | GPL-2.0 (Icarus), ISC (Yosys), LGPL-3.0 / Artistic-2.0 (Verilator) | active |
| [OriGen / OriGen_Fix (and later OriGent)](#origen--origen_fix-and-later-origent) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, apple | GPL-3.0 (OriGen LoRA); later variants Apache-2.0 or other | maintained |
| [SiliconMind-V1 (4B, 7B, 8B)](#siliconmind-v1-4b-7b-8b) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, apple, amd | Apache-2.0 | active |
| [VeriCoder (Qwen 14B and Gemma 12B)](#vericoder-qwen-14b-and-gemma-12b) | neural-model | 9 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [VeriPrefer (preference-tuned Verilog coders)](#veriprefer-preference-tuned-verilog-coders) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 (Qwen2.5-Coder-7B build) | maintained |
| [VeriReason (1.5B, 3B, 7B)](#verireason-15b-3b-7b) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple, amd | not stated on the model cards | maintained |
| [VeriThoughts reasoning models](#verithoughts-reasoning-models) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [ChiseLLM-32B (Q4_K_M)](#chisellm-32b-q4_k_m) | neural-model | 21.5 GB | 32 GB class | nvidia, apple, amd, cpu | MIT | stale |
| [CodeV (original series)](#codev-original-series) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | superseded |
| [HaVen](#haven) | neural-model | 5 GB | ≤16 GB | cpu, nvidia | MuLan PSL 2.0 (per the repo badge) | stale |
| [RTLCoder (Mistral-7B and DeepSeek-Coder-6.7B versions)](#rtlcoder-mistral-7b-and-deepseek-coder-67b-versions) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 (model card); training data had separate access rules | stale |
| [VeriGen / VGen (CodeGen fine-tunes)](#verigen--vgen-codegen-fine-tunes) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple | bigcode-openrail-m (gated; use restrictions apply) | superseded |

## Entries

### ChipSeek-R1

**neural-model** · by rong-hash / zhirongchen · 7B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** Reinforcement learning for Verilog where the reward also comes from synthesis and place-and-route style analysis (Icarus Verilog, Yosys, OpenROAD in Docker), aiming at functionally correct and efficient hardware; weights on Qwen2.5 and DeepSeek-Coder bases. Repo notes an ACL 2026 paper.
- **Good at:** Optimising for area/power feedback, not only passing a testbench.
- **Weak at:** Very new; the HF cards are empty apart from the licence and training needs Docker toolchains.
- **Research note (no link, unverified):** No outside discussion found yet.
- **Links:** [Hugging Face](https://huggingface.co/zhirongchen/chipseek-r1-qwen2.5) · [Repo](https://github.com/rong-hash/chipseek)
- **Popularity:** 19 GitHub stars · 16 recent downloads · licence on record: apache-2.0

### ChiseLLM (7B, 32B)

**neural-model** · by observerw (community) · 7B (32B too large) params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2025-04 · maintained

- **What it does:** Reasoning models on Qwen2.5-Coder for Chisel (the Scala hardware construction language): spec to Chisel, and Verilog decompiled into Chisel.
- **Good at:** The only widely quantized open model aimed at Chisel.
- **Weak at:** Narrow: Chisel only, and a small user base.
- **Research note (no link, unverified):** No discussion found.
- **Links:** [Hugging Face](https://huggingface.co/observerw/ChiseLLM-7B) · [Repo](https://github.com/observerw/ChiseLLM)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen2.5-Coder-7B-Instruct](../documents-text/table-question-answering-legacy.md#qwen25-coder-7b-instruct)
- **Popularity:** 27 GitHub stars · 1 Hugging Face likes · 16 recent downloads · licence on record: mit

### CodeT5+ 770M VHDL

**neural-model** · by OSS-forge · 770M params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: GPL-3.0 · released 2025-11 · active

- **What it does:** A very small CodeT5+ fine-tune for VHDL; the card only states the base model and licence, so the name is the main documentation.
- **Good at:** Runs anywhere, including CPU, for VHDL experiments.
- **Weak at:** No documentation of training data, tasks or limits.
- **Research note (no link, unverified):** No threads found.
- **Links:** [Hugging Face](https://huggingface.co/OSS-forge/codet5p-770m-vhdl)
- **Family** (as declared on Hugging Face): fine-tuned from [Salesforce/codet5p-770m](https://huggingface.co/Salesforce/codet5p-770m)
- **Popularity:** 7 Hugging Face likes · 46 recent downloads · licence on record: gpl-3.0

### CodeV-R1 (Distill and RL 7B)

**neural-model** · by Chinese Academy of Sciences, IPRC-DIP group · 7B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: RL model card states no licence; the Distill sibling is Apache-2.0 · released 2025-06 · maintained

- **What it does:** A reasoning Verilog model on Qwen2.5-Coder-7B: first distilled from a large reasoning model for a cold start, then trained with reinforcement learning whose reward comes from a rule-based testbench generator that checks equivalence against golden reference code. Training code, SFT data and RL data are published.
- **Good at:** Spec-to-Verilog with a long chain of thought; the most reproducible RL-for-Verilog recipe, with an open testbench generator reused by others.
- **Weak at:** Long reasoning output is slow on a small GPU, and it is trained on single-module problems rather than whole designs.
- **What people say:** GitHub issues ask for the 180k dataset and for the cleaning method, report an Arrow offset-overflow crash when running SFT on the full set, and note a broken model link at one point. One outside design house shared that a hosted frontier model solved most of a hard problem subset in one try and asked whether the team would distill it; the maintainers said no plans.
- **Links:** [Hugging Face](https://huggingface.co/zhuyaoyu/CodeV-R1-RL-Qwen-7B) · [Repo](https://github.com/IPRC-DIP/CodeV-R1) · [Paper](https://arxiv.org/abs/2505.24183) · [Home](https://iprc-dip.github.io/CodeV-R1/)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen2.5-Coder-7B-Instruct](../documents-text/table-question-answering-legacy.md#qwen25-coder-7b-instruct)
- **Discussion:** [1](https://github.com/IPRC-DIP/CodeV-R1/issues/3) · [2](https://github.com/IPRC-DIP/CodeV-R1/issues/4)
- **Popularity:** 60 GitHub stars · 7 Hugging Face likes · 2,196 recent downloads
- **Discussions that name it:** [1](https://github.com/IPRC-DIP/CodeV-R1/issues/1)

### CodeV-SVA (8B, 14B)

**neural-model** · by IPRC-DIP group · 8B / 14B (also a 27B vision variant) params · needs about 6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-11 · active

- **What it does:** Qwen3-based models that turn a natural-language verification property into a SystemVerilog Assertion, trained on data synthesised from real RTL, with a formal-verification server used to check outputs.
- **Good at:** Writing assertions, a different job from writing RTL and one with few open models.
- **Weak at:** Needs a commercial or open formal tool to be sure an assertion is right.
- **Research note (no link, unverified):** No outside threads found.
- **Links:** [Hugging Face](https://huggingface.co/wyt2000/CodeV-SVA-8B) · [Repo](https://github.com/wyt2000/CodeV-SVA) · [Paper](https://arxiv.org/abs/2603.14239)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B)
- **Popularity:** 8 GitHub stars · 182 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “We introduce CodeV-SVA, a family of large language models designed to translate natural-language verification properties into SystemVerilog Assertions (SVAs).” [source](https://huggingface.co/wyt2000/CodeV-SVA-8B)

### HeliosLM HDL E4B

**neural-model** · by Bitstar Inc. · about 8B total (Gemma 4 E4B, text only) params · needs about 6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** A Gemma 4 E4B fine-tune for Verilog and SystemVerilog that also covers fixing bugs from compiler or test logs, UPF low-power descriptions, UVM testbenches, SVA assertions and regression failure analysis; made by RL on simulator rewards, a chat-vector merge and several LoRA rounds. A GGUF build targets 8 GB cards.
- **Good at:** Widest task coverage of any small HDL model (RTL, UVM, UPF, assertions); keeps chat ability.
- **Weak at:** Brand new; claims are unverified by outsiders.
- **Research note (no link, unverified):** No discussion found; the card itself says bf16 needs a 16 GB GPU and points 8 GB users to the GGUF.
- **Links:** [Hugging Face](https://huggingface.co/chienhsinlin/helioslm-hdl-e4b)
- **Family** (as declared on Hugging Face): fine-tuned from [Gemma 4 (E2B, E4B, 12B, 26B-A4B)](../agents-safety/tool-function-calling-small-llms.md#gemma-4-e2b-e4b-12b-26b-a4b)
- **Popularity:** 338 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “HeliosLM HDL E4B is a model for Verilog / SystemVerilog hardware design, based on Google Gemma 4 E4B-it.” [source](https://huggingface.co/chienhsinlin/helioslm-hdl-e4b)

### Open EDA verification loop (Icarus Verilog, Yosys, Verilator)

**library** · by community / YosysHQ / Verilator project · needs about 1 GB of memory (estimate) · runs on cpu · licence: GPL-2.0 (Icarus), ISC (Yosys), LGPL-3.0 / Artistic-2.0 (Verilator) · released 2008 · active

- **What it does:** The non-neural tools every open RTL model above relies on to judge its own output: Icarus Verilog to simulate testbenches, Yosys to synthesise and check equivalence, Verilator to lint and run fast simulation.
- **Good at:** Giving a hard pass/fail signal so a small model can be run in a generate-compile-fix loop.
- **Weak at:** Version differences change results (an old iverilog from apt silently skewed one reproduction) and they cover only the open subset of SystemVerilog.
- **What people say:** A GitHub reproduction thread showed that upgrading iverilog from 10.3 to a source-built 12.0 fixed mismatched scores. On Hacker News one commenter said writing HDL was only 10-30 percent of real FPGA work, with timing and board debugging taking the rest.
- **Links:** [Repo](https://github.com/YosysHQ/yosys) · [Home](https://steveicarus.github.io/iverilog/)
- **Discussion:** [1](https://github.com/pku-liang/OriGen/issues/2) · [2](https://news.ycombinator.com/item?id=47648299)
- **Popularity:** 4,941 GitHub stars · licence on record: ISC
- **Discussions that name it:** [1](https://github.com/YosysHQ/yosys/pull/1816) · [2](https://github.com/YosysHQ/yosys/pull/4516) · [3](https://github.com/YosysHQ/yosys/pull/4740) · [4](https://github.com/YosysHQ/yosys/pull/4524)

### OriGen / OriGen_Fix (and later OriGent)

**neural-model** · by Peking University (pku-liang) · 7B (later 8B and 35B-A3B variants) params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: GPL-3.0 (OriGen LoRA); later variants Apache-2.0 or other · released 2024-08 · maintained

- **What it does:** A LoRA on DeepSeek-Coder-7B trained on code-to-code augmented data with self-reflection, plus OriGen_Fix, a companion that repairs syntax errors from compiler messages. The authors later published an 8B Qwen3 reasoning version and a 35B-A3B RL release (the 35B is too large for 16 GB).
- **Good at:** The generate-then-fix loop: draft with OriGen, feed compiler errors back to OriGen_Fix.
- **Weak at:** Older base model; results are sensitive to the simulator version used.
- **What people say:** A GitHub issue shows a user whose reproduced score was far below the reference until they replaced apt Icarus Verilog 10.3 with a source-built 12.0, a warning that old iverilog skews every Verilog eval.
- **Links:** [Hugging Face](https://huggingface.co/henryen/OriGen) · [Repo](https://github.com/pku-liang/OriGen) · [Paper](https://arxiv.org/abs/2407.16237)
- **Family** (as declared on Hugging Face): adapter on [deepseek-ai/deepseek-coder-7b-instruct-v1.5](https://huggingface.co/deepseek-ai/deepseek-coder-7b-instruct-v1.5)
- **Discussion:** [1](https://github.com/pku-liang/OriGen/issues/2)
- **Popularity:** 35 GitHub stars · 2 Hugging Face likes · 97 recent downloads · licence on record: gpl-3.0
- **Discussions that name it:** [1](https://github.com/pku-liang/OriGen/issues/1)

### SiliconMind-V1 (4B, 7B, 8B)

**neural-model** · by AS-SiliconMind · 4B / 7B / 8B params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** A family on Qwen3-4B-Thinking, Qwen3-8B, Qwen2.5-Coder-7B and Olmo-3-7B-Think that is trained to generate Verilog, write its own test report and debug without calling external EDA tools, with regular, deep-thinking and agentic inference modes. GGUF builds in several quant sizes and an Ollama one-liner are published.
- **Good at:** Self-contained generate-test-debug loop on a single consumer GPU; wide choice of base sizes.
- **Weak at:** Its own testing is model-written, so it can be fooled where a real simulator would catch an error.
- **What people say:** The only GitHub issue asks whether the 36k training set will be released.
- **Links:** [Hugging Face](https://huggingface.co/AS-SiliconMind/SiliconMind-V1-Qwen3-8B) · [Repo](https://github.com/AS-SiliconMind/SiliconMind-V1) · [Paper](https://arxiv.org/abs/2603.08719)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B)
- **Discussion:** [1](https://github.com/AS-SiliconMind/SiliconMind-V1/issues/1)
- **Popularity:** 54 GitHub stars · 83 recent downloads · licence on record: apache-2.0

### VeriCoder (Qwen 14B and Gemma 12B)

**neural-model** · by LLM4Code (university research group) · 14B / 12B params · needs about 9 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-04 · maintained

- **What it does:** Larger Verilog coders fine-tuned on an expanded OriGen-derived set of about 126k examples; Qwen2.5-14B-Instruct and Gemma-2-12B bases, with GGUF quants available.
- **Good at:** Higher-capacity spec-to-RTL than the 7B models while still fitting a 16 GB card at 4-bit.
- **Weak at:** Model cards are thin; no reasoning mode and no tool loop.
- **Research note (no link, unverified):** No practitioner discussion found; popularity is visible only through third-party quant downloads.
- **Links:** [Hugging Face](https://huggingface.co/LLM4Code/VeriCoder_Qwen14B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-14B-Instruct](https://huggingface.co/Qwen/Qwen2.5-14B-Instruct)
- **Popularity:** 3 Hugging Face likes · 32 recent downloads · licence on record: apache-2.0

### VeriPrefer (preference-tuned Verilog coders)

**neural-model** · by LLM-EDA · 7B / 14B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 (Qwen2.5-Coder-7B build) · released 2025-04 · maintained

- **What it does:** Preference-optimised Verilog models on Qwen2.5-Coder-7B, DeepSeek-Coder-7B, CodeLlama-7B, Mistral-7B and Qwen2.5-14B, trained from simulator-checked good/bad pairs; GGUF quants available.
- **Good at:** Giving a choice of base model for the same preference recipe.
- **Weak at:** Single-turn, no reasoning mode.
- **What people say:** One user found that GRPO fine-tuning on top of the SFT model did not beat the SFT model, with negative rewards during training. Others have asked where the evaluation script for the generated Verilog is, and for the SFT checkpoint to be released for RL work.
- **Links:** [Hugging Face](https://huggingface.co/LLM-EDA/VeriPrefer-Qwen2.5-Coder-7B) · [Repo](https://github.com/CatIIIIIIII/VeriPrefer) · [Paper](https://arxiv.org/abs/2504.15804)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen2.5-Coder-7B-Instruct](../documents-text/table-question-answering-legacy.md#qwen25-coder-7b-instruct)
- **Discussion:** [1](https://github.com/CatIIIIIIII/VeriPrefer/issues/3) · [2](https://github.com/CatIIIIIIII/VeriPrefer/issues/1) · [3](https://github.com/CatIIIIIIII/VeriPrefer/issues/2)
- **Popularity:** 12 GitHub stars · 1 Hugging Face likes · 55 recent downloads · licence on record: apache-2.0

### VeriReason (1.5B, 3B, 7B)

**neural-model** · by Nellyw888 (university research group) · 1.5B / 3B / 7B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: not stated on the model cards · released 2025-05 · maintained

- **What it does:** Qwen2.5-Coder and CodeLlama models trained with supervised reasoning traces and then GRPO reinforcement learning using testbench feedback. The 3B model is the smallest useful RTL model of this generation and has GGUF builds.
- **Good at:** Verilog generation on very small hardware; the 1.5B and 3B sizes run on a phone-class or CPU-only machine.
- **Weak at:** Small models lose track on larger modules, and the cards give no licence, which matters for commercial use.
- **Research note (no link, unverified):** No substantive discussion found; the GitHub repo has no issues and uptake shows up as downloads of third-party GGUF quants.
- **Links:** [Hugging Face](https://huggingface.co/Nellyw888/VeriReason-Qwen2.5-3b-RTLCoder-Verilog-GRPO-reasoning-tb) · [Repo](https://github.com/NellyW8/VeriReason) · [Paper](https://arxiv.org/abs/2505.11849) · [Home](https://nellyw8.github.io/VeriReason/)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen2.5-Coder 3B (base)](../mid-size-single-job-llms/fill-in-the-middle-code-completion.md#qwen25-coder-3b-base)
- **Popularity:** 29 GitHub stars · 1 Hugging Face likes · 65 recent downloads
- **How it works, from the project's page** (picked by a model, not rewritten): “This study introduces VeriReason, a novel approach utilizing reinforcement learning with testbench feedback to enhance the performance of pre-trained models for Verilog RTL code generation.” “VeriReason-Qwen2.5-3B is a 3B parameter model based on Qwen2.5-Coder-3B that combines supervised fine-tuning with Guided Reward Proximal Optimization (GRPO) reinforcement learning, specifically tailored for RTL code generation.” [source](https://huggingface.co/Nellyw888/VeriReason-Qwen2.5-3b-RTLCoder-Verilog-GRPO-reasoning-tb)
- **When to use it, from the project's page** (picked by a model, not rewritten): “VeriReason-Qwen2.5-3B is a 3B parameter model based on Qwen2.5-Coder-3B that combines supervised fine-tuning with Guided Reward Proximal Optimization (GRPO) reinforcement learning, specifically tailored for RTL code generation.” [source](https://huggingface.co/Nellyw888/VeriReason-Qwen2.5-3b-RTLCoder-Verilog-GRPO-reasoning-tb)

### VeriThoughts reasoning models

**neural-model** · by NYU DICE Lab · 7B / 8B / 14B (also 32B, too big) params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-05 · maintained

- **What it does:** Reasoning Verilog models trained on a reasoning-trace dataset, in Qwen2.5 and later Qwen3-8B and Qwen3-14B variants.
- **Good at:** Reasoning-style RTL on commodity hardware.
- **Weak at:** Model cards are untouched auto-generated trainer stubs, so little is documented about data or limits.
- **Research note (no link, unverified):** No community discussion found.
- **Links:** [Hugging Face](https://huggingface.co/nyu-dice-lab/VeriThoughts-Reasoning-7B-Qwen3)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B)
- **Popularity:** 1 Hugging Face likes · 40 recent downloads · licence on record: apache-2.0

### ChiseLLM-32B (Q4_K_M)

**neural-model** · by observerw · 32B params · needs about 21.5 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: MIT · released 2025-04 · stale

- **What it does:** Chisel hardware-construction-language coder; Q4_K_M GGUF is 19.9 GB.
- **Good at:** Chisel and RTL code generation.
- **Weak at:** Niche and not actively updated.
- **Links:** [Hugging Face](https://huggingface.co/observerw/ChiseLLM-32B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen2.5-Coder-32B (Q4_K_M)](../mid-size-single-job-llms/fill-in-the-middle-code-completion.md#qwen25-coder-32b-q4_k_m)
- **Popularity:** 24 recent downloads · licence on record: mit

### CodeV (original series)

**neural-model** · by Chinese Academy of Sciences, IPRC-DIP group · 6.7B-7B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-07 · superseded

- **What it does:** Instruction-tuned Verilog generators built on DeepSeek-Coder-6.7B, CodeLlama-7B and CodeQwen1.5-7B, trained on Verilog paired with multi-level summaries written by another LLM.
- **Good at:** Plain spec-to-Verilog generation with small hardware needs.
- **Weak at:** No reasoning traces and no simulator feedback loop; the authors themselves moved on to CodeV-R1.
- **Research note (no link, unverified):** The model card still says the repo is under development; no practitioner threads found, uptake is mainly through third-party GGUF quants.
- **Links:** [Hugging Face](https://huggingface.co/yang-z/CodeV-QW-7B) · [Paper](https://arxiv.org/abs/2407.10424)
- **Popularity:** 3 Hugging Face likes · 25 recent downloads · licence on record: apache-2.0

### HaVen

**neural-model** · by Intelligent Computing Research Group · 7B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia · licence: MuLan PSL 2.0 (per the repo badge) · released 2024-12 · stale

- **What it does:** A CodeQwen1.5-7B fine-tune built to reduce hallucinated Verilog (wrong symbols, wrong logic) with data aligned to how HDL engineers write specs.
- **Good at:** Attacking specific hallucination types in RTL.
- **Weak at:** Dated base model; not updated since release.
- **Research note (no link, unverified):** No threads found.
- **Links:** [Hugging Face](https://huggingface.co/yangyiyao/HaVen-CodeQwen) · [Repo](https://github.com/Intelligent-Computing-Research-Group/HaVen) · [Paper](https://arxiv.org/pdf/2501.04908)
- **Popularity:** 43 GitHub stars · 45 recent downloads

### RTLCoder (Mistral-7B and DeepSeek-Coder-6.7B versions)

**neural-model** · by HKUST (Zhiyao Xie group) · 7B / 6.7B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 (model card); training data had separate access rules · released 2024-01 · stale

- **What it does:** One of the first fully open Verilog code generators: a 7B model trained on an automatically generated set of Verilog problems and answers, with data-generation and training scripts published. A 4-bit GGUF build exists.
- **Good at:** Short to medium Verilog modules from a plain spec; a simple, well-documented baseline that runs on a laptop-class GPU or CPU.
- **Weak at:** Does not reason step by step, ignores simulator feedback, and has been overtaken by the reasoning/RL models from 2025 onward.
- **What people say:** The GitHub issues are mostly people asking how to obtain the 80K/verified-7K training sets, and one user warns not to use the released dataset for research because they found an instance where the stated answer contradicts the instruction.
- **Links:** [Hugging Face](https://huggingface.co/ishorn5/RTLCoder-Deepseek-v1.1) · [Repo](https://github.com/hkust-zhiyao/RTL-Coder) · [Paper](https://zhiyaoxie.github.io/files/TCAD25_RTLCoder.pdf)
- **Discussion:** [1](https://github.com/hkust-zhiyao/RTL-Coder/issues/17) · [2](https://github.com/hkust-zhiyao/RTL-Coder/issues/16)
- **Popularity:** 331 GitHub stars · 6 Hugging Face likes · 1,508 recent downloads · licence on record: apache-2.0

### VeriGen / VGen (CodeGen fine-tunes)

**neural-model** · by Shailja Thakur et al. (NYU) · 2B / 6B / 16B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: bigcode-openrail-m (gated; use restrictions apply) · released 2022-09 · superseded

- **What it does:** The first open Verilog-specific code models, CodeGen-multi fine-tuned on GitHub Verilog; the 2B is tiny enough for CPU.
- **Good at:** Historical baseline and very small footprint.
- **Weak at:** Code completion style only; far behind modern models.
- **Research note (no link, unverified):** No threads found; cited mainly as a baseline in later papers.
- **Links:** [Hugging Face](https://huggingface.co/shailja/fine-tuned-codegen-2B-Verilog)
- **Popularity:** 8 Hugging Face likes · 337 recent downloads · licence on record: bigcode-openrail-m
- **When not to use it, from the project's page** (picked by a model, not rewritten): “As such it is _not_ an instruction model and commands like "Write a module that implements a 2-to-1 Mux." do not work well.” [source](https://huggingface.co/shailja/fine-tuned-codegen-2B-Verilog)

## Where to watch

- huggingface.co/LLM-EDA, huggingface.co/rtl-llm, huggingface.co/nyu-dice-lab
- github.com/qhy991/Awesome-LLM-Circuit-Agent (curated list of RTL and circuit LLM papers)
- github.com/HPAI-BSC/TuRTLe (unified RTL evaluation harness)
- github.com/NVlabs/verilog-eval
- IPRC-DIP (CodeV family), HKUST zhiyao group
- mradermacher and bartowski on Hugging Face for GGUF quants
