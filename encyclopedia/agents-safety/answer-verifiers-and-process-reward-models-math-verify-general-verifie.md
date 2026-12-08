# Answer verifiers and process reward models (Math-Verify, general-verifier, step-level PRMs)

*Family: [Agents & safety](README.md) · 15 entries · maturity: moving-fast · researched 2026-12-02*

Tools and small models that decide whether a model's final answer matches a reference (answer verifiers) or score each reasoning step for correctness (process reward models).

**Uses:** Reward signal for reinforcement learning on math and reasoning (RLVR); Grade evals where answers are written in different but equivalent forms; Best-of-N selection and step-level search at inference; Filter synthetic reasoning data

## State of play

For math, a rule-based verifier is the workhorse: Hugging Face's Math-Verify parses LaTeX and plain expressions, normalises them with SymPy-based tooling and checks equivalence; it is the default grader in many RL and eval stacks. Where answers are free-form (physics, chemistry, text), small LLM verifiers fill in: TIGER-Lab's 1.5B general-verifier, xVerify (0.5B to 32B, non-commercial) and CompassVerifier (3B, 7B, 32B). Process reward models score steps instead of final answers: Qwen2.5-Math-PRM-7B is by far the most downloaded, with Skywork-o1 PRMs, ThinkPRM and GenPRM (generative PRMs that write a verification chain of thought), ReasonFlux-PRM and IBM's Granite math PRM following. Rule-based verifiers have edge-case bugs that can reward wrong answers (shorthand LaTeX, restating the question), which matters when they drive RL. PRMs are usually domain-specific (math) and many are older than the current reasoning models, so their step formats may not match today's long chains of thought.

## What's still missing

