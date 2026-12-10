# Zero-shot and few-shot text classification

*Family: [Documents & text](README.md) · 23 entries · maturity: moving-fast · researched 2026-12-02*

Assigns text to categories you define at run time (zero-shot) or from a handful of labelled examples (few-shot), without training a model per task.

**Uses:** Ticket and email triage; Intent and topic routing; Content moderation labels; Tagging documents without a training set; Cheap pre-filters in front of a bigger model; Policy and guardrail checks

## State of play

Three styles coexist. NLI cross-encoders (bart-large-mnli, the DeBERTa and ModernBERT 'zeroshot' families) turn each label into an entailment question and are the long-standing default. Label-conditioned encoders (GLiClass, GLiNER2, GLiNER2.5-Decide) score every label in one forward pass and run on CPU. The newest thing is 'decision models' (vLLM Semantic Router's d3 family, THX-02, Bespoke-Nimble): small models that return a probability per answer instead of generating text. For few labelled examples, SetFit and a plain embedding model plus logistic regression are still the practical answer, and Model2Vec makes that CPU-cheap. A 2026 benchmark paper reports that modern rerankers are the strongest zero-shot classifiers, embedding models give the best accuracy-per-speed, instruct LLMs are competitive on topics, and NLI cross-encoders hit a ceiling. Open issues: threshold calibration, label wording sensitivity, long inputs (most encoders stop at 512 tokens), and non-English quality. Hosted decision services such as Jev are out of scope here because they are API-only.

## What's still missing

No well-calibrated, multilingual, long-context zero-shot classifier exists at 16 GB or less; calibration guidance (thresholds per label) is still folk knowledge, and open decision models are brand new with little third-party testing.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Bespoke-Nimble-9B-v3 (GGUF)](#bespoke-nimble-9b-v3-gguf) | neural-model | 6.5 GB | ≤16 GB | nvidia, apple, cpu | CC-BY-NC-4.0 (non-commercial) | active |
| [cross-encoder nli-deberta-v3 (xsmall, small, base, large)](#cross-encoder-nli-deberta-v3-xsmall-small-base-large) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, browser | Apache-2.0 | maintained |
| [DeBERTa-v3 zeroshot-v2.0 (large, base, xsmall) and -c variants](#deberta-v3-zeroshot-v20-large-base-xsmall-and--c-variants) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, apple, browser | MIT (models marked -c use only commercially friendly training data) | maintained |
| [Embedding model plus logistic regression (linear probe)](#embedding-model-plus-logistic-regression-linear-probe) | classical-method | 0.2 GB | ≤16 GB | cpu, nvidia, apple, browser, phone | varies: Apache-2.0 (Qwen3-Embedding, MiniLM), Gemma terms (EmbeddingGemma) | active |
| [GLiClass (edge, base, large, multilingual, v4-edge)](#gliclass-edge-base-large-multilingual-v4-edge) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [GLiNER2 (large-v1 and variants)](#gliner2-large-v1-and-variants) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [GLiNER2.5 Multi](#gliner25-multi) | neural-model | 0.7 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [GLiNER2.5-Decide](#gliner25-decide) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [mDeBERTa-v3 XNLI and bge-m3-zeroshot-v2.0 (multilingual)](#mdeberta-v3-xnli-and-bge-m3-zeroshot-v20-multilingual) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [Model2Vec static embeddings (potion) with classifier training](#model2vec-static-embeddings-potion-with-classifier-training) | library | 30 MB | ≤16 GB | cpu, browser, phone | MIT | active |
| [ModernBERT zeroshot-v2.0 (base, large)](#modernbert-zeroshot-v20-base-large) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [Qwen3-Reranker as zero-shot classifier](#qwen3-reranker-as-zero-shot-classifier) | neural-model | 1.3 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [scikit-learn TF-IDF with linear models or Naive Bayes](#scikit-learn-tf-idf-with-linear-models-or-naive-bayes) | classical-method | 50 MB | ≤16 GB | cpu, mcu, phone, browser | BSD-3-Clause | active |
| [SetFit](#setfit) | library | 0.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [Small instruct LLM with constrained decoding (Qwen3.5, Gemma 4 E2B/E4B)](#small-instruct-llm-with-constrained-decoding-qwen35-gemma-4-e2be4b) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 (Qwen3.5 and Gemma 4 on the Hub) | active |
| [Tamarillo zeroshot-policy-guard (base, small, tiny-en)](#tamarillo-zeroshot-policy-guard-base-small-tiny-en) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, browser | Apache-2.0 | active |
| [tasksource NLI models (ModernBERT-large-nli, UltraBERT-150M-nli, deberta-v3 tasksource-nli)](#tasksource-nli-models-modernbert-large-nli-ultrabert-150m-nli-deberta-v3-tasksource-nli) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [THX-02](#thx-02) | neural-model | 9 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [vLLM Semantic Router d3 decision models (d3-edge, d3-lite, d3-nano, d3-mini)](#vllm-semantic-router-d3-decision-models-d3-edge-d3-lite-d3-nano-d3-mini) | neural-model | 0.9 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [zeroshot-choice-400m](#zeroshot-choice-400m) | neural-model | 0.9 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 (training data carries mixed CC licences; check) | active |
| [bart-large-mnli](#bart-large-mnli) | neural-model | 0.9 GB | ≤16 GB | cpu, nvidia, apple, browser | MIT | superseded |
| [Early HF zero-shot checkpoints (joeddav xlm-roberta-large-xnli, typeform distilbert-mnli, valhalla distilbart-mnli)](#early-hf-zero-shot-checkpoints-joeddav-xlm-roberta-large-xnli-typeform-distilbert-mnli-valhalla-distilbart-mnli) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia | MIT (xlm-roberta-large-xnli); others not declared on the card | superseded |
| [fastText supervised classifier](#fasttext-supervised-classifier) | library | 0.1 GB | ≤16 GB | cpu, mcu, phone | MIT | stale |

## Entries

### Bespoke-Nimble-9B-v3 (GGUF)

**neural-model** · by Bespoke (GGUF by ggml-org) · 9B (Qwen3.5-9B adapter) params · needs about 6.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: CC-BY-NC-4.0 (non-commercial) · released 2026-10 · active

- **What it does:** A decision model served through llama.cpp's /v1/systemone endpoint; the ggml-org build is 6.3 GB at Q4_K_M.
- **Good at:** Largest of the decision-model options with first-party llama.cpp packaging.
- **Weak at:** Non-commercial licence; heavy compared with encoder classifiers.
- **Research note (no link, unverified):** The Hub tags it for zero-shot classification but the card calls it a decision model.
- **Links:** [Hugging Face](https://huggingface.co/ggml-org/Bespoke-Nimble-9B-v3-GGUF)
- **Family** (as declared on Hugging Face): quantized from [bespokelabs/Bespoke-Nimble-9B-v3](https://huggingface.co/bespokelabs/Bespoke-Nimble-9B-v3)
- **Popularity:** 12 Hugging Face likes · 11,939 recent downloads · licence on record: cc-by-nc-4.0

### cross-encoder nli-deberta-v3 (xsmall, small, base, large)

**neural-model** · by UKP Lab / Sentence-Transformers · 71M / 142M / 184M / 435M params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: Apache-2.0 · released 2022-03 · maintained

- **What it does:** Compact NLI cross-encoders that work directly with the zero-shot pipeline; xsmall has a Transformers.js build.
- **Good at:** Small sizes for edge CPUs; Apache licence.
- **Weak at:** Older training recipe; English only.
- **Research note (no link, unverified):** Widely downloaded as the small-footprint alternative to bart-large-mnli.
- **Links:** [Hugging Face](https://huggingface.co/cross-encoder/nli-deberta-v3-small)
- **Family** (as declared on Hugging Face): quantized from [microsoft/deberta-v3-small](https://huggingface.co/microsoft/deberta-v3-small)
- **Popularity:** 18 Hugging Face likes · 309,913 recent downloads · licence on record: apache-2.0

### DeBERTa-v3 zeroshot-v2.0 (large, base, xsmall) and -c variants

**neural-model** · by Moritz Laurer (Hugging Face) · 435M / 184M / 71M params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: MIT (models marked -c use only commercially friendly training data) · released 2024-04 · maintained

- **What it does:** NLI-based universal classifiers trained on a mix of NLI sets plus synthetic data generated with Mixtral; the -c variants avoid datasets with restrictive licences. Designed for the zero-shot pipeline with multi_label on or off.
- **Good at:** Best-known open English zero-shot NLI family; clear licence story; xsmall and base fit tight CPUs; few-shot variants exist for up to 500 examples per class.
- **Weak at:** English only (card points to bge-m3 versions or translate-first); 512-token input; one pass per label; score calibration is up to you.
- **What people say:** Hub threads show the two classic mistakes: using multi_label=False when labels are independent (forces a high score on one label) and forgetting the hypothesis template. The author answers promptly, which is part of why this family became the default recommendation.
- **Links:** [Hugging Face](https://huggingface.co/MoritzLaurer/deberta-v3-large-zeroshot-v2.0)
- **Family** (as declared on Hugging Face): quantized from [microsoft/deberta-v3-large](https://huggingface.co/microsoft/deberta-v3-large)
- **Discussion:** [1](https://huggingface.co/MoritzLaurer/deberta-v3-large-zeroshot-v2.0/discussions/3) · [2](https://huggingface.co/MoritzLaurer/deberta-v3-large-zeroshot-v2.0/discussions/2)
- **Popularity:** 146 Hugging Face likes · 235,617 recent downloads · licence on record: mit

### Embedding model plus logistic regression (linear probe)

**classical-method** · by community (sentence-transformers, EmbeddingGemma, Qwen3-Embedding, bge, MiniLM) · 22M to 0.6B encoders params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, apple, browser, phone · licence: varies: Apache-2.0 (Qwen3-Embedding, MiniLM), Gemma terms (EmbeddingGemma) · released ongoing · active

- **What it does:** Embed texts once with a frozen encoder, then train a scikit-learn logistic regression or nearest-neighbour on the vectors. Also used zero-shot by comparing a text's embedding with label-description embeddings.
- **Good at:** Fastest to build and debug; easy to retrain on new labels; embeddings can be reused for search and clustering.
- **Weak at:** Zero-shot label similarity is noisier than NLI or label-conditioned models; frozen embeddings cap accuracy on subtle tasks.
- **What people say:** A 2026 zero-shot benchmark paper found embedding models give the best balance of accuracy and speed, and a Polish few-shot study used this exact recipe as a baseline next to SetFit.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B) · [Repo](https://github.com/huggingface/sentence-transformers) · [Paper](https://arxiv.org/pdf/2603.11991)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3-0.6B-Base](https://huggingface.co/Qwen/Qwen3-0.6B-Base); others here built on it: [Octen-Embedding-0.6B / 4B / 8B](../retrieval-embeddings/text-embeddings.md#octen-embedding-06b--4b--8b), [Skill-Venus-Embedding-0.6B](../retrieval-embeddings/tool-and-skill-retrieval-for-agents.md#skill-venus-embedding-06b)
- **Discussion:** [1](https://arxiv.org/pdf/2404.17832)
- **Popularity:** 19,334 GitHub stars · 1,304 Hugging Face likes · 5,503,110 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/huggingface/sentence-transformers/issues/75) · [2](https://github.com/huggingface/sentence-transformers/issues/695)

### GLiClass (edge, base, large, multilingual, v4-edge)

**neural-model** · by Knowledgator · 33M (edge-v3) up to 440M (large, v4-edge) params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-07 (v4-edge 2026-10) · active

- **What it does:** A GLiNER-style classifier that reads the text and all labels together and scores every label in one forward pass, in single- or multi-label mode. v4-edge is instruction-following and exposes a decision-style API.
- **Good at:** Many labels at once; CPU latency in the low tens of milliseconds for edge builds; multilingual and ModernBERT variants.
- **Weak at:** Knowledge-heavy and multi-step questions; label wording and thresholds matter; calibration drifts far from training domains; judgment calls like severity should be checked.
- **What people say:** Commenters treat GLiClass as a coherent, performant open zero-shot classifier and a sensible foundation to build on. One says its zero-shot scores are in the same ballpark as the Terra-level results Jev points to, while another says it is not in the same ballpark as Terra. It is mostly mentioned as prior art or a comparison point for newer models like Jev and Laya, and one reader wanted latency and zero-shot accuracy listed against NLI-style BERT approaches.
- **Links:** [Hugging Face](https://huggingface.co/knowledgator/gliclass-v4-edge) · [Paper](https://arxiv.org/abs/2508.07662)
- **Family** (as declared on Hugging Face): quantized from [microsoft/deberta-v3-large](https://huggingface.co/microsoft/deberta-v3-large)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49926858) · [2](https://news.ycombinator.com/item?id=49850146) · [3](https://news.ycombinator.com/item?id=49725988) · [4](https://news.ycombinator.com/item?id=49721925) · [5](https://news.ycombinator.com/item?id=49720553)
- **Popularity:** 32 Hugging Face likes · 3,661 recent downloads · licence on record: apache-2.0

### GLiNER2 (large-v1 and variants)

**neural-model** · by Fastino · 0.2B-0.5B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-07 · active

- **What it does:** One encoder that does named-entity extraction, text classification, relation extraction and structured JSON extraction from a schema you pass at run time; CPU-first by design.
- **Good at:** Classification and extraction in a single small model; no prompt template; a Rust inference port (gline-rs) is in progress.
- **Weak at:** Python packaging is rough; a dependency on the original gliner package; short input windows.
- **What people say:** On HN, readers liked the CPU-first design and the unified schema, but one commenter listed packaging gripes (emoji output, an HF connection on every import, no ruff/uv) and wanted a PDF recommendation; others pointed to Docling for turning PDFs into text first.
- **Links:** [Hugging Face](https://huggingface.co/fastino/gliner2-large-v1) · [Repo](https://github.com/fastino-ai/GLiNER2) · [Paper](https://arxiv.org/pdf/2507.18546)
- **Family** (as declared on Hugging Face): others here built on it: [Decision-model routers (GLiNER2.5-Decide, Kev, d1, Jeff)](../agents-safety/model-routers.md#decision-model-routers-gliner25-decide-kev-d1-jeff)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47266736)
- **Popularity:** 2,516 GitHub stars · 109 Hugging Face likes · 40,082 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50264803) · [2](https://github.com/fastino-ai/GLiNER2/issues/17)

### GLiNER2.5 Multi

**neural-model** · by Fastino · 287M (mDeBERTa-v3-base; small 74M and base 194M English variants) params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-08 · active

- **What it does:** One schema-driven model that does entity extraction, single/multi-label classification, relations, span attributes and structured records in a single call, using a boundary-pairing architecture instead of the older span grid.
- **Good at:** Classification and extraction from one small model; multilingual; long-document helpers up to 4096 tokens per chunk.
- **Weak at:** Different loader (AutoExtractor) from legacy GLiNER2; relations and spans only kept within one chunk on long documents; joint extraction can return infeasible constraint results that you must check.
- **Research note (no link, unverified):** Hub shows about 85k downloads and 305 likes, one of the most-liked small extraction models of 2026. Limits above come from the card.
- **Links:** [Hugging Face](https://huggingface.co/fastino/gliner2.5-multi-v1)
- **Family** (as declared on Hugging Face): others here built on it: [GLiNER2.5-multi-Decide (287M) and Decide-1B](../agents-safety/decision-pick-one-of-n-encoders.md#gliner25-multi-decide-287m-and-decide-1b)
- **Popularity:** 305 Hugging Face likes · 85,203 recent downloads · licence on record: apache-2.0

### GLiNER2.5-Decide

**neural-model** · by Fastino · 0.34B (DeBERTa-v3-large encoder) params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-09 · active

- **What it does:** A decision model: you pass label sets or yes/no questions at call time and get probabilities in one forward pass, for routing, intent, priority, policy and spam decisions. A multilingual sibling exists and a community MLX Swift port runs it on Macs.
- **Good at:** Operational classification without a prompt or generated tokens; label descriptions and ordinal scales.
- **Weak at:** Not a reasoner; English-focused; a high probability can still be wrong, for example by ignoring negation; short input limit.
- **What people say:** A third-party write-up on the Swift port stresses that a confident score is not a correct answer and that application code must still confirm irreversible actions.
- **Links:** [Hugging Face](https://huggingface.co/fastino/GLiNER2.5-Decide)
- **Family** (as declared on Hugging Face): fine-tuned from [GLiNER2 (first generation)](../documents-text/named-entity-and-relation-extraction.md#gliner2-first-generation)
- **Discussion:** [1](https://soniqo.audio/blog/gliner-decide-vs-jev) · [2](https://news.ycombinator.com/item?id=49864950)
- **Popularity:** 446 Hugging Face likes · 25,347 recent downloads · licence on record: apache-2.0

### mDeBERTa-v3 XNLI and bge-m3-zeroshot-v2.0 (multilingual)

**neural-model** · by Moritz Laurer (Hugging Face) · 0.28B / 0.57B params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2022-08 (mDeBERTa), 2024-04 (bge-m3-zeroshot) · maintained

- **What it does:** Multilingual NLI classifiers, the usual choice for zero-shot outside English. The mDeBERTa XNLI model has an ONNX build.
- **Good at:** Cross-lingual zero-shot with a small footprint.
- **Weak at:** Weaker than the English models; same 512-token limit; mixed training-data licences on some variants.
- **Research note (no link, unverified):** The author's card says multilingual versions perform worse than the English ones and suggests translating to English first for the hardest cases.
- **Links:** [Hugging Face](https://huggingface.co/MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7)
- **Popularity:** 400 Hugging Face likes · 678,298 recent downloads · licence on record: mit

### Model2Vec static embeddings (potion) with classifier training

**library** · by MinishLab · 7.5M (potion-base-8M) to 128M (potion-multilingual) params · needs about 30 MB of memory (estimate) · runs on cpu, browser, phone · licence: MIT · released 2024-10 · active

- **What it does:** Distils a sentence-transformer into a static embedding table, with a train-a-classifier mode for single- and multi-label tasks; the base install depends only on numpy.
- **Good at:** Hundreds of times faster than a transformer on CPU and only tens of MB; good for classification and clustering.
- **Weak at:** Uncontextualised, so it trails full transformers on harder or order-sensitive tasks.
- **What people say:** Project and Hub material claims large CPU speedups.
- **Links:** [Hugging Face](https://huggingface.co/minishlab/potion-multilingual-128M) · [Repo](https://github.com/MinishLab/model2vec)
- **Discussion:** [1](https://huggingface.co/blog/Pringled/model2vec)
- **Popularity:** 2,300 GitHub stars · 68 Hugging Face likes · 225,465 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/MinishLab/model2vec/issues/209) · [2](https://github.com/MinishLab/model2vec/pull/206)

### ModernBERT zeroshot-v2.0 (base, large)

**neural-model** · by Moritz Laurer (Hugging Face) · 150M / 396M params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-12 · maintained

- **What it does:** The same zeroshot-v2.0 recipe on the ModernBERT encoder, which handles much longer inputs and runs faster than DeBERTa-v3; ONNX builds exist in onnx-community.
- **Good at:** Longer context and higher throughput than the DeBERTa versions; Apache licence.
- **Weak at:** English only; same NLI one-pass-per-label cost.
- **What people say:** One commenter notes that the large ModernBERT zeroshot-v2.0 model can run on fairly modest hardware, likely without a GPU and with roughly 2GB of RAM on top of whatever else is being hosted.
- **Links:** [Hugging Face](https://huggingface.co/MoritzLaurer/ModernBERT-large-zeroshot-v2.0)
- **Family** (as declared on Hugging Face): quantized from [answerdotai/ModernBERT-large](https://huggingface.co/answerdotai/ModernBERT-large)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50102792)
- **Popularity:** 79 Hugging Face likes · 10,609 recent downloads · licence on record: apache-2.0

### Qwen3-Reranker as zero-shot classifier

**neural-model** · by Alibaba Qwen · 0.6B (also 4B, 8B) params · needs about 1.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-05 · active

- **What it does:** A reranker that scores relevance of a label description to a text; used as a classifier by ranking labels. The BTZSC benchmark paper found rerankers the strongest zero-shot classifiers overall.
- **Good at:** Accuracy per label pair; long inputs; multilingual.
- **Weak at:** One pass per label; not designed as a classifier; bigger than encoder alternatives.
- **Research note (no link, unverified):** Evidence is from the BTZSC benchmark paper rather than forum threads.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-Reranker-0.6B) · [Paper](https://arxiv.org/pdf/2603.11991)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3-0.6B-Base](https://huggingface.co/Qwen/Qwen3-0.6B-Base)
- **Popularity:** 433 Hugging Face likes · 1,328,380 recent downloads · licence on record: apache-2.0

### scikit-learn TF-IDF with linear models or Naive Bayes

**classical-method** · by community (scikit-learn) · needs about 50 MB of memory (estimate) · runs on cpu, mcu, phone, browser · licence: BSD-3-Clause · released 2007 (library) · active

- **What it does:** Bag-of-words or character n-gram TF-IDF features into logistic regression, linear SVM or Naive Bayes; the baseline any new classifier should beat. spaCy's textcat is the packaged neural equivalent.
- **Good at:** Trains in seconds, interpretable, trivially deployable; strong when labels follow keywords.
- **Weak at:** No semantics; needs labelled data; weak on paraphrase and short text.
- **Research note (no link, unverified):** Studies and practitioners keep finding classical baselines competitive on narrow in-domain tasks, which is why they stay in every comparison.
- **Links:** [Repo](https://github.com/scikit-learn/scikit-learn)
- **Popularity:** 68,451 GitHub stars · licence on record: BSD-3-Clause

### SetFit

**library** · by Hugging Face (with Intel Labs) · n/a (fine-tunes a sentence-transformer, 22M-110M typical) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2022-09 · maintained

- **What it does:** Few-shot classification: contrastively fine-tune a small sentence-transformer on a handful of examples per class, then fit a logistic-regression head, without prompts or a large LLM. Also supports aspect-based sentiment.
- **Good at:** Strong results from 8 to 64 examples per class on a laptop; model stays small and fast at inference; works multilingual by swapping the base encoder.
- **Weak at:** Needs labelled data per task; quality tied to the chosen sentence-transformer; less glamorous than LLM prompting so fewer new tutorials.
- **What people say:** HN answers to 'best framework for few-shot text classification' and 'zero-shot on a CPU' both just say SetFit; it remains the community default for few-shot encoders.
- **Links:** [Repo](https://github.com/huggingface/setfit) · [Paper](https://www.alphaxiv.org/abs/2209.11055)
- **Discussion:** [1](https://news.ycombinator.com/item?id=35503456) · [2](https://news.ycombinator.com/item?id=41756863)
- **Popularity:** 2,874 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “SetFit is an efficient and prompt-free framework for few-shot fine-tuning of Sentence Transformers.” “SetFit dispenses with prompts altogether by generating rich embeddings directly from text examples.” [source](https://github.com/huggingface/setfit)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48695604)

### Small instruct LLM with constrained decoding (Qwen3.5, Gemma 4 E2B/E4B)

**neural-model** · by Alibaba Qwen / Google (runtimes: llama.cpp, Outlines) · 0.8B to 8B (E4B 8.0B with embeddings, 4B effective) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 (Qwen3.5 and Gemma 4 on the Hub) · released 2026-02 · active

- **What it does:** Prompt a small general model with the label list and force its output to one valid label using grammar or JSON-schema constraints (llama.cpp GBNF, Outlines).
- **Good at:** Handles odd or evolving labels and multi-field outputs with no training; one model serves many tasks.
- **Weak at:** Slower and costlier than a 0.1-0.4B encoder; labels can bias the answer; a study found fine-tuned small encoders still beat zero-shot generative models on classification.
- **Research note (no link, unverified):** Academic comparisons repeat that fine-tuned smaller models outperform zero-shot generative ones; the mid-sized LLM 'sweet spot' for zero-shot sentiment is cited in a 2026 compact-LLM paper.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3.5-4B) · [Repo](https://github.com/dottxt-ai/outlines) · [Paper](https://arxiv.org/pdf/2406.08660)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3.5-4B-Base](https://huggingface.co/Qwen/Qwen3.5-4B-Base); others here built on it: [Qwen3.5-4B-SFT-decompiler-O0 (community fine-tune)](../security-ops/neural-decompilation.md#qwen35-4b-sft-decompiler-o0-community-fine-tune), [EnAmouur Qwen3.5-4B BetterNote v1 (French meeting notes)](../documents-text/summarization.md#enamouur-qwen35-4b-betternote-v1-french-meeting-notes), [qwen3.5-4b-memory-v2 (ZeroMem)](../agents-safety/memory-extraction-and-query-expansion.md#qwen35-4b-memory-v2-zeromem), [chart2table-qwen3.5-4b-v1](../documents-text/chart-and-figure-to-data-table.md#chart2table-qwen35-4b-v1), [Transliteration 2.0 (UnimeType)](../documents-text/transliteration-romanisation-and-diacritic-restoration.md#transliteration-20-unimetype), [DR-Tulu2-4B](../agents-safety/memory-extraction-and-query-expansion.md#dr-tulu2-4b) and 15 more
- **Popularity:** 16,032 GitHub stars · 1,276 Hugging Face likes · 3,014,678 recent downloads · licence on record: apache-2.0

### Tamarillo zeroshot-policy-guard (base, small, tiny-en)

**neural-model** · by Tamarillo · 307M base / 141M small / 32M tiny-en params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** Entailment-style zero-shot classifiers on mmBERT/ModernBERT for policy and topic checks, drop-in for the HF zero-shot pipeline and llm-guard's BanTopics. Base supports 8k context, ONNX INT8 builds are 61 MB (tiny) to 611 MB.
- **Good at:** Very small English tiny variant for browser or client-side use; long context; 19 languages directly.
- **Weak at:** Slow on long inputs on CPU (about 3 seconds at 2k tokens on 4 threads); label wording and threshold need calibration; false positives on benign discussion; no multi-turn or encoded-payload detection.
- **Research note (no link, unverified):** Hub shows about 90-100 downloads each and 0 likes (weeks old). Evidence is the card only.
- **Links:** [Hugging Face](https://huggingface.co/Tamarillo/zeroshot-policy-guard-base)
- **Family** (as declared on Hugging Face): quantized from [mmBERT (small, base)](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#mmbert-small-base)
- **Popularity:** 90 recent downloads · licence on record: apache-2.0

### tasksource NLI models (ModernBERT-large-nli, UltraBERT-150M-nli, deberta-v3 tasksource-nli)

**neural-model** · by tasksource (Damien Sileo) · 142M-435M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2023-01 (new ModernBERT and UltraBERT builds 2024-2026) · active

- **What it does:** Encoders fine-tuned on hundreds of tasks, usable as zero-shot classifiers through NLI; recent builds add long-context variants.
- **Good at:** Broad task coverage in the training mix; long-context versions.
- **Weak at:** Less documentation than the Laurer models.
- **What people say:** An HN commenter pointed to tasksource ModernBERT-large-nli as a similar zero-shot encoder when discussing GLiNER2.
- **Links:** [Hugging Face](https://huggingface.co/tasksource/ModernBERT-large-nli)
- **Family** (as declared on Hugging Face): fine-tuned from [answerdotai/ModernBERT-large](https://huggingface.co/answerdotai/ModernBERT-large)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47266736)
- **Popularity:** 16 Hugging Face likes · 5,715 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47268299)

### THX-02

**neural-model** · by HAL-X-AI · 4.5B plus 60M think adapter params · needs about 9 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** A decision model that answers typed questions (choice, yes/no, score) over text, JSON or images and returns probabilities; optional 'thinking' notes need a separate vLLM server.
- **Good at:** Up to 64 questions per call; checks its own confidence before escalating to thinking.
- **Weak at:** Large for a classifier; GPU preferred; calibration tuned on its training distribution; its hosted free tier is rate-limited by IP.
- **Research note (no link, unverified):** The card asks users to validate on a few hundred labelled examples in any very different domain.
- **Links:** [Hugging Face](https://huggingface.co/HAL-X-AI/THX-02)
- **Popularity:** 80 Hugging Face likes · 260,593 recent downloads · licence on record: apache-2.0

### vLLM Semantic Router d3 decision models (d3-edge, d3-lite, d3-nano, d3-mini)

**neural-model** · by vLLM Semantic Router project · 0.4B to 4.5B (d3-lite 0.85B on Qwen3.5-0.8B) params · needs about 0.9 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** Decision 3.0: models that take text, JSON, images or video plus a set of choice, yes/no or score questions and return a probability per answer without generating text. W4A16 community quantisations exist.
- **Good at:** Routing and policy decisions, multiple questions about one input in a single call, multimodal inputs; ships with a serving mode in the router.
- **Weak at:** Needs trust_remote_code and a pinned transformers version; small differences between batched and single runs near ties; engine mode returns 503 under load.
- **Research note (no link, unverified):** The Hub shows rapid adoption of the lite and mini sizes and several quantised re-uploads within weeks.
- **Links:** [Hugging Face](https://huggingface.co/vllm-sr/d3-lite)
- **Family** (as declared on Hugging Face): fine-tuned from [Same-family small draft models (Qwen3-0.6B for Qwen3, Qwen3.5-0.8B for Qwen3.5, Llama-3.2-1B for Llama-3.1-8B)](../agents-safety/speculative-decoding-drafters.md#same-family-small-draft-models-qwen3-06b-for-qwen3-qwen35-08b-for-qwen35-llama-32-1b-for-llama-31-8b)
- **Popularity:** 43 Hugging Face likes · 5,227 recent downloads · licence on record: apache-2.0

### zeroshot-choice-400m

**neural-model** · by kavoye · 396M params · needs about 0.9 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 (training data carries mixed CC licences; check) · released 2026-11 · active

- **What it does:** An Ettin/ModernBERT reranker-based encoder that picks among options you supply (labels, yes/no, actions, multiple choice), scoring all options in one pass independent of order.
- **Good at:** One pass for many options; handles yes/no and action selection as well as labels.
- **Weak at:** English only; must be given a 'none of these' option; overconfident on untrained tasks; 4096-token cap; weaker on rule-heavy structured records.
- **Research note (no link, unverified):** Hub shows 56 downloads and 0 likes (days old). Card admits small test sets mean 1-2 point differences may be noise.
- **Links:** [Hugging Face](https://huggingface.co/kavoye/zeroshot-choice-400m)
- **Family** (as declared on Hugging Face): fine-tuned from [cross-encoder/ettin-reranker-400m-v1](https://huggingface.co/cross-encoder/ettin-reranker-400m-v1)
- **Popularity:** 62 recent downloads · licence on record: apache-2.0

### bart-large-mnli

**neural-model** · by Meta (Facebook AI) · 0.41B params · needs about 0.9 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: MIT · released 2020 (Hub repo 2022-03) · superseded

- **What it does:** The original model behind the Hugging Face zero-shot-classification pipeline: BART fine-tuned on MNLI, with each candidate label turned into a hypothesis like 'This text is about X'. Xenova ONNX builds run it in the browser.
- **Good at:** Works with no setup on any label set; enormous ecosystem and tutorials.
- **Weak at:** Slow for many labels (one pass per label); English only; older and beaten by DeBERTa-v3 zeroshot models; quality fades on long text.
- **What people say:** Still the Hub's most downloaded zero-shot model. An HN thread about running zero-shot on a low-end CPU-only VPS got advice to use ONNX with OpenVINO, Hugging Face's Text Embeddings Inference, or switch to SetFit; the Hub discussion tab is mostly deployment and timeout questions.
- **Links:** [Hugging Face](https://huggingface.co/facebook/bart-large-mnli)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41756863) · [2](https://huggingface.co/facebook/bart-large-mnli/discussions/46)
- **Popularity:** 1,633 Hugging Face likes · 3,525,699 recent downloads · licence on record: mit

### Early HF zero-shot checkpoints (joeddav xlm-roberta-large-xnli, typeform distilbert-mnli, valhalla distilbart-mnli)

**neural-model** · by community · 67M-560M params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT (xlm-roberta-large-xnli); others not declared on the card · released 2020 · superseded

- **What it does:** The first zero-shot NLI models used with the pipeline, including a multilingual XLM-R option.
- **Good at:** Distilled variants run cheaply on CPU; widely documented.
- **Weak at:** Superseded by DeBERTa-v3 and ModernBERT recipes; some licences are undeclared.
- **Research note (no link, unverified):** Still pulled in by old tutorials; newer guidance points to the Laurer and tasksource families.
- **Links:** [Hugging Face](https://huggingface.co/joeddav/xlm-roberta-large-xnli)
- **Popularity:** 296 Hugging Face likes · 139,646 recent downloads · licence on record: mit

### fastText supervised classifier

**library** · by Facebook AI Research · n/a (linear n-gram model) params · needs about 0.1 GB of memory (estimate) · runs on cpu, mcu, phone · licence: MIT · released 2016 · stale

- **What it does:** Trains a linear bag-of-n-grams text classifier in seconds on CPU; the engine behind fastText language identification and many dataset-filtering classifiers. The GitHub repo is archived.
- **Good at:** Microsecond inference, tiny models, millions of examples.
- **Weak at:** Needs training data; no contextual understanding; project is archived.
- **What people say:** Its 2017 launch thread on HN praised speed and accuracy; practitioners still use it for high-volume filtering.
- **Links:** [Repo](https://github.com/facebookresearch/fastText) · [Home](https://fasttext.cc/blog/2017/10/02/blog-post.html)
- **Discussion:** [1](https://news.ycombinator.com/item?id=15393518)
- **Popularity:** 26,494 GitHub stars · licence on record: MIT
- **When to use it, from the project's page** (picked by a model, not rewritten): “This library can also be used to train supervised text classifiers, for instance for sentiment analysis.” [source](https://github.com/facebookresearch/fastText)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=16501760) · [2](https://github.com/facebookresearch/fastText/issues/512) · [3](https://github.com/facebookresearch/fastText/issues/474) · [4](https://github.com/facebookresearch/fastText/issues/73) · [5](https://news.ycombinator.com/item?id=16224727)

## Where to watch

- MoritzLaurer, knowledgator, fastino-ai and tasksource on the Hub
- vllm-project semantic-router (decision-model line)
- huggingface/setfit and MinishLab/model2vec releases
- BTZSC and other zero-shot classification benchmark papers on arXiv
- HN threads on zero-shot / few-shot classifiers
