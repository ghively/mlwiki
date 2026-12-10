# Automated essay and short-answer grading

*Family: [Long-tail domains](README.md) · 8 entries · maturity: moving-fast · researched 2026-12-02*

Scores student writing or short answers against a rubric using trained scoring models or a language model acting as a judge.

**Uses:** Giving practice feedback on essays (for example IELTS-style writing); First-pass scoring of short answers for a teacher to review; Running a rubric-based judge model locally on private student text

## State of play

Two approaches coexist. Trained scorers (fine-tuned DeBERTa, RoBERTa or small LLMs) turn an essay into a score or several rubric scores, usually trained on one competition or exam dataset such as the Kaggle Automated Essay Scoring 2.0 data, so they generalise poorly to new prompts. Open judge models (the Prometheus family) take a rubric and a reference and return a 1 to 5 score with written feedback, and the 7B version fits in a consumer GPU. The older feature-based EASE engine from edX is archived. Model cards stress validating on your own essays, and none of the open models found are certified for high-stakes marking.

## What's still missing

No open, bias-audited scorer exists that generalises across prompts and grade levels; short-answer grading has almost no maintained open models (one LoRA on Gemma was all that was found). Most models are single-dataset fine-tunes.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [DeBERTa-v3-base](#deberta-v3-base) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [IELTS_essay_scoring](#ielts_essay_scoring) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [M-Prometheus (3B, 7B, 14B)](#m-prometheus-3b-7b-14b) | neural-model | 2 GB | ≤16 GB | nvidia, apple, cpu | unknown (check each model card) | maintained |
| [Prometheus 2 (7B)](#prometheus-2-7b) | neural-model | 5 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 (training feedback data is subject to OpenAI terms) | maintained |
| [Qwen3-32B (Q4_K_M)](#qwen3-32b-q4_k_m) | neural-model | 21.5 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Qwen3.5-27B (Q4_K_M)](#qwen35-27b-q4_k_m) | neural-model | 18 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Smollm2-360M-Essay-Scoring](#smollm2-360m-essay-scoring) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [EASE (Enhanced AI Scoring Engine)](#ease-enhanced-ai-scoring-engine) | classical-method | 0.5 GB | ≤16 GB | cpu | AGPL-3.0 | superseded |

## Entries

### DeBERTa-v3-base

**neural-model** · by Microsoft · 0.086B backbone plus embeddings params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2021 · maintained

- **What it does:** General language-understanding encoder commonly used as the starting point for essay or answer scoring fine-tunes.
- **Good at:** Strong small encoder you can fine-tune on a few thousand scored essays on one GPU.
- **Weak at:** You must bring labelled data; zero-shot it scores nothing.
- **Research note (no link, unverified):** Hub essay-scoring repos mostly use DistilBERT, RoBERTa or small LLM bases instead.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/deberta-v3-base)
- **Family** (as declared on Hugging Face): others here built on it: [FinerWeb quality classifier (line level)](../documents-text/readability-and-text-quality-scoring-readability-formulas-fineweb-edu-.md#finerweb-quality-classifier-line-level), [agentlans deberta-v3-base-readability-v2](../documents-text/readability-and-text-quality-scoring-readability-formulas-fineweb-edu-.md#agentlans-deberta-v3-base-readability-v2), [NLI cross-encoders (DeBERTa-v3, BART-MNLI, finecat-nli)](../agents-safety/hallucination-and-grounding-checks.md#nli-cross-encoders-deberta-v3-bart-mnli-finecat-nli), [PIGuard (formerly InjecGuard)](../tiny-tinyml-on-device/tiny-jailbreak-guard-classifiers.md#piguard-formerly-injecguard), [ProtectAI deberta-v3-base-prompt-injection-v2](../agents-safety/prompt-injection-detection.md#protectai-deberta-v3-base-prompt-injection-v2)
- **Popularity:** 462 Hugging Face likes · 1,901,466 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “DeBERTa improves the BERT and RoBERTa models using disentangled attention and enhanced mask decoder.” [source](https://huggingface.co/microsoft/deberta-v3-base)

### IELTS_essay_scoring

**neural-model** · by community (KevSun) · unknown (RoBERTa-class) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024 · maintained

- **What it does:** Text classifier that scores English IELTS essays on Task Achievement, Coherence and Cohesion, Vocabulary, Grammar and Overall, trained on about 18,000 essays with official scores.
- **Good at:** Quick multi-dimension band estimates on a CPU.
- **Weak at:** Specific to IELTS-style essays; the author says it could only replace human raters to some degree; output scaling in the sample code is simplistic.
- **Research note (no link, unverified):** The most-liked essay scoring model found on the Hub.
- **Links:** [Hugging Face](https://huggingface.co/KevSun/IELTS_essay_scoring) · [Paper](https://arxiv.org/abs/2406.01198)
- **Popularity:** 22 Hugging Face likes · 42 recent downloads · licence on record: mit

### M-Prometheus (3B, 7B, 14B)

**neural-model** · by Unbabel and prometheus-eval collaborators · 3B to 14B params · needs about 2 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: unknown (check each model card) · released 2025-04 · maintained

- **What it does:** Multilingual follow-up to Prometheus that judges responses against rubrics in several languages.
- **Good at:** Rubric grading beyond English; three sizes so the 3B and quantised 7B fit small GPUs.
- **Weak at:** Less documented than Prometheus 2; one open issue reports results that vary with temperature.
- **What people say:** Users in the toolkit tracker ask about reproducibility with sampling temperature.
- **Links:** [Repo](https://github.com/prometheus-eval/prometheus-eval)
- **Discussion:** [1](https://github.com/prometheus-eval/prometheus-eval/issues)
- **Popularity:** 1,126 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/prometheus-eval/prometheus-eval/issues/25) · [2](https://github.com/prometheus-eval/prometheus-eval/issues/32) · [3](https://github.com/prometheus-eval/prometheus-eval/issues/11)

### Prometheus 2 (7B)

**neural-model** · by KAIST AI and collaborators (prometheus-eval) · 7B params · needs about 5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 (training feedback data is subject to OpenAI terms) · released 2024-05 · maintained

- **What it does:** Mistral-7B-based open judge model that grades one response from 1 to 5 against a rubric and reference answer with written feedback, or compares two responses. GGUF builds exist; the 8x7B sibling is too large for 16 GB.
- **Good at:** Rubric-driven scoring and feedback with private data kept local, which suits short-answer and essay marking experiments.
- **Weak at:** English only; needs its exact prompt template; the fixed 1 to 5 scale; toolkit still described as beta.
- **What people say:** Open issues ask for score ranges beyond 1 to 5, report score-extraction regex errors, and ask about Korean and quantised support.
- **Links:** [Hugging Face](https://huggingface.co/prometheus-eval/prometheus-7b-v2.0) · [Repo](https://github.com/prometheus-eval/prometheus-eval)
- **Discussion:** [1](https://github.com/prometheus-eval/prometheus-eval/issues)
- **Popularity:** 1,126 GitHub stars · 111 Hugging Face likes · 2,363 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/prometheus-eval/prometheus-eval/issues/11) · [2](https://github.com/prometheus-eval/prometheus-eval/issues/25)

### Qwen3-32B (Q4_K_M)

**neural-model** · by Alibaba Qwen · 32B params · needs about 21.5 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-06 · active

- **What it does:** Dense LLM with a thinking mode; 19.8 GB Q4_K_M file.
- **Good at:** Step-by-step explanations, rubric-style judging, reasoning.
- **Weak at:** Slow on Apple Silicon versus MoE; thinking mode costs tokens.
- **What people say:** One thread asks whether vLLM can load Qwen3 GGUF files and reports a validation error that the GGUF architecture is not supported in that vLLM version. The thread has no confirmed fix.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Qwen3-32B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen3-32B](../general-purpose-local-llms/general-purpose-32-gb-class-llms-20-36b-quantized-to-fit-24-28-gb.md#qwen3-32b)
- **Discussion:** [1](https://huggingface.co/Qwen/Qwen3-32B-GGUF/discussions/3)
- **Popularity:** 104 Hugging Face likes · 60,856 recent downloads · licence on record: apache-2.0

### Qwen3.5-27B (Q4_K_M)

**neural-model** · by Alibaba Qwen · 27B params · needs about 18 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2026-03 · active

- **What it does:** Dense general LLM; 16.7 GB Q4_K_M file plus context.
- **Good at:** Reasoning, instruction following, multilingual text.
- **Weak at:** Slower per token than the A3B MoE variants.
- **What people say:** One commenter has used it as a solid chat model since it came out, though the dense 27B is slow for agentic work on an M1 Max because prompt prefill becomes the bottleneck. Another says they have used the full-precision version in internal products for a long time and found its output quality stable.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Qwen3.5-27B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen3.5-27B (Q4_K_M)](../mid-size-single-job-llms/small-coding-agents.md#qwen35-27b-q4_k_m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50789820) · [2](https://news.ycombinator.com/item?id=50755787)
- **Popularity:** 508 Hugging Face likes · 460,084 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50343478) · [2](https://news.ycombinator.com/item?id=48929708)

### Smollm2-360M-Essay-Scoring

**neural-model** · by community (jatinmehra) · 0.4B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2024 · maintained

- **What it does:** SmolLM2-360M-Instruct fine-tuned as a classifier that scores English essays on a 0 to 5 scale mapped to 1 to 6, trained on the Kaggle Automated Essay Scoring 2.0 data.
- **Good at:** Very small and cheap to run locally.
- **Weak at:** Optimised for the Kaggle dataset, may not generalise; not for creative writing, plagiarism or non-English text; author tells users to validate first.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/jatinmehra/Smollm2-360M-Essay-Scoring)
- **Family** (as declared on Hugging Face): fine-tuned from [SmolLM2 135M / 360M / 1.7B Instruct (as distillation bases)](../tiny-tinyml-on-device/task-distilled-specialist-small-lms-teacher-to-student-single-task-270.md#smollm2-135m--360m--17b-instruct-as-distillation-bases)
- **Popularity:** 2 Hugging Face likes · 56 recent downloads · licence on record: mit
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The model is not designed for creative writing evaluation, detecting plagiarism, or scoring in languages other than English.” “The model’s performance is optimized for the Kaggle dataset and may not generalize well to other datasets.” “Potential biases may arise from the training data, such as over-representation or under-representation of certain essay topics or writing styles.” [source](https://huggingface.co/jatinmehra/Smollm2-360M-Essay-Scoring)

### EASE (Enhanced AI Scoring Engine)

**classical-method** · by edX (openedx-unsupported) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 · released unknown · superseded

- **What it does:** Library for machine-learning classification of free text, with student essay scoring as the main use; you write your own code around it.
- **Good at:** Historic CPU-only baseline in the Open edX world.
- **Weak at:** Archived and read-only since February 2024.
- **Research note (no link, unverified):** Moved to an unsupported organisation before being archived.
- **Links:** [Repo](https://github.com/edx/ease)
- **Popularity:** 215 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://github.com/openedx-unsupported/ease/issues/44) · [2](https://github.com/openedx-unsupported/ease/pull/51)

## Where to watch

- prometheus-eval on GitHub and Hugging Face
- Kaggle Learning Agency Lab essay competitions
- Hugging Face text-classification models tagged essay scoring
- r/Teachers and r/LocalLLaMA threads on local grading
