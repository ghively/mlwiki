# Small math reasoners

*Family: [Mid-size single-job LLMs](README.md) · 37 entries · maturity: moving-fast · researched 2026-12-10*

Small models trained to solve competition and school maths step by step, often with long chains of thought, and the tools that check or replace their arithmetic.

**Uses:** Tutoring and homework checking; Competition-style problem solving; Reward models and verifiers for RL

## State of play

Small maths ability now comes mostly from general thinking models (Qwen3.5 at 9B and 4B, Qwen3-4B-Thinking) rather than maths-only releases. The specialist wave of 2025 left usable recipes and checkpoints: DeepScaleR and ProRL at 1.5B, Phi-4-mini-reasoning at 3.8B, Polaris-4B, OpenReasoning-Nemotron and AceReason at 7B, R1-0528-Qwen3-8B, Olmo-3-7B-Think. Most are distillations or RL runs on Qwen or DeepSeek bases and are English-centric. Practical problems people report are tokenizer and chat-template quirks, very long thinking, and 4-bit quantization damaging the end-of-thinking behaviour. Nemotron-3.5-Lightning (30B-A3B) is popular for maths but its smallest GGUF is about 19 GB, so it is left out. Exact tools (SymPy, Z3) and answer checkers (Math-Verify) remain the standard way to avoid arithmetic errors.

## What's still missing

