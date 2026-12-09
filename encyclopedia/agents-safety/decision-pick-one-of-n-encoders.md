# Decision / pick-one-of-N encoders

*Family: [Agents & safety](README.md) · 19 entries · maturity: moving-fast · researched 2026-12-02*

Small models that read some text (or an image) plus a list of options and return a calibrated probability for each option in one forward pass, without generating text: a label, a yes or no, or a rating.

**Uses:** Intent and ticket routing; Allow or block checks on an agent's next action; Tool and next-step selection; Spam, urgency, sentiment and moderation triage; Escalate to a bigger model only when confidence is low

## State of play

This category exploded in September and October 2026 after a closed hosted API called Jev (from TypeSafe) popularised 'decision models': you send a state plus typed questions (choice, score, yes-no) and get probabilities back in milliseconds. Within weeks open equivalents appeared with Jev-compatible APIs: Fastino's GLiNER2.5-Decide (340M encoder, Apache-2.0), Liquid AI's d1 family (600M to 3B), Kev (0.8B to 27B on Qwen3.5), Jeff, Cloudflare's Clef, AutoTrust's Decider and Jev-style fine-tunes; Ollaya packages many of them behind an Ollama-like runner. Only the encoder and small decoder versions fit the 16 GB limit; the 27B and 30B flagships (Clef, mammoth-1, Perplexity Decider, Kev-27B) do not. Alongside them the older toolbox still works: zero-shot NLI encoders, GLiClass, SetFit, embeddings with logistic regression, fastText. Practitioners are divided: some say 'classification models have been around for a while' and that a few dozen examples plus embeddings and a logistic regression get high accuracy in under a megabyte, others value the calibrated probabilities and the single-call multi-question interface. Known weak spots are negation ('do not set a timer' still scores set_timer high), out-of-distribution calibration, and accuracy against the hosted original when run zero-shot.

## What's still missing

