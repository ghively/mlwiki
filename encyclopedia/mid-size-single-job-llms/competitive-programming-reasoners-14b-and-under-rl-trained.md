# Competitive-programming reasoners (14B and under, RL-trained)

*Family: [Mid-size single-job LLMs](README.md) · 17 entries · maturity: moving-fast · researched 2026-12-02*

Reasoning models tuned with reinforcement learning on code problems with test cases, so they think at length before writing a solution to a contest-style algorithm problem.

**Uses:** Solve LeetCode or Codeforces-style problems locally; Practice algorithm contests with a private model; Generate and sanity-check hard algorithm code before putting it in a project; Study RL-for-code recipes with open data

## State of play

In 2025 the field settled on reinforcement learning from test-case pass/fail rewards on top of a distilled reasoning model: DeepCoder-14B, AceReason-Nemotron, Skywork-OR1, Klear-Reasoner, MiMo-7B-RL, Seed-Coder-8B-Reasoning and Nemotron-Cascade all use some variant of GRPO. Tiny models (VibeThinker-1.5B and the June 2026 VibeThinker-3B) claim to compete far above their size on contest problems. Practitioners repeatedly say these models are for contest-style puzzles, think for a very long time (tens of thousands of tokens), and do not replace a general coder model for real projects or agentic editing. Several (OlympicCoder, OpenCodeReasoning) are distillation-only, not RL, and appear here as the contrast. The open problems are token cost of the thinking, python-only training, and no tool use.

## What's still missing

