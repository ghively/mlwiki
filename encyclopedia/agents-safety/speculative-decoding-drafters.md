# Speculative-decoding drafters

*Family: [Agents & safety](README.md) · 16 entries · maturity: moving-fast · researched 2026-12-02*

A small helper model (or extra heads on the main model) guesses several upcoming tokens and the big model checks them in one pass, so the same text comes out faster.

**Uses:** Faster generation on a single consumer GPU or Mac; Lower latency for local coding assistants; Serving more users per GPU; Squeezing speed out of MoE and dense models alike

## State of play

In 2026 drafters moved from 'pick a small model from the same family' to purpose-trained heads that read the target's hidden states. llama.cpp now lists draft models, EAGLE-3, MTP, DFlash, DFlash2, DSpark and LiliCorr as separate --spec-type values, and the n-gram types for model-free drafting. Google ships official MTP 'assistant' drafters for every Gemma 4 size; Qwen3.5 and 3.6 ship MTP heads inside the model; z-lab's DFlash and DeepSeek-plus-PKU's DSpark (confidence-scheduled blocks) are block-style drafters that guess many tokens in parallel; EAGLE-3 remains the common drafter for vLLM and SGLang servers. Community experience is mixed on consumer hardware: users report net slowdowns on 12 GB cards with hybrid (Gated DeltaNet) Qwen3.5 targets, on Intel Arc, and on a 3090 with a Qwen3.6 MoE, while dense targets and Apple silicon tend to gain. Open bugs include greedy output diverging from vanilla on quantised targets. The best results quoted by vendors were measured on data-centre GPUs, so treat speed-up claims as upper bounds and measure on your own card. Targets of 27B and above (Qwen3.8-27B DFlash2/DSpark/EAGLE-4 drafters) now dominate Hub downloads but sit at or beyond the 16 GB limit, so they are left out below.

## What's still missing

