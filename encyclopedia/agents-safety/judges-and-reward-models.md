# Judges and reward models

*Family: [Agents & safety](README.md) · 33 entries · maturity: moving-fast · researched 2026-12-02*

Score or rank a model's answers (a single number, a pass/fail verdict, a pairwise winner or a step-by-step check) so the best candidate can be picked, a training run steered, or an agent run audited.

**Uses:** Best-of-n sampling and rejection sampling for local models; Preference-data filtering and RLHF/GRPO reward signals; Offline evals and regression checks with a local LLM-as-judge; RAG groundedness and hallucination checks; Step-level checking of math or code reasoning; Scoring coding-agent trajectories

## State of play

The field has split into four families. Scalar 'Bradley-Terry' reward models (Skywork-Reward-V2 from 0.6B up, the older ArmoRM and Tulu-3 RMs, the 2023-era OpenAssistant DeBERTa) give one number per answer in a single forward pass and are what people use for best-of-n and RL; they cannot explain themselves. Generative judges (Selene-1-Mini, Prometheus 2, Flow-Judge, GLIDER, CompassJudger-2) write a critique and a verdict, take a custom rubric, and are the usual choice for offline evals. A newer wave of reasoning or criteria-first reward models (RM-R1, GRAM-R2, CE-RM, RubricRM, RewardAnything, POLAR) generates its own rubric or reasoning before scoring. Narrow verifiers fill the gaps: process reward models for math steps (Qwen2.5-Math-PRM, Skywork-o1 PRM, ReasonFlux-PRM, ThinkPRM), hallucination checkers (HHEM, MiniCheck, Lynx), answer-equivalence checkers (Math-Verify, general-verifier) and an agent-trajectory critic (OpenHands critic). Practitioners report that very small or generic local judges are stable but not accurate: a local gpt-oss judge gave near-identical scores on reruns yet agreed poorly with human ratings, so any judge should be checked against a few hundred human-labelled items before it is trusted. The public RewardBench leaderboard is no longer maintained by its authors, so there is no neutral scoreboard to follow; new models mostly show up on Hugging Face with their own paper.

## What's still missing

