# Hallucination and grounding checks

*Family: [Agents & safety](README.md) · 14 entries · maturity: moving-fast · researched 2026-12-02*

Small models that compare an AI answer with its source text or retrieved documents and flag claims the source does not support.

**Uses:** RAG answer verification before showing a reply; Highlight the unsupported span in a summary; Check tool-grounded or agent output against evidence; Filter synthetic training data for faithfulness

## State of play

The dominant open recipe is a small encoder or seq2seq model that treats grounding as entailment: HHEM-2.1-Open (T5-base size), MiniCheck (Flan-T5-large, DeBERTa, RoBERTa), AlignScore and a family of NLI cross-encoders. LettuceDetect moved the field to token-level span detection on ModernBERT, and in 2026 grew an mmBERT v2 and a 2B generative variant; vLLM Semantic Router bundles it into a three-stage HaluGate pipeline. A wave of Apache-2.0 2026 encoders (Horizon-Labs, Tamarillo, EuroEval's per-language mmBERT, vLLM-SR fact-check) targets long contexts and many languages. Larger judge models such as Patronus Lynx and Glider, Bespoke-MiniCheck-7B and Granite Guardian 4.1 sit in the 4B to 8B range and are non-commercial in some cases. Open problems are long documents (most encoders see 512 to 8k tokens), world-knowledge claims with no source, domain shift away from RAGTruth-style data, and the sceptic view on Hacker News that a detector good enough to catch hallucinations means the generator could have avoided them.

## What's still missing

No open small model reliably checks claims needing world knowledge with no source document, and long-document (over 8k tokens) grounding is mostly handled by chunking.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Bespoke-MiniCheck-7B](#bespoke-minicheck-7b) | neural-model | 5 GB | ≤16 GB | nvidia, apple, cpu | not shown in Hub metadata; check the card | maintained |
| [EuroEval mmBERT-small hallucination detectors](#euroeval-mmbert-small-hallucination-detectors) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia | not stated in Hub metadata | active |
| [Granite Guardian 4.1 groundedness and function-call checks](#granite-guardian-41-groundedness-and-function-call-checks) | neural-model | 5.5 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [HHEM-2.1-Open](#hhem-21-open) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Horizon-Labs hallucination-guard (small / base)](#horizon-labs-hallucination-guard-small--base) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [LettuceDetect (ModernBERT, EuroBERT, mmBERT v2)](#lettucedetect-modernbert-eurobert-mmbert-v2) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia, apple | MIT (v1) and Apache-2.0 (v2) | active |
| [Lexical, number and entity overlap checks](#lexical-number-and-entity-overlap-checks) | classical-method | <1 MB | ≤16 GB | cpu, mcu, browser, phone | n/a (spaCy, regex, rapidfuzz are all permissive) | active |
| [MiniCheck (Flan-T5-Large, DeBERTa-v3-Large, RoBERTa-Large)](#minicheck-flan-t5-large-deberta-v3-large-roberta-large) | neural-model | 1.8 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [NLI cross-encoders (DeBERTa-v3, BART-MNLI, finecat-nli)](#nli-cross-encoders-deberta-v3-bart-mnli-finecat-nli) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, browser | MIT and Apache-2.0 depending on model | maintained |
| [Tamarillo groundedness-guard (tiny / small / base)](#tamarillo-groundedness-guard-tiny--small--base) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [vLLM Semantic Router fact-check classifier and HaluGate](#vllm-semantic-router-fact-check-classifier-and-halugate) | neural-model | 0.7 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [AlignScore](#alignscore) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [Patronus Lynx and Glider](#patronus-lynx-and-glider) | neural-model | 2.8 GB | ≤16 GB | nvidia, apple, cpu | CC-BY-NC-4.0 (non-commercial) | stale |
| [SelfCheckGPT](#selfcheckgpt) | library | 1 GB | ≤16 GB | cpu, nvidia | MIT | stale |

## Entries

### Bespoke-MiniCheck-7B

**neural-model** · by Bespoke Labs · 7.7B params · needs about 5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: not shown in Hub metadata; check the card · released 2024-08 · maintained

- **What it does:** A Llama 3.1 7B grounded-fact-checker built on the MiniCheck recipe that takes a document and a sentence and returns supported or not, with up to 32K tokens of document.
- **Good at:** Long documents without chunking; also served through Ollama.
- **Weak at:** Heavier than the encoder checkers; licence unclear from the metadata.
- **Research note (no link, unverified):** Fairly popular on the Hub for its size; no detailed forum threads found.
- **Links:** [Hugging Face](https://huggingface.co/bespokelabs/Bespoke-MiniCheck-7B)
- **Popularity:** 94 Hugging Face likes · 2,207 recent downloads

### EuroEval mmBERT-small hallucination detectors

**neural-model** · by EuroEval · small mmBERT (about 140M) params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia · licence: not stated in Hub metadata · released 2026-08 · active

- **What it does:** A series of per-language token classifiers (Danish, German, Czech, Spanish, English, Bosnian and more) trained on synthetic wiki-QA hallucinations plus RAGTruth.
- **Good at:** Small language-specific detectors for European languages.
- **Weak at:** Evaluation tooling rather than production models; licences unstated.
- **Research note (no link, unverified):** No forum discussion found.
- **Links:** [Hugging Face](https://huggingface.co/EuroEval/mmBERT-small-multi-wiki-qa-synthetic-hallucinations-with-ragtruth-en)
- **Popularity:** 630 recent downloads

### Granite Guardian 4.1 groundedness and function-call checks

**neural-model** · by IBM · 8B params · needs about 5.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** The same 8B guardian that moderates safety also judges whether a RAG answer is grounded in its context, whether the retrieved context is relevant, and whether an agent's tool call is a hallucinated function or argument.
- **Good at:** Covers agent function-call hallucination, which few open checkers do; custom criteria.
- **Weak at:** English; heavier than encoder checkers.
- **What people say:** Reviewers highlight it as the open model that checks tool calls and groundedness in one place.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-guardian-4.1-8b)
- **Family** (as declared on Hugging Face): fine-tuned from [ibm-granite/granite-4.1-8b](https://huggingface.co/ibm-granite/granite-4.1-8b)
- **Discussion:** [1](https://vdf.ai/blog/open-weight-guard-models-on-premises-ai/)
- **Popularity:** 52 Hugging Face likes · 9,601 recent downloads · licence on record: apache-2.0

### HHEM-2.1-Open

**neural-model** · by Vectara · 110M (Flan-T5-base class) params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2023-10 · active

- **What it does:** A small T5-based classifier that scores 0 to 1 how consistent a response is with a source text; it is the open version of Vectara's hallucination evaluation model.
- **Good at:** RAG summarisation checks on CPU; unlimited-length input handling through its own wrapper; easy transformers use.
- **Weak at:** Needs trust_remote_code; long-context behaviour confuses users; needs the source text, so not a general fact checker.
- **What people say:** Hub threads ask how it compares with top NLI cross-encoders, how to use a GPU, how to fine-tune it, and what the true maximum length is.
- **Links:** [Hugging Face](https://huggingface.co/vectara/hallucination_evaluation_model) · [Home](https://vectara.com/blog/hhem-2-1-a-better-hallucination-detection-model/)
- **Family** (as declared on Hugging Face): fine-tuned from [google/flan-t5-base](https://huggingface.co/google/flan-t5-base)
- **Discussion:** [1](https://huggingface.co/vectara/hallucination_evaluation_model/discussions/24) · [2](https://huggingface.co/vectara/hallucination_evaluation_model/discussions/21) · [3](https://news.ycombinator.com/item?id=41167247)
- **Popularity:** 377 Hugging Face likes · 95,729 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “It takes a list of pairs of (premise, hypothesis) as the input and returns a score between 0 and 1 for each pair where 0 means that the hypothesis is not evidenced at all by the premise and 1 means the hypothesis is fully supported by the premise.” [source](https://huggingface.co/vectara/hallucination_evaluation_model)

### Horizon-Labs hallucination-guard (small / base)

**neural-model** · by Horizon-Labs · 141M / 308M params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-09 · active

- **What it does:** mmBERT-based hallucination classifiers from the same lab as its prompt-injection guards, for multilingual grounding checks.
- **Good at:** Permissive licence and long context from the mmBERT backbone.
- **Weak at:** Brand new with little independent testing.
- **Research note (no link, unverified):** No substantive discussion yet.
- **Links:** [Hugging Face](https://huggingface.co/Horizon-Labs/hallucination-guard-base)
- **Family** (as declared on Hugging Face): quantized from [mmBERT (small, base)](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#mmbert-small-base)
- **Popularity:** 2 Hugging Face likes · 970 recent downloads · licence on record: apache-2.0

### LettuceDetect (ModernBERT, EuroBERT, mmBERT v2)

**neural-model** · by KR Labs · 149M / 395M (ModernBERT), 210M to 610M (EuroBERT), mmBERT-base v2, 2B Qwen generative params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT (v1) and Apache-2.0 (v2) · released 2025-02 · active

- **What it does:** Token-classification hallucination detectors that mark the exact spans of an answer unsupported by the context, with 4k to 8k token windows, trained on RAGTruth and extended in 2026 to code agent and tool-grounded outputs.
- **Good at:** Span-level highlighting (not just a yes or no), fast on one GPU, language-specific variants for German, Spanish, French and others, pip package.
- **Weak at:** Trained mostly on RAGTruth-style data so domain shift hurts; first versions limited to the encoder's window.
- **What people say:** The Show HN thread had a single heavily sceptical comment (a detector implies the generator could have known), while vLLM Semantic Router adopted LettuceDetect v2 as its generative hallucination endpoint.
- **Links:** [Hugging Face](https://huggingface.co/KRLabsOrg/lettucedect-large-modernbert-en-v1) · [Repo](https://github.com/KRLabsOrg/LettuceDetect) · [Paper](https://arxiv.org/html/2502.17125v1)
- **Family** (as declared on Hugging Face): fine-tuned from [ModernBERT (base, large)](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#modernbert-base-large)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43736950) · [2](https://news.ycombinator.com/item?id=49201431)
- **Popularity:** 626 GitHub stars · 30 Hugging Face likes · 2,384 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “LettuceDetect is a transformer-based model for hallucination detection on context and answer pairs, designed for Retrieval-Augmented Generation (RAG) applications.” [source](https://huggingface.co/KRLabsOrg/lettucedect-large-modernbert-en-v1)
- **Discussions that name it:** [1](https://github.com/KRLabsOrg/LettuceDetect/issues/3) · [2](https://github.com/KRLabsOrg/LettuceDetect/issues/32) · [3](https://github.com/KRLabsOrg/LettuceDetect/pull/60)

### Lexical, number and entity overlap checks

**classical-method** · by community · needs about <1 MB of memory (estimate) · runs on cpu, mcu, browser, phone · licence: n/a (spaCy, regex, rapidfuzz are all permissive) · released unknown · active

- **What it does:** Cheap rule checks that every number, date, name and quoted string in an answer appears in the retrieved text, using regex, named-entity tools and fuzzy matching.
- **Good at:** Catches fabricated figures and names instantly and deterministically; a good first stage before a neural checker.
- **Weak at:** Cannot judge paraphrase, negation or reasoning.
- **Research note (no link, unverified):** Practitioners commonly describe layering such rules under a small NLI model rather than relying on one detector.

### MiniCheck (Flan-T5-Large, DeBERTa-v3-Large, RoBERTa-Large)

**neural-model** · by UT Austin / NYU (Tang, Laban, Durrett) · 770M / 435M / 355M params · needs about 1.8 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2024-04 · maintained

- **What it does:** Sentence-level fact checkers that take a document and a claim and say whether the claim is supported, trained on synthetic multi-sentence reasoning data.
- **Good at:** Strong small checker per its authors; GGUF and ONNX ports; available through Ollama as bespoke-minicheck.
- **Weak at:** Claim-by-claim (you split the answer into sentences); documents beyond the context window must be chunked.
- **What people say:** One commenter describes the Bespoke-MiniCheck model as a pretty good detector of whether a claim is supported by its context, and calls it very useful for RAG. GitHub users mostly raise practical questions: how to run the 7B model under vLLM, how to enable GPU use now that the device parameter is gone, and how to reproduce the fine-tuning recipe.
- **Links:** [Hugging Face](https://huggingface.co/lytang/MiniCheck-Flan-T5-Large) · [Repo](https://github.com/Liyan06/MiniCheck)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42325209) · [2](https://github.com/Liyan06/MiniCheck/issues/12) · [3](https://github.com/Liyan06/MiniCheck/issues/7) · [4](https://github.com/Liyan06/MiniCheck/issues/15)
- **Popularity:** 234 GitHub stars · 16 Hugging Face likes · 27,642 recent downloads · licence on record: mit

### NLI cross-encoders (DeBERTa-v3, BART-MNLI, finecat-nli)

**neural-model** · by community / Hugging Face ecosystem · 184M to 435M params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: MIT and Apache-2.0 depending on model · released 2022 · maintained

- **What it does:** Natural-language-inference models that score whether a premise entails or contradicts a hypothesis; used sentence-by-sentence as a grounding check.
- **Good at:** Mature, many ONNX builds, no extra library; the zero-effort baseline for any RAG pipeline.
- **Weak at:** Short context (usually 512 tokens), sentence-level only, not trained on LLM-style hallucinations.
- **What people say:** A Hub user asked Vectara how HHEM compares with top NLI models such as DeBERTa-v3-large MNLI and finecat-nli-l, showing NLI is the reference point people measure specialised detectors against.
- **Links:** [Hugging Face](https://huggingface.co/cross-encoder/nli-deberta-v3-base)
- **Family** (as declared on Hugging Face): quantized from [DeBERTa-v3 (xsmall to large) and mDeBERTa-v3](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#deberta-v3-xsmall-to-large-and-mdeberta-v3)
- **Discussion:** [1](https://huggingface.co/vectara/hallucination_evaluation_model/discussions/24)
- **Popularity:** 53 Hugging Face likes · 213,947 recent downloads · licence on record: apache-2.0

### Tamarillo groundedness-guard (tiny / small / base)

**neural-model** · by Tamarillo · tiny, small, base encoders params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** Token-classification groundedness detectors in three sizes for checking answers against source passages.
- **Good at:** Size ladder from tiny to base for CPU budgets.
- **Weak at:** Weeks old; no documentation beyond the cards and no independent review.
- **Research note (no link, unverified):** Too new for community comment.
- **Links:** [Hugging Face](https://huggingface.co/Tamarillo/groundedness-guard-base)
- **Family** (as declared on Hugging Face): quantized from [mmBERT (small, base)](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#mmbert-small-base)
- **Popularity:** 81 recent downloads · licence on record: apache-2.0

### vLLM Semantic Router fact-check classifier and HaluGate

**neural-model** · by vLLM Semantic Router project · 307M (mmBERT-32K) params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** A 32K-context mmBERT classifier that decides whether a prompt needs fact-checking, feeding a three-stage HaluGate pipeline that finishes with LettuceDetect v2.
- **Good at:** Fits into a router that already runs safety and intent signals on the same ONNX runtime.
- **Weak at:** Designed as a router component, not a standalone verifier.
- **What people say:** The router project's own blog describes the pipeline; the fact-check checkpoint has high download counts but little discussion.
- **Links:** [Hugging Face](https://huggingface.co/vllm-sr/mmbert32k-factcheck-classifier-merged) · [Repo](https://github.com/vllm-project/semantic-router)
- **Family** (as declared on Hugging Face): quantized from [vllm-sr/mmbert-32k-yarn](https://huggingface.co/vllm-sr/mmbert-32k-yarn)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49201431)
- **Popularity:** 6,616 GitHub stars · 2 Hugging Face likes · 88,849 recent downloads · licence on record: apache-2.0

### AlignScore

**neural-model** · by academic (Zha et al.) · 125M (base) / 355M (large) params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023-06 · stale

- **What it does:** A RoBERTa-based factual consistency metric trained on a unified alignment task across many datasets and used to score a claim against a context.
- **Good at:** Long-standing baseline with ONNX and converted HF ports; handles chunking of long contexts itself.
- **Weak at:** Not updated; older than MiniCheck and LettuceDetect; best used as a baseline.
- **Research note (no link, unverified):** Often cited as the baseline other detectors are compared against; third-party conversions keep appearing.
- **Links:** [Hugging Face](https://huggingface.co/yzha/AlignScore)
- **Popularity:** 8 Hugging Face likes · licence on record: mit

### Patronus Lynx and Glider

**neural-model** · by Patronus AI · Lynx 8B / 70B; Glider 3.8B params · needs about 2.8 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: CC-BY-NC-4.0 (non-commercial) · released 2024-07 · stale

- **What it does:** Llama-3-based hallucination judge (Lynx) and a 3.8B small judge (Glider) that return a reasoned verdict on whether an answer is faithful to the supplied context.
- **Good at:** Reasoned judgments with explanations; Glider is a rare small judge; GGUF builds exist.
- **Weak at:** Non-commercial licence; not updated since 2024; the 70B Lynx does not fit.
- **Research note (no link, unverified):** Mostly appears in comparisons and in third-party GGUF uploads; little hands-on discussion.
- **Links:** [Hugging Face](https://huggingface.co/PatronusAI/glider)
- **Family** (as declared on Hugging Face): fine-tuned from [microsoft/Phi-3.5-mini-instruct](https://huggingface.co/microsoft/Phi-3.5-mini-instruct)
- **Popularity:** 47 Hugging Face likes · 116 recent downloads · licence on record: cc-by-nc-4.0

### SelfCheckGPT

**library** · by Cambridge (Manakul et al.) · n/a (BERTScore, NLI, QA or n-gram variants) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023-03 · stale

- **What it does:** A zero-resource method that samples several answers from the same model and measures how much they disagree, treating inconsistency as a hallucination signal; variants use BERTScore, QA, NLI or n-grams.
- **Good at:** Needs no source document, so it works for open-ended answers; classic baseline.
- **Weak at:** Costs several generations per check; the repo has been quiet since 2024.
- **Research note (no link, unverified):** A standard citation in hallucination surveys; few current practitioners use it directly.
- **Links:** [Repo](https://github.com/potsawee/selfcheckgpt)
- **Popularity:** 635 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/potsawee/selfcheckgpt/issues/15) · [2](https://news.ycombinator.com/item?id=40543591)

## Where to watch

- huggingface.co/KRLabsOrg
- huggingface.co/vectara
- huggingface.co/lytang
- RAGTruth and HalluMix style benchmark releases
- vLLM Semantic Router blog
- r/LocalLLaMA and r/Rag threads on grounding checks
