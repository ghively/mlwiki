# 1-bit / ternary LLMs

*Family: [Tiny, TinyML & on-device](README.md) · 14 entries · maturity: moving-fast · researched 2026-12-02*

Language models whose weights are stored as one bit (-1/+1) or three values (-1/0/+1, about 1.58 bits) so a model fits in a fraction of the memory and matrix multiplies turn into additions and lookups.

**Uses:** fit a 27B-class model in about 6 GB of RAM; fast CPU-only chat and agents on laptops and phones; tiny on-device assistants; low-energy edge inference; cheap embedding models on CPUs

## State of play

This went from a research curiosity to something people actually run in 2026. Microsoft's BitNet b1.58 2B4T (2025) proved native ternary training works at 2B, and bitnet.cpp gave it fast CPU kernels, but Microsoft never scaled it further for LLMs. PrismML's Bonsai families changed the picture: 1-bit Bonsai (March 2026, 1.7B to 8B, later 27B at about 3.9 GB) and Ternary Bonsai (2026, 2B to 27B; the 2.5 release in November 2026 is a 27B-class model in 5.9 GB) are Apache-2.0, run on llama.cpp (CUDA, Metal) and MLX, and are the first ones people compare directly with 4-bit Qwen. Microsoft followed with 1-bit embedding models and a BitNet ASR model in July 2026. Community opinion is split between 'impressive per byte' and 'benchmark-maxed, loops and hallucinates', and the recurring criticism is that comparisons are against FP16 rather than good 2-4 bit quants. Custom kernels are still needed for the best formats, though a Q2_0 packing now runs on stock llama.cpp. Falcon-E/Falcon3 1.58-bit, TriLM and EdgeRazor are the older or academic alternatives.

## What's still missing