Very few judges under 2B are trained on modern data; most are 4B-8B. There is no maintained neutral leaderboard for small judges now that RewardBench is unmaintained, and no good open judge trained specifically on agent or tool-use behaviour beyond the OpenHands critic. Nothing open is built to decide whether an agent's loop goal is met or whether a single agent action should be approved; small general instruct models are used instead, and practitioners report they can be consistent across reruns yet poorly correlated with human ratings, so deterministic checks should come first. One practitioner found a small local judge consistent across reruns but poorly correlated with human ratings, harsher than humans and confident when wrong; keep a loop-turn limit and test any judge against a couple of dozen outcomes you have labelled yourself.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [CE-RM-4B](#ce-rm-4b) | neural-model | 3 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 | active |
| [CompassJudger-2-7B-Instruct](#compassjudger-2-7b-instruct) | neural-model | 5 GB | ≤16 GB | nvidia, amd, apple | Apache-2.0 | maintained |
| [Eval harnesses that accept a local judge (prometheus-eval, DeepEval, Ragas, Inspect AI)](#eval-harnesses-that-accept-a-local-judge-prometheus-eval-deepeval-ragas-inspect-ai) | library | ? | ? | cpu, nvidia, apple | Apache-2.0 (prometheus-eval, DeepEval, Ragas); MIT (Inspect AI) | active |
| [general-verifier (TIGER-Lab) and Math-Verify](#general-verifier-tiger-lab-and-math-verify) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 (both) | active |
| [GLIDER](#glider) | neural-model | 2.5 GB | ≤16 GB | nvidia, amd, apple, cpu | CC-BY-NC-4.0 (non-commercial) | maintained |
| [GRAM / GRAM-R2 generative reward models](#gram--gram-r2-generative-reward-models) | neural-model | 3.5 GB | ≤16 GB | nvidia, amd, apple | Apache-2.0 | maintained |
| [GRM (Ray2333) reward models, Llama-3.2-3B and Gemma-2-2B](#grm-ray2333-reward-models-llama-32-3b-and-gemma-2-2b) | neural-model | 3.5 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 | maintained |
| [HHEM-2.1-Open (Vectara hallucination evaluation model)](#hhem-21-open-vectara-hallucination-evaluation-model) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | active |
| [LettuceDetect (ModernBERT base and large)](#lettucedetect-modernbert-base-and-large) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [MiniCheck (Flan-T5-Large, RoBERTa-Large, DeBERTa-v3-Large, Bespoke-MiniCheck-7B)](#minicheck-flan-t5-large-roberta-large-deberta-v3-large-bespoke-minicheck-7b) | neural-model | 1.6 GB | ≤16 GB | cpu, nvidia, apple | MIT for the Flan-T5/RoBERTa/DeBERTa checkers; Bespoke-MiniCheck-7B licence not declared in HF metadata (check the card) | maintained |
| [Newer process verifiers (ReasonFlux-PRM 1.5B/7B, ThinkPRM-1.5B, GenPRM-7B, Granite-3.3-8B-Math-PRM-v2)](#newer-process-verifiers-reasonflux-prm-15b7b-thinkprm-15b-genprm-7b-granite-33-8b-math-prm-v2) | neural-model | 3.6 GB | ≤16 GB | nvidia, amd, apple | MIT (ReasonFlux-PRM, GenPRM); Apache-2.0 (ThinkPRM, Granite) | active |
| [OpenHands critic (4B)](#openhands-critic-4b) | neural-model | 8.5 GB | ≤16 GB | nvidia, amd | MIT | active |
| [OpenRubrics RubricRM / RubricARM / RubricARROW judges (4B, 8B)](#openrubrics-rubricrm--rubricarm--rubricarrow-judges-4b-8b) | neural-model | 3 GB | ≤16 GB | nvidia, amd, apple | not stated on the model cards | active |
| [Plain small instruct models used as judges (Qwen3 / Qwen3.5 4B-8B, Gemma 4, gpt-oss-20b)](#plain-small-instruct-models-used-as-judges-qwen3--qwen35-4b-8b-gemma-4-gpt-oss-20b) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 / Gemma terms (varies by base model) | active |
| [POLAR (1.8B, 7B)](#polar-18b-7b) | neural-model | 4 GB | ≤16 GB | nvidia, amd, cpu | Apache-2.0 | maintained |
| [Pollux-4B-Judge (Russian)](#pollux-4b-judge-russian) | neural-model | 8.5 GB | ≤16 GB | nvidia, amd | MIT | active |
| [Qwen2.5-Math-PRM-7B](#qwen25-math-prm-7b) | neural-model | 5 GB | ≤16 GB | nvidia, amd, apple | Qwen licence (HF tag 'other'); check the licence file | maintained |
| [Ragas](#ragas) | library | ? | ? | cpu | Apache-2.0 | active |
| [RewardAnything-8B-v1](#rewardanything-8b-v1) | neural-model | 5 GB | ≤16 GB | nvidia, amd, apple | Apache-2.0 | maintained |
| [RM-R1 (7B, 14B)](#rm-r1-7b-14b) | neural-model | 5 GB | ≤16 GB | nvidia, amd, apple | MIT | maintained |
| [Selene-1-Mini-Llama-3.1-8B](#selene-1-mini-llama-31-8b) | neural-model | 5 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 | maintained |
| [Skywork-Reward-V2 larger siblings (Qwen3-1.7B/4B/8B, Llama-3.2-1B/3B, Llama-3.1-8B)](#skywork-reward-v2-larger-siblings-qwen3-17b4b8b-llama-32-1b3b-llama-31-8b) | neural-model | 4.5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 for the Qwen3 variants; Llama community licences for the Llama variants | active |
| [Skywork-Reward-V2-Qwen3-0.6B](#skywork-reward-v2-qwen3-06b) | neural-model | 1.3 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [TRL RewardTrainer and OpenRLHF](#trl-rewardtrainer-and-openrlhf) | library | ? | ? | nvidia, amd | Apache-2.0 | active |
| [ZTC-Judge (4B, 9B, 27B probes on Qwen3.5)](#ztc-judge-4b-9b-27b-probes-on-qwen35) | neural-model | 9.5 GB | ≤16 GB | nvidia, amd | Apache-2.0 base model; probe files, code and tables are the authors' own assets | active |
| [Flow-Judge-v0.1](#flow-judge-v01) | neural-model | 2.5 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 | stale |
| [Older open judges (JudgeLM, Skywork-Critic-Llama-3.1-8B, Patronus Lynx 8B)](#older-open-judges-judgelm-skywork-critic-llama-31-8b-patronus-lynx-8b) | neural-model | 5 GB | ≤16 GB | nvidia, amd, apple | JudgeLM: not declared in HF metadata (LLaMA-derived); Skywork-Critic: 'other'; Lynx: CC-BY-NC-4.0 | superseded |
| [OpenAssistant reward-model-deberta-v3-large-v2](#openassistant-reward-model-deberta-v3-large-v2) | neural-model | 0.9 GB | ≤16 GB | cpu, nvidia, amd, apple, browser | MIT | superseded |
| [Previous-generation 8B reward models (ArmoRM-Llama3-8B, Skywork-Reward-Llama-3.1-8B-v0.2, Llama-3.1-Tulu-3-8B-RM, Llama-3-OffsetBias-RM-8B)](#previous-generation-8b-reward-models-armorm-llama3-8b-skywork-reward-llama-31-8b-v02-llama-31-tulu-3-8b-rm-llama-3-offsetbias-rm-8b) | neural-model | 5 GB | ≤16 GB | nvidia, amd, apple | Llama 3 / 3.1 community licences (Skywork v0.2 card declares none in metadata) | superseded |
| [Prometheus 2 (7B) and M-Prometheus (3B, 7B, 14B)](#prometheus-2-7b-and-m-prometheus-3b-7b-14b) | neural-model | 4.5 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 for Prometheus-7B-v2.0; M-Prometheus tagged 'other' on Hugging Face (check the licence file) | stale |
| [RewardBench (and RewardBench 2)](#rewardbench-and-rewardbench-2) | library | 0.1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |
| [Skywork-o1-Open-PRM (1.5B, 7B)](#skywork-o1-open-prm-15b-7b) | neural-model | 3 GB | ≤16 GB | nvidia, amd, cpu | Skywork community licence (HF tag 'other') | stale |
| [Skywork-Reward-Gemma-2-27B-v0.2 (Q4, approx)](#skywork-reward-gemma-2-27b-v02-q4-approx) | neural-model | 18 GB | 32 GB class | nvidia, apple, amd, cpu | see model card | superseded |

## Entries

### CE-RM-4B

**neural-model** · by PKU-ONELab (Peking University) · 4B params · needs about 3 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** A pointwise generative reward model that first writes evaluation criteria for the query, then scores one response against them. Fine-tuned from Qwen3-4B-Instruct-2507 with RL on a small selected preference subset. GGUF builds exist.
- **Good at:** Scoring a single answer without needing a pair; criteria make the score auditable; good fit for best-of-n.
- **Weak at:** Two-step prompt flow and long outputs; very new with little independent testing; the generic snippet on the card does not show the criteria-then-score flow.
- **Research note (no link, unverified):** Early stage: the model has only a handful of downloads and likes, and the only discussion found is the paper and a vendor comparison article.
- **Links:** [Hugging Face](https://huggingface.co/PKU-ONELab/CE-RM-4B) · [Paper](https://arxiv.org/pdf/2601.20327)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-4B-Instruct-2507](../documents-text/summarization.md#qwen3-4b-instruct-2507)
- **Popularity:** 4 Hugging Face likes · 16 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Therefore, we propose CE-RM-4B, a pointwise generative reward model trained with a dedicated two-stage rollout method, and adopting unified query-based criteria.” [source](https://huggingface.co/PKU-ONELab/CE-RM-4B)

### CompassJudger-2-7B-Instruct

**neural-model** · by OpenCompass (Shanghai AI Lab) · 7B (also 32B) params · needs about 5 GB of memory (estimate) · runs on nvidia, amd, apple · licence: Apache-2.0 · released 2025-07 · maintained

- **What it does:** A generalist judge model that can do pointwise and pairwise judging and also generate critiques; trained with verifiable-reward reinforcement learning on a Qwen2.5 base.
- **Good at:** Broad judging range in one model; Apache; GGUF conversions exist.
- **Weak at:** Limited English-language community discussion; 7B size.
- **Research note (no link, unverified):** Low visibility outside the OpenCompass ecosystem.
- **Links:** [Hugging Face](https://huggingface.co/opencompass/CompassJudger-2-7B-Instruct)
- **Popularity:** 4 Hugging Face likes · 649 recent downloads · licence on record: apache-2.0

### Eval harnesses that accept a local judge (prometheus-eval, DeepEval, Ragas, Inspect AI)

**library** · by KAIST AI / Confident AI / Ragas / UK AISI · memory need unknown · runs on cpu, nvidia, apple · licence: Apache-2.0 (prometheus-eval, DeepEval, Ragas); MIT (Inspect AI) · released 2023 · active

- **What it does:** Frameworks that wrap judge prompts, metrics and datasets and can point at an OpenAI-compatible local endpoint, so you can swap in a local judge model.
- **Good at:** Reusing metric definitions instead of writing prompts from scratch.
- **Weak at:** Their default metrics were tuned on frontier judges; swapping in a 4B judge changes results.
- **Research note (no link, unverified):** Widely adopted (tens of thousands of stars across DeepEval and Ragas); prometheus-eval itself has gone quiet since 2025.
- **Links:** [Repo](https://github.com/confident-ai/deepeval) · [Home](https://github.com/UKGovernmentBEIS/inspect_ai)
- **Popularity:** 19,861 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/confident-ai/deepeval/issues/286)

### general-verifier (TIGER-Lab) and Math-Verify

**neural-model** · by TIGER-Lab (Waterloo) / Hugging Face · 1.5B (verifier); n/a (Math-Verify) params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 (both) · released 2025-04 · active

- **What it does:** Two ways to check whether a model's final answer is right. general-verifier is a 1.5B model that outputs a verdict on whether an answer matches the reference. Math-Verify is a rule-based package that extracts answers and compares them symbolically with SymPy (no model).
- **Good at:** Reward signals for verifiable-answer RL; Math-Verify needs no GPU and is deterministic.
- **Weak at:** Math-Verify needs LaTeX-delimited answers and is asymmetric by design; general-verifier is a learned model and can be fooled.
- **What people say:** The comments are all GitHub issues about Math-Verify, and none cover general-verifier. Users running it in RL training and evaluation report install and import errors (a missing antlr_parser module), crashes during comparison such as AttributeErrors on SymPy objects, and unclear README instructions and normalization options. Some also report false positives, where verify returns True for answers that differ, such as very small values or equations with different solution sets.
- **Links:** [Hugging Face](https://huggingface.co/TIGER-Lab/general-verifier) · [Repo](https://github.com/huggingface/Math-Verify)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-Math-1.5B](https://huggingface.co/Qwen/Qwen2.5-Math-1.5B)
- **Discussion:** [1](https://github.com/huggingface/Math-Verify/issues/15) · [2](https://github.com/huggingface/Math-Verify/issues/24) · [3](https://github.com/huggingface/Math-Verify/pull/8) · [4](https://github.com/huggingface/Math-Verify/issues/30) · [5](https://github.com/huggingface/Math-Verify/issues/36) · [6](https://github.com/huggingface/Math-Verify/issues/14)
- **Popularity:** 1,212 GitHub stars · 21 Hugging Face likes · 667 recent downloads · licence on record: apache-2.0

### GLIDER

**neural-model** · by Patronus AI · 3.8B params · needs about 2.5 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: CC-BY-NC-4.0 (non-commercial) · released 2024-12 · maintained

- **What it does:** A Phi-3.5-mini based judge that scores texts, conversations and RAG setups against user-defined criteria and rubrics, replying with reasoning, highlighted spans and a score. GGUF available.
- **Good at:** Custom criteria and span highlights; multilingual coverage; tiny.
- **Weak at:** Non-commercial licence blocks many uses; needs the exact prompt template.
- **Research note (no link, unverified):** Frequently listed beside Flow-Judge and Selene as the small-judge shortlist; the non-commercial licence is the common complaint.
- **Links:** [Hugging Face](https://huggingface.co/PatronusAI/glider)
- **Family** (as declared on Hugging Face): fine-tuned from [microsoft/Phi-3.5-mini-instruct](https://huggingface.co/microsoft/Phi-3.5-mini-instruct)
- **Popularity:** 47 Hugging Face likes · 116 recent downloads · licence on record: cc-by-nc-4.0

### GRAM / GRAM-R2 generative reward models

**neural-model** · by NiuTrans (Northeastern University, China) · 1.7B, 4B, 8B, 14B (Qwen3) and 3B (Llama-3.2) params · needs about 3.5 GB of memory (estimate) · runs on nvidia, amd, apple · licence: Apache-2.0 · released 2025-06 · maintained

- **What it does:** Generative reward models that are first pre-trained on unlabelled text and then tuned on preferences, so they need less labelled preference data; the R2 variant (2025-09) writes a rationale before its judgement. Community GGUF builds exist.
- **Good at:** Small sizes (1.7B-4B) with a reasoning-style judgement; Apache licence.
- **Weak at:** Few independent evaluations; the 14B is outside a 16 GB comfortable fit at full precision.
- **Research note (no link, unverified):** Mostly discussed in survey-style posts on open generative reward models; there is little hands-on feedback from local users yet.
- **Links:** [Hugging Face](https://huggingface.co/NiuTrans/GRAM-Qwen3-1.7B-RewardModel)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-1.7B](../tiny-tinyml-on-device/tiny-language-models-100-600m.md#qwen3-17b)
- **Popularity:** 6 Hugging Face likes · 101 recent downloads · licence on record: apache-2.0

### GRM (Ray2333) reward models, Llama-3.2-3B and Gemma-2-2B

**neural-model** · by Ray2333 (academic) · 2B-3B params · needs about 3.5 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 · released 2024-10 · maintained

- **What it does:** Small reward models trained with a hidden-state regularisation that is meant to keep them from over-fitting to the preference set. The 3B Llama-3.2 version is the one most people pick.
- **Good at:** Fits in 4 GB when quantised; Apache licence; decent generalisation for its size.
- **Weak at:** Older training data than Skywork-V2; limited independent comparison.
- **Research note (no link, unverified):** Modest uptake (a couple of thousand monthly downloads); mostly cited in papers on reward over-optimisation rather than discussed in forums.
- **Links:** [Hugging Face](https://huggingface.co/Ray2333/GRM-Llama3.2-3B-rewardmodel-ft)
- **Family** (as declared on Hugging Face): fine-tuned from [Ray2333/GRM-llama3.2-3B-sftreg](https://huggingface.co/Ray2333/GRM-llama3.2-3B-sftreg)
- **Popularity:** 14 Hugging Face likes · 2,477 recent downloads · licence on record: apache-2.0

### HHEM-2.1-Open (Vectara hallucination evaluation model)

**neural-model** · by Vectara · 0.11B params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2023-10 · active

- **What it does:** A Flan-T5-base classifier that takes a source passage and a statement and returns a consistency score: does the passage support the statement? Unlimited context in version 2.1; the cross-lingual HHEM-2.3 is hosted only.
- **Good at:** Fast, tiny CPU check of RAG answers against retrieved text; the most downloaded hallucination checker on the Hub.
- **Weak at:** English only; checks support from the premise, not world truth; direction of the pair matters; trust_remote_code required.
- **What people say:** People mostly engage with HHEM through the Vectara hallucination leaderboard: a student asks whether it can score one model's summary against another's, others ask how to reproduce the leaderboard locally and add new models, and one asks for instance-level outputs to visualize in Zeno, calling the work "fantastic". The comments are mainly questions about use, with little detailed praise or criticism of the model itself.
- **Links:** [Hugging Face](https://huggingface.co/vectara/hallucination_evaluation_model) · [Repo](https://github.com/vectara/hallucination-leaderboard)
- **Family** (as declared on Hugging Face): fine-tuned from [google/flan-t5-base](https://huggingface.co/google/flan-t5-base)
- **Discussion:** [1](https://github.com/vectara/hallucination-leaderboard/issues/89) · [2](https://github.com/vectara/hallucination-leaderboard/issues/127) · [3](https://github.com/vectara/hallucination-leaderboard/issues/6)
- **Popularity:** 3,334 GitHub stars · 377 Hugging Face likes · 95,729 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “These are particularly useful in the context of building retrieval-augmented-generation (RAG) applications or Agentic workflows, where a set of facts is summarized by an LLM, and HHEM can be used to measure the extent to which this summary is factually consistent with the facts.” “The longer context length allows HHEM-2.1-Open to provide more accurate hallucination detection for RAG which often needs more than 512 tokens.” [source](https://huggingface.co/vectara/hallucination_evaluation_model)

### LettuceDetect (ModernBERT base and large)

**neural-model** · by KRLabs · 150M (base) params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2025-02 · active

- **What it does:** A token-classification model that marks which spans of a RAG answer are unsupported by the retrieved context, using ModernBERT's long context.
- **Good at:** Span-level highlighting of hallucinated text, small enough for CPU.
- **Weak at:** English-focused; checks grounding in supplied context, not world truth.
- **Research note (no link, unverified):** Commonly named next to HHEM and MiniCheck as a lightweight RAG hallucination checker.
- **Links:** [Hugging Face](https://huggingface.co/KRLabsOrg/lettucedect-base-modernbert-en-v1) · [Paper](https://arxiv.org/abs/2502.17125)
- **Family** (as declared on Hugging Face): fine-tuned from [ModernBERT (base, large)](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#modernbert-base-large)
- **Popularity:** 19 Hugging Face likes · 5,118 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “LettuceDetect is a transformer-based model for hallucination detection on context and answer pairs, designed for Retrieval-Augmented Generation (RAG) applications.” [source](https://huggingface.co/KRLabsOrg/lettucedect-base-modernbert-en-v1)

### MiniCheck (Flan-T5-Large, RoBERTa-Large, DeBERTa-v3-Large, Bespoke-MiniCheck-7B)

**neural-model** · by UT Austin (Tang et al.) / Bespoke Labs · 0.4B-7.7B params · needs about 1.6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT for the Flan-T5/RoBERTa/DeBERTa checkers; Bespoke-MiniCheck-7B licence not declared in HF metadata (check the card) · released 2024-04 · maintained

- **What it does:** Fact-checking classifiers that verify whether a document supports a claim, trained on synthetic data so a small model approaches larger checkers. The Flan-T5-Large version is the most downloaded.
- **Good at:** Grounding checks and claim verification on CPU; handles multi-sentence claims.
- **Weak at:** Document-grounded only; no world knowledge; the 7B variant is not tiny.
- **What people say:** The only direct practitioner remark is from a Bespoke Labs team member, who says they trained a model to detect whether a claim is supported by a context and pitches it as useful for RAG. Separately, a developer of a streaming guardrail tool says they use a DeBERTa-based checker because it is cheaper and faster than calling a frontier LLM for each check and can run fully local. Both are self-promotional, and none of the comments are independent user reports.
- **Links:** [Hugging Face](https://huggingface.co/lytang/MiniCheck-Flan-T5-Large) · [Home](https://huggingface.co/bespokelabs/Bespoke-MiniCheck-7B)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42325209) · [2](https://news.ycombinator.com/item?id=47161699)
- **Popularity:** 16 Hugging Face likes · 27,642 recent downloads · licence on record: mit

### Newer process verifiers (ReasonFlux-PRM 1.5B/7B, ThinkPRM-1.5B, GenPRM-7B, Granite-3.3-8B-Math-PRM-v2)

**neural-model** · by Gen-Verse / launch / GenPRM / IBM · 1.5B-8B params · needs about 3.6 GB of memory (estimate) · runs on nvidia, amd, apple · licence: MIT (ReasonFlux-PRM, GenPRM); Apache-2.0 (ThinkPRM, Granite) · released 2025-04 · active

- **What it does:** A second wave of PRMs. ThinkPRM and GenPRM verify each step by writing a chain-of-thought; ReasonFlux-PRM scores whole reasoning trajectories as well as steps; IBM's Granite 3.3 8B math PRM v2 (2026-01) is a maintained enterprise option.
- **Good at:** Smaller sizes (1.5B) with explicit verification; permissive licences.
- **Weak at:** Math-focused; little evidence they transfer to other domains; thin independent testing.
- **Research note (no link, unverified):** Mostly discussed in papers and vendor comparison posts; there is little hands-on local feedback yet.
- **Links:** [Hugging Face](https://huggingface.co/launch/ThinkPRM-1.5B) · [Home](https://huggingface.co/ibm-granite/granite-3.3-8b-math-prm-v2)
- **Popularity:** 5 Hugging Face likes · 731 recent downloads · licence on record: apache-2.0

### OpenHands critic (4B)

**neural-model** · by OpenHands (All Hands AI) · 4B params · needs about 8.5 GB of memory (estimate) · runs on nvidia, amd · licence: MIT · released 2026-03 · active

- **What it does:** A Qwen3-4B classifier that reads a coding-agent trajectory and predicts behavioural rubric features and a task-success score, used to rank or filter agent runs.
- **Good at:** Scoring long coding-agent runs without calling a frontier judge; MIT licence.
- **Weak at:** Needs the OpenHands SDK for input formatting; full-length contexts need substantial memory; card gives no accuracy results; served through vLLM's classification task.
- **Research note (no link, unverified):** The main discussion is the OpenHands announcement material, with little independent testing.
- **Links:** [Hugging Face](https://huggingface.co/OpenHands/openhands-critic-4b-v1.0) · [Repo](https://github.com/OpenHands/OpenHands)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-4B](../general-purpose-local-llms/general-purpose-small-chat-and-reasoning-llms-1-14b.md#qwen3-4b)
- **Popularity:** 94,783 GitHub stars · 10 Hugging Face likes · 115 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “A 4B parameter critic model for evaluating AI agent trajectories, trained to predict behavioral rubrics and task success.” [source](https://huggingface.co/OpenHands/openhands-critic-4b-v1.0)
- **When to use it, from the project's page** (picked by a model, not rewritten): “A 4B parameter critic model for evaluating AI agent trajectories, trained to predict behavioral rubrics and task success.” [source](https://huggingface.co/OpenHands/openhands-critic-4b-v1.0)

### OpenRubrics RubricRM / RubricARM / RubricARROW judges (4B, 8B)

**neural-model** · by OpenRubrics (academic) · 4B, 8B params · needs about 3 GB of memory (estimate) · runs on nvidia, amd, apple · licence: not stated on the model cards · released 2025-10 · active

- **What it does:** A two-part scheme: a rubric generator writes criteria for the instruction, and a Qwen3-based judge compares two responses against that rubric, naming one 'gatekeeper' criterion first and then a winner. Several versions (v1, v2, ARM, ARROW) have appeared through May 2026; GGUF builds exist.
- **Good at:** Rubric-driven pairwise judging with an explicit audit trail; 4B fits in about 3 GB at 4-bit.
- **Weak at:** Needs a separate rubric generator; cards are incomplete (inference code marked unfinished, parameter count inconsistent) and no licence is stated.
- **Research note (no link, unverified):** Still low-visibility; practitioners mostly meet it through the paper or the GGUF conversions.
- **Links:** [Hugging Face](https://huggingface.co/OpenRubrics/RubricRM-4B-Judge-v2)
- **Popularity:** 1 Hugging Face likes · 17 recent downloads

### Plain small instruct models used as judges (Qwen3 / Qwen3.5 4B-8B, Gemma 4, gpt-oss-20b)

**neural-model** · by various · 4B-21B params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 / Gemma terms (varies by base model) · released 2025 · active

- **What it does:** Instead of a purpose-built judge, many teams prompt a general local model with a rubric. Dozens of small Qwen3.5-4B 'judge' fine-tunes appeared on the Hub in late 2026.
- **Good at:** Zero extra download if you already run the model; flexible rubrics.
- **Weak at:** Reliability: a practitioner who ran a local gpt-oss judge found it consistent across reruns but poorly correlated with human ratings, harsher than humans and confident when wrong.
- **What people say:** A widely shared write-up argues that stable answers do not prove accuracy and that judges must be validated against human labels with thresholds set beforehand.
- **Links:** [Home](https://dev.to/izdravkov/an-honest-look-at-llm-as-a-judge-23ej)
- **Discussion:** [1](https://dev.to/izdravkov/an-honest-look-at-llm-as-a-judge-23ej)

### POLAR (1.8B, 7B)

**neural-model** · by Shanghai AI Laboratory (InternLM) · 1.8B, 7B params · needs about 4 GB of memory (estimate) · runs on nvidia, amd, cpu · licence: Apache-2.0 · released 2025-07 · maintained

- **What it does:** A reward model pre-trained to tell whether two answers come from the same policy, so it scores a candidate against a supplied reference answer rather than against abstract taste. Base and preference-tuned checkpoints are released.
- **Good at:** Reference-based scoring for tasks that have a known good answer; small enough for a single consumer GPU.
- **Weak at:** Every query needs a reference answer, so it is not a drop-in replacement for ordinary reward models; serving needs pinned lmdeploy/sglang/vllm versions; scores are unbounded.
- **Research note (no link, unverified):** Niche so far: the cards and papers are the main discussion.
- **Links:** [Hugging Face](https://huggingface.co/internlm/POLAR-1_8B)
- **Family** (as declared on Hugging Face): fine-tuned from [internlm/internlm2_5-1_8b](https://huggingface.co/internlm/internlm2_5-1_8b)
- **Popularity:** 10 Hugging Face likes · 75 recent downloads · licence on record: apache-2.0

### Pollux-4B-Judge (Russian)

**neural-model** · by ai-forever (Sber) · 4B params · needs about 8.5 GB of memory (estimate) · runs on nvidia, amd · licence: MIT · released 2026-04 · active

- **What it does:** A Qwen3-4B judge for Russian-language tasks from the POLLUX evaluation project: scores one criterion at a time from the instruction, answer and rubric and explains its score.
- **Good at:** One of few open judges built for Russian.
- **Weak at:** One criterion per run; Russian only; the card warns of errors and bias.
- **Research note (no link, unverified):** Niche; limited discussion outside Russian-language communities.
- **Links:** [Hugging Face](https://huggingface.co/ai-forever/Pollux-4B-Judge)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-4B](../general-purpose-local-llms/general-purpose-small-chat-and-reasoning-llms-1-14b.md#qwen3-4b)
- **Popularity:** 8 Hugging Face likes · 530 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “Pollux-4B-Judge is a 4-billion parameter generative language model specifically designed to evaluate the quality of other language models' responses in Russian.” [source](https://huggingface.co/ai-forever/Pollux-4B-Judge)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Pollux-4B-Judge is specifically designed for assessing text responses against a single, predefined criterion per evaluation run.” [source](https://huggingface.co/ai-forever/Pollux-4B-Judge)

### Qwen2.5-Math-PRM-7B

**neural-model** · by Alibaba Qwen · 7B (also 72B) params · needs about 5 GB of memory (estimate) · runs on nvidia, amd, apple · licence: Qwen licence (HF tag 'other'); check the licence file · released 2025-01 · maintained

- **What it does:** A process reward model for math: it scores each reasoning step (separated by a special token) between 0 and 1 so errors can be caught mid-solution and best-of-n can pick better chains.
- **Good at:** Step-level checking of math solutions; by far the most downloaded PRM on the Hub.
- **Weak at:** Math only; requires remote code and exact step-separator formatting; not documented for other domains.
- **Research note (no link, unverified):** Downloads are very high because it is a standard component in math-RL pipelines, but forum discussion is mostly about formatting pitfalls.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen2.5-Math-PRM-7B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-Math-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-Math-7B-Instruct)
- **Popularity:** 90 Hugging Face likes · 694,904 recent downloads · licence on record: other

### Ragas

**library** · by Ragas (explodinggradients) · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** Evaluation toolkit for LLM and RAG applications with metrics and test-set generation; judge metrics call an LLM you configure.
- **Good at:** Open source and self-hostable.
- **Weak at:** The page's example uses a hosted OpenAI model; local judges are not described, and metrics were tuned on large judges. The repository page showed a different organisation name, so it may have moved.
- **What people say:** Users ask whether Ragas can run without an OpenAI key, since the default evaluation asks for one, and how to use local models instead. One thread reports a ModuleNotFoundError for ragas.metrics.critique after the import path changed.
- **Links:** [Repo](https://github.com/explodinggradients/ragas) · [Home](https://pypi.org/project/ragas/)
- **Discussion:** [1](https://stackoverflow.com/questions/77940468) · [2](https://stackoverflow.com/questions/79512981)

### RewardAnything-8B-v1

**neural-model** · by WisdomShell (academic) · 8B params · needs about 5 GB of memory (estimate) · runs on nvidia, amd, apple · licence: Apache-2.0 · released 2025-06 · maintained

- **What it does:** A Qwen3-8B reward model that takes a natural-language principle at run time (for example 'prefer concise, correct answers') and ranks candidate responses against it, with model names masked to reduce bias. Ships a Python package and a vLLM server mode.
- **Good at:** Changing the grading standard without retraining; good for custom-rubric best-of-n.
- **Weak at:** 8B generative judge is slower than a scalar RM; limited independent evidence.
- **Research note (no link, unverified):** Small but real interest (about two dozen likes).
- **Links:** [Hugging Face](https://huggingface.co/WisdomShell/RewardAnything-8B-v1)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-8B](../general-purpose-local-llms/general-purpose-small-chat-and-reasoning-llms-1-14b.md#qwen3-8b)
- **Popularity:** 24 Hugging Face likes · 71 recent downloads · licence on record: apache-2.0

### RM-R1 (7B, 14B)

**neural-model** · by Chen et al. (academic) · 7B, 14B (also 32B) params · needs about 5 GB of memory (estimate) · runs on nvidia, amd, apple · licence: MIT · released 2025-05 · maintained

- **What it does:** A family of reasoning reward models that first write a rubric or chain of reasoning about the two candidate answers and then give a verdict. Built on Qwen2.5-Instruct and DeepSeek-R1-distilled Qwen bases; community GGUFs exist.
- **Good at:** Gives an explanation with the verdict; MIT licence; 7B runs in about 5 GB at 4-bit.
- **Weak at:** Long reasoning traces make it slower than scalar models; superseded in newer comparison tables by CE-RM and GRAM-R2.
- **Research note (no link, unverified):** A frequent name in 2025 survey and comparison posts for 'reasoning RMs'; actual local-use reports are sparse.
- **Links:** [Hugging Face](https://huggingface.co/gaotang/RM-R1-Qwen2.5-Instruct-7B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct)
- **Popularity:** 4 Hugging Face likes · 89 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “RM-R1 is a training framework for *Reasoning Reward Model* (ReasRM) that judges two candidate answers by first thinking out loud—generating structured rubrics or reasoning traces—then emitting its preference.” [source](https://huggingface.co/gaotang/RM-R1-Qwen2.5-Instruct-7B)

### Selene-1-Mini-Llama-3.1-8B

**neural-model** · by Atla · 8B params · needs about 5 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 · released 2025-01 · maintained

- **What it does:** A general-purpose evaluator post-trained from Llama-3.1-8B. Handles absolute scoring, yes/no classification and pairwise preference, and writes a short critique. Official Q4/Q8 GGUF and GPTQ builds.
- **Good at:** The most widely used small open generalist judge; works with custom criteria; multilingual (several languages besides English).
- **Weak at:** Needs the Llama-3 chat template and Atla's prompt templates for best results; 8B is not tiny; the company has since focused on its hosted product.
- **What people say:** Launch discussion on Hacker News was brief and positive but light on hands-on detail; independent write-ups warn that any small judge, Selene included, needs checking against human labels.
- **Links:** [Hugging Face](https://huggingface.co/AtlaAI/Selene-1-Mini-Llama-3.1-8B) · [Paper](https://arxiv.org/pdf/2501.17195) · [Home](https://huggingface.co/blog/AtlaAI/selene-1-mini)
- **Family** (as declared on Hugging Face): fine-tuned from [Llama 3.1 8B Instruct](../general-purpose-local-llms/general-purpose-small-chat-and-reasoning-llms-1-14b.md#llama-31-8b-instruct)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42866216)
- **Popularity:** 108 Hugging Face likes · 3,362 recent downloads · licence on record: apache-2.0

### Skywork-Reward-V2 larger siblings (Qwen3-1.7B/4B/8B, Llama-3.2-1B/3B, Llama-3.1-8B)

**neural-model** · by Skywork (Kunlun) · 1.2B-8B params · needs about 4.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 for the Qwen3 variants; Llama community licences for the Llama variants · released 2025-06 · active

- **What it does:** Same recipe as the 0.6B at larger sizes; the 8B is what the authors recommend for most uses. Needs about 4.5 GB at 8-bit for the 4B and about 9 GB at 8-bit for the 8B.
- **Good at:** Best open scalar reward models that fit in 16 GB; Qwen3 variants carry a clean Apache licence.
- **Weak at:** Same single-number output as the 0.6B; Llama variants inherit Llama licence terms; long contexts beyond 16k are out of distribution.
- **What people say:** Commonly used as the 'reference' reward model in recent RL and preference-data work; the RewardBench-2 results dataset maintainers note the seven V2 models are the entries with cleanly formatted per-item files.
- **Links:** [Hugging Face](https://huggingface.co/Skywork/Skywork-Reward-V2-Qwen3-4B) · [Paper](https://arxiv.org/abs/2507.01352v1)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-4B](../general-purpose-local-llms/general-purpose-small-chat-and-reasoning-llms-1-14b.md#qwen3-4b)
- **Discussion:** [1](https://github.com/allenai/reward-bench/issues/273)
- **Popularity:** 11 Hugging Face likes · 2,280 recent downloads · licence on record: apache-2.0

### Skywork-Reward-V2-Qwen3-0.6B

**neural-model** · by Skywork (Kunlun) · 0.6B params · needs about 1.3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-06 · active

- **What it does:** Smallest member of the Skywork-Reward-V2 family: a Qwen3-0.6B with a scalar head that returns one preference score per conversation. Trained on a curated preference-pair mix of about 26 million pairs.
- **Good at:** Very cheap ranking of many candidate answers (best-of-n, data filtering) on CPU or any small GPU; permissive licence.
- **Weak at:** No explanation of its score; trained for 16k-token contexts and the card says not to use system prompts; the card itself recommends the 8B for most uses and the 0.6B only for low-resource settings.
- **What people say:** The model card positions it as the low-resource option, and the whole V2 family is the usual baseline other reward-model papers compare against. The RewardBench maintainers have said the public leaderboard is no longer maintained, so claims about relative quality are mostly authors' own.
- **Links:** [Hugging Face](https://huggingface.co/Skywork/Skywork-Reward-V2-Qwen3-0.6B) · [Paper](https://arxiv.org/abs/2507.01352v1)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3 0.6B and 1.7B](../how-people-use-them-app-level-categories/background-task-models-for-chat-apps.md#qwen3-06b-and-17b)
- **Discussion:** [1](https://github.com/allenai/reward-bench/issues/291) · [2](https://github.com/allenai/reward-bench/issues/273)
- **Popularity:** 14 Hugging Face likes · 19,237 recent downloads · licence on record: apache-2.0

### TRL RewardTrainer and OpenRLHF

**library** · by Hugging Face / OpenRLHF community · memory need unknown · runs on nvidia, amd · licence: Apache-2.0 · released 2023 · active

- **What it does:** Standard open-source libraries for training your own reward model (Bradley-Terry) or using one inside PPO/GRPO loops. Both are heavily maintained.
- **Good at:** Training a small custom reward or judge model from your own preference pairs.
- **Weak at:** Training a 4B-8B RM still needs a good GPU; quality is dominated by data, not code.
- **Research note (no link, unverified):** Both are the default recommendations when someone asks how to fine-tune their own judge; maintenance is active (commits within days).
- **Links:** [Repo](https://github.com/huggingface/trl) · [Home](https://github.com/OpenRLHF/OpenRLHF)
- **Popularity:** 19,893 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/huggingface/trl/pull/1540) · [2](https://github.com/huggingface/trl/pull/508) · [3](https://github.com/huggingface/trl/pull/2127) · [4](https://github.com/huggingface/trl/pull/3072) · [5](https://github.com/huggingface/trl/pull/1181)

### ZTC-Judge (4B, 9B, 27B probes on Qwen3.5)

**neural-model** · by FINAL-Bench / VIDRAFT · 4B, 9B, 27B params · needs about 9.5 GB of memory (estimate) · runs on nvidia, amd · licence: Apache-2.0 base model; probe files, code and tables are the authors' own assets · released 2026-09 · active

- **What it does:** An answer verifier that attaches a small linear or RBF probe to the last hidden state of an unmodified Qwen3.5 model, scoring how likely a question-answer pair is correct from one forward pass with no generated tokens. The 4B and 9B sizes fit in 16 GB; the 27B does not.
- **Good at:** Very cheap scoring once the base model is loaded; ranks answers from any generator.
- **Weak at:** Weakest on safety and disaster content; scores are ranks, not probabilities; tied to one base-model revision; only measured on five domains; not a grounding checker.
- **Research note (no link, unverified):** The card is unusually candid about what it should not be used for.
- **Links:** [Hugging Face](https://huggingface.co/FINAL-Bench/ZTC-Judge-4B)
- **Popularity:** 41 Hugging Face likes · 76 recent downloads · licence on record: apache-2.0

### Flow-Judge-v0.1

**neural-model** · by Flow AI · 3.8B params · needs about 2.5 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 · released 2024-09 · stale

- **What it does:** A Phi-3.5-mini fine-tune built for custom-rubric evaluation of LLM systems (RAG, summarisation, agent steps). Official GGUF, AWQ and llamafile builds.
- **Good at:** Small enough for a CPU or 4 GB GPU; Apache licence; custom rubrics.
- **Weak at:** Not updated since 2024; 3.8B base limits nuance.
- **Research note (no link, unverified):** Appears in small-judge comparisons as a lightweight baseline.
- **Links:** [Hugging Face](https://huggingface.co/flowaicom/Flow-Judge-v0.1)
- **Family** (as declared on Hugging Face): fine-tuned from [microsoft/Phi-3.5-mini-instruct](https://huggingface.co/microsoft/Phi-3.5-mini-instruct)
- **Popularity:** 73 Hugging Face likes · 3,296 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Flow-Judge-v0.1 supports multiple scoring scales, provides qualitative feedback, and generates structured evaluation outputs.” [source](https://huggingface.co/flowaicom/Flow-Judge-v0.1)

### Older open judges (JudgeLM, Skywork-Critic-Llama-3.1-8B, Patronus Lynx 8B)

**neural-model** · by BAAI / Skywork / Patronus AI · 7B-8B params · needs about 5 GB of memory (estimate) · runs on nvidia, amd, apple · licence: JudgeLM: not declared in HF metadata (LLaMA-derived); Skywork-Critic: 'other'; Lynx: CC-BY-NC-4.0 · released 2023-10 · superseded

- **What it does:** 2023-24 judge models: JudgeLM-7B (BAAI) was an early fine-tuned judge, Skywork-Critic is a pairwise critic on Llama-3.1-8B, and Lynx detects hallucinations in RAG answers.
- **Good at:** Historical baselines; Lynx is aimed at RAG faithfulness.
- **Weak at:** Superseded by Selene/CompassJudger/Skywork-V2; Lynx non-commercial; JudgeLM licence unclear.
- **Research note (no link, unverified):** Appear in older comparison tables; little current use.
- **Links:** [Hugging Face](https://huggingface.co/BAAI/JudgeLM-7B-v1.0)
- **Popularity:** 18 Hugging Face likes · 531 recent downloads

### OpenAssistant reward-model-deberta-v3-large-v2

**neural-model** · by OpenAssistant (LAION community) · 0.44B params · needs about 0.9 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, browser · licence: MIT · released 2023-02 · superseded

- **What it does:** A DeBERTa-v3-large encoder with a scalar head, trained on public human-preference sets from 2022-23. One of the first openly released reward models and still the most-downloaded small one.
- **Good at:** Runs on a laptop CPU in milliseconds; trivial to wire into scoring scripts; MIT licence.
- **Weak at:** Short context (encoder limit), old preference data, no knowledge of modern chat or reasoning answers.
- **Research note (no link, unverified):** Still the default 'tiny reward model' in tutorials and course material because it is small and MIT-licensed, even though newer models are stronger.
- **Links:** [Hugging Face](https://huggingface.co/OpenAssistant/reward-model-deberta-v3-large-v2)
- **Popularity:** 247 Hugging Face likes · 9,918 recent downloads · licence on record: mit

### Previous-generation 8B reward models (ArmoRM-Llama3-8B, Skywork-Reward-Llama-3.1-8B-v0.2, Llama-3.1-Tulu-3-8B-RM, Llama-3-OffsetBias-RM-8B)

**neural-model** · by RLHFlow / Skywork / Ai2 / NCSOFT · 8B params · needs about 5 GB of memory (estimate) · runs on nvidia, amd, apple · licence: Llama 3 / 3.1 community licences (Skywork v0.2 card declares none in metadata) · released 2024-05 · superseded

- **What it does:** The 2024 generation of Llama-8B-based reward models. ArmoRM mixes several interpretable reward dimensions (helpfulness, safety, verbosity and so on) through a gating layer into one score; OffsetBias RM was trained to resist stylistic biases; Tulu-3-8B-RM is Ai2's open RLHF reward model.
- **Good at:** Still in wide use as drop-in scorers in existing RLHF pipelines; ArmoRM's per-dimension scores are interpretable.
- **Weak at:** Superseded by Skywork-Reward-V2 at the same size; Llama licences; 4-bit 8B needs roughly 5 GB and quantised reward heads are not well tested.
- **Research note (no link, unverified):** ArmoRM remains one of the most-liked reward models on the Hub (188 likes) but has seen no updates since 2024; people now start from the V2 family instead.
- **Links:** [Hugging Face](https://huggingface.co/RLHFlow/ArmoRM-Llama3-8B-v0.1)
- **Popularity:** 188 Hugging Face likes · 14,367 recent downloads · licence on record: llama3

### Prometheus 2 (7B) and M-Prometheus (3B, 7B, 14B)

**neural-model** · by KAIST AI / Unbabel · 3B-14B params · needs about 4.5 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 for Prometheus-7B-v2.0; M-Prometheus tagged 'other' on Hugging Face (check the licence file) · released 2024-02 · stale

- **What it does:** Open generative judges that follow a rubric you supply and give feedback plus a 1-5 score or a pairwise choice. M-Prometheus (Qwen2.5-based, 2025-04) extends the recipe to many languages. Official GGUF of the 7B exists.
- **Good at:** The original rubric-conditioned open judge, with a maintained evaluation library; good for local reproducible evals.
- **Weak at:** Dated by 2026 standards; the prometheus-eval repository has not been updated since April 2025; fine-tuned judges tend to be tied to the scoring format they were trained on.
- **Research note (no link, unverified):** Still the name people reach for in 'local LLM-as-judge' tutorials; academic studies of fine-tuned judges find they are tied to specific evaluation schemes and are not a general substitute for stronger judges.
- **Links:** [Hugging Face](https://huggingface.co/prometheus-eval/prometheus-7b-v2.0) · [Repo](https://github.com/prometheus-eval/prometheus-eval) · [Paper](https://arxiv.org/html/2405.01535v2)
- **Popularity:** 1,126 GitHub stars · 111 Hugging Face likes · 2,363 recent downloads · licence on record: apache-2.0

### RewardBench (and RewardBench 2)

**library** · by Allen Institute for AI · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024 · stale

- **What it does:** The standard evaluation harness for reward models (sequence-classifier and generative). The public leaderboard is no longer maintained by its authors, though the code is still used to reproduce results.
- **Good at:** Reproducing a reward model's behaviour on a fixed suite; community PRs keep adding loaders.
- **Weak at:** No longer updates a leaderboard; per-item results files have had labelling errors.
- **What people say:** In October 2026 the lead maintainer said they are not maintaining the leaderboard any more, and an issue in the results dataset reports wrong ids in 179 of 188 per-item files.
- **Links:** [Repo](https://github.com/allenai/reward-bench)
- **Discussion:** [1](https://github.com/allenai/reward-bench/issues/291) · [2](https://github.com/allenai/reward-bench/issues/273)
- **Popularity:** 751 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/allenai/reward-bench/issues/137) · [2](https://github.com/allenai/reward-bench/issues/143)

### Skywork-o1-Open-PRM (1.5B, 7B)

**neural-model** · by Skywork · 1.5B, 7B params · needs about 3 GB of memory (estimate) · runs on nvidia, amd, cpu · licence: Skywork community licence (HF tag 'other') · released 2024-11 · stale

- **What it does:** Open step-level reward models for math and code reasoning on Qwen2.5-Math bases. The 1.5B version is among the smallest usable PRMs.
- **Good at:** A PRM small enough for a modest GPU or CPU.
- **Weak at:** Superseded by newer PRMs; custom licence.
- **Research note (no link, unverified):** Still downloaded by people who need a tiny PRM.
- **Links:** [Hugging Face](https://huggingface.co/Skywork/Skywork-o1-Open-PRM-Qwen-2.5-1.5B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen2.5-Math 1.5B Instruct](../mid-size-single-job-llms/small-math-reasoners.md#qwen25-math-15b-instruct)
- **Popularity:** 34 Hugging Face likes · 6,487 recent downloads · licence on record: other

### Skywork-Reward-Gemma-2-27B-v0.2 (Q4, approx)

**neural-model** · by Skywork · 27B params · needs about 18 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: see model card · released 2024-10 · superseded

- **What it does:** Scalar reward model for ranking responses (bf16 is 54.5 GB; Q4 footprint estimated).
- **Good at:** Preference scoring.
- **Weak at:** Superseded by Skywork-Reward-V2 line (smaller).
- **What people say:** One thread reports that the sample code did not reproduce the published scores and gave NaN values when loaded in float16. Maintainers replied that their results held on several machines and recommended pinned package versions and bfloat16 with flash attention.
- **Links:** [Hugging Face](https://huggingface.co/Skywork/Skywork-Reward-Gemma-2-27B-v0.2)
- **Family** (as declared on Hugging Face): fine-tuned from [google/gemma-2-27b-it](https://huggingface.co/google/gemma-2-27b-it)
- **Discussion:** [1](https://huggingface.co/Skywork/Skywork-Reward-Gemma-2-27B-v0.2/discussions/1)
- **Popularity:** 34 Hugging Face likes · 3,792 recent downloads

## Where to watch

- Hugging Face tags: text-classification + 'reward model'; text-ranking
- Skywork, NiuTrans, OpenRubrics, InternLM, PKU-ONELab and Atla on the Hub
- arXiv cs.CL searches for 'generative reward model' and 'LLM-as-a-judge'
- r/LocalLLaMA and r/MachineLearning threads on judges
- allenai/reward-bench issues for community model submissions