No small RL-trained model that also handles tool use or agentic editing; most training data is Python or C++ contest style; the thinking length makes them slow on consumer GPUs.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AceReason-Nemotron (1.0 7B and 14B, 1.1 7B)](#acereason-nemotron-10-7b-and-14b-11-7b) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, apple | NVIDIA Open Model License (non-Apache; read terms) | maintained |
| [DeepCoder-1.5B-Preview](#deepcoder-15b-preview) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple, amd, phone | MIT | maintained |
| [DeepCoder-14B-Preview](#deepcoder-14b-preview) | neural-model | 9 GB | ≤16 GB | cpu, nvidia, apple, amd | MIT | maintained |
| [Klear-Reasoner-8B](#klear-reasoner-8b) | neural-model | 6 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [MiMo-7B-RL (and RL-0530)](#mimo-7b-rl-and-rl-0530) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [Nemotron-Cascade (8B and 14B Thinking)](#nemotron-cascade-8b-and-14b-thinking) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, apple | NVIDIA Open Model License | active |
| [OlympicCoder-32B (Q4_K_M)](#olympiccoder-32b-q4_k_m) | neural-model | 21.5 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | maintained |
| [OlympicCoder-7B](#olympiccoder-7b) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [Open-R1 and rllm training libraries](#open-r1-and-rllm-training-libraries) | library | ? | ? | nvidia | Apache-2.0 | maintained |
| [OpenCodeReasoning-Nemotron (7B and 14B)](#opencodereasoning-nemotron-7b-and-14b) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [OpenCodeReasoning-Nemotron-1.1-32B (Q4_K_M)](#opencodereasoning-nemotron-11-32b-q4_k_m) | neural-model | 21.5 GB | 32 GB class | nvidia, apple, amd, cpu | see model card | maintained |
| [Phi-4-reasoning-plus](#phi-4-reasoning-plus) | neural-model | 9 GB | ≤16 GB | cpu, nvidia, apple, amd | MIT | maintained |
| [Seed-Coder-8B-Reasoning](#seed-coder-8b-reasoning) | neural-model | 6 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [VibeThinker-1.5B](#vibethinker-15b) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple, amd, phone | MIT | maintained |
| [VibeThinker-3B](#vibethinker-3b) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple, phone | MIT | active |
| [AlphaCodium flow](#alphacodium-flow) | library | ? | ? | cpu | AGPL-3.0 | stale |
| [Skywork-OR1-7B](#skywork-or1-7b) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 (repo; the HF card sets none) | stale |

## Entries

### AceReason-Nemotron (1.0 7B and 14B, 1.1 7B)

**neural-model** · by NVIDIA · 7B / 14B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: NVIDIA Open Model License (non-Apache; read terms) · released 2025-05 · maintained

- **What it does:** Math and code reasoning models trained with SFT and then RL, first on math and then on code; version 1.1 builds RL on a stronger SFT base.
- **Good at:** Contest-style code and maths with the RL data recipe documented in a technical report.
- **Weak at:** Custom licence; the code RL data was not initially released.
- **What people say:** On the HF repo a user asked NVIDIA to open-source the code training data and the hard maths subset.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/AceReason-Nemotron-1.1-7B) · [Paper](https://arxiv.org/abs/2506.13284)
- **Discussion:** [1](https://huggingface.co/nvidia/AceReason-Nemotron-14B/discussions/2)
- **Popularity:** 59 Hugging Face likes · 2,784 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44081840)

### DeepCoder-1.5B-Preview

**neural-model** · by Agentica / Together AI · 1.5B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple, amd, phone · licence: MIT · released 2025-04 · maintained

- **What it does:** The same RL recipe as the 14B applied to a 1.5B distilled base, so contest-style reasoning runs on CPU or a phone.
- **Good at:** Small enough for any hardware.
- **Weak at:** Quality drops sharply with size on harder problems.
- **Links:** [Hugging Face](https://huggingface.co/agentica-org/DeepCoder-1.5B-Preview) · [Repo](https://github.com/agentica-project/rllm)
- **Family** (as declared on Hugging Face): fine-tuned from [deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B](https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B)
- **Popularity:** 419 GitHub stars · 76 Hugging Face likes · 337 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “DeepCoder-1.5B-Preview is a code reasoning LLM fine-tuned from DeepSeek-R1-Distilled-Qwen-1.5B using distributed reinforcement learning (RL) to scale up to long context lengths.” [source](https://huggingface.co/agentica-org/DeepCoder-1.5B-Preview)
- **Discussions that name it:** [1](https://github.com/agentica-project/rllm/issues/3)

### DeepCoder-14B-Preview

**neural-model** · by Agentica / Together AI · 14B params · needs about 9 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: MIT · released 2025-04 · maintained

- **What it does:** A DeepSeek-R1-Distill-Qwen-14B further trained with distributed RL (GRPO+ with long-context scaling) on about 24K verified coding problems; weights, data and the rllm training code are open.
- **Good at:** Contest-style Python problems at a size that fits a 16 GB card at 4-bit.
- **Weak at:** Overthinks simple requests; one tester asked it to write a short regex script and watched it loop for minutes.
- **What people say:** On Hacker News one user with 16 GB VRAM got a solid Delphi method in Q4 but not fully correct; another thought it far from useful after a simple regex task. HF users ask what sampling to use; the answer was temperature 0.6, top_p 0.95 and long max tokens.
- **Links:** [Hugging Face](https://huggingface.co/agentica-org/DeepCoder-14B-Preview) · [Repo](https://github.com/agentica-project/rllm)
- **Family** (as declared on Hugging Face): fine-tuned from [DeepSeek-R1-Distill-Qwen-14B](../general-purpose-local-llms/general-purpose-small-chat-and-reasoning-llms-1-14b.md#deepseek-r1-distill-qwen-14b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43629058) · [2](https://huggingface.co/agentica-org/DeepCoder-14B-Preview/discussions/1)
- **Popularity:** 419 GitHub stars · 683 Hugging Face likes · 1,054 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “DeepCoder-14B-Preview is a code reasoning LLM fine-tuned from DeepSeek-R1-Distilled-Qwen-14B using distributed reinforcement learning (RL) to scale up to long context lengths.” [source](https://huggingface.co/agentica-org/DeepCoder-14B-Preview)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43642838) · [2](https://news.ycombinator.com/item?id=43638019) · [3](https://news.ycombinator.com/item?id=43634994) · [4](https://news.ycombinator.com/item?id=43629800) · [5](https://news.ycombinator.com/item?id=43626622) · [6](https://github.com/agentica-project/rllm/issues/3)

### Klear-Reasoner-8B

**neural-model** · by Kuaishou Kwai-Klear · 8B params · needs about 6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-08 · maintained

- **What it does:** A Qwen3-8B based long-reasoning model trained with GPPO, which keeps gradients from clipped tokens, on about 30K maths and 15K code problems with open data.
- **Good at:** Reproducible open RL recipe for maths and code.
- **Weak at:** Little independent feedback.
- **What people say:** One thread asks whether the reported scores assume a long inference budget with YaRN, since the config.json has no rope_scaling entry. The authors reply that RoPE is set at inference time and point to the repository's evaluation scripts.
- **Links:** [Hugging Face](https://huggingface.co/Kwai-Klear/Klear-Reasoner-8B) · [Paper](https://arxiv.org/pdf/2508.07629)
- **Family** (as declared on Hugging Face): fine-tuned from [Kwai-Klear/Klear-Reasoner-8B-SFT](https://huggingface.co/Kwai-Klear/Klear-Reasoner-8B-SFT)
- **Discussion:** [1](https://huggingface.co/Kwai-Klear/Klear-Reasoner-8B/discussions/2)
- **Popularity:** 19 Hugging Face likes · 88 recent downloads · licence on record: apache-2.0

### MiMo-7B-RL (and RL-0530)

**neural-model** · by Xiaomi · 7B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2025-04 · maintained

- **What it does:** A 7B model pretrained for reasoning and then post-trained with RL on maths and code; the 0530 refresh scales SFT data and the RL window.
- **Good at:** Strong small-size maths and contest code.
- **Weak at:** Long thinking; HF repo mainly carries evaluation tables.
- **What people say:** Heavily downloaded; the GitHub issues seen are about Xiaomi's hosted token plan and an easy-data filter question rather than the open weights.
- **Links:** [Hugging Face](https://huggingface.co/XiaomiMiMo/MiMo-7B-RL) · [Repo](https://github.com/XiaomiMiMo/MiMo)
- **Discussion:** [1](https://github.com/XiaomiMiMo/MiMo/issues/12)
- **Popularity:** 2,416 GitHub stars · 282 Hugging Face likes · 27,506 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43854613) · [2](https://news.ycombinator.com/item?id=43843428) · [3](https://news.ycombinator.com/item?id=43844471) · [4](https://news.ycombinator.com/item?id=43848182)

### Nemotron-Cascade (8B and 14B Thinking)

**neural-model** · by NVIDIA · 8B / 14B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: NVIDIA Open Model License · released 2025-12 · active

- **What it does:** Qwen3 base models post-trained with sequential domain-wise RL (Cascade RL), including a code stage; the card notes RL for alignment boosts reasoning.
- **Good at:** General reasoning plus contest code in a single model.
- **Weak at:** Custom licence; a general model, not a pure contest specialist.
- **What people say:** Users question the benchmark chart on the model card, saying it compares against different models. One thread reports that its LiveCodeBench reproduction falls well short of the reported score and asks for the exact evaluation setup.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/Nemotron-Cascade-14B-Thinking) · [Paper](https://arxiv.org/abs/2512.13607)
- **Discussion:** [1](https://huggingface.co/nvidia/Nemotron-Cascade-14B-Thinking/discussions/1) · [2](https://huggingface.co/nvidia/Nemotron-Cascade-14B-Thinking/discussions/2)
- **Popularity:** 83 Hugging Face likes · 2,599 recent downloads · licence on record: other

### OlympicCoder-32B (Q4_K_M)

**neural-model** · by Hugging Face Open-R1 · 32B params · needs about 21.5 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-03 · maintained

- **What it does:** Qwen2.5-Coder-32B fine-tuned on CodeForces-CoTs; Q4_K_M GGUF is 19.9 GB.
- **Good at:** Competitive programming with long reasoning.
- **Weak at:** Narrow focus; verbose.
- **What people say:** Users ask for recommended sampling parameters for code generation, and a reply points to the generation config file. A special-token question gets a reply that stop strings can be used instead. Earlier problems with an upload in float32 instead of bfloat16 and missing inference-endpoint tags were fixed by the maintainers.
- **Links:** [Hugging Face](https://huggingface.co/open-r1/OlympicCoder-32B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen2.5-Coder-32B (Q4_K_M)](../mid-size-single-job-llms/fill-in-the-middle-code-completion.md#qwen25-coder-32b-q4_k_m)
- **Discussion:** [1](https://huggingface.co/open-r1/OlympicCoder-32B/discussions/5) · [2](https://huggingface.co/open-r1/OlympicCoder-32B/discussions/9) · [3](https://huggingface.co/open-r1/OlympicCoder-32B/discussions/8) · [4](https://huggingface.co/open-r1/OlympicCoder-32B/discussions/2)
- **Popularity:** 157 Hugging Face likes · 154 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43539711)

### OlympicCoder-7B

**neural-model** · by Hugging Face Open-R1 · 7B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-03 · maintained

- **What it does:** A Qwen2.5-Coder-7B fine-tuned on C++ solutions to Codeforces problems (SFT on R1-written traces, not RL), released with its dataset.
- **Good at:** C++ contest problems; fully open data.
- **Weak at:** Overthinks even a plain hello, and forgets the think tag in some chat setups; not RL-trained.
- **What people say:** HF users reported it producing minutes of reasoning for a greeting and omitting the opening think tag in LM Studio; an Open-R1 maintainer said it is not trained for anything but competitive programming and that the template pre-fills the tag.
- **Links:** [Hugging Face](https://huggingface.co/open-r1/OlympicCoder-7B) · [Repo](https://github.com/huggingface/open-r1)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen2.5-Coder-7B-Instruct](../documents-text/table-question-answering-legacy.md#qwen25-coder-7b-instruct)
- **Discussion:** [1](https://huggingface.co/open-r1/OlympicCoder-7B/discussions/3) · [2](https://huggingface.co/open-r1/OlympicCoder-7B/discussions/2)
- **Popularity:** 26,498 GitHub stars · 185 Hugging Face likes · 638 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43342584)

### Open-R1 and rllm training libraries

**library** · by Hugging Face / Agentica · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2025-01 · maintained

- **What it does:** The training code that produced OlympicCoder and DeepCoder (Open-R1 and rllm), including evaluation and RL scripts.
- **Good at:** Reproducing or adapting the recipes for your own coding RL.
- **Weak at:** Needs multi-GPU hardware for real training.
- **Research note (no link, unverified):** Open-R1 is among the most-starred reproduction projects.
- **Links:** [Repo](https://github.com/huggingface/open-r1)
- **Popularity:** 26,498 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/huggingface/open-r1/issues/239) · [2](https://github.com/huggingface/open-r1/pull/213)

### OpenCodeReasoning-Nemotron (7B and 14B)

**neural-model** · by NVIDIA · 7B / 14B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-04 · maintained

- **What it does:** Distillation-only (SFT) reasoning coders on Qwen2.5 trained on a large open set of contest solutions; included as the non-RL contrast to the models above.
- **Good at:** Clean Apache-2.0 contest-code reasoners with open data.
- **Weak at:** Not RL-trained; Python and C++ contest style only.
- **What people say:** One commenter notes that it can be run through Ollama by pulling a community GGUF quantisation from Hugging Face.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/OpenCodeReasoning-Nemotron-14B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-14B-Instruct](https://huggingface.co/Qwen/Qwen2.5-14B-Instruct)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44744963)
- **Popularity:** 20 Hugging Face likes · 721 recent downloads · licence on record: apache-2.0

### OpenCodeReasoning-Nemotron-1.1-32B (Q4_K_M)

**neural-model** · by NVIDIA · 32B params · needs about 21.5 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: see model card · released 2025-06 · maintained

- **What it does:** Code-reasoning 32B trained on OpenCodeReasoning data; Q4_K_M GGUF is 19.9 GB.
- **Good at:** Competitive and algorithmic coding.
- **Weak at:** Narrow focus; verbose.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/OpenCodeReasoning-Nemotron-1.1-32B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-32B-Instruct](https://huggingface.co/Qwen/Qwen2.5-32B-Instruct)
- **Popularity:** 49 Hugging Face likes · 457 recent downloads

### Phi-4-reasoning-plus

**neural-model** · by Microsoft · 14B params · needs about 9 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: MIT · released 2025-04 · maintained

- **What it does:** Phi-4 fine-tuned on chain-of-thought traces and then RL, focused on maths, science and coding, with common GGUF and MLX builds.
- **Good at:** Fits a 16 GB card; permissive licence; broader than pure contest code.
- **Weak at:** Long reasoning; general code is not its only job.
- **What people say:** A Hacker News thread with about 130 points discusses the Phi reasoning release.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/Phi-4-reasoning-plus)
- **Family** (as declared on Hugging Face): fine-tuned from [microsoft/phi-4](https://huggingface.co/microsoft/phi-4)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43852564)
- **Popularity:** 349 Hugging Face likes · 8,342 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43853410) · [2](https://news.ycombinator.com/item?id=43852970)

### Seed-Coder-8B-Reasoning

**neural-model** · by ByteDance Seed · 8B params · needs about 6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2025-04 · maintained

- **What it does:** The RL-trained reasoning version of the Seed-Coder 8B family with a 64K context, trained on public data.
- **Good at:** MIT licence and long context for contest problems.
- **Weak at:** Mixed outside reports; one user said the Instruct sibling underperformed its published numbers on several benchmarks.
- **What people say:** A GitHub issue from a Chinese-speaking user says their own runs of the sibling Instruct model with each benchmark's official harness looked mediocre; chat-template inconsistencies across the family were also raised.
- **Links:** [Hugging Face](https://huggingface.co/ByteDance-Seed/Seed-Coder-8B-Reasoning) · [Repo](https://github.com/ByteDance-Seed/Seed-Coder)
- **Family** (as declared on Hugging Face): fine-tuned from [Seed-Coder-8B-Base](../mid-size-single-job-llms/fill-in-the-middle-code-completion.md#seed-coder-8b-base)
- **Discussion:** [1](https://github.com/ByteDance-Seed/Seed-Coder/issues/16)
- **Popularity:** 761 GitHub stars · 154 Hugging Face likes · 3,353 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/ByteDance-Seed/Seed-Coder/issues/12) · [2](https://github.com/ByteDance-Seed/Seed-Coder/issues/11)

### VibeThinker-1.5B

**neural-model** · by Weibo AI · 1.5B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple, amd, phone · licence: MIT · released 2025-11 · maintained

- **What it does:** A 1.5B Qwen2.5-Math model trained with a Spectrum-to-Signal pipeline (diverse SFT, then RL) for competition-style maths and algorithm coding; the card says to use it only for that.
- **Good at:** Runs on CPU at usable speed and is surprisingly good on simple Python and maths.
- **Weak at:** Rambling thinking, nonsense on general explanation tasks, no tool use; contest time-out risk.
- **What people say:** Hacker News users found it far better than expected at small Python and maths but not comparable to Qwen3 Coder for real code; one saw nonsense on explanation tasks. An HF tester spent over 45K tokens on a Div. 3 Codeforces A problem without a conclusion.
- **Links:** [Hugging Face](https://huggingface.co/WeiboAI/VibeThinker-1.5B) · [Repo](https://github.com/WeiboAI/VibeThinker)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-Math-1.5B](https://huggingface.co/Qwen/Qwen2.5-Math-1.5B)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45910410) · [2](https://huggingface.co/WeiboAI/VibeThinker-1.5B/discussions/10) · [3](https://huggingface.co/WeiboAI/VibeThinker-1.5B/discussions/7)
- **Popularity:** 1,591 GitHub stars · 560 Hugging Face likes · 1,299 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/WeiboAI/VibeThinker/issues/12) · [2](https://github.com/WeiboAI/VibeThinker/issues/15) · [3](https://github.com/WeiboAI/VibeThinker/issues/13)

### VibeThinker-3B

**neural-model** · by Weibo AI · 3B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: MIT · released 2026-06 · active

- **What it does:** The 3B follow-up on Qwen2.5-Coder-3B with the same SSP post-training; the card states it has no tool-calling or agent training and recommends it for LeetCode-style problems.
- **Good at:** Small contest-problem reasoner with GGUF, LiteRT and quant builds.
- **Weak at:** No agentic coding, and benchmark claims are contested.
- **What people say:** A Hacker News thread of around 400 points argued over its claims; one commenter noted it has no tool calling and another found a simple drawing task failed.
- **Links:** [Hugging Face](https://huggingface.co/WeiboAI/VibeThinker-3B) · [Paper](https://arxiv.org/abs/2606.16140)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen2.5-Coder 3B (base)](../mid-size-single-job-llms/fill-in-the-middle-code-completion.md#qwen25-coder-3b-base)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48639240)
- **Popularity:** 854 Hugging Face likes · 2,006 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49338449)

### AlphaCodium flow

**library** · by Qodo (CodiumAI) · memory need unknown · runs on cpu · licence: AGPL-3.0 · released 2024-01 · stale

- **What it does:** A multi-step flow for contest code: restate the problem, generate tests, iterate on solutions against them. Built and reported with hosted models, so using it locally needs you to supply your own.
- **Good at:** Showing that test-driven iteration helps any model.
- **Weak at:** Not updated since 2024, with a hosted-model setup.
- **Research note (no link, unverified):** Mostly cited as a paper rather than discussed.
- **Links:** [Repo](https://github.com/Codium-ai/AlphaCodium) · [Paper](https://arxiv.org/abs/2401.08500)
- **Popularity:** 3,968 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40396880) · [2](https://news.ycombinator.com/item?id=41846067) · [3](https://news.ycombinator.com/item?id=42324214) · [4](https://news.ycombinator.com/item?id=39180181)

### Skywork-OR1-7B

**neural-model** · by Skywork AI · 7B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 (repo; the HF card sets none) · released 2025-05 · stale

- **What it does:** A DeepSeek-R1-Distill-Qwen-7B further trained with large-scale rule-based RL on maths and code, with open data and training code.
- **Good at:** Open RL data and code for a 7B model.
- **Weak at:** Not updated since mid-2025.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/Skywork/Skywork-OR1-7B) · [Repo](https://github.com/SkyworkAI/Skywork-OR1) · [Paper](https://arxiv.org/abs/2505.22312)
- **Family** (as declared on Hugging Face): fine-tuned from [DeepSeek-R1-Distill-Qwen-7B](../general-purpose-local-llms/general-purpose-small-chat-and-reasoning-llms-1-14b.md#deepseek-r1-distill-qwen-7b)
- **Popularity:** 738 GitHub stars · 14 Hugging Face likes · 2,111 recent downloads · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The Skywork-OR1 (Open Reasoner 1) model series consists of powerful math and code reasoning models trained using large-scale rule-based reinforcement learning with carefully designed datasets and training recipes.” [source](https://huggingface.co/Skywork/Skywork-OR1-7B)

## Where to watch

- huggingface.co/agentica-org, huggingface.co/open-r1, huggingface.co/nvidia
- github.com/huggingface/open-r1 and github.com/agentica-project/rllm
- WeiboAI (VibeThinker), Kwai-Klear, XiaomiMiMo, ByteDance-Seed
- r/LocalLLaMA for sampling and quant reports
- livecodebench.github.io (evaluation harness)