Few open PRMs are trained on long chain-of-thought traces from current reasoning models, and almost none cover code or agent trajectories; small open verifiers beyond math have little independent evaluation.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [CompassVerifier (3B, 7B, 32B)](#compassverifier-3b-7b-32b) | neural-model | 2.5 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 | maintained |
| [Executable and rule verifiers (unit tests, exact match, regex, schema)](#executable-and-rule-verifiers-unit-tests-exact-match-regex-schema) | classical-method | ? | ? | cpu | n/a | active |
| [general-verifier (TIGER-Lab)](#general-verifier-tiger-lab) | neural-model | 1.5 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 | maintained |
| [GenPRM (1.5B and 7B)](#genprm-15b-and-7b) | neural-model | 1.5 GB | ≤16 GB | nvidia, amd, apple, cpu | MIT | maintained |
| [Granite-3.3-8B Math PRM v2](#granite-33-8b-math-prm-v2) | neural-model | 6 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 | active |
| [Math-Verify](#math-verify) | library | ? | ? | cpu | Apache-2.0 | active |
| [Qwen2.5-Math-PRM-7B](#qwen25-math-prm-7b) | neural-model | 5 GB | ≤16 GB | nvidia, amd, apple, cpu | Qwen licence (listed as 'other' on the Hub) | maintained |
| [ReasonFlux-PRM (1.5B and 7B)](#reasonflux-prm-15b-and-7b) | neural-model | 1.5 GB | ≤16 GB | nvidia, amd, apple, cpu | Check card | maintained |
| [SymPy / latex2sympy2_extended equivalence checking](#sympy--latex2sympy2_extended-equivalence-checking) | classical-method | ? | ? | cpu | BSD-3-Clause (SymPy); check latex2sympy2_extended | active |
| [ThinkPRM (1.5B and 14B)](#thinkprm-15b-and-14b) | neural-model | 1.5 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 | maintained |
| [xVerify (0.5B to 32B)](#xverify-05b-to-32b) | neural-model | 0.5 GB | ≤16 GB | nvidia, amd, apple, cpu | CC-BY-NC-ND-4.0 (non-commercial, no derivatives) | maintained |
| [Math-Shepherd PRM (Mistral-7B)](#math-shepherd-prm-mistral-7b) | neural-model | 5 GB | ≤16 GB | nvidia, amd, apple, cpu | Not stated on the card | superseded |
| [RLHFlow Llama3.1-8B-PRM](#rlhflow-llama31-8b-prm) | neural-model | 6 GB | ≤16 GB | nvidia, amd, apple, cpu | Not stated on the card | superseded |
| [Skywork-o1-Open-PRM (1.5B and 7B)](#skywork-o1-open-prm-15b-and-7b) | neural-model | 1.5 GB | ≤16 GB | nvidia, amd, apple, cpu | Skywork licence (listed as 'other') | stale |
| [VersaPRM](#versaprm) | neural-model | 3 GB | ≤16 GB | nvidia, amd, apple, cpu | Check card | stale |

## Entries

### CompassVerifier (3B, 7B, 32B)

**neural-model** · by OpenCompass · 3.4B and 7.6B (32B too large) params · needs about 2.5 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 · released 2025-07 · maintained

- **What it does:** Lightweight verifier models for judging LLM answers across subjects, from the OpenCompass team, trained with an accompanying verification benchmark.
- **Good at:** Apache licence; handles abnormal or invalid responses explicitly.
- **Weak at:** Limited uptake so far.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Little community discussion found.
- **Links:** [Hugging Face](https://huggingface.co/opencompass/CompassVerifier-3B)
- **Popularity:** 7 Hugging Face likes · 240 recent downloads · licence on record: apache-2.0

### Executable and rule verifiers (unit tests, exact match, regex, schema)

**classical-method** · by community · memory need unknown · runs on cpu · licence: n/a · released n/a · active

- **What it does:** The oldest verifier: run the code against tests, compare strings or check a schema and give a 0/1 reward with no model.
- **Good at:** Cheap, exact and hard to game when well designed.
- **Weak at:** Only works when answers have a checkable form.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Standard choice for code RL and structured-output tasks.

### general-verifier (TIGER-Lab)

**neural-model** · by TIGER-Lab · 1.5B (Qwen2.5-Math-1.5B) params · needs about 1.5 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 · released 2025-04 · maintained

- **What it does:** A small generative verifier used in General-Reasoner: given a question, ground-truth answer and a student answer, it outputs a final yes/no on equivalence without solving the problem itself.
- **Good at:** Handles free-form and multi-domain answers where Math-Verify cannot parse; tiny; GGUFs exist.
- **Weak at:** Single-pass judgement can be fooled by formatting or long answers; trained on one data recipe.
- **What people say:** A GitHub user asks what data the verifier was trained on, since the paper's description of how its Gemini-generated labels were produced is unclear to them.
- **Links:** [Hugging Face](https://huggingface.co/TIGER-Lab/general-verifier) · [Repo](https://github.com/TIGER-AI-Lab/General-Reasoner)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-Math-1.5B](https://huggingface.co/Qwen/Qwen2.5-Math-1.5B)
- **Discussion:** [1](https://github.com/TIGER-AI-Lab/General-Reasoner/issues/1)
- **Popularity:** 233 GitHub stars · 21 Hugging Face likes · 667 recent downloads · licence on record: apache-2.0

### GenPRM (1.5B and 7B)

**neural-model** · by GenPRM authors · 1.8B and 7.6B params · needs about 1.5 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: MIT · released 2025-04 · maintained

- **What it does:** Generative process reward model that reasons about each step (with optional code execution) before scoring, built on DeepSeek-R1-Distill models.
- **Good at:** Test-time scaling of the verifier itself; MIT licence.
- **Weak at:** Slow because it generates reasoning per step.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Appears in PRM comparison papers.
- **Links:** [Hugging Face](https://huggingface.co/GenPRM/GenPRM-7B)
- **Family** (as declared on Hugging Face): fine-tuned from [deepseek-ai/DeepSeek-R1-Distill-Qwen-7B](https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B)
- **Popularity:** 6 Hugging Face likes · 121 recent downloads · licence on record: mit

### Granite-3.3-8B Math PRM v2

**neural-model** · by IBM · 8B params · needs about 6 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** Step-level math PRM fine-tuned from Granite 3.3 8B Instruct.
- **Good at:** Apache licence from a major vendor; moderate downloads.
- **Weak at:** Math only.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: About 2,600 downloads; no discussion found.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-3.3-8b-math-prm-v2)
- **Family** (as declared on Hugging Face): fine-tuned from [ibm-granite/granite-3.3-8b-instruct](https://huggingface.co/ibm-granite/granite-3.3-8b-instruct)
- **Popularity:** 15 Hugging Face likes · 2,643 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Granite 3.3 8B Math PRM v2 is a finetuned version of the 8-billion parameter language model, Granite-3.3-8B-Instruct, built for use a generative process reward model (PRM) for process supervision in mathematical reasoning.” “Granite 3.3 8B Math PRM v2 is finetuned version of Granite-3.3-8B-Instruct, which gives the language model the ability of process supervision on mathematical reasoning steps by assessing the correctness of each step of a reasoning chain.” [source](https://huggingface.co/ibm-granite/granite-3.3-8b-math-prm-v2)

### Math-Verify

**library** · by Hugging Face · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2025-01 · active

- **What it does:** Python library that extracts answers from LLM output (LaTeX, plain expressions, literal strings) and verifies mathematical equivalence with SymPy-based normalisation, handling sets, intervals, matrices, units and relations.
- **Good at:** Much more tolerant of formatting differences than string matching; the usual reward function for math RL and the grader inside many eval harnesses; no GPU.
- **Weak at:** Edge cases remain: open reports show shorthand like \frac\pi4 being mangled (which can verify a wrong answer), default parsing giving credit to answers that merely restate the problem, and equivalent chained relations rejected.
- **What people say:** A team using it as the reference grader for RL reward tests reported that a response copying the problem statement verified as correct on 32 of 500 MATH-500 problems; another issue traced a normalisation bug to latex2sympy2_extended.
- **Links:** [Repo](https://github.com/huggingface/Math-Verify)
- **Discussion:** [1](https://github.com/huggingface/Math-Verify/issues/105) · [2](https://github.com/huggingface/Math-Verify/issues/102)
- **Popularity:** 1,212 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “A robust mathematical expression evaluation system designed for assessing Large Language Model outputs in mathematical tasks.” [source](https://github.com/huggingface/Math-Verify)
- **Discussions that name it:** [1](https://github.com/huggingface/Math-Verify/issues/15) · [2](https://github.com/huggingface/Math-Verify/issues/24) · [3](https://github.com/huggingface/Math-Verify/issues/30) · [4](https://github.com/huggingface/Math-Verify/issues/36)

### Qwen2.5-Math-PRM-7B

**neural-model** · by Alibaba Qwen · 7B (72B also exists) params · needs about 5 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Qwen licence (listed as 'other' on the Hub) · released 2025-01 · maintained

- **What it does:** A math process reward model that scores each reasoning step; trained from Qwen2.5-Math-7B-Instruct and widely used for best-of-N and RL.
- **Good at:** By far the most downloaded PRM (hundreds of thousands of pulls); easy to plug in.
- **Weak at:** Math only; step format from non-reasoning models; not designed for today's long thinking traces.
- **Research note (no link, unverified):** Its huge download count versus every other PRM suggests it is the default baseline.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen2.5-Math-PRM-7B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-Math-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-Math-7B-Instruct)
- **Popularity:** 90 Hugging Face likes · 694,904 recent downloads · licence on record: other

### ReasonFlux-PRM (1.5B and 7B)

**neural-model** · by Gen-Verse (Princeton/UIUC) · 1.5B and 7B params · needs about 1.5 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Check card · released 2025-06 · maintained

- **What it does:** A trajectory-aware PRM that scores both intermediate thinking steps and final answers, intended for data selection and RL as well as test-time search.
- **Good at:** Designed for long reasoning traces, which older PRMs mis-score.
- **Weak at:** Smaller community; GGUFs only from third parties.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Hub has about a dozen likes per checkpoint.
- **Links:** [Hugging Face](https://huggingface.co/Gen-Verse/ReasonFlux-PRM-7B)
- **Popularity:** 9 Hugging Face likes · 66 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “ReasonFlux-PRM is able to support both offline and online reward supervision, by selecting high-quality training data for model distillation, providing dense process-level rewards for policy optimization during reinforcement learning, and enabling reward-guided test-time scaling.” [source](https://huggingface.co/Gen-Verse/ReasonFlux-PRM-7B)

### SymPy / latex2sympy2_extended equivalence checking

**classical-method** · by community (SymPy; Hugging Face fork) · memory need unknown · runs on cpu · licence: BSD-3-Clause (SymPy); check latex2sympy2_extended · released 2007 · active

- **What it does:** The symbolic-maths engine and LaTeX parser that rule-based verifiers build on: parse the answer to an expression, simplify the difference and test for zero.
- **Good at:** Exact and explainable for algebra and calculus answers.
- **Weak at:** Slow or timing out on heavy expressions; LaTeX parsing edge cases.
- **What people say:** The Math-Verify tracker shows many bugs trace back to the LaTeX parser layer.
- **Links:** [Home](https://github.com/huggingface/Math-Verify)
- **Discussion:** [1](https://github.com/huggingface/Math-Verify/issues/102)
- **Popularity:** 1,212 GitHub stars · licence on record: Apache-2.0

### ThinkPRM (1.5B and 14B)

**neural-model** · by LAUNCH lab · 1.8B and 14.8B params · needs about 1.5 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 · released 2025-04 · maintained

- **What it does:** A generative PRM that writes a verification chain of thought for each step, trained on very few step labels; the 14B needs a quantized build for 16 GB.
- **Good at:** Label-efficient; explains its verdicts.
- **Weak at:** Longer outputs than discriminative PRMs; mostly math.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Low download counts; mainly referenced in papers.
- **Links:** [Hugging Face](https://huggingface.co/launch/ThinkPRM-1.5B)
- **Popularity:** 5 Hugging Face likes · 731 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “ThinkPRM-1.5B provides step-level verification scores by generating natural language critiques and correctness judgments for each step in a given solution prefix.” [source](https://huggingface.co/launch/ThinkPRM-1.5B)
- **When to use it, from the project's page** (picked by a model, not rewritten): “ThinkPRM-1.5B is intended for verifying the correctness of step-by-step reasoning processes.” [source](https://huggingface.co/launch/ThinkPRM-1.5B)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43872743)

### xVerify (0.5B to 32B)

**neural-model** · by IAAR-Shanghai · 0.5B to 32B params · needs about 0.5 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: CC-BY-NC-ND-4.0 (non-commercial, no derivatives) · released 2025-03 · maintained

- **What it does:** Family of answer-verification models that judge whether an LLM's answer matches a reference across question types, including multiple choice and short answer.
- **Good at:** Very small variants; broad answer-type coverage.
- **Weak at:** Non-commercial no-derivatives licence limits use; some checkpoints are Llama-based and carry that licence too.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Download counts are small; mainly appears in papers.
- **Links:** [Hugging Face](https://huggingface.co/IAAR-Shanghai/xVerify-0.5B-I)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen2.5-0.5B-Instruct](../tiny-tinyml-on-device/tiny-language-models-100-600m.md#qwen25-05b-instruct)
- **Popularity:** 11 Hugging Face likes · 107 recent downloads · licence on record: cc-by-nc-nd-4.0

### Math-Shepherd PRM (Mistral-7B)

**neural-model** · by Peiyi Wang et al. · 7B params · needs about 5 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Not stated on the card · released 2024-01 · superseded

- **What it does:** One of the first open automatic-label PRMs, trained from rollouts without human step annotation.
- **Good at:** Historical baseline.
- **Weak at:** Mistral-7B era; outclassed by newer PRMs.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Referenced in almost every PRM paper.
- **Links:** [Hugging Face](https://huggingface.co/peiyi9979/math-shepherd-mistral-7b-prm)
- **Popularity:** 49 Hugging Face likes · 8,365 recent downloads

### RLHFlow Llama3.1-8B-PRM

**neural-model** · by RLHFlow · 8B params · needs about 6 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Not stated on the card · released 2024-11 · superseded

- **What it does:** Open PRMs trained on DeepSeek- and Mistral-generated step data using a next-token prediction formulation.
- **Good at:** Simple recipe.
- **Weak at:** Older base model.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Cited in best-of-N work.
- **Links:** [Hugging Face](https://huggingface.co/RLHFlow/Llama3.1-8B-PRM-Deepseek-Data)
- **Popularity:** 40 Hugging Face likes · 1,013 recent downloads

### Skywork-o1-Open-PRM (1.5B and 7B)

**neural-model** · by Skywork (Kunlun) · 1.5B and 7B params · needs about 1.5 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Skywork licence (listed as 'other') · released 2024-11 · stale

- **What it does:** Early open PRMs for math and code built on Qwen2.5-Math, used with Skywork's o1-style reasoning models.
- **Good at:** The 1.5B is small enough for CPU-adjacent use.
- **Weak at:** Older, community fine-tuning guidance is thin.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Cited as an early open PRM; limited new discussion.
- **Links:** [Hugging Face](https://huggingface.co/Skywork/Skywork-o1-Open-PRM-Qwen-2.5-1.5B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen2.5-Math 1.5B Instruct](../mid-size-single-job-llms/small-math-reasoners.md#qwen25-math-15b-instruct)
- **Popularity:** 34 Hugging Face likes · 6,487 recent downloads · licence on record: other

### VersaPRM

**neural-model** · by UW-Madison Lee Lab · 3B and 8B params · needs about 3 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Check card · released 2025-02 · stale

- **What it does:** A multi-domain PRM trained on synthetic data beyond math, including law and biology, to test whether PRMs generalise.
- **Good at:** One of few non-math PRMs.
- **Weak at:** Modest downloads and uncertain upkeep.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Mostly seen in papers on PRM generalisation.
- **Links:** [Hugging Face](https://huggingface.co/UW-Madison-Lee-Lab/VersaPRM)
- **Family** (as declared on Hugging Face): adapter on [UW-Madison-Lee-Lab/Llama-PRM800K](https://huggingface.co/UW-Madison-Lee-Lab/Llama-PRM800K)
- **Popularity:** 4 Hugging Face likes · 89 recent downloads · licence on record: llama3.1

## Where to watch

- github.com/huggingface/Math-Verify and latex2sympy2_extended
- Hugging Face orgs: Qwen, TIGER-Lab, opencompass, Gen-Verse, ibm-granite
- arXiv cs.CL on process reward models
- r/LocalLLaMA and r/MachineLearning RLVR threads
