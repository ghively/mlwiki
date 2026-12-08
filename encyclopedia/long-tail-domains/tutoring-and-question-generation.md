# Tutoring and question generation

*Family: [Long-tail domains](README.md) · 16 entries · maturity: early · researched 2026-12-02*

Makes a model teach by asking guiding questions, writes quiz questions and flashcards from text, and schedules reviews so learners remember.

**Uses:** Socratic maths tutoring; Generating quiz and multiple-choice questions; Flashcard creation for spaced repetition; Homework helpers that do not just give the answer; Estimating what a learner knows

## State of play

Open tutoring models are young and research-driven. The clearest releases are ETH Zurich's TutorRL-7B (2025, GRPO training so a Qwen2.5-7B guides instead of solving), its pedagogical reward model, SALT's PedagogicalRL-Qwen3-8B adapter (2026) and Socratic fine-tunes of Qwen and Gemma, mostly maths. Question generation is split between old fine-tuned T5 models (2020 to 2022, still heavily downloaded) and the practical modern route of prompting a small instruct LLM (Qwen3-4B, Gemma-class) with a good template. The strongest non-neural parts of this category are scheduling and modelling: the FSRS spaced-repetition scheduler (now in Anki) and knowledge-tracing libraries such as pyKT. Community sentiment is cautious: LLM-generated flashcards are useful as drafts but writing cards yourself aids learning, and older local models were judged weak at it. Open problems: evaluating whether a tutor actually teaches, safe behaviour with children, and age-appropriate language.

## What's still missing