The strongest decision models (Clef 27B, mammoth-1, Perplexity Decider 27B, Kev-27B) do not fit 16 GB, and no small open model handles negation, long documents and out-of-distribution calibration reliably yet.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AutoTrust Decider Mini 9B](#autotrust-decider-mini-9b) | neural-model | 6.5 GB | ≤16 GB | nvidia, apple | Apache-2.0 | active |
| [Cloudflare Clef Flash (9B)](#cloudflare-clef-flash-9b) | neural-model | 6.5 GB | ≤16 GB | nvidia, apple, amd | Apache-2.0 | active |
| [Constrained choice decoding (Outlines, XGrammar, llama.cpp grammars)](#constrained-choice-decoding-outlines-xgrammar-llamacpp-grammars) | library | 2 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 / MIT | active |
| [Embeddings plus logistic regression or kNN](#embeddings-plus-logistic-regression-or-knn) | classical-method | 0.1 GB | ≤16 GB | cpu, phone, browser, mcu | n/a (scikit-learn BSD-3) | active |
| [GLiClass (v3 and v4 edge)](#gliclass-v3-and-v4-edge) | neural-model | 0.9 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [GLiNER2 / GLiNER2.5 (74M, 194M, 287M extraction and classification)](#gliner2--gliner25-74m-194m-287m-extraction-and-classification) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | active |
| [GLiNER2.5-Decide (340M)](#gliner25-decide-340m) | neural-model | 0.9 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [GLiNER2.5-multi-Decide (287M) and Decide-1B](#gliner25-multi-decide-287m-and-decide-1b) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Intent classifier checkpoints (vLLM-SR mmBERT-32K, tanaos, Onyx hybrid intent)](#intent-classifier-checkpoints-vllm-sr-mmbert-32k-tanaos-onyx-hybrid-intent) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia | Apache-2.0 and MIT | active |
| [Jeff decision functions (0.8B, 2B)](#jeff-decision-functions-08b-2b) | neural-model | 1.7 GB | ≤16 GB | nvidia, apple | MIT (library); open Qwen3.5 and Gemma fine-tunes reported as Apache-2.0 | active |
| [JevK5 (Lite 437M, 4B, 9B)](#jevk5-lite-437m-4b-9b) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Kev (0.8B, 4B, 9B)](#kev-08b-4b-9b) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Liquid AI d1 (omni-600M, 2B, 3B)](#liquid-ai-d1-omni-600m-2b-3b) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | LFM Open License (listed as 'other' on the Hub; check card) | active |
| [Martelo-1](#martelo-1) | neural-model | 8.5 GB | ≤16 GB | cpu, nvidia, apple | apache-2.0 | active |
| [Ollaya](#ollaya) | tool-app | 1 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 (model weights have their own licences) | active |
| [SetFit](#setfit) | library | 0.3 GB | ≤16 GB | cpu, nvidia, browser | Apache-2.0 | maintained |
| [StartLux-Decision v1.1 (4B, 9B)](#startlux-decision-v11-4b-9b) | neural-model | 3 GB | ≤16 GB | nvidia, apple, cpu | CC-BY-NC-4.0 (non-commercial) | active |
| [Zero-shot NLI classifiers (DeBERTa-v3 zeroshot, ModernBERT-zeroshot, BART-MNLI)](#zero-shot-nli-classifiers-deberta-v3-zeroshot-modernbert-zeroshot-bart-mnli) | neural-model | 0.9 GB | ≤16 GB | cpu, nvidia, browser | MIT and Apache-2.0 | maintained |
| [fastText text classifier](#fasttext-text-classifier) | classical-method | 0.1 GB | ≤16 GB | cpu, phone, browser, mcu | MIT | stale |

## Entries

### AutoTrust Decider Mini 9B

**neural-model** · by AutoTrust · 9.0B params · needs about 6.5 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2026-09 · active

- **What it does:** A Qwen3.5-9B based model combining fast calibrated 'System 1' decisions in one forward pass with a normal 'System 2' reasoning mode from the untouched base, in one set of weights; it also takes images.
- **Good at:** Both decision and generation modes in one deployment; image input.
- **Weak at:** 9B is large for a decision model; its 26B Gemma-based GEV sibling does not fit comfortably in 16 GB.
- **Research note (no link, unverified):** It had high early downloads on the Hub; the card is mostly the maker's own demos.
- **Links:** [Hugging Face](https://huggingface.co/autotrust/AutoTrust-Decider-Mini-9B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3.5 small family (0.8B, 2B, 4B, 9B) and Qwen3-4B-Instruct-2507](../agents-safety/tool-function-calling-small-llms.md#qwen35-small-family-08b-2b-4b-9b-and-qwen3-4b-instruct-2507)
- **Popularity:** 102 Hugging Face likes · 68,751 recent downloads · licence on record: apache-2.0

### Cloudflare Clef Flash (9B)

**neural-model** · by Cloudflare · 9.4B params · needs about 6.5 GB of memory (estimate) · runs on nvidia, apple, amd · licence: Apache-2.0 · released 2026-09 · active

- **What it does:** A 9B multimodal decision model post-trained from Qwen3.5-9B with a joint schema head that scores every option of every question at once, compatible with Jev's API; the 27B Clef and 30B-A3B Clef Omni siblings are too big for the catalogue.
- **Good at:** Image and video states as well as text; GGUF conversions already on the Hub; Apache-2.0.
- **Weak at:** 9B is heavy for CPU-only use; the bigger siblings that lead the board do not fit 16 GB.
- **What people say:** The Cloudflare announcement thread asked how so many decision models appeared within weeks of Jev and whether they are useful without fine-tuning; one commenter said these models are far less useful without a way to pass in priors or fine-tune.
- **Links:** [Hugging Face](https://huggingface.co/Cloudflare/clef-flash) · [Home](https://blog.cloudflare.com/clef-decision-models/)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3.5 small family (0.8B, 2B, 4B, 9B) and Qwen3-4B-Instruct-2507](../agents-safety/tool-function-calling-small-llms.md#qwen35-small-family-08b-2b-4b-9b-and-qwen3-4b-instruct-2507)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49923692)
- **Popularity:** 898 Hugging Face likes · 33,187 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50027543) · [2](https://news.ycombinator.com/item?id=49928781)

### Constrained choice decoding (Outlines, XGrammar, llama.cpp grammars)

**library** · by dottxt / MLC / ggml · n/a (works with any small LLM) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 / MIT · released 2023-03 · active

- **What it does:** Methods that force a small general LLM to output exactly one of N choices (or a schema) by masking invalid tokens, so any local model becomes a pick-one decider.
- **Good at:** Works with models you already have; guarantees valid output; XGrammar and Outlines are built into vLLM and other engines.
- **Weak at:** No calibration by default (you read token probabilities yourself); slower than an encoder.
- **What people say:** One practitioner reports that scoring choices by their logprobs worked very reliably for them, provided the choice tokens dominate the output distribution. Another notes that grammar-aware sampling can sometimes skip the model call entirely when only one token is allowed.
- **Links:** [Repo](https://github.com/dottxt-ai/outlines)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49813549) · [2](https://news.ycombinator.com/item?id=47640050)
- **Popularity:** 16,032 GitHub stars · licence on record: Apache-2.0

### Embeddings plus logistic regression or kNN

**classical-method** · by community · embedding model plus a sub-megabyte classifier params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser, mcu · licence: n/a (scikit-learn BSD-3) · released unknown · active

- **What it does:** Compute a text embedding with any small model and fit logistic regression or a nearest-neighbour rule on a few dozen to hundreds of labelled examples to pick one of N classes.
- **Good at:** Trains in minutes on CPU, result under a megabyte, runs on a phone, learns your preferences rather than a generic taxonomy.
- **Weak at:** Needs labelled examples; no calibrated reasoning over novel labels.
- **What people say:** A commenter on the Kev thread reports that email classification works well from only 50 to 100 labelled examples with this method, with training in under five minutes of CPU training and sub-100 ms inference.
- **Discussion:** [1](https://news.ycombinator.com/item?id=49783999)

### GLiClass (v3 and v4 edge)

**neural-model** · by Knowledgator · from about 100M to 440M params · needs about 0.9 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-07 · active

- **What it does:** Instruction-following zero-shot classifiers: you pass labels and an optional instruction and get a score per label from one encoder pass; v4 edge is a 0.4B CPU-targeted release with calibrated scores.
- **Good at:** Multi-label zero-shot classification on CPU; multilingual mini variant.
- **Weak at:** Accuracy depends on how well labels are worded; encoder context limits.
- **What people say:** GLiClass is described as performant, with zero-shot scores in the same ballpark as the Terra-level results Jev points to, and commenters treat it as a coherent precedent and a useful open foundation, though one says it falls short of Terra. In a comparison thread it is ranked between NLI models and Laya among BERT-style classifiers, with a request for latency and accuracy listings. GitHub users report practical friction: every label scoring near 0.99 on a simple query, breakage with transformers v5, noisy tqdm output in the pipeline, and requests for LoRA fine-tuning guidance, ONNX/Transformers.js support and a new release.
- **Links:** [Hugging Face](https://huggingface.co/knowledgator/gliclass-v4-edge) · [Repo](https://github.com/Knowledgator/GLiClass)
- **Family** (as declared on Hugging Face): quantized from [microsoft/deberta-v3-large](https://huggingface.co/microsoft/deberta-v3-large)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49721925) · [2](https://news.ycombinator.com/item?id=49725988) · [3](https://news.ycombinator.com/item?id=49926858) · [4](https://news.ycombinator.com/item?id=49850146) · [5](https://github.com/Knowledgator/GLiClass/issues/12) · [6](https://github.com/Knowledgator/GLiClass/issues/44)
- **Popularity:** 594 GitHub stars · 32 Hugging Face likes · 3,661 recent downloads · licence on record: apache-2.0

### GLiNER2 / GLiNER2.5 (74M, 194M, 287M extraction and classification)

**neural-model** · by Fastino · 74M / 194M / 287M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2025-07 · active

- **What it does:** Schema-based multitask encoders that do entity extraction, text classification, structured records and relations in one model; the base from which Decide was post-trained.
- **Good at:** Tiny CPU-friendly extraction plus classification; PII and guardrail variants exist.
- **Weak at:** Not tuned for calibrated decisions out of the box (use the Decide variants).
- **What people say:** The GLiNER2 launch thread was well received on HN as a unified extraction framework; derivative models have hundreds of thousands of downloads.
- **Links:** [Hugging Face](https://huggingface.co/fastino/gliner2.5-multi-v1) · [Repo](https://github.com/fastino-ai/GLiNER2)
- **Family** (as declared on Hugging Face): others here built on it: [GLiNER2.5-multi-Decide (287M) and Decide-1B](../agents-safety/decision-pick-one-of-n-encoders.md#gliner25-multi-decide-287m-and-decide-1b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47266736)
- **Popularity:** 2,516 GitHub stars · 305 Hugging Face likes · 85,203 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/fastino-ai/GLiNER2/issues/17) · [2](https://github.com/fastino-ai/GLiNER2/issues/42)

### GLiNER2.5-Decide (340M)

**neural-model** · by Fastino · 340M params · needs about 0.9 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-09 · active

- **What it does:** An English encoder you hand any label set at call time (intent, routing, sentiment, priority, policy, multi-label tags); it scores all labels in one pass with no prompt template and no generated tokens.
- **Good at:** Runs on CPU in about a tenth of a second, calibrated multi-head output, installs with pip, has a Swift/MLX port for Macs, ready-made fine-tuning formats.
- **Weak at:** English only; short inputs (512 tokens in the Swift port); misses negation and multi-entity subtleties; not a reasoning model.
- **What people say:** A blog comparing it with Jev found it good for private offline high-volume use but showed it giving a high score to 'set timer' for 'do not set a timer'. The Hub card has 25k downloads and hundreds of likes within weeks.
- **Links:** [Hugging Face](https://huggingface.co/fastino/GLiNER2.5-Decide) · [Repo](https://github.com/fastino-ai/GLiNER2) · [Home](https://fastino.ai/blog/decision-models-explained)
- **Family** (as declared on Hugging Face): fine-tuned from [GLiNER2 (first generation)](../documents-text/named-entity-and-relation-extraction.md#gliner2-first-generation)
- **Discussion:** [1](https://soniqo.audio/blog/gliner-decide-vs-jev) · [2](https://news.ycombinator.com/item?id=49835745)
- **Popularity:** 2,516 GitHub stars · 446 Hugging Face likes · 25,347 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “It is a specialist for operational decisions: customer and banking intent, travel and clinic requests, review sentiment, document type, email and ticket routing, human handoff, agent completion, moderation, severity, urgency, and spam.” [source](https://huggingface.co/fastino/GLiNER2.5-Decide)
- **Discussions that name it:** [1](https://github.com/fastino-ai/GLiNER2/issues/17) · [2](https://github.com/fastino-ai/GLiNER2/issues/42)

### GLiNER2.5-multi-Decide (287M) and Decide-1B

**neural-model** · by Fastino · 287M multilingual (mDeBERTa) / 1.19B params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-09 · active

- **What it does:** The multilingual and larger siblings of GLiNER2.5-Decide: same label-set-at-call-time interface, one multilingual and one 1.2B for harder decisions.
- **Good at:** Multilingual routing and triage on CPU; a bigger 1B option when the 340M is not accurate enough.
- **Weak at:** Less documented than the flagship; the 1B has few downloads so far.
- **Research note (no link, unverified):** The multilingual one has ten thousand downloads in its first weeks; community fine-tunes of the 1B (clinical Spanish) already exist.
- **Links:** [Hugging Face](https://huggingface.co/fastino/GLiNER2.5-multi-Decide)
- **Family** (as declared on Hugging Face): fine-tuned from [GLiNER2 / GLiNER2.5 (74M, 194M, 287M extraction and classification)](../agents-safety/decision-pick-one-of-n-encoders.md#gliner2--gliner25-74m-194m-287m-extraction-and-classification)
- **Popularity:** 77 Hugging Face likes · 11,335 recent downloads · licence on record: apache-2.0

### Intent classifier checkpoints (vLLM-SR mmBERT-32K, tanaos, Onyx hybrid intent)

**neural-model** · by vLLM-SR / Tanaos / Onyx · from 60M to 307M params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 and MIT · released 2024-08 · active

- **What it does:** Fixed-label intent classifiers for routing a user turn to a workflow, including a 32K-context multilingual one from vLLM Semantic Router and a search-versus-chat token classifier from Onyx.
- **Good at:** Plug-in routing heads that match a specific product; ONNX-ready.
- **Weak at:** Labels are fixed at training time; narrow domain.
- **Research note (no link, unverified):** Download counts are in the low thousands each; mostly used inside their parent products.
- **Links:** [Hugging Face](https://huggingface.co/vllm-sr/mmbert32k-intent-classifier-merged)
- **Family** (as declared on Hugging Face): quantized from [vllm-sr/mmbert-32k-yarn](https://huggingface.co/vllm-sr/mmbert-32k-yarn)
- **Popularity:** 3 Hugging Face likes · 2,748 recent downloads · licence on record: apache-2.0

### Jeff decision functions (0.8B, 2B)

**neural-model** · by firelex (community) · 0.8B / 2B params · needs about 1.7 GB of memory (estimate) · runs on nvidia, apple · licence: MIT (library); open Qwen3.5 and Gemma fine-tunes reported as Apache-2.0 · released 2026-09 · active

- **What it does:** Small open Qwen3.5 and Gemma fine-tunes for zero-shot decisions plus a hub of task-specific adapters (including prompt-injection detection) that return typed answers with calibrated confidence and an abstain option.
- **Good at:** Local on Apple silicon or CUDA; SDKs for Python, Node, Rust, C# and Java; decides in tens of milliseconds on an M4 Max.
- **Weak at:** One HN user compared it with the hosted Jev on their classification task and found it far less accurate; a hosted API sits beside the local mode.
- **What people say:** The thread was popular (hundreds of points); commenters asked how long before frontier models absorb this, and others celebrated that the 0.8B decides in under 30 ms.
- **Links:** [Repo](https://github.com/firelex/jeff) · [Home](https://jeffhub.ai)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49883844)
- **Popularity:** 1,612 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/firelex/jeff/issues/1)

### JevK5 (Lite 437M, 4B, 9B)

**neural-model** · by community (alibiserikbay) · 437M (DeBERTa-v3-large) / 4B / 9B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-09 · active

- **What it does:** A family of Jev-compatible models including a CPU-class DeBERTa-v3-large preview that reads several label sets in one pass and returns calibrated probabilities.
- **Good at:** Better calibrated than GLiNER2.5-Decide on the author's neutral test, and runs on CPU.
- **Weak at:** Preview release; the author says accuracy does not beat the model it was built against.
- **What people say:** Practitioners who use it locally report very good results: one says it was right up there with Jev on their workload, and another calls JevK5-4B excellent for judging whether an answer is correct given the provided evidence, landing close to Jev on their own check. It is also seen placing near the top of a community leaderboard alongside Jev and other local models.
- **Links:** [Hugging Face](https://huggingface.co/alibiserikbay/JevK5-Lite)
- **Family** (as declared on Hugging Face): fine-tuned from [microsoft/deberta-v3-large](https://huggingface.co/microsoft/deberta-v3-large)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50399451) · [2](https://news.ycombinator.com/item?id=50097064) · [3](https://news.ycombinator.com/item?id=49849014)
- **Popularity:** 1 Hugging Face likes · 469 recent downloads · licence on record: apache-2.0

### Kev (0.8B, 4B, 9B)

**neural-model** · by Jared Palmer (community) · 0.8B / 4B / 9B (a 27B and older Qwen3 variants also exist) params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-09 · active

- **What it does:** Jev-style decision models fine-tuned from Qwen3.5 base models that answer yes-no, multiple-choice and rating questions in one request with calibrated probabilities, behind an API that matches TypeSafe's so its SDK works unchanged.
- **Good at:** Size ladder from a 4 GB-GPU 0.8B to 9B; MLX on Apple Silicon; documents up to 65k tokens; train your own with the provided recipe.
- **Weak at:** The 0.8B generalises noticeably worse to unseen sources than the larger sizes; 27B does not fit the budget.
- **What people say:** The HN thread drew hundreds of comments: some call it a 'Jev explosion', one engineer pointed out an embeddings plus logistic regression classifier gets similar results for narrow tasks, another worried about opportunistic releases.
- **Links:** [Hugging Face](https://huggingface.co/jaredpalmer/kev-4b) · [Repo](https://github.com/jaredpalmer/kev)
- **Family** (as declared on Hugging Face): adapter on [Qwen/Qwen3.5-4B-Base](https://huggingface.co/Qwen/Qwen3.5-4B-Base)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49783999)
- **Popularity:** 10,207 GitHub stars · 189 Hugging Face likes · 8,156 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/jaredpalmer/kev/issues/71) · [2](https://github.com/jaredpalmer/kev/pull/26) · [3](https://github.com/jaredpalmer/kev/pull/38)

### Liquid AI d1 (omni-600M, 2B, 3B)

**neural-model** · by Liquid AI · 0.59B / 1.9B / about 3B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: LFM Open License (listed as 'other' on the Hub; check card) · released 2026-10 · active

- **What it does:** Open decision models on Liquid's LFM backbone that take text, JSON, images, video or speech as the state plus named questions and return typed answers with probabilities and no generated tokens; they can also extract spans and estimate quantities with intervals.
- **Good at:** Multimodal decisions (including speech in the 600M) from an edge-sized model; GGUF builds; millisecond latency on a GPU.
- **Weak at:** Not Apache-style licensing; the hosted d1-ultra flagship is closed; new.
- **What people say:** The 600M omni GGUF alone passed 15k downloads within weeks; a Liquid blog post positions open d1 for pipelines needing a yes or no, a pick from named options or a rating.
- **Links:** [Hugging Face](https://huggingface.co/LiquidAI/d1-omni-600M) · [Home](https://huggingface.co/blog/LiquidAI/open-d1)
- **Family** (as declared on Hugging Face): fine-tuned from [LFM2.5-Encoder (230M, 350M)](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#lfm25-encoder-230m-350m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50025515)
- **Popularity:** 172 Hugging Face likes · 4,936 recent downloads · licence on record: other

### Martelo-1

**neural-model** · by Fabrício Carraro (independent, fine-tuned from maritaca-ai/S5-nano) · 4.2B params · needs about 8.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: apache-2.0 · released 2026-12-02 · active

- **What it does:** Reads a text or JSON state in Brazilian Portuguese and answers typed questions about it (a choice among options, yes or no, or a score), giving each option a calibrated probability and a decided flag. It generates no free text.
- **Good at:** Routing Brazilian public administration texts, such as which ministry a Diário Oficial act comes from, and asking for missing information when a question needs it.
- **Weak at:** Generating text, since it outputs only option probabilities; it is a specialist for Portuguese decision tasks and is not a general chat model.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/fabriciocarraro/Martelo-1)

### Ollaya

**tool-app** · by community · n/a (runner for about 30 open decision model families) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 (model weights have their own licences) · released 2026-09 · active

- **What it does:** An 'Ollama for decision models' runner that pulls open decision models (laya, kev, nli, gliclass, decider and more) by name and serves the Jev request shape on localhost, with CLI, desktop app and Docker.
- **Good at:** One install for many decision models; CPU works for small ones; MLX GPU on Mac for some.
- **Weak at:** AMD and Intel GPUs fall back to CPU; model licences are not stated in one place.
- **What people say:** Show HN thread about the Jev-style ecosystem; the author reports its own benchmark rather than independent testing.
- **Links:** [Home](https://ollaya.dev/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49848269)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49850429) · [2](https://news.ycombinator.com/item?id=49850862) · [3](https://news.ycombinator.com/item?id=49932279)

### SetFit

**library** · by Hugging Face · sentence-transformer plus linear head (about 22M to 110M) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: Apache-2.0 · released 2022-06 · maintained

- **What it does:** A few-shot framework that fine-tunes a sentence-transformer with contrastive pairs and trains a small classification head, reaching useful accuracy from about eight labelled examples per class.
- **Good at:** Strong accuracy per labelled example, trains in minutes on CPU or a small GPU, tiny result.
- **Weak at:** Needs at least a few labelled examples per label; many open issues; superseded for pure zero-shot by label-set encoders.
- **What people say:** One practitioner used it for intent matching and found it effective, with multilingual intents working without translated training data. A pull request added an initial ONNX export path for models with a scikit-learn head.
- **Links:** [Repo](https://github.com/huggingface/setfit)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48693446) · [2](https://github.com/huggingface/setfit/pull/156)
- **Popularity:** 2,874 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “SetFit is an efficient and prompt-free framework for few-shot fine-tuning of Sentence Transformers.” [source](https://github.com/huggingface/setfit)

### StartLux-Decision v1.1 (4B, 9B)

**neural-model** · by StartLux · 4B / 9B (27B also exists) params · needs about 3 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: CC-BY-NC-4.0 (non-commercial) · released 2026-10 · active

- **What it does:** Decision models in instant and auto-think modes released as GGUF builds.
- **Good at:** GGUF packaging for llama.cpp users.
- **Weak at:** Non-commercial licence.
- **Research note (no link, unverified):** Several thousand downloads each.
- **Links:** [Hugging Face](https://huggingface.co/startlux-models/StartLux-Decision-v1.1-4B-Instant-GGUF)
- **Family** (as declared on Hugging Face): quantized from [startlux-models/StartLux-Decision-v1.1-4B-Instant](https://huggingface.co/startlux-models/StartLux-Decision-v1.1-4B-Instant)
- **Popularity:** 7 Hugging Face likes · 5,324 recent downloads · licence on record: cc-by-nc-4.0

### Zero-shot NLI classifiers (DeBERTa-v3 zeroshot, ModernBERT-zeroshot, BART-MNLI)

**neural-model** · by Moritz Laurer / Meta · 395M to 435M params · needs about 0.9 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: MIT and Apache-2.0 · released 2022 · maintained

- **What it does:** Natural-language-inference models used through the transformers zero-shot pipeline: each candidate label becomes a hypothesis and the best-entailed label is picked.
- **Good at:** No training data needed; BART-MNLI is among the most downloaded models on the Hub; ONNX and browser builds.
- **Weak at:** One forward pass per label so cost grows with N; weaker than modern decision models on nuanced tasks.
- **What people say:** Practitioners call zero-shot NLI encoders "so cool" and suggest them (alongside tasksource and GLiNER) as a good project for going deeper on small language models. One person built a client classifier and an open-source library on them, and a skeptic argues that newer zero-shot classifier products are essentially rebranded NLI and should be benchmarked against cross-encoders. A common complaint is that they are hard to prompt-tune, since you describe labels through verbalizations and can miss how the model interprets them.
- **Links:** [Hugging Face](https://huggingface.co/MoritzLaurer/deberta-v3-large-zeroshot-v2.0)
- **Family** (as declared on Hugging Face): quantized from [microsoft/deberta-v3-large](https://huggingface.co/microsoft/deberta-v3-large)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49765989) · [2](https://news.ycombinator.com/item?id=49806549) · [3](https://news.ycombinator.com/item?id=48625118) · [4](https://news.ycombinator.com/item?id=47268299) · [5](https://news.ycombinator.com/item?id=50444011)
- **Popularity:** 146 Hugging Face likes · 235,617 recent downloads · licence on record: mit

### fastText text classifier

**classical-method** · by Meta (archived) · linear bag-of-n-grams, about 1 to 100 MB params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser, mcu · licence: MIT · released 2016-07 · stale

- **What it does:** A linear text classifier over hashed word and character n-grams that trains in seconds and classifies in microseconds.
- **Good at:** Speed and size; many language-ID and topic filters still use it.
- **Weak at:** No contextual understanding; the repository was archived in 2024.
- **Research note (no link, unverified):** Still the first thing data engineers reach for when they need millions of cheap classifications.
- **Links:** [Repo](https://github.com/facebookresearch/fastText)
- **Popularity:** 26,494 GitHub stars · licence on record: MIT
- **When to use it, from the project's page** (picked by a model, not rewritten): “This library can also be used to train supervised text classifiers, for instance for sentiment analysis.” [source](https://github.com/facebookresearch/fastText)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=18771552) · [2](https://news.ycombinator.com/item?id=27614029) · [3](https://news.ycombinator.com/item?id=18803694)

## Where to watch

- huggingface.co/fastino
- huggingface.co/LiquidAI
- github.com/jaredpalmer/kev
- huggingface.co/Cloudflare
- ollaya.dev
- Hacker News 'decision model' threads
- huggingface.co/knowledgator