No new small maths-only model from 2026 that clearly beats general 4-9B thinking models; no open small model that reliably writes natural-language proofs; multilingual maths is weak.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AceReason-Nemotron-1.1-7B](#acereason-nemotron-11-7b) | neural-model | 5.5 GB | ≤16 GB | cpu, nvidia, amd, apple | NVIDIA licence (other; read terms) | maintained |
| [DeepScaleR-1.5B-Preview](#deepscaler-15b-preview) | neural-model | 2.5 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | MIT | maintained |
| [DeepSeek-R1-0528-Qwen3-8B](#deepseek-r1-0528-qwen3-8b) | neural-model | 6 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | maintained |
| [Intern-S1-mini](#intern-s1-mini) | neural-model | 6 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | maintained |
| [JustRL-DeepSeek-1.5B](#justrl-deepseek-15b) | neural-model | 2.5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | maintained |
| [LFM2-350M-Math](#lfm2-350m-math) | neural-model | 0.9 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | LFM 1.0 licence (lfm1.0) | active |
| [Magistral Small 2509 (24B)](#magistral-small-2509-24b) | neural-model | 14.5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Math-Verify](#math-verify) | library | ? | ? | cpu | Apache-2.0 | maintained |
| [Ministral 3 14B and 8B Reasoning](#ministral-3-14b-and-8b-reasoning) | neural-model | 9.5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Nemotron-Research-Reasoning-Qwen-1.5B (ProRL)](#nemotron-research-reasoning-qwen-15b-prorl) | neural-model | 2.5 GB | ≤16 GB | cpu, nvidia, amd, apple | CC-BY-NC-4.0 (non-commercial) | maintained |
| [NVIDIA Nemotron Nano 9B v2](#nvidia-nemotron-nano-9b-v2) | neural-model | 6.5 GB | ≤16 GB | cpu, nvidia, amd, apple | NVIDIA Open Model License (commercial use allowed, custom terms) | active |
| [Olmo-3-7B-Think](#olmo-3-7b-think) | neural-model | 5.5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | maintained |
| [Olmo-3.1-32B-Think (Q4_K_M)](#olmo-31-32b-think-q4_k_m) | neural-model | 21 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [OpenMath-Nemotron (1.5B, 7B, 14B)](#openmath-nemotron-15b-7b-14b) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, amd, apple | CC-BY-4.0 | maintained |
| [OpenMath-Nemotron-32B (Q4_K_M)](#openmath-nemotron-32b-q4_k_m) | neural-model | 21.5 GB | 32 GB class | nvidia, apple, amd, cpu | CC-BY-4.0 | active |
| [OpenReasoning-Nemotron (1.5B, 7B, 14B)](#openreasoning-nemotron-15b-7b-14b) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, amd, apple | CC-BY-4.0 | maintained |
| [Phi-4-mini-reasoning](#phi-4-mini-reasoning) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | MIT | maintained |
| [Phi-4-reasoning (14B)](#phi-4-reasoning-14b) | neural-model | 10 GB | ≤16 GB | nvidia, amd, apple, cpu | MIT | maintained |
| [QED-Nano](#qed-nano) | neural-model | 9.6 GB | ≤16 GB | cpu, nvidia, amd, apple | apache-2.0 | active |
| [Qwen2.5-Math-PRM-7B](#qwen25-math-prm-7b) | neural-model | 5.5 GB | ≤16 GB | nvidia, amd, apple, cpu | Qwen licence (other; read terms) | maintained |
| [Qwen3-30B-A3B-Thinking-2507 (Q4_K_M)](#qwen3-30b-a3b-thinking-2507-q4_k_m) | neural-model | 20 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | maintained |
| [Qwen3-4B-Thinking-2507](#qwen3-4b-thinking-2507) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | Apache-2.0 | maintained |
| [Qwen3.5-4B (thinking)](#qwen35-4b-thinking) | neural-model | 3.5 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | Apache-2.0 | active |
| [Qwen3.5-9B (thinking)](#qwen35-9b-thinking) | neural-model | 7 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | Apache-2.0 | active |
| [rStar2-Agent 14B](#rstar2-agent-14b) | neural-model | 9.5 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | active |
| [Skywork-OR1-32B (Q4_K_M)](#skywork-or1-32b-q4_k_m) | neural-model | 21.5 GB | 32 GB class | nvidia, apple, amd, cpu | see model card | maintained |
| [SymPy](#sympy) | library | ? | ? | cpu, browser | BSD-3-Clause | active |
| [Z3 SMT solver](#z3-smt-solver) | classical-method | ? | ? | cpu | MIT | active |
| [DeepSeek-R1-Distill-Qwen-32B (Q4_K_M)](#deepseek-r1-distill-qwen-32b-q4_k_m) | neural-model | 21.5 GB | 32 GB class | nvidia, apple, amd, cpu | MIT | superseded |
| [Fathom-R1-14B](#fathom-r1-14b) | neural-model | 10 GB | ≤16 GB | nvidia, amd, apple, cpu | MIT | stale |
| [Light-R1-14B-DS](#light-r1-14b-ds) | neural-model | 9.5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | stale |
| [Mathstral-7B and DeepSeekMath-7B](#mathstral-7b-and-deepseekmath-7b) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 (Mathstral) / DeepSeek licence (DeepSeekMath) | superseded |
| [MiMo-7B-RL](#mimo-7b-rl) | neural-model | 5.5 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | stale |
| [Polaris-4B-Preview](#polaris-4b-preview) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | Apache-2.0 | stale |
| [Qwen2.5-Math 1.5B Instruct](#qwen25-math-15b-instruct) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | Apache-2.0 | superseded |
| [QwQ-32B (Q4_K_M)](#qwq-32b-q4_k_m) | neural-model | 21.5 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | superseded |
| [Skywork-OR1 (Math-7B, 7B)](#skywork-or1-math-7b-7b) | neural-model | 5.5 GB | ≤16 GB | cpu, nvidia, amd, apple, apple | unconfirmed (card metadata empty; check the repo) | stale |

## Entries

### AceReason-Nemotron-1.1-7B

**neural-model** · by NVIDIA · 7.6B params · needs about 5.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: NVIDIA licence (other; read terms) · released 2025-06 · maintained

- **What it does:** 7B maths and code reasoner trained with a mix of SFT and reinforcement learning; datasets and eval code are published.
- **Good at:** Open recipe on both the SFT and RL data.
- **Weak at:** NVIDIA licence rather than a standard open one.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/AceReason-Nemotron-1.1-7B) · [Paper](https://arxiv.org/abs/2506.13284)
- **Popularity:** 59 Hugging Face likes · 2,784 recent downloads · licence on record: other

### DeepScaleR-1.5B-Preview

**neural-model** · by Agentica Project · 1.8B params · needs about 2.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: MIT · released 2025-01 · maintained

- **What it does:** DeepSeek-R1-Distill-Qwen-1.5B improved with reinforcement learning on maths problems, with a released recipe and datasets.
- **Good at:** Surprisingly capable maths for 1.5B; easy to run on CPU.
- **Weak at:** English-centric maths data: a user found German prompts handled badly; no tool use and no non-maths skill.
- **What people say:** A user calls it a 'genuinely impressive little model' that beat larger R1 distills for reasoning and speed; others ask for tool-integrated reasoning (the authors said an internal version exists), non-maths versions, and note the poor non-English handling.
- **Links:** [Hugging Face](https://huggingface.co/agentica-org/DeepScaleR-1.5B-Preview) · [Repo](https://github.com/agentica-project/rllm)
- **Family** (as declared on Hugging Face): fine-tuned from [deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B](https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B)
- **Discussion:** [1](https://huggingface.co/agentica-org/DeepScaleR-1.5B-Preview/discussions/16) · [2](https://huggingface.co/agentica-org/DeepScaleR-1.5B-Preview/discussions/17) · [3](https://huggingface.co/agentica-org/DeepScaleR-1.5B-Preview/discussions/19)
- **Popularity:** 419 GitHub stars · 580 Hugging Face likes · 8,301 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “DeepScaleR-1.5B-Preview is a language model fine-tuned from DeepSeek-R1-Distilled-Qwen-1.5B using distributed reinforcement learning (RL) to scale up to long context lengths.” [source](https://huggingface.co/agentica-org/DeepScaleR-1.5B-Preview)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43018767) · [2](https://news.ycombinator.com/item?id=43018494)

### DeepSeek-R1-0528-Qwen3-8B

**neural-model** · by DeepSeek · 8.2B params · needs about 6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2025-05 · maintained

- **What it does:** Qwen3-8B post-trained on traces from the large R1-0528 model; one of the most downloaded small reasoners.
- **Good at:** Popular, MIT, easy to run via Unsloth, LM Studio and MLX builds.
- **Weak at:** Long thinking; superseded by Qwen3.5-class models for many tasks.
- **What people say:** Praised as the best small local model for programming in one comparison, and described as quite comparable to much larger models in real-world use. Slower than smaller models on simple factual questions, and often confused with the full R1 model in app listings.
- **Links:** [Hugging Face](https://huggingface.co/deepseek-ai/DeepSeek-R1-0528-Qwen3-8B)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44499376) · [2](https://news.ycombinator.com/item?id=44136132) · [3](https://news.ycombinator.com/item?id=44805481) · [4](https://news.ycombinator.com/item?id=46280774)
- **Popularity:** 1,103 Hugging Face likes · 573,110 recent downloads · licence on record: mit

### Intern-S1-mini

**neural-model** · by InternLM (Shanghai AI Lab) · 8.5B params · needs about 6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-08 · maintained

- **What it does:** Science-oriented multimodal reasoning model (chemistry, materials, maths) at 8B.
- **Good at:** Handles science figures and formulas as well as text.
- **Weak at:** Not a pure maths model.
- **What people say:** One thread reports that the tokenizer splits bracketed inorganic SMILES, such as ions, into fragments, and the maintainers reply that the vocabulary is built from word frequency rather than atomic units. Users ask whether FlashAttention 2 is supported, and the reply says the attention implementation can be set through the transformers attention interface.
- **Links:** [Hugging Face](https://huggingface.co/internlm/Intern-S1-mini)
- **Discussion:** [1](https://huggingface.co/internlm/Intern-S1-mini/discussions/8) · [2](https://huggingface.co/internlm/Intern-S1-mini/discussions/4)
- **Popularity:** 114 Hugging Face likes · 14,640 recent downloads · licence on record: apache-2.0

### JustRL-DeepSeek-1.5B

**neural-model** · by THUNLP · 1.8B params · needs about 2.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-10 · maintained

- **What it does:** R1-Distill-1.5B trained with a deliberately simple single-stage RL recipe as a counterpoint to complicated pipelines.
- **Good at:** Minimal, reproducible recipe.
- **Weak at:** Research artefact; maths-only.
- **What people say:** The simple recipe is praised, but people trying to reproduce it report training metrics that do not match the paper. One notes the entropy metric may be wrong under verl 0.9.
- **Links:** [Hugging Face](https://huggingface.co/hbx/JustRL-DeepSeek-1.5B) · [Repo](https://github.com/thunlp/JustRL)
- **Family** (as declared on Hugging Face): fine-tuned from [deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B](https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B)
- **Discussion:** [1](https://github.com/thunlp/JustRL/issues/3) · [2](https://github.com/thunlp/JustRL/issues/4) · [3](https://github.com/thunlp/JustRL/issues/5)
- **Popularity:** 316 GitHub stars · 12 Hugging Face likes · 1,668 recent downloads · licence on record: apache-2.0

### LFM2-350M-Math

**neural-model** · by Liquid AI · 0.35B params · needs about 0.9 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: LFM 1.0 licence (lfm1.0) · released 2025-08 · active

- **What it does:** A 350M-parameter reasoning model from Liquid AI, fine-tuned for math problems on top of LFM2-350M.
- **Good at:** Short math problems on phones and other small devices.
- **Weak at:** Limited capacity at 350M parameters, so harder multi-step problems may fail.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/LiquidAI/LFM2-350M-Math)

### Magistral Small 2509 (24B)

**neural-model** · by Mistral AI · 24B (with vision) params · needs about 14.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-09 · active

- **What it does:** Mistral's open reasoning model built on Mistral Small; fits 16 GB only at around 4-bit with a short context.
- **Good at:** Multilingual reasoning with a visible thinking trace; Apache licence; official and Unsloth GGUFs.
- **Weak at:** Tight fit in 16 GB; a vLLM example bug left the answer unset; not maths-only.
- **What people say:** HF threads cover a vLLM inference bug and wanting JSON-schema enforcement; widely downloaded in GGUF.
- **Links:** [Hugging Face](https://huggingface.co/mistralai/Magistral-Small-2509)
- **Family** (as declared on Hugging Face): fine-tuned from [Mistral Small 3.2 24B Instruct (vision)](../mid-size-single-job-llms/mid-size-vision-language-models.md#mistral-small-32-24b-instruct-vision)
- **Discussion:** [1](https://huggingface.co/mistralai/Magistral-Small-2509/discussions/9) · [2](https://huggingface.co/mistralai/Magistral-Small-2509/discussions/8)
- **Popularity:** 306 Hugging Face likes · 20,553 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46134276) · [2](https://news.ycombinator.com/item?id=45642739)

### Math-Verify

**library** · by Hugging Face · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2025-01 · maintained

- **What it does:** Python library that checks whether a model's final math answer equals the reference, handling different notations.
- **Good at:** Reliable answer checking for evaluation and RL rewards.
- **Weak at:** Checks the final answer, not the reasoning.
- **Links:** [Repo](https://github.com/huggingface/Math-Verify)
- **Popularity:** 1,212 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/huggingface/Math-Verify/issues/15) · [2](https://github.com/huggingface/Math-Verify/issues/24) · [3](https://github.com/huggingface/Math-Verify/pull/8) · [4](https://github.com/huggingface/Math-Verify/issues/30) · [5](https://github.com/huggingface/Math-Verify/issues/36)

### Ministral 3 14B and 8B Reasoning

**neural-model** · by Mistral AI · 8B / 14B params · needs about 9.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-10 · active

- **What it does:** Reasoning variants of the Ministral 3 dense family; 14B at 4-bit about 9-10 GB.
- **Good at:** Thinking mode with a permissive licence and vision input.
- **Weak at:** Newer, less independent testing on maths than Qwen3.5 thinking models.
- **What people say:** One user runs the Ministral 3 14B reasoning model on a MacBook alongside Qwen3 8B, and uses a Ministral variant as the default on an RTX 3090 rig.
- **Links:** [Hugging Face](https://huggingface.co/mistralai/Ministral-3-14B-Reasoning-2512)
- **Family** (as declared on Hugging Face): fine-tuned from [mistralai/Ministral-3-14B-Base-2512](https://huggingface.co/mistralai/Ministral-3-14B-Base-2512)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46861755)
- **Popularity:** 162 Hugging Face likes · 271,452 recent downloads · licence on record: apache-2.0

### Nemotron-Research-Reasoning-Qwen-1.5B (ProRL)

**neural-model** · by NVIDIA · 1.8B params · needs about 2.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: CC-BY-NC-4.0 (non-commercial) · released 2025-05 · maintained

- **What it does:** R1-Distill-1.5B trained with prolonged reinforcement learning across maths, code and logic tasks; a BroRL checkpoint followed in Nov 2025.
- **Good at:** Generalist small reasoner that goes beyond maths.
- **Weak at:** Non-commercial licence.
- **Research note (no link, unverified):** Community GGUFs exist.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/Nemotron-Research-Reasoning-Qwen-1.5B)
- **Family** (as declared on Hugging Face): fine-tuned from [deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B](https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B)
- **Popularity:** 244 Hugging Face likes · 5,790 recent downloads · licence on record: cc-by-nc-4.0

### NVIDIA Nemotron Nano 9B v2

**neural-model** · by NVIDIA · 8.9B params · needs about 6.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: NVIDIA Open Model License (commercial use allowed, custom terms) · released 2025-08 · active

- **What it does:** Hybrid Mamba-Transformer 9B with a switchable reasoning mode and long context at low memory use; native in recent transformers and llama.cpp.
- **Good at:** Reasoning and tool use with a small KV cache thanks to Mamba layers; good for long inputs on 16 GB.
- **Weak at:** Custom NVIDIA licence rather than Apache; hybrid architecture needed engine support at launch.
- **What people say:** Very heavily downloaded; the card's recent threads are about vLLM tool parsers and dropping remote code.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/NVIDIA-Nemotron-Nano-9B-v2)
- **Family** (as declared on Hugging Face): fine-tuned from [nvidia/NVIDIA-Nemotron-Nano-12B-v2](https://huggingface.co/nvidia/NVIDIA-Nemotron-Nano-12B-v2); others here built on it: [NVIDIA Nemotron-3 Nano 4B](../agents-safety/tool-function-calling-small-llms.md#nvidia-nemotron-3-nano-4b), [NVIDIA-Nemotron-Nano-9B-v2-Japanese](../mid-size-single-job-llms/multilingual-small-chat.md#nvidia-nemotron-nano-9b-v2-japanese)
- **Discussion:** [1](https://huggingface.co/nvidia/NVIDIA-Nemotron-Nano-9B-v2/discussions/40)
- **Popularity:** 527 Hugging Face likes · 298,585 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “NVIDIA-Nemotron-Nano-9B-v2 is a large language model (LLM) trained from scratch by NVIDIA, and designed as a unified model for both reasoning and non-reasoning tasks.” [source](https://huggingface.co/nvidia/NVIDIA-Nemotron-Nano-9B-v2)
- **When to use it, from the project's page** (picked by a model, not rewritten): “NVIDIA-Nemotron-Nano-9B-v2 is a general purpose reasoning and chat model intended to be used in English and coding languages.” [source](https://huggingface.co/nvidia/NVIDIA-Nemotron-Nano-9B-v2)

### Olmo-3-7B-Think

**neural-model** · by Allen Institute for AI · 7.3B params · needs about 5.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-11 · maintained

- **What it does:** Fully open 7B reasoning model: data, code and checkpoints are released.
- **Good at:** Most transparent small reasoner; trained on open Dolma 3/Dolci data.
- **Weak at:** Less specialised for maths than the dedicated recipes.
- **What people say:** Users who ran it in LM Studio report that its thinking output can wander off-topic. Its fully open release is the main point discussed, and one team fine-tuned it on an ethics dataset.
- **Links:** [Hugging Face](https://huggingface.co/allenai/Olmo-3-7B-Think)
- **Family** (as declared on Hugging Face): fine-tuned from [allenai/Olmo-3-7B-Think-DPO](https://huggingface.co/allenai/Olmo-3-7B-Think-DPO)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46003372) · [2](https://news.ycombinator.com/item?id=46569210)
- **Popularity:** 112 Hugging Face likes · 79,590 recent downloads · licence on record: apache-2.0

### Olmo-3.1-32B-Think (Q4_K_M)

**neural-model** · by Allen Institute for AI · 32B params · needs about 21 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-12 · active

- **What it does:** Fully open 32B thinking model with open data and training recipe; Q4_K_M GGUF is 19.5 GB.
- **Good at:** Transparent reasoning model for research and math.
- **Weak at:** Behind Qwen3.5-class models on practical coding.
- **What people say:** One thread asks why the chat template omits the opening thinking tag when earlier assistant turns are included, and a maintainer reply says the behaviour is intentional.
- **Links:** [Hugging Face](https://huggingface.co/allenai/Olmo-3.1-32B-Think)
- **Family** (as declared on Hugging Face): fine-tuned from [allenai/Olmo-3-32B-Think-DPO](https://huggingface.co/allenai/Olmo-3-32B-Think-DPO)
- **Discussion:** [1](https://huggingface.co/allenai/Olmo-3.1-32B-Think/discussions/3)
- **Popularity:** 124 Hugging Face likes · 8,043 recent downloads · licence on record: apache-2.0

### OpenMath-Nemotron (1.5B, 7B, 14B)

**neural-model** · by NVIDIA · 1.5B / 7.6B / 14.8B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: CC-BY-4.0 · released 2025-04 · maintained

- **What it does:** Qwen2.5-Math fine-tunes trained on NVIDIA's OpenMathReasoning set, with chain-of-thought and tool-integrated (Python) modes; a 14B Kaggle variant was built for the AIMO competition.
- **Good at:** Competition maths with optional code execution; permissive licence.
- **Weak at:** Maths only; long outputs; superseded by the OpenReasoning-Nemotron line for new work.
- **Research note (no link, unverified):** The Kaggle 14B variant is mentioned in AIMO write-ups.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/OpenMath-Nemotron-7B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-Math-7B](https://huggingface.co/Qwen/Qwen2.5-Math-7B)
- **Popularity:** 15 Hugging Face likes · 1,180 recent downloads · licence on record: cc-by-4.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Please note that these models have not been instruction tuned on general data and thus might not provide good answers outside of math domain.” [source](https://huggingface.co/nvidia/OpenMath-Nemotron-7B)

### OpenMath-Nemotron-32B (Q4_K_M)

**neural-model** · by NVIDIA · 32B params · needs about 21.5 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: CC-BY-4.0 · released 2025-04 · active

- **What it does:** Math-specialist 32B tuned on OpenMathReasoning; Q4_K_M GGUF is 19.9 GB.
- **Good at:** Competition-style math problem solving with CoT, tool or GenSelect modes.
- **Weak at:** Math only; weak outside that domain.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/OpenMath-Nemotron-32B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-32B](https://huggingface.co/Qwen/Qwen2.5-32B)
- **Popularity:** 32 Hugging Face likes · 749 recent downloads · licence on record: cc-by-4.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Please note that these models have not been instruction tuned on general data and thus might not provide good answers outside of math domain.” [source](https://huggingface.co/nvidia/OpenMath-Nemotron-32B)

### OpenReasoning-Nemotron (1.5B, 7B, 14B)

**neural-model** · by NVIDIA · 1.5B / 7B / 14B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: CC-BY-4.0 · released 2025-07 · maintained

- **What it does:** Qwen2.5 models distilled with supervised fine-tuning only from DeepSeek-R1-0528 traces for maths, code and science; up to 64K output tokens.
- **Good at:** Clear open licence with commercial use; three sizes that fit from phones to 12 GB GPUs.
- **Weak at:** SFT-only (no RL), so it follows the teacher's style; the 32B sibling is out of scope.
- **What people say:** NVIDIA confirmed on HF that these are SFT-only; others asked for the 5M-sample training set (promised).
- **Links:** [Hugging Face](https://huggingface.co/nvidia/OpenReasoning-Nemotron-7B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-7B](https://huggingface.co/Qwen/Qwen2.5-7B)
- **Discussion:** [1](https://huggingface.co/nvidia/OpenReasoning-Nemotron-7B/discussions/3) · [2](https://huggingface.co/nvidia/OpenReasoning-Nemotron-7B/discussions/2)
- **Popularity:** 50 Hugging Face likes · 1,012 recent downloads · licence on record: cc-by-4.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44687808) · [2](https://news.ycombinator.com/item?id=44641826)

### Phi-4-mini-reasoning

**neural-model** · by Microsoft · 3.8B params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: MIT · released 2025-04 · maintained

- **What it does:** 3.8B model trained on synthetic reasoning-dense data and fine-tuned specifically for maths, with 128K context.
- **Good at:** Cleanly licensed maths specialist that fits on a phone-class device.
- **Weak at:** Math-focused only; unusual tokenizer without think tokens, which confuses some tools.
- **What people say:** HF threads: users ask why the tokenizer has no &lt;think> tokens unlike Phi-4-reasoning, and ask for recommended sampling settings. Quantized GGUF and MLX builds are popular.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/Phi-4-mini-reasoning)
- **Discussion:** [1](https://huggingface.co/microsoft/Phi-4-mini-reasoning/discussions/2) · [2](https://huggingface.co/microsoft/Phi-4-mini-reasoning/discussions/1)
- **Popularity:** 249 Hugging Face likes · 91,923 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “Phi-4-mini-reasoning is a lightweight open model built upon synthetic data with a focus on high-quality, reasoning dense data further finetuned for more advanced math reasoning capabilities.” [source](https://huggingface.co/microsoft/Phi-4-mini-reasoning)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Phi-4-mini-reasoning is designed for multi-step, logic-intensive mathematical problem-solving tasks under memory/compute constrained environments and latency bound scenarios.” “Some of the use cases include formal proof generation, symbolic computation, advanced word problems, and a wide range of mathematical reasoning scenarios.” “Phi-4-mini-reasoning balances reasoning ability with efficiency, making it potentially suitable for educational applications, embedded tutoring, and lightweight deployment on edge or mobile systems.” [source](https://huggingface.co/microsoft/Phi-4-mini-reasoning)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “However, it is still fundamentally limited by its size for certain tasks.” [source](https://huggingface.co/microsoft/Phi-4-mini-reasoning)

### Phi-4-reasoning (14B)

**neural-model** · by Microsoft · 14.7B params · needs about 10 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: MIT · released 2025-04 · maintained

- **What it does:** 14B reasoning model; a 4-bit build is about 9 GB.
- **Good at:** Wider maths and science reasoning than the mini model while still fitting 12 GB.
- **Weak at:** Slow on small GPUs; older than Qwen3.5.
- **What people say:** In one agent-style test, GPT-OSS 20B handled an ill-posed prompt better than Phi-4 Reasoning 14B. Default Ollama settings with temperature at 0 caused bad behaviour until the sampling was changed, and the phi4 reasoning build was reported to write buggy code in one test.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/Phi-4-reasoning)
- **Family** (as declared on Hugging Face): fine-tuned from [microsoft/phi-4](https://huggingface.co/microsoft/phi-4); others here built on it: [Phi-4-reasoning-vision (15B)](../vision/small-vision-language-models-image-chat.md#phi-4-reasoning-vision-15b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44834571) · [2](https://news.ycombinator.com/item?id=44392540) · [3](https://news.ycombinator.com/item?id=43859587) · [4](https://news.ycombinator.com/item?id=44238042)
- **Popularity:** 230 Hugging Face likes · 20,419 recent downloads · licence on record: mit

### QED-Nano

**neural-model** · by lm-provers (community) · 4B params · needs about 9.6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: apache-2.0 · released 2026-02 · active

- **What it does:** A 4B model post-trained to write natural-language mathematical proofs. It is built on Qwen3-4B-Thinking-2507 and its page describes an agent scaffold for longer inference.
- **Good at:** Writing olympiad-style proofs in English at a small size.
- **Weak at:** Aimed at proof writing rather than short numeric answers. The page says the scaffold matters for its best results.
- **What people say:** Users ask whether the model can write Lean 4 formal proofs or use tools, and the maintainers reply that it was trained only for natural-language proofs with no tool-calling fine-tune. One thread asks about training costs, which the maintainers answered by adding figures to the model card.
- **Links:** [Hugging Face](https://huggingface.co/lm-provers/QED-Nano)
- **Discussion:** [1](https://huggingface.co/lm-provers/QED-Nano/discussions/2) · [2](https://huggingface.co/lm-provers/QED-Nano/discussions/1)

### Qwen2.5-Math-PRM-7B

**neural-model** · by Qwen (Alibaba) · 7.6B params · needs about 5.5 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Qwen licence (other; read terms) · released 2025-01 · maintained

- **What it does:** Process reward model that scores each step of a maths solution, used to pick better samples or train reasoners.
- **Good at:** Step-level verification rather than whole-answer checking.
- **Weak at:** Needs a separate generator; Qwen2.5-Math format.
- **Research note (no link, unverified):** Large download count (hundreds of thousands) shows it is a common building block.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen2.5-Math-PRM-7B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-Math-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-Math-7B-Instruct)
- **Popularity:** 90 Hugging Face likes · 694,904 recent downloads · licence on record: other

### Qwen3-30B-A3B-Thinking-2507 (Q4_K_M)

**neural-model** · by Qwen (Alibaba) · 30B (3B active) params · needs about 20 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-07 · maintained

- **What it does:** Thinking-only MoE; Q4_K_M GGUF is 18.6 GB.
- **Good at:** Fast chain-of-thought reasoning thanks to 3B active parameters.
- **Weak at:** Always thinks, so short answers cost extra tokens.
- **What people say:** A DeepSpeed ZeRO-3 training run hangs at the first step with this MoE model, and one user reports it was solved with a code snippet. With vLLM 0.10.0, reasoning text appears in the content field instead of reasoning_content. One thread reports the model breaks into repeated output after it admits an error in a conversation, and another asks for a hybrid version.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507)
- **Discussion:** [1](https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507/discussions/9) · [2](https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507/discussions/2) · [3](https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507/discussions/7) · [4](https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507/discussions/8)
- **Popularity:** 382 Hugging Face likes · 66,439 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49165158) · [2](https://news.ycombinator.com/item?id=44815442) · [3](https://news.ycombinator.com/item?id=44735733)

### Qwen3-4B-Thinking-2507

**neural-model** · by Qwen (Alibaba) · 4.0B params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: Apache-2.0 · released 2025-08 · maintained

- **What it does:** Thinking-only update of Qwen3-4B with deeper reasoning in logic, maths, science and coding.
- **Good at:** Strong reasoning in 3 GB; the basis for several RL recipes such as Polaris.
- **Weak at:** Superseded by Qwen3.5-4B; verbose.
- **What people say:** Recommended as a local option alongside a cloud CLI with a free tier. The 2507 update is said to have surpassed the older 14B Qwen, though slow reasoning is a trade-off when quick answers are wanted.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507)
- **Family** (as declared on Hugging Face): others here built on it: [Hebrew Math Tutor](../long-tail-domains/tutoring-and-question-generation.md#hebrew-math-tutor), [MedPsy-4B and MedPsy-1.7B](../mid-size-single-job-llms/medical-llms.md#medpsy-4b-and-medpsy-17b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45178495) · [2](https://news.ycombinator.com/item?id=44865355)
- **Popularity:** 625 Hugging Face likes · 183,807 recent downloads · licence on record: apache-2.0

### Qwen3.5-4B (thinking)

**neural-model** · by Qwen (Alibaba) · 4.7B params · needs about 3.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** Smaller sibling with the same thinking mode; Q4 is about 2.7 GB. Also available at 2B and 0.8B.
- **Good at:** Fits almost any laptop or 4-6 GB GPU while keeping step-by-step reasoning.
- **Weak at:** Long thinking traces slow it down; less reliable on olympiad-level problems than the 9B.
- **What people say:** Very widely downloaded (millions); a thread on the 9B repo benchmarks the 0.8B-9B ladder on an Intel Iris Xe laptop.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3.5-4B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3.5-4B-Base](https://huggingface.co/Qwen/Qwen3.5-4B-Base); others here built on it: [Qwen3.5-4B-SFT-decompiler-O0 (community fine-tune)](../security-ops/neural-decompilation.md#qwen35-4b-sft-decompiler-o0-community-fine-tune), [EnAmouur Qwen3.5-4B BetterNote v1 (French meeting notes)](../documents-text/summarization.md#enamouur-qwen35-4b-betternote-v1-french-meeting-notes), [qwen3.5-4b-memory-v2 (ZeroMem)](../agents-safety/memory-extraction-and-query-expansion.md#qwen35-4b-memory-v2-zeromem), [chart2table-qwen3.5-4b-v1](../documents-text/chart-and-figure-to-data-table.md#chart2table-qwen35-4b-v1), [Transliteration 2.0 (UnimeType)](../documents-text/transliteration-romanisation-and-diacritic-restoration.md#transliteration-20-unimetype), [DR-Tulu2-4B](../agents-safety/memory-extraction-and-query-expansion.md#dr-tulu2-4b) and 15 more
- **Discussion:** [1](https://huggingface.co/Qwen/Qwen3.5-9B/discussions/78)
- **Popularity:** 1,276 Hugging Face likes · 3,014,678 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50501942)

### Qwen3.5-9B (thinking)

**neural-model** · by Qwen (Alibaba) · 9.7B params · needs about 7 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** General multimodal model with a thinking mode; the strongest all-round small model many people simply use for maths too. Q4 GGUF is under 6 GB.
- **Good at:** Long step-by-step reasoning plus tool calling in 6-8 GB; a base for many specialist tunes.
- **Weak at:** Thinking can run very long; 4-bit quantization can break the end-of-thinking behaviour; code and maths want different sampling settings.
- **What people say:** An HF thread claims standard 4-bit breaks thinking closure and that even 16-bit needs two incompatible presence-penalty profiles for code and for maths. Others report MTP speculative decoding nearly doubling throughput and give iGPU laptop benchmarks.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3.5-9B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3.5-9B-Base](https://huggingface.co/Qwen/Qwen3.5-9B-Base); others here built on it: [scadcoder-qwen3.5-9b](../long-tail-domains/text-to-cad.md#scadcoder-qwen35-9b), [Estragon-9B](../mid-size-single-job-llms/engine-verified-language-coders.md#estragon-9b), [CaptchaKraken v1.2](../security-ops/captcha-and-visual-challenge-solving-threat-model-beside-bot-defence.md#captchakraken-v12), [Clairic-flash](../documents-text/receipt-and-invoice-extraction-to-json.md#clairic-flash), [Cloudflare Clef Flash (9B)](../agents-safety/decision-pick-one-of-n-encoders.md#cloudflare-clef-flash-9b), [Lumine 2](../robotics-games-simulation/game-playing-and-npc-agents.md#lumine-2) and 10 more
- **Discussion:** [1](https://huggingface.co/Qwen/Qwen3.5-9B/discussions/80) · [2](https://huggingface.co/Qwen/Qwen3.5-9B/discussions/77) · [3](https://huggingface.co/Qwen/Qwen3.5-9B/discussions/78)
- **Popularity:** 2,390 Hugging Face likes · 5,354,462 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50604696) · [2](https://news.ycombinator.com/item?id=50514378) · [3](https://news.ycombinator.com/item?id=50493666) · [4](https://news.ycombinator.com/item?id=50443570)

### rStar2-Agent 14B

**neural-model** · by Microsoft Research (weights by community reproducers) · 14.8B params · needs about 9.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2025-08 · active

- **What it does:** 14B model trained with agentic RL to write and run Python while reasoning about maths; the HF repo is a reproduction release, not an official Microsoft upload.
- **Good at:** Tool-using maths reasoning; shorter chains than plain thinking models.
- **Weak at:** Needs a Python sandbox in the loop; unofficial weights; little tooling.
- **Research note (no link, unverified):** Few likes and almost no discussion; treat as a research artefact.
- **Links:** [Hugging Face](https://huggingface.co/rstar2-reproduce/rStar2-Agent-14B) · [Paper](https://arxiv.org/abs/2508.20722)
- **Popularity:** 28 Hugging Face likes · 58 recent downloads · licence on record: mit

### Skywork-OR1-32B (Q4_K_M)

**neural-model** · by Skywork (Kunlun) · 32B params · needs about 21.5 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: see model card · released 2025-05 · maintained

- **What it does:** RL-trained 32B reasoner for math and code; Q4_K_M GGUF is 19.9 GB.
- **Good at:** Math and code reasoning.
- **Weak at:** Long outputs; older RL recipe.
- **What people say:** One commenter calls the vendor's claimed math and coding results impressive, if true, and notes that the data selection and training code were released in full.
- **Links:** [Hugging Face](https://huggingface.co/Skywork/Skywork-OR1-32B)
- **Family** (as declared on Hugging Face): fine-tuned from [DeepSeek-R1-Distill-Qwen-32B (Q4_K_M)](../mid-size-single-job-llms/small-math-reasoners.md#deepseek-r1-distill-qwen-32b-q4_k_m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43673908)
- **Popularity:** 22 Hugging Face likes · 193 recent downloads
- **How it works, from the project's page** (picked by a model, not rewritten): “The Skywork-OR1 (Open Reasoner 1) model series consists of powerful math and code reasoning models trained using large-scale rule-based reinforcement learning with carefully designed datasets and training recipes.” [source](https://huggingface.co/Skywork/Skywork-OR1-32B)

### SymPy

**library** · by community · memory need unknown · runs on cpu, browser · licence: BSD-3-Clause · released 2010-04 · active

- **What it does:** Pure-Python computer algebra: exact symbolic solving, calculus, linear algebra and equation manipulation.
- **Good at:** Exact answers, no hallucination; the standard tool a math model should call instead of doing arithmetic itself.
- **Weak at:** Cannot read word problems or choose a strategy.
- **What people say:** Cited by users as the cure for small-model arithmetic errors (requests for tool-integrated reasoning in the DeepScaleR threads).
- **Links:** [Repo](https://github.com/sympy/sympy)
- **Discussion:** [1](https://huggingface.co/agentica-org/DeepScaleR-1.5B-Preview/discussions/19)
- **Popularity:** 15,161 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9290172) · [2](https://news.ycombinator.com/item?id=9274606) · [3](https://news.ycombinator.com/item?id=973108)

### Z3 SMT solver

**classical-method** · by Microsoft Research · memory need unknown · runs on cpu · licence: MIT · released 2015-03 · active

- **What it does:** Satisfiability-modulo-theories solver that proves or refutes arithmetic, logic and constraint statements.
- **Good at:** Decisive on integer/real arithmetic and discrete puzzles.
- **Weak at:** Needs the problem formalised first; undecidable cases time out.
- **Research note (no link, unverified):** Commonly paired with LLMs that translate a word problem into constraints.
- **Links:** [Repo](https://github.com/Z3Prover/z3)
- **Popularity:** 13,038 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45900845) · [2](https://news.ycombinator.com/item?id=46298421) · [3](https://news.ycombinator.com/item?id=48750009)

### DeepSeek-R1-Distill-Qwen-32B (Q4_K_M)

**neural-model** · by DeepSeek · 32B params · needs about 21.5 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: MIT · released 2025-01 · superseded

- **What it does:** Qwen2.5-32B distilled from R1 reasoning traces; Q4_K_M GGUF is 19.9 GB.
- **Good at:** Math and reasoning at 24 GB.
- **Weak at:** Verbose reasoning; older than 2026 models.
- **What people say:** One commenter found the responses of a Gemma 3 27B build better than those from this distill, and its image recognition stronger than expected. Another says the distilled 32B version is good enough to run on older GPUs with most of the performance.
- **Links:** [Hugging Face](https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-32B)
- **Family** (as declared on Hugging Face): others here built on it: [Skywork-OR1-32B (Q4_K_M)](../mid-size-single-job-llms/small-math-reasoners.md#skywork-or1-32b-q4_k_m), [StepFun-Prover-Preview-32B (Q4_K_M)](../mid-size-single-job-llms/theorem-proving-lean-4.md#stepfun-prover-preview-32b-q4_k_m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43743810) · [2](https://news.ycombinator.com/item?id=43539939)
- **Popularity:** 1,651 Hugging Face likes · 590,087 recent downloads · licence on record: mit

### Fathom-R1-14B

**neural-model** · by Fractal AI Research · 14.8B params · needs about 10 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: MIT · released 2025-05 · stale

- **What it does:** R1-Distill-14B tuned for competition maths under a 16K context, advertised as a very low-cost training recipe.
- **Good at:** Maths-focused 14B that fits 12 GB at 4-bit.
- **Weak at:** Short context by design; older.
- **Research note (no link, unverified):** Over 280 likes.
- **Links:** [Hugging Face](https://huggingface.co/FractalAIResearch/Fathom-R1-14B)
- **Family** (as declared on Hugging Face): fine-tuned from [DeepSeek-R1-Distill-Qwen-14B](../general-purpose-local-llms/general-purpose-small-chat-and-reasoning-llms-1-14b.md#deepseek-r1-distill-qwen-14b)
- **Popularity:** 284 Hugging Face likes · 125 recent downloads · licence on record: mit

### Light-R1-14B-DS

**neural-model** · by Qihoo 360 · 14.8B params · needs about 9.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-03 · stale

- **What it does:** DeepSeek-R1-Distill-Qwen-14B further trained with a curriculum of SFT, DPO and RL on maths; released with data and code.
- **Good at:** Competition maths at 14B on a single 16 GB card at 4-bit.
- **Weak at:** Maths-specific; long reasoning chains; ageing.
- **Research note (no link, unverified):** Liked on HF (dozens of likes).
- **Links:** [Hugging Face](https://huggingface.co/qihoo360/Light-R1-14B-DS)
- **Family** (as declared on Hugging Face): fine-tuned from [DeepSeek-R1-Distill-Qwen-14B](../general-purpose-local-llms/general-purpose-small-chat-and-reasoning-llms-1-14b.md#deepseek-r1-distill-qwen-14b)
- **Popularity:** 37 Hugging Face likes · 77 recent downloads · licence on record: apache-2.0

### Mathstral-7B and DeepSeekMath-7B

**neural-model** · by Mistral AI / DeepSeek · 7B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 (Mathstral) / DeepSeek licence (DeepSeekMath) · released 2024-02 · superseded

- **What it does:** First-generation open 7B maths models (DeepSeekMath Feb 2024, Mathstral July 2024).
- **Good at:** Historic baselines still found in older tutorials.
- **Weak at:** Outclassed by current reasoning-trained models.
- **Research note (no link, unverified):** Still widely mirrored as GGUF.
- **Links:** [Hugging Face](https://huggingface.co/mistralai/Mathstral-7B-v0.1)
- **Popularity:** 245 Hugging Face likes · 2,115 recent downloads · licence on record: apache-2.0

### MiMo-7B-RL

**neural-model** · by Xiaomi · 7.8B params · needs about 5.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2025-04 · stale

- **What it does:** 7B model trained from scratch for reasoning with RL on maths and code.
- **Good at:** MIT-licensed from-scratch reasoning base.
- **Weak at:** Older; superseded by newer 4-9B models.
- **What people say:** One commenter reports that MiMo-7B-RL answers a simple prompt mostly in English rather than Chinese, so calls it English-first. Others mention GGUF builds for Ollama and LM Studio, and one notes that an unofficial demo kept generating the user's turns.
- **Links:** [Hugging Face](https://huggingface.co/XiaomiMiMo/MiMo-7B-RL)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43854613) · [2](https://news.ycombinator.com/item?id=43848182) · [3](https://news.ycombinator.com/item?id=43843428)
- **Popularity:** 282 Hugging Face likes · 27,506 recent downloads · licence on record: mit

### Polaris-4B-Preview

**neural-model** · by POLARIS Project · 4.0B params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: Apache-2.0 · released 2025-06 · stale

- **What it does:** Qwen3-4B post-trained with a scaled reinforcement-learning recipe aimed at advanced maths reasoning.
- **Good at:** Open recipe for training your own small reasoner.
- **Weak at:** Preview release; overtaken by Qwen3.5.
- **Research note (no link, unverified):** Over 140 likes.
- **Links:** [Hugging Face](https://huggingface.co/POLARIS-Project/Polaris-4B-Preview) · [Repo](https://github.com/ChenxinAn-fdu/POLARIS)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-4B](../general-purpose-local-llms/general-purpose-small-chat-and-reasoning-llms-1-14b.md#qwen3-4b)
- **Popularity:** 698 GitHub stars · 142 Hugging Face likes · 143 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Polaris is an open-source post-training method that uses reinforcement learning (RL) scaling to refine and enhance models with advanced reasoning abilities.” [source](https://huggingface.co/POLARIS-Project/Polaris-4B-Preview)

### Qwen2.5-Math 1.5B Instruct

**neural-model** · by Qwen (Alibaba) · 1.5B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: Apache-2.0 · released 2024-09 · superseded

- **What it does:** Maths-only 1.5B model with chain-of-thought and tool-integrated reasoning (it can call Python).
- **Good at:** Tool-integrated reasoning avoids arithmetic slips.
- **Weak at:** Superseded by the reasoning-trained small models above.
- **What people say:** A DeepScaleR user asked for TIR 'like Qwen2.5-Math-Instruct' because it avoids arithmetic errors.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen2.5-Math-1.5B-Instruct)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-Math-1.5B](https://huggingface.co/Qwen/Qwen2.5-Math-1.5B); others here built on it: [Skywork-o1-Open-PRM (1.5B, 7B)](../agents-safety/judges-and-reward-models.md#skywork-o1-open-prm-15b-7b)
- **Discussion:** [1](https://huggingface.co/agentica-org/DeepScaleR-1.5B-Preview/discussions/19)
- **Popularity:** 59 Hugging Face likes · 171,373 recent downloads · licence on record: apache-2.0

### QwQ-32B (Q4_K_M)

**neural-model** · by Qwen (Alibaba) · 32B params · needs about 21.5 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-03 · superseded

- **What it does:** RL-trained 32B reasoning model; Q4_K_M is about 20 GB.
- **Good at:** Long chain-of-thought math and logic.
- **Weak at:** Very long outputs; superseded by Qwen3 and Qwen3.5 thinking modes.
- **What people say:** Commenters describe it as prone to endless reasoning loops, which one says took a lot of tweaking to curb. Another was surprised by how well its thinking phase kept it on track when role-playing an assigned persona.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/QwQ-32B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-32B](https://huggingface.co/Qwen/Qwen2.5-32B)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49204374) · [2](https://news.ycombinator.com/item?id=44837088)
- **Popularity:** 2,919 Hugging Face likes · 30,089 recent downloads · licence on record: apache-2.0

### Skywork-OR1 (Math-7B, 7B)

**neural-model** · by Skywork (Kunlun) · 7.6B params · needs about 5.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, apple · licence: unconfirmed (card metadata empty; check the repo) · released 2025-05 · stale

- **What it does:** RL-trained reasoning models from DeepSeek-R1-Distill-Qwen, aimed at maths and code, with open training data and code.
- **Good at:** Maths and code reasoning at 7B with an open RL recipe.
- **Weak at:** Licence not stated in metadata; long outputs; overtaken by Qwen3 thinking models.
- **What people say:** A user posted an M1 Max test on the card; otherwise sparse discussion.
- **Links:** [Hugging Face](https://huggingface.co/Skywork/Skywork-OR1-7B)
- **Family** (as declared on Hugging Face): fine-tuned from [DeepSeek-R1-Distill-Qwen-7B](../general-purpose-local-llms/general-purpose-small-chat-and-reasoning-llms-1-14b.md#deepseek-r1-distill-qwen-7b)
- **Discussion:** [1](https://huggingface.co/Skywork/Skywork-OR1-7B/discussions/1)
- **Popularity:** 14 Hugging Face likes · 2,111 recent downloads
- **How it works, from the project's page** (picked by a model, not rewritten): “The Skywork-OR1 (Open Reasoner 1) model series consists of powerful math and code reasoning models trained using large-scale rule-based reinforcement learning with carefully designed datasets and training recipes.” [source](https://huggingface.co/Skywork/Skywork-OR1-7B)

## Where to watch

- Qwen, NVIDIA, Microsoft, Agentica and Allen AI orgs on Hugging Face
- Unsloth GGUF repos for template fixes
- r/LocalLLaMA
- MathArena (for discovering models; scores not copied here)