No open tutor trained for non-maths subjects with verified pedagogy, no small model validated for children's tutoring safety, and no open answer-aware question generator with modern LLM quality at under 1B parameters.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [anki-llm](#anki-llm) | tool-app | ? | ? | cpu, nvidia, apple | MIT | active |
| [FSRS (Free Spaced Repetition Scheduler)](#fsrs-free-spaced-repetition-scheduler) | library | 10 MB | ≤16 GB | cpu, phone, browser | MIT (py-fsrs, fsrs4anki); BSD-3-Clause (fsrs-rs) | active |
| [Gemma 4 31B-it (Q4_K_M)](#gemma-4-31b-it-q4_k_m) | neural-model | 20 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Gemma-4 E4B tutor fine-tune (WintsWorks)](#gemma-4-e4b-tutor-fine-tune-wintsworks) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, apple, phone | CC-BY-NC-4.0 (non-commercial) | active |
| [Hebrew Math Tutor](#hebrew-math-tutor) | neural-model | 3 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 | maintained |
| [PedagogicalRL-Qwen3-8B (LoRA adapter)](#pedagogicalrl-qwen3-8b-lora-adapter) | neural-model | 5.5 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [pyBKT](#pybkt) | library | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [pyKT (knowledge tracing toolkit)](#pykt-knowledge-tracing-toolkit) | library | 1 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [Qwen2.5-1.5B pedagogical reward model](#qwen25-15b-pedagogical-reward-model) | neural-model | 3.2 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-4.0 | maintained |
| [Qwen3-32B (Q4_K_M)](#qwen3-32b-q4_k_m) | neural-model | 21.5 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Qwen3-4B-Instruct-2507 and similar small instruct models as quiz and tutor engines](#qwen3-4b-instruct-2507-and-similar-small-instruct-models-as-quiz-and-tutor-engines) | neural-model | 2.5 GB | ≤16 GB | cpu, nvidia, apple, amd, phone | Apache-2.0 (Qwen3, SmolLM3); Gemma terms for Gemma | active |
| [Qwen3.5-27B (Q4_K_M)](#qwen35-27b-q4_k_m) | neural-model | 18 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [TutorRL-7B and TutorRL-7B-think](#tutorrl-7b-and-tutorrl-7b-think) | neural-model | 5 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 on the Hugging Face card; the code repo LICENSE appears to be CC-BY-4.0, so check before commercial use | maintained |
| [MQAG and distractor models (potsawee T5-large, BART, T5 distractors)](#mqag-and-distractor-models-potsawee-t5-large-bart-t5-distractors) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |
| [SocraticLM](#socraticlm) | neural-model | 5 GB | ≤16 GB | nvidia, apple | custom licence (listed as other; main repo is gated with automatic approval) | stale |
| [T5 question generation (valhalla, patil-suraj, iarfmoose, mrm8488)](#t5-question-generation-valhalla-patil-suraj-iarfmoose-mrm8488) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | MIT (valhalla and the question_generation repo); others Apache-2.0 or unstated | stale |

## Entries

### anki-llm

**tool-app** · by community (raine) · n/a (bring your own model) params · memory need unknown · runs on cpu, nvidia, apple · licence: MIT · released 2025-11 · active

- **What it does:** A CLI and TUI that bulk-generates and improves Anki flashcards with any chat-completion endpoint including Ollama and other OpenAI-compatible servers, editing decks in place via AnkiConnect and adding text-to-speech.
- **Good at:** Reviewable file workflows, in-place deck editing and local-model support; well-documented.
- **Weak at:** Quality depends on the model you pick; not a tutor.
- **What people say:** Hacker News commenters praised the detailed README and the AnkiConnect approach, while others argued that making cards yourself is part of the learning.
- **Links:** [Repo](https://github.com/raine/anki-llm) · [Home](https://anki-llm.raine.dev)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45790443)
- **Popularity:** 312 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45843504) · [2](https://github.com/raine/anki-llm/issues/5) · [3](https://github.com/raine/anki-llm/issues/2)

### FSRS (Free Spaced Repetition Scheduler)

**library** · by open-spaced-repetition community · 21 trainable parameters (FSRS-6) params · needs about 10 MB of memory (estimate) · runs on cpu, phone, browser · licence: MIT (py-fsrs, fsrs4anki); BSD-3-Clause (fsrs-rs) · released 2022 · active

- **What it does:** A spaced-repetition scheduler that models memory as stability and retrievability and can be fitted to a learner's own review history; FSRS-6 landed in 2025 and implementations exist in Python, Rust and Anki.
- **Good at:** Decides when to show each question again using far fewer reviews; tiny, and runs anywhere.
- **Weak at:** Needs review history to personalise; only schedules, it does not create content.
- **What people say:** Hacker News commenters adopt FSRS in flashcard apps and the Python package tracked FSRS-5 and FSRS-6 within months of each release. On the Anki forums, users report mixed first experiences: some find FSRS schedules more cards at 90 percent retention, others do fewer reviews than with SM-2, and comparisons are mostly self-reported; Anki's own FAQ calls it roughly on par with the SM-17 algorithm.
- **Links:** [Repo](https://github.com/open-spaced-repetition/py-fsrs) · [Home](https://github.com/open-spaced-repetition/fsrs4anki)
- **Discussion:** [1](https://news.ycombinator.com/item?id=37960534) · [2](https://github.com/open-spaced-repetition/py-fsrs/pull/104) · [3](https://forums.ankiweb.net/t/struggles-adjusting-to-fsrs/69849) · [4](https://forums.ankiweb.net/t/should-everyone-switch-to-fsrs/45382)
- **Popularity:** 543 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Py-FSRS is a python package that allows developers to easily create their own spaced repetition system using the Free Spaced Repetition Scheduler algorithm .” [source](https://github.com/open-spaced-repetition/py-fsrs)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50669836) · [2](https://news.ycombinator.com/item?id=50668736) · [3](https://news.ycombinator.com/item?id=50667687) · [4](https://news.ycombinator.com/item?id=50662640) · [5](https://github.com/open-spaced-repetition/py-fsrs/pull/82) · [6](https://github.com/open-spaced-repetition/py-fsrs/pull/14)

### Gemma 4 31B-it (Q4_K_M)

**neural-model** · by Google · 31B params · needs about 20 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2026-07 · active

- **What it does:** Dense multimodal instruction model; a general LLM used here as the capable local base for text tasks.
- **Good at:** Long context, multilingual text, image input, strong instruction following.
- **Weak at:** Needs 20+ GB with context; slower than MoE options.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/gemma-4-31B-it-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Gemma 4 31B-it (Q4_K_M)](../mid-size-single-job-llms/small-coding-agents.md#gemma-4-31b-it-q4_k_m)
- **Popularity:** 694 Hugging Face likes · 561,565 recent downloads · licence on record: apache-2.0

### Gemma-4 E4B tutor fine-tune (WintsWorks)

**neural-model** · by community (WintsWorks) · 4B-class effective (Gemma 4 E4B) params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: CC-BY-NC-4.0 (non-commercial) · released 2026-11 · active

- **What it does:** A community Socratic tutor fine-tune of Gemma 4 E4B in GGUF form; one of several 2026 community tutor builds, including German-language Gemma and Granite tutors.
- **Good at:** Tutor behaviour on a phone- or laptop-sized model.
- **Weak at:** Non-commercial licence and unevaluated; one author, no documentation of training data.
- **Research note (no link, unverified):** A couple of thousand downloads; typical of many small tutor fine-tunes appearing on the Hub in late 2026.
- **Links:** [Hugging Face](https://huggingface.co/WintsWorks/gemma-4-e4b-tutor-GGUF)
- **Family** (as declared on Hugging Face): quantized from [unsloth/gemma-4-E4B-it](https://huggingface.co/unsloth/gemma-4-E4B-it)
- **Popularity:** 2,065 recent downloads · licence on record: cc-by-nc-4.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Primary use: Lightweight local tutoring, debugging walkthroughs, and self-study (especially when paired with RAG over textbooks or course notes).” [source](https://huggingface.co/WintsWorks/gemma-4-e4b-tutor-GGUF)

### Hebrew Math Tutor

**neural-model** · by Intel · 4.4B params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 · released 2025-09 · maintained

- **What it does:** Fine-tune of a Qwen 4B model that solves and explains maths problems in Hebrew with step-by-step reasoning.
- **Good at:** Non-English maths tutoring in a model that fits on a laptop GPU.
- **Weak at:** Hebrew maths only; a solver more than a Socratic tutor.
- **Research note (no link, unverified):** Tiny uptake (about 50 monthly downloads) but a rare non-English tutor from a major vendor.
- **Links:** [Hugging Face](https://huggingface.co/Intel/hebrew-math-tutor-v1)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-4B-Thinking-2507](../mid-size-single-job-llms/small-math-reasoners.md#qwen3-4b-thinking-2507)
- **Popularity:** 9 Hugging Face likes · 50 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Hebrew Math Tutor is a specialized mathematical reasoning model that provides step-by-step solutions to math problems in Hebrew.” [source](https://huggingface.co/Intel/hebrew-math-tutor-v1)

### PedagogicalRL-Qwen3-8B (LoRA adapter)

**neural-model** · by SALT-NLP (Stanford) · 8B base plus LoRA adapter params · needs about 5.5 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** A LoRA adapter on Qwen3-8B reproducing the PedagogicalRL tutoring method as the baseline for the Sherpa adaptive-teaching paper; replies are structured reasoning plus a student-facing output or an end signal.
- **Good at:** Newest open tutoring adapter with a permissive licence and a clean serving recipe.
- **Weak at:** Needs the prompts from the Sherpa code repository and an SGLang or similar LoRA-capable server.
- **Research note (no link, unverified):** Too new for community discussion.
- **Links:** [Hugging Face](https://huggingface.co/SALT-NLP/PedagogicalRL-Qwen3-8B) · [Repo](https://github.com/SALT-NLP/Sherpa)
- **Family** (as declared on Hugging Face): adapter on [Qwen/Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B)
- **Popularity:** 13 GitHub stars · 61 recent downloads · licence on record: apache-2.0

### pyBKT

**library** · by CAHLR (UC Berkeley) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2017-05 · active

- **What it does:** Python implementation of Bayesian Knowledge Tracing with extensions (forgetting, item difficulty) that estimates whether a learner knows a skill from right or wrong answers.
- **Good at:** A transparent, tiny statistical alternative to neural knowledge tracing; fits in seconds on a CPU.
- **Weak at:** Needs skill-tagged problem data and assumes discrete skills.
- **What people say:** Users describe Bayesian Knowledge Tracing as the simplest knowledge-tracing model, a probability update fitted with expectation maximisation. One GitHub user could not read the current knowledge state from the Model class and only saw the step-0 prior.
- **Links:** [Repo](https://github.com/CAHLR/pyBKT)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44027560) · [2](https://github.com/CAHLR/pyBKT/issues/19)
- **Popularity:** 296 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Python implementation of the Bayesian Knowledge Tracing algorithm and variants, estimating student cognitive mastery from problem solving sequences.” [source](https://github.com/CAHLR/pyBKT)
- **Discussions that name it:** [1](https://github.com/CAHLR/pyBKT/issues/40) · [2](https://github.com/CAHLR/pyBKT/issues/20)

### pyKT (knowledge tracing toolkit)

**library** · by pykt-team · n/a (many small models such as DKT and SAKT) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022 · maintained

- **What it does:** A Python library that benchmarks deep knowledge-tracing models, which estimate a learner's mastery from their answer history so the next question can be chosen.
- **Good at:** Compares many knowledge-tracing models on standard education datasets.
- **Weak at:** Research-grade; users report data preprocessing bugs on some datasets.
- **What people say:** Issues are about dataset preprocessing errors and which metric to report, typical of a research benchmark library.
- **Links:** [Repo](https://github.com/pykt-team/pykt-toolkit)
- **Discussion:** [1](https://github.com/pykt-team/pykt-toolkit/issues/124) · [2](https://github.com/pykt-team/pykt-toolkit/issues/147)
- **Popularity:** 466 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/pykt-team/pykt-toolkit/issues/144) · [2](https://github.com/pykt-team/pykt-toolkit/issues/190) · [3](https://github.com/pykt-team/pykt-toolkit/issues/131)

### Qwen2.5-1.5B pedagogical reward model

**neural-model** · by ETH Zurich (eth-nlped) · 1.5B params · needs about 3.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-4.0 · released 2025-02 · maintained

- **What it does:** A text classifier that scores whether a tutor reply is pedagogically good, useful for evaluating or training tutors.
- **Good at:** A small judge for tutoring replies.
- **Weak at:** Narrow, tied to the TutorRL research setting.
- **Research note (no link, unverified):** Small adoption (hundreds of downloads); no discussion found.
- **Links:** [Hugging Face](https://huggingface.co/eth-nlped/Qwen2.5-1.5B-pedagogical-rewardmodel)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct)
- **Popularity:** 5 Hugging Face likes · 961 recent downloads · licence on record: cc-by-4.0

### Qwen3-32B (Q4_K_M)

**neural-model** · by Alibaba Qwen · 32B params · needs about 21.5 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-06 · active

- **What it does:** Dense LLM with a thinking mode; 19.8 GB Q4_K_M file.
- **Good at:** Step-by-step explanations, rubric-style judging, reasoning.
- **Weak at:** Slow on Apple Silicon versus MoE; thinking mode costs tokens.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Qwen3-32B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen/Qwen3-32B](https://huggingface.co/Qwen/Qwen3-32B)
- **Popularity:** 104 Hugging Face likes · 60,856 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50449829) · [2](https://news.ycombinator.com/item?id=50110478)

### Qwen3-4B-Instruct-2507 and similar small instruct models as quiz and tutor engines

**neural-model** · by Alibaba Qwen (also Google Gemma 3n/4, HuggingFace SmolLM3) · 4.0B (SmolLM3 3.1B) params · needs about 2.5 GB of memory (estimate) · runs on cpu, nvidia, apple, amd, phone · licence: Apache-2.0 (Qwen3, SmolLM3); Gemma terms for Gemma · released 2025-08 · active

- **What it does:** General small instruction-tuned models prompted with a tutoring or quiz template; the practical route for question and flashcard generation today.
- **Good at:** Flexible: multiple-choice, short-answer, hints and flashcards in one model with strong quantised builds.
- **Weak at:** Will answer instead of tutoring unless prompted; needs checking for factual errors, especially for children.
- **What people say:** A 2023 flashcard comparison found local Llama-2 era models made limited sense for flashcards unless run at scale, and newer small models have mostly been adopted via tools such as anki-llm; HN commenters stress hand-writing cards aids learning but LLM drafts help busy learners.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507)
- **Family** (as declared on Hugging Face): others here built on it: [CE-RM-4B](../agents-safety/judges-and-reward-models.md#ce-rm-4b), [Molmo2 (4B / 8B)](../vision/video-question-answering-small-video-llms.md#molmo2-4b--8b), [CyberSecQwen-4B](../security-ops/security-domain-and-offensive-security-llms.md#cybersecqwen-4b), [Plano and Plano-Orchestrator (4B)](../agents-safety/model-routers.md#plano-and-plano-orchestrator-4b), [recipe-lens-4b](../long-tail-domains/recipe-generation.md#recipe-lens-4b), [TCAndon-Router](../agents-safety/model-routers.md#tcandon-router)
- **Discussion:** [1](https://www.alexejgossmann.com/LLMs-for-spaced-repetition/) · [2](https://news.ycombinator.com/item?id=45790443)
- **Popularity:** 1,056 Hugging Face likes · 17,200,741 recent downloads · licence on record: apache-2.0

### Qwen3.5-27B (Q4_K_M)

**neural-model** · by Alibaba Qwen · 27B params · needs about 18 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2026-03 · active

- **What it does:** Dense general LLM; 16.7 GB Q4_K_M file plus context.
- **Good at:** Reasoning, instruction following, multilingual text.
- **Weak at:** Slower per token than the A3B MoE variants.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Qwen3.5-27B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen3.5-27B (Q4_K_M)](../mid-size-single-job-llms/small-coding-agents.md#qwen35-27b-q4_k_m)
- **Popularity:** 508 Hugging Face likes · 460,084 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50343478) · [2](https://news.ycombinator.com/item?id=49165158)

### TutorRL-7B and TutorRL-7B-think

**neural-model** · by ETH Zurich (eth-nlped) · 7.6B params · needs about 5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 on the Hugging Face card; the code repo LICENSE appears to be CC-BY-4.0, so check before commercial use · released 2025-05 · maintained

- **What it does:** A Qwen2.5-7B-Instruct fine-tuned with multi-turn reinforcement learning against a simulated student so it scaffolds and asks guiding questions on maths problems instead of giving the answer; the think variant plans in tags first.
- **Good at:** Socratic maths tutoring with no human labels needed in training; community GGUF builds exist.
- **Weak at:** Maths only; training needs four-GPU setups and the repo reports tensor-size errors in some runs.
- **What people say:** A research recipe with a modest user base; issues are about training errors and dataset sizes rather than inference.
- **Links:** [Hugging Face](https://huggingface.co/eth-nlped/TutorRL-7B) · [Repo](https://github.com/eth-lre/PedagogicalRL) · [Paper](https://arxiv.org/abs/2505.15607)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct)
- **Discussion:** [1](https://github.com/eth-lre/PedagogicalRL/issues/2) · [2](https://github.com/eth-lre/PedagogicalRL/issues/3)
- **Popularity:** 55 GitHub stars · 9 Hugging Face likes · 712 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “TutorRL-7B is a fine-tuned variant of Qwen/Qwen2.5-7B-Instruct, trained to act as a math tutor rather than a solver.” [source](https://huggingface.co/eth-nlped/TutorRL-7B)

### MQAG and distractor models (potsawee T5-large, BART, T5 distractors)

**neural-model** · by community (potsawee, voidful, fares7elsadek) · 770M (T5-large) and smaller params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2023-02 · stale

- **What it does:** Models that generate a question and answer together or produce wrong-answer distractors from a context, giving a path to multiple-choice questions.
- **Good at:** Multiple-choice generation without a big LLM.
- **Weak at:** Quality of distractors varies; trained on RACE and SQuAD data.
- **What people say:** A user on a T5 question model's Hub page asks whether it can generate multiple-choice questions, showing the common need; most now do this with an instruct LLM instead.
- **Links:** [Hugging Face](https://huggingface.co/potsawee/t5-large-generation-race-Distractor)
- **Discussion:** [1](https://huggingface.co/mrm8488/t5-base-finetuned-question-generation-ap/discussions/2)
- **Popularity:** 12 Hugging Face likes · 139 recent downloads · licence on record: apache-2.0

### SocraticLM

**neural-model** · by CogBase (USTC) · 7.6B (Qwen2.5-Math-7B base) plus Llama, GLM variants params · needs about 5 GB of memory (estimate) · runs on nvidia, apple · licence: custom licence (listed as other; main repo is gated with automatic approval) · released 2024-10 · stale

- **What it does:** Maths tutors trained on Socratic teaching dialogues that respond to student mistakes with guiding questions.
- **Good at:** Socratic style maths dialogue, with GGUF builds of the Qwen2.5-Math version.
- **Weak at:** Custom gated licence; maths only; low download counts.
- **Research note (no link, unverified):** Small adoption; hobbyist adapters and GGUFs exist but no discussion found.
- **Links:** [Hugging Face](https://huggingface.co/CogBase-USTC/SocraticLM)
- **Popularity:** 16 Hugging Face likes · 43 recent downloads · licence on record: other

### T5 question generation (valhalla, patil-suraj, iarfmoose, mrm8488)

**neural-model** · by community · 60M (small) to 220M (base) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT (valhalla and the question_generation repo); others Apache-2.0 or unstated · released 2020 · stale

- **What it does:** Fine-tuned T5 models that extract answer spans and write questions from a passage (answer-aware and end-to-end), the classic cheap quiz generators.
- **Good at:** CPU-only generation of simple factual questions from a paragraph.
- **Weak at:** Factual short questions only, brittle pipelines and English; fine-tuned on SQuAD so distractors and higher-order questions are not covered.
- **What people say:** The pipeline repo's most discussed issues are crashes when the extracted answer text no longer matches the sentence because of whitespace or encoding changes, a fragility many users hit.
- **Links:** [Hugging Face](https://huggingface.co/valhalla/t5-base-qg-hl) · [Repo](https://github.com/patil-suraj/question_generation)
- **Discussion:** [1](https://github.com/patil-suraj/question_generation/issues/11) · [2](https://github.com/patil-suraj/question_generation/issues/78)
- **Popularity:** 1,138 GitHub stars · 12 Hugging Face likes · 495 recent downloads · licence on record: mit

## Where to watch

- huggingface.co/eth-nlped
- github.com/eth-lre/PedagogicalRL
- github.com/open-spaced-repetition
- github.com/pykt-team
- r/LocalLLaMA tutoring and flashcard threads
- r/Anki