No independent, widely accepted head-to-head of ternary models against good 2-4 bit quants of the same base; no ternary model under 1B parameters that is genuinely good; nothing tuned for tiny tool calling or classification.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [1-bit Bonsai (1.7B / 4B / 8B / 27B)](#1-bit-bonsai-17b--4b--8b--27b) | neural-model | 0.24 GB | ≤16 GB | nvidia, apple, cpu, phone | Apache-2.0 | active |
| [BitNet b1.58 2B4T](#bitnet-b158-2b4t) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [BitNet Embedding 270M / 0.6B](#bitnet-embedding-270m--06b) | neural-model | 0.2 GB | ≤16 GB | cpu | MIT | active |
| [bitnet.cpp](#bitnetcpp) | library | ? | ? | cpu, nvidia | MIT | active |
| [BitNetMCU](#bitnetmcu) | library | ? | ? | mcu | GPL-3.0 | maintained |
| [EdgeRazor (Qwen3-0.6B / 1.7B and MobileLLM-350M at 1.58-2.79 bit)](#edgerazor-qwen3-06b--17b-and-mobilellm-350m-at-158-279-bit) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, phone | Apache-2.0 (Qwen-based); 'other' for the MobileLLM-based ones | active |
| [ESP32-S3 BitNet LLM cluster](#esp32-s3-bitnet-llm-cluster) | tool-app | ? | ? | mcu | MIT | active |
| [Falcon-E 1B / 3B and Falcon3 1.58-bit](#falcon-e-1b--3b-and-falcon3-158-bit) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | Falcon-LLM License (custom) | maintained |
| [Ternary Bonsai 2 (2B / 4B / 9B / 27B)](#ternary-bonsai-2-2b--4b--9b--27b) | neural-model | 0.52 GB | ≤16 GB | nvidia, apple, amd, cpu, phone | Apache-2.0 | active |
| [Ternary Bonsai 2.5 27B](#ternary-bonsai-25-27b) | neural-model | 5.9 GB | ≤16 GB | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [VibeVoice-ASR-BitNet](#vibevoice-asr-bitnet) | neural-model | 0.5 GB | ≤16 GB | cpu | MIT | active |
| [Llama3-8B-1.58-100B-tokens](#llama3-8b-158-100b-tokens) | neural-model | 3 GB | ≤16 GB | cpu, nvidia | Llama 3 community licence (not stated on the card) | stale |
| [Ternary Bonsai (v1) 1.7B / 4B / 8B](#ternary-bonsai-v1-17b--4b--8b) | neural-model | 0.5 GB | ≤16 GB | nvidia, apple, cpu, phone | Apache-2.0 | superseded |
| [TriLM (Spectra suite)](#trilm-spectra-suite) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |

## Entries

### 1-bit Bonsai (1.7B / 4B / 8B / 27B)

**neural-model** · by PrismML · 1.7B, 4B, 8B and 27B at true 1-bit (plus FP16 group scale every 128 weights) params · needs about 0.24 GB of memory (estimate) · runs on nvidia, apple, cpu, phone · licence: Apache-2.0 · released 2026-03 · active

- **What it does:** End-to-end 1-bit models (embeddings, attention, MLP and LM head all 1-bit). Sizes on disk: about 0.24 GB (1.7B), 1.15-1.28 GB (8B, down from 16 GB), and about 3.9 GB for the 27B added in July 2026. GGUF for llama.cpp and MLX 1-bit for Apple silicon.
- **Good at:** The smallest footprint for a model that can drive tools: one user got the 8B driving Cursor with some tool use; 44 tokens/s claimed on an iPhone.
- **Weak at:** Hallucination (a launch-thread tester got a fabricated 'discovery'); comparisons against FP16 are seen as flattering; ternary generation is generally preferred when accuracy matters.
- **What people say:** The March 2026 HN launch (430 points) mixes enthusiasm ('driving Cursor') with complaints about nonsense answers and about not comparing against 2-4 bit quants, and users ask whether Bonsai is 1-bit or 1.58-bit.
- **Links:** [Hugging Face](https://huggingface.co/prism-ml/Bonsai-27B-gguf) · [Home](https://prismml.com/news/bonsai-8b)
- **Family** (as declared on Hugging Face): quantized from [Qwen3.6-27B (Q4_K_M)](../mid-size-single-job-llms/small-coding-agents.md#qwen36-27b-q4_k_m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47593422)
- **Popularity:** 947 Hugging Face likes · 102,093 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49178537) · [2](https://news.ycombinator.com/item?id=49177774) · [3](https://news.ycombinator.com/item?id=48911314)

### BitNet b1.58 2B4T

**neural-model** · by Microsoft Research · 2B (about 2.4B including embeddings) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2025-04 · maintained

- **What it does:** The first open natively trained ternary LLM at 2B parameters (4T training tokens, 4096 context), released as BF16, packed and GGUF weights; works with Hugging Face transformers and with bitnet.cpp for fast CPU inference.
- **Good at:** Quick, low-energy CPU chat and a clean MIT-licensed reference for ternary research; models in the 0.4 GB range.
- **Weak at:** Only 4096 tokens of context, English-centric, hallucinates (an HN tester got a false answer on the French election); plain transformers does not give the speed benefits, you need bitnet.cpp.
- **What people say:** HN readers asked what a 2B model is actually good for, one built it at home and found it unimpressive on list-making ('gave me three, then six'), and another noted its 2-bit packing is not even 1.58-bit optimal.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/bitnet-b1.58-2B-4T) · [Repo](https://github.com/microsoft/BitNet) · [Paper](https://arxiv.org/abs/2504.12285)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43714004)
- **Popularity:** 42,597 GitHub stars · 1,523 Hugging Face likes · 8,066 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50341539) · [2](https://news.ycombinator.com/item?id=49278321) · [3](https://news.ycombinator.com/item?id=47337358)

### BitNet Embedding 270M / 0.6B

**neural-model** · by Microsoft Research · 270M and 0.6B params · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2026-07 · active

- **What it does:** Multilingual 1.58-bit text-embedding models (decoder-only, last-token pooling, 32k context) with an I2_S conversion for CPU inference in bitnet.cpp.
- **Good at:** Embedding on CPUs with lower memory use than the same-size full-precision sibling (Harrier-OSS-v1 270M).
- **Weak at:** Speedups reported over F16 are moderate; needs bitnet.cpp for the gains.
- **What people say:** Users of the BitNet tooling report setup trouble with setup_env.py, including compile failures on macOS, a SIGKILL during setup and a Windows error. They ask for a server mode and a Docker image.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/bitnet-embedding-270m) · [Repo](https://github.com/microsoft/BitNet) · [Paper](https://arxiv.org/abs/2606.25674)
- **Discussion:** [1](https://github.com/microsoft/BitNet/issues/202) · [2](https://github.com/microsoft/BitNet/issues/27) · [3](https://github.com/microsoft/BitNet/issues/25) · [4](https://github.com/microsoft/BitNet/issues/206)
- **Popularity:** 42,597 GitHub stars · 23 Hugging Face likes · 1,465 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “The models use decoder-only architecture with last-token pooling and L2 normalization to produce dense text embeddings.” [source](https://huggingface.co/microsoft/bitnet-embedding-270m)
- **When to use it, from the project's page** (picked by a model, not rewritten): “They can be applied to a wide range of tasks, including text retrieval, clustering, semantic similarity, classification, bitext mining, and reranking.” “Efficient information retrieval for RAG, web search, enterprise search, and question answering applications.” [source](https://huggingface.co/microsoft/bitnet-embedding-270m)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Limited Training Data Representation: While the training data includes a mix of multilingual datasets, it may not represent diverse linguistic, cultural, or geographical contexts for low-resource languages.” “Domain-Specific Limitations: The training data predominantly covers general-purpose knowledge tasks.” [source](https://huggingface.co/microsoft/bitnet-embedding-270m)

### bitnet.cpp

**library** · by Microsoft · memory need unknown · runs on cpu, nvidia · licence: MIT · released 2024-10 · active

- **What it does:** The official inference framework for 1-bit/ternary LLMs, built on llama.cpp, with CPU kernels (x86 and ARM, I2_S format) and a GPU kernel; updated in 2026 for embedding models and VibeASR.cpp.
- **Good at:** Fast, lossless CPU inference of BitNet-format models with large energy savings on ARM and x86.
- **Weak at:** Only works with a limited list of supported model families; Microsoft's headline '100B on one CPU' referred to the engine, not an existing 100B model.
- **What people say:** The March 2026 HN thread called the 100B headline misleading because no trained model that large exists (official models stay at or under 10B), though people found the engineering interesting and the project's renewed momentum welcome.
- **Links:** [Repo](https://github.com/microsoft/BitNet) · [Paper](https://arxiv.org/abs/2502.11880)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47334694)
- **Popularity:** 42,597 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48917668) · [2](https://news.ycombinator.com/item?id=48198412) · [3](https://news.ycombinator.com/item?id=47336813)

### BitNetMCU

**library** · by community (cpldcpu) · tiny CNN/MLP (kilobytes) params · memory need unknown · runs on mcu · licence: GPL-3.0 · released 2024-04 · maintained

- **What it does:** Training and inference code for very low-bit (1 to 4 bit) neural networks on microcontrollers without a hardware multiplier, demonstrated on a 10-cent RISC-V CH32V003.
- **Good at:** Fitting digit-class neural nets onto the cheapest MCUs.
- **Weak at:** Not a language model; GPL licence limits product use.
- **What people say:** Posted to HN as a curiosity; the idea that multiplier-free ternary weights suit cheap hardware echoes what the Bonsai and BitNet threads say.
- **Links:** [Repo](https://github.com/cpldcpu/BitNetMCU) · [Home](https://cpldcpu.wordpress.com/2024/04/24/implementing-neural-networks-on-the-10-cent-risc-v-mcu-without-multiplier/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40163994)
- **Popularity:** 350 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “BitNetMCU is a project focused on the training and inference of low-bit quantized neural networks, specifically designed to run efficiently on low-end microcontrollers like the CH32V003.” [source](https://github.com/cpldcpu/BitNetMCU)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43892965)

### EdgeRazor (Qwen3-0.6B / 1.7B and MobileLLM-350M at 1.58-2.79 bit)

**neural-model** · by Nanjing University (zhangsq-nju) · 0.35B, 0.6B, 1.7B params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: Apache-2.0 (Qwen-based); 'other' for the MobileLLM-based ones · released 2026-04 · active

- **What it does:** A low-bit quantisation method applied to small existing models, publishing 1.58, 1.88, 2.79 and 4-bit versions and GGUFs of Qwen3-0.6B, Qwen3-1.7B and MobileLLM-350M.
- **Good at:** Mixed-precision ternary-class versions of tiny models you already know.
- **Weak at:** Small adoption (a few thousand downloads); no external reviews.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/zhangsq-nju/Qwen3-0.6B-EdgeRazor-1.58bit)
- **Family** (as declared on Hugging Face): quantized from [Qwen3 0.6B and 1.7B](../how-people-use-them-app-level-categories/background-task-models-for-chat-apps.md#qwen3-06b-and-17b)
- **Popularity:** 1 Hugging Face likes · 5,032 recent downloads · licence on record: apache-2.0

### ESP32-S3 BitNet LLM cluster

**tool-app** · by community (Low-Zi-Hong) · 0.4-0.5B Qwen-derived, 1.58-bit params · memory need unknown · runs on mcu · licence: MIT · released 2026-09 · active

- **What it does:** Seven ESP32-S3 boards on an SPI daisy-chain run a sliced, quantisation-aware-trained 1.58-bit model: one master holds the tokenizer and an INT4 embedding table, six nodes hold four transformer blocks each.
- **Good at:** A striking proof that a 0.5B ternary model can be split across cheap microcontrollers.
- **Weak at:** No speed or accuracy numbers in the README; output quality is a 'fancy noise-maker' per one commenter.
- **What people say:** The HN post got 150 points; people found it charming but noted heavy compression leaves it close to noise, and asked about speed and practical use.
- **Links:** [Repo](https://github.com/Low-Zi-Hong/ESP32s3-LLM-Cluster)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49884625)
- **Popularity:** 265 GitHub stars · licence on record: MIT

### Falcon-E 1B / 3B and Falcon3 1.58-bit

**neural-model** · by TII (Technology Innovation Institute) · Falcon-E 1B and 3B; Falcon3 1.58-bit at 1B, 3B, 7B, 10B params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Falcon-LLM License (custom) · released 2025-04 · maintained

- **What it does:** Falcon-Edge: ternary models produced by quantisation-aware training from Falcon3, shipped in three flavours (BitNet, a pre-quantised checkpoint for fine-tuning, and bf16). Works with transformers and bitnet.cpp.
- **Good at:** Falcon-E 1B fits in about 0.5 GB and is easy to fine-tune; larger Falcon3 1.58-bit 7B/10B reach desktop CPUs.
- **Weak at:** Custom licence; less attention than Microsoft or PrismML models, with under a thousand downloads each.
- **What people say:** In the bitnet.cpp thread, commenters note the biggest 1.58-bit models are 10B (Falcon3), an order of magnitude below the engine's 100B claim.
- **Links:** [Hugging Face](https://huggingface.co/tiiuae/Falcon-E-1B-Instruct)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47334694)
- **Popularity:** 10 Hugging Face likes · 797 recent downloads · licence on record: other

### Ternary Bonsai 2 (2B / 4B / 9B / 27B)

**neural-model** · by PrismML · 2B, 4B, 9B (Qwen3.5 base, vision-language) and 27B params · needs about 0.52 GB of memory (estimate) · runs on nvidia, apple, amd, cpu, phone · licence: Apache-2.0 · released 2026-09 · active

- **What it does:** The second Ternary Bonsai generation: ternary language weights across embeddings, attention and MLP with FP16 group scales. Language-model files are about 0.52 GB (2B), 1.15 GB (4B), 2.4 GB (9B) and 5.9 GB (27B), with an optional vision tower and up to 262k context on the hybrid-attention backbone.
- **Good at:** Very small multimodal and text assistants; the 2B and 4B fit on phones; stock llama.cpp can run the Q2_0 packing.
- **Weak at:** Custom kernel formats (PTQ1_0 / PQ2_0) need PrismML's llama.cpp build; no independent head-to-head against equally small 4-bit quants has been widely accepted.
- **What people say:** Commenters call Bonsai 2 'certified usable' compared with Bonsai 1, which could barely hold a multi-turn chat, though one user who tried V2 found it got stuck in loops and gave poor output.
- **Links:** [Hugging Face](https://huggingface.co/prism-ml/Ternary-Bonsai-2-4B-gguf) · [Home](https://prismml.com/news/ternary-bonsai)
- **Family** (as declared on Hugging Face): quantized from [Small instruct LLM with constrained decoding (Qwen3.5, Gemma 4 E2B/E4B)](../documents-text/zero-shot-and-few-shot-text-classification.md#small-instruct-llm-with-constrained-decoding-qwen35-gemma-4-e2be4b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50633922) · [2](https://news.ycombinator.com/item?id=47812749)
- **Popularity:** 53 Hugging Face likes · 361,278 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50736824) · [2](https://news.ycombinator.com/item?id=50622057)

### Ternary Bonsai 2.5 27B

**neural-model** · by PrismML · 27B (ternary weights, based on Qwen3.8 27B) params · needs about 5.9 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** A 27B-class ternary model squeezed into a 5.9 GB language-model file, tuned in the 2.5 release for agentic coding, multi-turn tool use and recovering when a step fails. Runs on llama.cpp (CUDA, Metal, a Q2_0 packing also works in stock llama.cpp) and MLX.
- **Good at:** Multi-step agent workflows and tool use in a laptop-sized footprint; long context (128k in memory on a 24 GB Mac per one user); the biggest ternary model that fits comfortably in 16 GB.
- **Weak at:** Quality claims come from the vendor; best formats need PrismML's llama.cpp fork or custom kernels; style quirks and occasional repetition loops reported on earlier versions.
- **What people say:** The HN launch thread (545 points) is mixed: users say it is 'actually useful' compared with earlier Bonsai versions, with agentic calls solid and speeds like 22 tokens/s on a Mac mini M5 Pro; others say earlier versions looped and hallucinated, and some remain sceptical of the benchmark framing and the company's business model.
- **Links:** [Hugging Face](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF) · [Home](https://prismml.com/news/bonsai-2-5-27b)
- **Family** (as declared on Hugging Face): quantized from [Qwen3.8-27B](../mid-size-single-job-llms/mid-size-vision-language-models.md#qwen38-27b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50633922)
- **Popularity:** 1,168 Hugging Face likes · 962,541 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50736824)

### VibeVoice-ASR-BitNet

**neural-model** · by Microsoft · 323M params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released 2026-07 · active

- **What it does:** A speech-recognition model quantised with BitNet I2_S, with a matching VibeASR.cpp engine for real-time multilingual CPU transcription.
- **Good at:** CPU-only multilingual speech recognition.
- **Weak at:** Brand new; not an LLM, listed here because it extends the 1-bit toolchain to speech.
- **Research note (no link, unverified):** Heavily downloaded (about 100k) soon after release.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/VibeVoice-ASR-BitNet) · [Repo](https://github.com/microsoft/BitNet)
- **Popularity:** 42,597 GitHub stars · 214 Hugging Face likes · 96,460 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “VibeVoice-ASR-BitNet is a compressed variant of VibeVoice-ASR optimized for real-time inference on edge CPUs — no GPU required.” [source](https://huggingface.co/microsoft/VibeVoice-ASR-BitNet)

### Llama3-8B-1.58-100B-tokens

**neural-model** · by HF1BitLLM (Hugging Face community) · 8B (Llama 3) fine-tuned to 1.58 bit params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia · licence: Llama 3 community licence (not stated on the card) · released 2024-09 · stale

- **What it does:** A Llama-3-8B fine-tuned to ternary weights with 100B tokens following Hugging Face's BitNet fine-tuning recipe; community GGUF and TQ1_0 versions exist.
- **Good at:** An early demonstration that a pretrained Llama can be retrofitted to 1.58 bits.
- **Weak at:** Noticeably weaker than the original; superseded by Bonsai and Falcon-E.
- **Research note (no link, unverified):** Moderate interest (a couple hundred likes) as an experiment.
- **Links:** [Hugging Face](https://huggingface.co/HF1BitLLM/Llama3-8B-1.58-100B-tokens)
- **Family** (as declared on Hugging Face): quantized from [meta-llama/Meta-Llama-3-8B-Instruct](https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct)
- **Popularity:** 236 Hugging Face likes · 656 recent downloads

### Ternary Bonsai (v1) 1.7B / 4B / 8B

**neural-model** · by PrismML · 1.7B, 4B, 8B params · needs about 0.5 GB of memory (estimate) · runs on nvidia, apple, cpu, phone · licence: Apache-2.0 · released 2026-04 · superseded

- **What it does:** The first ternary Bonsai release, released with 1.58-bit weights across embeddings, attention and MLP; the 8B runs at interactive speed on an M4 Pro according to the vendor.
- **Good at:** Small footprint with decent answers for its size; a benchmark published by a user put the 8B near Qwen3.5-4B in accuracy but ahead per byte.
- **Weak at:** Annoyingly literal and repetitive in some tests; hallucinations noted; superseded by Bonsai 2 and 2.5.
- **What people say:** In the April 2026 HN thread one tester reports accuracy-per-byte wins over Qwen3.5-0.8B and 4B; others criticised comparing against unquantized rivals, and one found it repeating a name over and over.
- **Links:** [Hugging Face](https://huggingface.co/prism-ml/Ternary-Bonsai-8B-gguf) · [Home](https://prismml.com/news/ternary-bonsai)
- **Family** (as declared on Hugging Face): quantized from [prism-ml/Ternary-Bonsai-8B-unpacked](https://huggingface.co/prism-ml/Ternary-Bonsai-8B-unpacked)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47812749)
- **Popularity:** 180 Hugging Face likes · 114,008 recent downloads · licence on record: apache-2.0

### TriLM (Spectra suite)

**neural-model** · by SpectraSuite (academic collaboration) · 99M, 190M, 560M, 1.5B, 2.4B, 3.9B params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-07 · stale

- **What it does:** A research suite of ternary 'TriLM' models trained from scratch at six sizes, alongside FloatLM and quantised siblings, with llamafile and GGUF ports from Mozilla and the community.
- **Good at:** Open ternary models down to 99M for studying scaling of ternary LMs.
- **Weak at:** Research quality only; weak as assistants.
- **Research note (no link, unverified):** Cited mostly in scaling-law papers.
- **Links:** [Hugging Face](https://huggingface.co/SpectraSuite/TriLM_99M_Unpacked)
- **Popularity:** 2 Hugging Face likes · 767 recent downloads · licence on record: apache-2.0

## Where to watch

- prism-ml and microsoft on Hugging Face
- microsoft/BitNet repository
- tiiuae (Falcon-Edge)
- r/LocalLLaMA 1-bit threads
- llama.cpp releases that add Q1_0 / Q2_0 / TQ formats