Almost no drafter exists for non-Qwen, non-Gemma, non-Liquid families at 7-14B except EAGLE-3 conversions; llama.cpp's DSpark path supports Qwen3 backbones only; independent speed measurements on 8-16 GB consumer GPUs are rare and mixed.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Amazon Ergo DSpark](#amazon-ergo-dspark) | neural-model | 6.48 GB | ≤16 GB | nvidia, amd, cpu | Amazon Ergo Open-Weights License (other) | active |
| [DFlash 2 drafters (Qwen3-8B speculator and 27B-class family)](#dflash-2-drafters-qwen3-8b-speculator-and-27b-class-family) | neural-model | 6 GB | ≤16 GB | nvidia, apple | Apache-2.0 | active |
| [DFlash drafters (Qwen3.5-4B/9B, Qwen3-4B/8B, Llama-3.1-8B, Ornith-1.5-9B)](#dflash-drafters-qwen35-4b9b-qwen3-4b8b-llama-31-8b-ornith-15-9b) | neural-model | 3.5 GB | ≤16 GB | nvidia, apple, amd | Apache-2.0 (Qwen3.5 drafts); MIT (Qwen3, Llama, Ornith drafts) | active |
| [Drafter training toolkits (vLLM speculators, SpecForge, DeepSpec, AngelSlim)](#drafter-training-toolkits-vllm-speculators-specforge-deepspec-angelslim) | library | ? | ? | nvidia | Apache-2.0 (speculators); MIT (SpecForge, DeepSpec); AngelSlim reports no clear licence | active |
| [DSpark drafters (MiniCPM5-2B, MiniCPM-V-4.7-1B and DeepSpec)](#dspark-drafters-minicpm5-2b-minicpm-v-47-1b-and-deepspec) | neural-model | 2.5 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 (OpenBMB drafts); MIT (DeepSpec code) | active |
| [EAGLE-3 drafters (SafeAILab reference, Red Hat speculators, AngelSlim, SpecForge)](#eagle-3-drafters-safeailab-reference-red-hat-speculators-angelslim-specforge) | neural-model | 3 GB | ≤16 GB | nvidia, amd, apple | Apache-2.0 for the Red Hat and Llama-3.1 drafts; AngelSlim drafts declare no licence in metadata; the EAGLE repository licence is unstated (GitHub reports none) | maintained |
| [Gemma 4 assistant drafters (E2B, E4B, 12B, 26B-A4B; MTP)](#gemma-4-assistant-drafters-e2b-e4b-12b-26b-a4b-mtp) | neural-model | 4 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 | active |
| [LFM2.5 DSpark sidecars (1.2B, 2.6B, 8B-A1B, 24B-A2B)](#lfm25-dspark-sidecars-12b-26b-8b-a1b-24b-a2b) | neural-model | 2 GB | ≤16 GB | nvidia, apple, cpu, amd | LFM Open License v1.0 (commercial use restricted by company size) | active |
| [llama.cpp speculative decoding (llama-server --spec-type)](#llamacpp-speculative-decoding-llama-server---spec-type) | tool-app | 0.1 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | active |
| [mlx-lm speculative decoding](#mlx-lm-speculative-decoding) | library | 0.1 GB | ≤16 GB | apple | MIT | active |
| [PARD and PARD2 drafters (Qwen3-0.6B, Llama-3.2-1B, PARD2-Qwen3-8B)](#pard-and-pard2-drafters-qwen3-06b-llama-32-1b-pard2-qwen3-8b) | neural-model | 2 GB | ≤16 GB | nvidia, amd, cpu | MIT | maintained |
| [Qwen3.5 / Qwen3.6 built-in MTP heads (Unsloth MTP GGUFs)](#qwen35--qwen36-built-in-mtp-heads-unsloth-mtp-ggufs) | neural-model | 3.3 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 | active |
| [Qwen4-35B-A3B-Dflash2](#qwen4-35b-a3b-dflash2) | neural-model | 0.8 GB | ≤16 GB | nvidia | apache-2.0 | active |
| [Same-family small draft models (Qwen3-0.6B for Qwen3, Qwen3.5-0.8B for Qwen3.5, Llama-3.2-1B for Llama-3.1-8B)](#same-family-small-draft-models-qwen3-06b-for-qwen3-qwen35-08b-for-qwen35-llama-32-1b-for-llama-31-8b) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 (Qwen); Llama community licence (Llama) | maintained |
| [Medusa and Lookahead decoding](#medusa-and-lookahead-decoding) | neural-model | 5 GB | ≤16 GB | nvidia | Apache-2.0 | superseded |
| [Mistral-Small-3.1-DRAFT-0.5B (vocab-transplanted draft)](#mistral-small-31-draft-05b-vocab-transplanted-draft) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | stale |

## Entries

### Amazon Ergo DSpark

**neural-model** · by Amazon · 3.24B params · needs about 6.48 GB of memory (estimate) · runs on nvidia, amd, cpu · licence: Amazon Ergo Open-Weights License (other) · released 2026-11-30 · active

- **What it does:** Draft model for speculative decoding: it proposes blocks of 8 tokens that the larger Amazon Ergo target model then verifies, speeding up generation.
- **Good at:** Acting as a fast companion to the Ergo target model in serving runtimes that support the DSparkDraftModel implementation.
- **Weak at:** Only useful alongside the Ergo target model and a runtime that provides its custom draft implementation; it does not generate useful output on its own.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/Amazon-FMR/Ergo-dspark)

### DFlash 2 drafters (Qwen3-8B speculator and 27B-class family)

**neural-model** · by inco.ai / z-lab / Red Hat · about 1.2B drafter for the 8B params · needs about 6 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2026-08 · active

- **What it does:** DFlash plus a local convolution and a candidate selector on each block, with optional truncation by selector confidence and probabilistic sampling. The 27B and 35B-A3B DFlash2 drafters dominate downloads, but only the smaller Red Hat Qwen3-8B speculator fits a 16 GB budget.
- **Good at:** Parallel drafting with a quality selector; supported in vLLM and llama.cpp (draft-dflash2).
- **Weak at:** The 8B drafter has far less community testing than the 27B ones; Metal and CPU prompt-processing regressions have been reported on recent llama.cpp builds.
- **What people say:** Launch thread comments focus on the 27B drafter (running on a DGX Spark, quantisation compatibility) rather than small targets.
- **Links:** [Hugging Face](https://huggingface.co/RedHatAI/Qwen3-8B-speculator.dflash2) · [Home](https://inco.ai/blog/dflash2/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49366792)
- **Popularity:** 1 Hugging Face likes · 531 recent downloads · licence on record: apache-2.0

### DFlash drafters (Qwen3.5-4B/9B, Qwen3-4B/8B, Llama-3.1-8B, Ornith-1.5-9B)

**neural-model** · by z-lab (with Modal) and community · 0.5B-1.3B drafters params · needs about 3.5 GB of memory (estimate) · runs on nvidia, apple, amd · licence: Apache-2.0 (Qwen3.5 drafts); MIT (Qwen3, Llama, Ornith drafts) · released 2026-01 · active

- **What it does:** A block-diffusion drafter: instead of one token at a time it fills a whole block of tokens in a single pass, conditioned on the target's hidden states, and the target verifies the block. The Qwen3.5-4B draft is 0.6B; repo includes an MLX backend and llama.cpp, vLLM and SGLang servers support it in varying degrees.
- **Good at:** Large gains reported at low concurrency (single user) on code and math, with a lossless guarantee when sampling is greedy.
- **Weak at:** Each draft is trained for one target; best numbers use Blackwell-class GPUs and specific SGLang builds; gains shrink at higher concurrency.
- **What people say:** Hacker News threads on DFlash 2 mention good decode speeds on a DGX Spark and caution that with probabilistic sampling you get different trajectories even though the distribution is the same.
- **Links:** [Hugging Face](https://huggingface.co/z-lab/Qwen3.5-4B-DFlash) · [Repo](https://github.com/z-lab/dflash) · [Paper](https://arxiv.org/abs/2602.06036)
- **Family** (as declared on Hugging Face): fine-tuned from [Small instruct LLM with constrained decoding (Qwen3.5, Gemma 4 E2B/E4B)](../documents-text/zero-shot-and-few-shot-text-classification.md#small-instruct-llm-with-constrained-decoding-qwen35-gemma-4-e2be4b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49366792)
- **Popularity:** 6,273 GitHub stars · 45 Hugging Face likes · 53,849 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49455637) · [2](https://news.ycombinator.com/item?id=49001956) · [3](https://github.com/z-lab/dflash/issues/52)

### Drafter training toolkits (vLLM speculators, SpecForge, DeepSpec, AngelSlim)

**library** · by Red Hat / LMSYS / DeepSeek / Tencent · memory need unknown · runs on nvidia · licence: Apache-2.0 (speculators); MIT (SpecForge, DeepSpec); AngelSlim reports no clear licence · released 2025 · active

- **What it does:** Libraries to train and package EAGLE-3, DFlash, DSpark and related drafters for a model of your own.
- **Good at:** Lets a team make a drafter for a fine-tune; most published drafts came from these.
- **Weak at:** Training needs data-centre GPUs and target-model generations as data.
- **Research note (no link, unverified):** Active repositories with commits within days; adoption mainly by serving teams rather than hobbyists.
- **Links:** [Repo](https://github.com/vllm-project/speculators) · [Home](https://github.com/sgl-project/SpecForge)
- **Popularity:** 985 GitHub stars · licence on record: Apache-2.0

### DSpark drafters (MiniCPM5-2B, MiniCPM-V-4.7-1B and DeepSpec)

**neural-model** · by DeepSeek + Peking University; OpenBMB · 0.2B-0.3B drafters params · needs about 2.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 (OpenBMB drafts); MIT (DeepSpec code) · released 2026-09 · active

- **What it does:** DSpark is DFlash plus a small Markov head that conditions each drafted token on the previous one and a confidence head that decides how long a block to submit. OpenBMB publishes DSpark drafts for MiniCPM5-2B and MiniCPM-V-4.7-1B; the method comes from DeepSeek's paper and the DeepSpec training repository.
- **Good at:** Tiny drafts (about 0.3B) with high accepted length on math and code; DeepSpec lets you train your own.
- **Weak at:** llama.cpp currently supports only Qwen3 backbones for its DSpark path (Gemma 4 planned); speed-ups are greater under greedy decoding than under temperature sampling.
- **What people say:** The DSpark paper thread on Hacker News drew nearly 800 points; commenters note DeepSeek says it replaced MTP-1 in production within weeks, and predict many small task-specific drafters.
- **Links:** [Hugging Face](https://huggingface.co/openbmb/MiniCPM5-2B-DSpark) · [Repo](https://github.com/deepseek-ai/DeepSpec) · [Paper](https://www.alphaxiv.org/abs/2607.05147)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48696585) · [2](https://github.com/ggml-org/llama.cpp/issues/25618)
- **Popularity:** 7,347 GitHub stars · 48 Hugging Face likes · 287,417 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/deepseek-ai/DeepSpec/issues/73) · [2](https://github.com/deepseek-ai/DeepSpec/issues/43)

### EAGLE-3 drafters (SafeAILab reference, Red Hat speculators, AngelSlim, SpecForge)

**neural-model** · by SafeAILab (Peking/Waterloo), Red Hat, Tencent AngelSlim, LMSYS · 0.2B-1B drafters params · needs about 3 GB of memory (estimate) · runs on nvidia, amd, apple · licence: Apache-2.0 for the Red Hat and Llama-3.1 drafts; AngelSlim drafts declare no licence in metadata; the EAGLE repository licence is unstated (GitHub reports none) · released 2025-03 · maintained

- **What it does:** A one-layer transformer that reads the target model's hidden states to draft tokens. Drafts exist for Qwen3-1.7B/4B/8B, Llama-3.1-8B, gpt-oss-20b and Gemma 4; supported in vLLM, SGLang and llama.cpp (draft-eagle3).
- **Good at:** Broadest set of ready-made drafts and tooling; higher acceptance than a standalone small model of the same size.
- **Weak at:** Must match the exact target and tokenizer; llama.cpp needs conversion with --target-model-dir; the repo licence is unclear; DFlash and DSpark are now ahead on reported speed.
- **What people say:** Still the 'default' drafter in serving stacks, but fresh interest has moved to DFlash/DSpark; an EAGLE-4 release (Qwen3.8-27B only) was announced on Hacker News in October.
- **Links:** [Hugging Face](https://huggingface.co/RedHatAI/Qwen3-8B-speculator.eagle3) · [Repo](https://github.com/SafeAILab/EAGLE)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50184118)
- **Popularity:** 2,587 GitHub stars · 29 Hugging Face likes · 50,248 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/SafeAILab/EAGLE/issues/244) · [2](https://github.com/SafeAILab/EAGLE/issues/95)

### Gemma 4 assistant drafters (E2B, E4B, 12B, 26B-A4B; MTP)

**neural-model** · by Google · 78M (E2B/E4B) to 420M (12B, 26B-A4B) params · needs about 4 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** Official multi-token-prediction drafters paired with each Gemma 4 instruct model; the target verifies their guesses so the output is unchanged. Footprint shown is the E2B target at 4-bit plus drafter; the 26B-A4B needs roughly 16 GB for target alone and a 31B drafter exists but does not fit.
- **Good at:** Official, Apache-licensed, tiny; works in transformers via assistant_model and in llama.cpp via draft-mtp; community GGUF and MLX conversions exist.
- **Weak at:** In llama.cpp the author of the MTP port saw no speed-up for the MoE model on his system while the dense model sped up a lot; users report slowdowns on Intel Arc, dual-GPU rigs and some NVIDIA setups; E2B/E4B support came later than the big sizes.
- **What people say:** Reports are split: dense 31B owners are happy, MoE and multi-GPU owners often see no gain or a loss, and an Intel Arc A770 user filed a net-loss report for the 26B-A4B drafter.
- **Links:** [Hugging Face](https://huggingface.co/google/gemma-4-E4B-it-assistant) · [Repo](https://github.com/ggml-org/llama.cpp/pull/23398)
- **Discussion:** [1](https://github.com/ggml-org/llama.cpp/pull/23398) · [2](https://github.com/ggml-org/llama.cpp/issues/32324)
- **Popularity:** 137,067 GitHub stars · 131 Hugging Face likes · 15,387 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48415627)

### LFM2.5 DSpark sidecars (1.2B, 2.6B, 8B-A1B, 24B-A2B)

**neural-model** · by Liquid AI · 0.3B-0.7B drafters params · needs about 2 GB of memory (estimate) · runs on nvidia, apple, cpu, amd · licence: LFM Open License v1.0 (commercial use restricted by company size) · released 2026-08 · active

- **What it does:** Standalone GGUF drafter files (5 attention layers) for Liquid's own models, run with llama-server -md ... --spec-type draft-dspark. The 2.6B sidecar is 664 MB in F16 and 191 MB at Q4_K_M; sub-4-bit quantisation of the draft hurts. Footprint shown is the 1.2B target plus sidecar.
- **Good at:** Official llama.cpp-ready files for a family that already runs well on phones and laptops.
- **Weak at:** Only works with the matching LFM2.5 target; licence has a revenue threshold; Liquid's headline speed-up was measured on B300 with SGLang.
- **Research note (no link, unverified):** Moderate download counts for the small sidecars; third-party repackagers have mirrored them.
- **Links:** [Hugging Face](https://huggingface.co/LiquidAI/LFM2.5-2.6B-DSpark-GGUF)
- **Family** (as declared on Hugging Face): quantized from [LiquidAI/LFM2.5-2.6B-DSpark](https://huggingface.co/LiquidAI/LFM2.5-2.6B-DSpark)
- **Popularity:** 60 Hugging Face likes · 1,932 recent downloads · licence on record: other

### llama.cpp speculative decoding (llama-server --spec-type)

**tool-app** · by ggml-org · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2023 · active

- **What it does:** The runtime most local users use for drafting: supports draft models, EAGLE-3, MTP, DFlash, DFlash2, DSpark, LiliCorr and several n-gram modes, printing acceptance statistics per request.
- **Good at:** One server for all the drafter families; clamps draft length to the draft's trained block size; probabilistic draft sampling now supported.
- **Weak at:** Moving target: flag names changed in May 2026; greedy outputs can diverge from vanilla on quantised targets; many open performance bugs by backend.
- **What people say:** Issue tracker shows steady reports of net-negative speed on particular backends and model types, alongside rapid fixes.
- **Links:** [Repo](https://github.com/ggml-org/llama.cpp) · [Home](https://github.com/ggml-org/llama.cpp/blob/master/docs/speculative.md)
- **Discussion:** [1](https://github.com/ggml-org/llama.cpp/issues/25618) · [2](https://github.com/ggml-org/llama.cpp/issues/32776)
- **Popularity:** 137,067 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/ggml-org/llama.cpp/pull/22673) · [2](https://news.ycombinator.com/item?id=39463578) · [3](https://news.ycombinator.com/item?id=47841456)

### mlx-lm speculative decoding

**library** · by Apple MLX team · needs about 0.1 GB of memory (estimate) · runs on apple · licence: MIT · released 2024 · active

- **What it does:** The Apple-silicon runtime's draft-model option (draft_model and num_draft_tokens); DFlash's own repo adds an MLX backend for Qwen DFlash drafts.
- **Good at:** Native Mac path with simple same-tokenizer draft models.
- **Weak at:** Fewer drafter types than llama.cpp or vLLM; gains depend on memory bandwidth.
- **What people say:** Contributors added native multi-token-prediction speculative decoding for Qwen3.5 checkpoints, so no separate draft model is needed.
- **Links:** [Repo](https://github.com/ml-explore/mlx-lm)
- **Discussion:** [1](https://github.com/ml-explore/mlx-lm/pull/990)
- **Popularity:** 7,819 GitHub stars · licence on record: MIT

### PARD and PARD2 drafters (Qwen3-0.6B, Llama-3.2-1B, PARD2-Qwen3-8B)

**neural-model** · by AMD · 0.5B-1.5B drafters params · needs about 2 GB of memory (estimate) · runs on nvidia, amd, cpu · licence: MIT · released 2025-05 · maintained

- **What it does:** Parallel draft models that guess a block of tokens at once; the original PARD drafters are target-independent, so one draft can serve a whole model family, and PARD2 adds a mode that uses the target's features. Serves through vLLM and SGLang.
- **Good at:** One small draft per family instead of one per target; MIT licence.
- **Weak at:** No llama.cpp path mentioned on the cards; AMD-centred documentation; smaller community than EAGLE.
- **What people say:** The comments are GitHub issues from people trying to train or adopt PARD, and they are generally appreciative of the work. They mostly ask practical questions: which hyperparameters to use for Qwen3-0.6B, how to train a draft when no small in-family model exists, why long-sequence training on 8xH100 is CPU-bound, and when vLLM integration will arrive and how it compares with EAGLE-3.
- **Links:** [Hugging Face](https://huggingface.co/amd/PARD-Qwen3-0.6B) · [Repo](https://github.com/AMD-AGI/PARD)
- **Discussion:** [1](https://github.com/AMD-AGI/PARD/issues/8) · [2](https://github.com/AMD-AGI/PARD/issues/6) · [3](https://github.com/AMD-AGI/PARD/issues/2) · [4](https://github.com/AMD-AGI/PARD/issues/1)
- **Popularity:** 40 GitHub stars · 3 Hugging Face likes · 1,272 recent downloads · licence on record: mit

### Qwen3.5 / Qwen3.6 built-in MTP heads (Unsloth MTP GGUFs)

**neural-model** · by Alibaba Qwen / Unsloth · 4B, 9B (and larger) with heads included params · needs about 3.3 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 · released 2026-05 · active

- **What it does:** Qwen3.5 and 3.6 models are trained with multi-token-prediction heads, so they can draft for themselves with no second model. Unsloth publishes MTP-enabled GGUFs; run with --spec-type draft-mtp. The 4B Q4 file is about 3 GB.
- **Good at:** No extra model to download or keep in sync; same weights serve both roles.
- **Weak at:** Needs a llama.cpp build with the MTP code; the card says MTP did not yet work with parallel slots or with the vision projector; speed-ups are workload and hardware dependent.
- **What people say:** Very popular (the 9B and 4B MTP GGUFs have six-figure downloads) but a long-running llama.cpp issue shows greedy output can differ from the non-speculative run on quantised targets.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Qwen3.5-4B-MTP-GGUF) · [Repo](https://github.com/ggml-org/llama.cpp/blob/master/docs/speculative.md)
- **Family** (as declared on Hugging Face): quantized from [Small instruct LLM with constrained decoding (Qwen3.5, Gemma 4 E2B/E4B)](../documents-text/zero-shot-and-few-shot-text-classification.md#small-instruct-llm-with-constrained-decoding-qwen35-gemma-4-e2be4b)
- **Discussion:** [1](https://github.com/ggml-org/llama.cpp/issues/25618)
- **Popularity:** 137,067 GitHub stars · 115 Hugging Face likes · 120,570 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/ggml-org/llama.cpp/pull/22673)

### Qwen4-35B-A3B-Dflash2

**neural-model** · by RadixArk · 395M params · needs about 0.8 GB of memory (estimate) · runs on nvidia · licence: apache-2.0 · released 2026-12 · active

- **What it does:** A draft model that proposes several tokens in parallel, which the larger Qwen4-35B-A3B target model then verifies, speeding up generation in SGLang. It has five causal attention layers and ships as one BF16 safetensors file; the target model must be served alongside it.
- **Good at:** Raising output speed for the Qwen4-35B-A3B target on SGLang, with strong acceptance on math and coding prompts and weaker acceptance on multi-turn chat.
- **Weak at:** It cannot generate useful text alone, needs the target model and an SGLang build with Qwen4 support, and acceptance quality at the full configured context length is not established.
- **What people say:** Users asked for a license file, which the authors added as Apache-2.0. One thread points to a llama.cpp pull request for support, and another reports a port to the Gufo engine on AMD Strix Halo hardware.
- **Links:** [Hugging Face](https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2)
- **Discussion:** [1](https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/discussions/1) · [2](https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/discussions/7) · [3](https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/discussions/5) · [4](https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/discussions/4)

### Same-family small draft models (Qwen3-0.6B for Qwen3, Qwen3.5-0.8B for Qwen3.5, Llama-3.2-1B for Llama-3.1-8B)

**neural-model** · by Alibaba / Meta · 0.6B-1B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 (Qwen); Llama community licence (Llama) · released 2023 · maintained

- **What it does:** The classic draft approach: a small model with the same tokenizer proposes tokens for the big one (llama.cpp -md / --spec-draft-model).
- **Good at:** Works with any runtime, no training needed, any family that ships a small sibling.
- **Weak at:** On hybrid Gated-DeltaNet targets like Qwen3.5 llama.cpp has to checkpoint state every step, and users measured 2x or worse slowdowns even at 56% acceptance; a 3090 owner found no net gain for Qwen3.6-35B-A3B.
- **What people say:** A November 2026 llama.cpp issue shows Qwen3.5-4B with a 0.8B draft running at about 0.4x speed on RTX 4070 and 3070 cards while a non-hybrid Qwen3 pair only lost 10-18%; a separate Hacker News post found no speed-up on an RTX 3090 across 19 configurations.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3.5-0.8B) · [Repo](https://github.com/ggml-org/llama.cpp)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3.5-0.8B-Base](https://huggingface.co/Qwen/Qwen3.5-0.8B-Base); others here built on it: [OvisOCR3](../documents-text/document-ocr-and-parsing-small-vlms.md#ovisocr3), [Holo3.1 (0.8B, 4B, 9B)](../agents-safety/gui-action-and-computer-use-agent-models-ui-tars-fara-holo-ui-venus-ma.md#holo31-08b-4b-9b), [Hindsight (agent memory system) and hs-decide-1-flash](../agents-safety/memory-extraction-and-query-expansion.md#hindsight-agent-memory-system-and-hs-decide-1-flash), [Umless-Lite-0.8B (and Umless app)](../how-people-use-them-app-level-categories/dictation-transcript-clean-up-and-rewrite-models.md#umless-lite-08b-and-umless-app), [ColQwen3.5-0.8B / 2B Embedding (leo-vnuuet)](../retrieval-embeddings/visual-document-retrieval.md#colqwen35-08b--2b-embedding-leo-vnuuet), [vLLM Semantic Router d3 decision models (d3-edge, d3-lite, d3-nano, d3-mini)](../documents-text/zero-shot-and-few-shot-text-classification.md#vllm-semantic-router-d3-decision-models-d3-edge-d3-lite-d3-nano-d3-mini)
- **Discussion:** [1](https://github.com/ggml-org/llama.cpp/issues/32776) · [2](https://news.ycombinator.com/item?id=47843553)
- **Popularity:** 137,067 GitHub stars · 861 Hugging Face likes · 1,811,347 recent downloads · licence on record: apache-2.0

### Medusa and Lookahead decoding

**neural-model** · by Princeton/Together (Medusa), UCSD Hao AI Lab (Lookahead) · extra heads / no extra model params · needs about 5 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2023-09 · superseded

- **What it does:** Early speculative methods: Medusa adds several extra decoding heads to the target; Lookahead decoding generates and verifies n-grams in parallel with no extra model.
- **Good at:** Historical baseline; simple to understand.
- **Weak at:** Repositories last updated 2024-25; superseded by EAGLE-3, MTP, DFlash and DSpark; few current models ship Medusa heads.
- **Research note (no link, unverified):** Remembered as stepping stones; current discussion has moved on.
- **Links:** [Repo](https://github.com/FasterDecoding/Medusa) · [Home](https://github.com/hao-ai-lab/LookaheadDecoding)
- **Popularity:** 2,775 GitHub stars · licence on record: Apache-2.0

### Mistral-Small-3.1-DRAFT-0.5B (vocab-transplanted draft)

**neural-model** · by alamios (community) · 0.5B params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-03 · stale

- **What it does:** A Qwen2.5-0.5B-derived model whose vocabulary was transplanted to match Mistral Small 3.1 so it can draft for it, since Mistral ships no small sibling. The pattern was popular for 24B-class targets.
- **Good at:** Gives families without a small sibling a draft; GGUF available.
- **Weak at:** Unofficial; unmaintained since 2025; 24B targets are at the edge of 16 GB.
- **Research note (no link, unverified):** Frequently recommended on r/LocalLLaMA in 2025 as the way to speed up Mistral Small; the technique is now less needed with MTP and EAGLE drafts.
- **Links:** [Hugging Face](https://huggingface.co/alamios/Mistral-Small-3.1-DRAFT-0.5B)
- **Family** (as declared on Hugging Face): fine-tuned from [alamios/Qwenstral-Small-3.1-0.5B](https://huggingface.co/alamios/Qwenstral-Small-3.1-0.5B)
- **Popularity:** 28 Hugging Face likes · 751 recent downloads · licence on record: apache-2.0

## Where to watch

- ggml-org/llama.cpp docs/speculative.md and issues labelled speculative
- z-lab, RedHatAI, LiquidAI, openbmb, google (gemma-4-*-assistant) orgs on Hugging Face
- vLLM and SGLang release notes
- arXiv speculative-decoding listings (DSpark follow-ups: TreeSpark, PCTree)
