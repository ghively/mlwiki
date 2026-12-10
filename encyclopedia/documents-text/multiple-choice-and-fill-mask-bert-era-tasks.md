# Multiple-choice and fill-mask (BERT-era tasks)

*Family: [Documents & text](README.md) · 22 entries · maturity: moving-fast · researched 2026-12-02*

Fill-mask predicts the hidden word in a sentence; multiple-choice scores several candidate answers against a context and picks one; both are the training and head formats of encoder-only (BERT-style) models.

**Uses:** cloze and typo-fixing probes; base encoders that are fine-tuned for classification, NER, retrieval and reranking; commonsense and reading-comprehension multiple-choice heads; domain-adapted encoders for medicine, law, finance and science; masked-diffusion style text generation experiments

## State of play

Nobody ships fill-mask or multiple-choice as a product any more; these are objectives that produce encoder backbones, and that encoder family is having a revival. ModernBERT (Dec 2024, Apache-2.0, 8K context) reopened the field, followed by EuroBERT (15 European languages), NeoBERT, Johns Hopkins' paired Ettin encoders and decoders (17M to 1B) and the multilingual mmBERT (1800+ languages), and in 2026 Liquid's CPU-oriented LFM2.5 encoders (230M and 350M, 8K context) converted from a decoder. Meanwhile the 2019-2021 workhorses (BERT, RoBERTa, DistilBERT, DeBERTa-v3, XLM-R, ELECTRA, ALBERT) still account for most Hub downloads, and domain and language BERTs (BiomedBERT, legal-BERT, CamemBERT, BERTimbau, Japanese BERT) are the practical choice for specialised text. A controlled 2025 study found DeBERTa-v3 beating ModernBERT on accuracy per training sample except for retrieval, while ModernBERT is faster, and a Hugging Face thread shows mmBERT fine-tuning stalling until FlashAttention was set up correctly. Multiple-choice heads (SWAG, RACE, CommonsenseQA fine-tunes) have been replaced by scoring answer options with an instruct LLM. Open problems are fine-tuning stability of the new architectures, custom-code dependencies, and a lack of maintained good small multilingual encoders under 100M. Recent uploads show the encoder revival spreading to individual languages and research variants (AraNeoBERT, ModernBERT-ja, ModernCamemBERT, a looped ModernBERT, MLM adaptations for Bengali and Vietnamese) as well as sub-100M content-safety classifiers; zero-shot and instruction-tuned ModernBERTs now cover some multiple-choice use without a task head.

## What's still missing

No maintained open small multilingual encoder under 100M parameters with long context; the new ModernBERT-family models still lack widely reliable fine-tuning recipes and several need custom code.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [BERT (base uncased/cased, large, multilingual)](#bert-base-uncasedcased-large-multilingual) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple, phone, browser | Apache-2.0 | maintained |
| [BioClinical-ModernBERT (base, large)](#bioclinical-modernbert-base-large) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [BiomedBERT (PubMedBERT) and Bio_ClinicalBERT](#biomedbert-pubmedbert-and-bio_clinicalbert) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [DeBERTa-v3 (xsmall to large) and mDeBERTa-v3](#deberta-v3-xsmall-to-large-and-mdeberta-v3) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [DistilBERT and DistilRoBERTa](#distilbert-and-distilroberta) | neural-model | 0.25 GB | ≤16 GB | cpu, nvidia, phone, browser | Apache-2.0 | maintained |
| [Ettin encoders (17M to 1B)](#ettin-encoders-17m-to-1b) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, apple, phone | MIT | active |
| [EuroBERT (210m, 610m, 2.1B)](#eurobert-210m-610m-21b) | neural-model | 0.7 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [KenLM (n-gram language model)](#kenlm-n-gram-language-model) | classical-method | 0.5 GB | ≤16 GB | cpu, phone | LGPL (per project; not auto-detected on the repo) | maintained |
| [Language-specific BERTs (CamemBERT, BERTimbau, BETO, Japanese BERT, ModernBERT-ja)](#language-specific-berts-camembert-bertimbau-beto-japanese-bert-modernbert-ja) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple | Mostly MIT or CC-BY-SA-4.0 (check each card) | maintained |
| [LFM2.5-Encoder (230M, 350M)](#lfm25-encoder-230m-350m) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | LFM Open License (listed as 'other' on the Hub) | active |
| [mmBERT (small, base)](#mmbert-small-base) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [ModernBERT (base, large)](#modernbert-base-large) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | active |
| [ModernBERT-Large-Instruct](#modernbert-large-instruct) | neural-model | 0.9 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [ModernBERT-large-zeroshot-v2.0](#modernbert-large-zeroshot-v20) | neural-model | 0.9 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [ModernCamemBERT and ModernGBERT (French and German ModernBERTs)](#moderncamembert-and-moderngbert-french-and-german-modernberts) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple | MIT (ModernCamemBERT); ModernGBERT listed as other on the Hub | active |
| [NeoBERT](#neobert) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [RoBERTa (base, large)](#roberta-base-large) | neural-model | 0.35 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [XLM-RoBERTa (base, large)](#xlm-roberta-base-large) | neural-model | 0.7 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [ALBERT (base-v2)](#albert-base-v2) | neural-model | 0.1 GB | ≤16 GB | cpu, phone, browser | Apache-2.0 | stale |
| [AutoModelForMultipleChoice recipe (SWAG, RACE, CommonsenseQA fine-tunes)](#automodelformultiplechoice-recipe-swag-race-commonsenseqa-fine-tunes) | library | 0.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 (transformers); checkpoints vary | stale |
| [ELECTRA (small, base, large) and MobileBERT](#electra-small-base-large-and-mobilebert) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, phone | Apache-2.0 | stale |
| [legal-bert, SciBERT, FinBERT (domain BERTs)](#legal-bert-scibert-finbert-domain-berts) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-SA-4.0 (legal-bert); FinBERT is CC-BY-NC-SA (non-commercial); SciBERT not tagged | stale |

## Entries

### BERT (base uncased/cased, large, multilingual)

**neural-model** · by Google · 110M (base) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, browser · licence: Apache-2.0 · released 2018 · maintained

- **What it does:** The original masked-LM encoder, still the most downloaded model on the Hub; many variants incl. cased, large and 104-language multilingual.
- **Good at:** Universal baseline with the broadest tooling and thousands of fine-tunes.
- **Weak at:** 512-token limit and 2018 training data; outclassed by newer encoders.
- **What people say:** A popular 2025 write-up argues BERT-style fill-mask is effectively one step of text diffusion, which has renewed interest in masked-LM encoders.
- **Links:** [Hugging Face](https://huggingface.co/google-bert/bert-base-uncased)
- **Family** (as declared on Hugging Face): others here built on it: [Caller-dialogue scam classifiers (BothBosu)](../speech-audio/voice-moderation-and-scam-call-detection.md#caller-dialogue-scam-classifiers-bothbosu), [Hub community log-anomaly classifiers (BERT-family fine-tunes)](../security-ops/log-anomaly-detection.md#hub-community-log-anomaly-classifiers-bert-family-fine-tunes), [followsci bert-ai-text-detector](../documents-text/ai-text-slop-detection.md#followsci-bert-ai-text-detector), [Hub BERT DGA fine-tunes](../security-ops/dga-and-malicious-domain-detection.md#hub-bert-dga-fine-tunes)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45644328)
- **Popularity:** 2,839 Hugging Face likes · 32,002,728 recent downloads · licence on record: apache-2.0

### BioClinical-ModernBERT (base, large)

**neural-model** · by Sounack et al. · 149M, 396M params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2025-05 · maintained

- **What it does:** ModernBERT continued-pretrained on biomedical literature and clinical notes with 8K context, successor to PubMedBERT and Bio_ClinicalBERT.
- **Good at:** Long clinical documents for NER and classification.
- **Weak at:** English only; clinical data origins mean you should check use rules for patient data.
- **Research note (no link, unverified):** Small but steady uptake and papers citing it.
- **Links:** [Hugging Face](https://huggingface.co/thomas-sounack/BioClinical-ModernBERT-base)
- **Family** (as declared on Hugging Face): fine-tuned from [ModernBERT (base, large)](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#modernbert-base-large)
- **Popularity:** 37 Hugging Face likes · 7,420 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “BioClinical ModernBERT is a domain-adapted encoder that builds on ModernBERT base and large, incorporating long-context processing and substantial improvements in speed and performance for biomedical and clinical NLP.” [source](https://huggingface.co/thomas-sounack/BioClinical-ModernBERT-base)

### BiomedBERT (PubMedBERT) and Bio_ClinicalBERT

**neural-model** · by Microsoft; Emily Alsentzer et al. · 110M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2020 · maintained

- **What it does:** BERT pre-trained from scratch on PubMed abstracts and full text (BiomedBERT) or further on MIMIC clinical notes (Bio_ClinicalBERT).
- **Good at:** Biomedical and clinical NER, classification and QA fine-tunes.
- **Weak at:** Old vocabulary and 512-token window.
- **Research note (no link, unverified):** Among the most downloaded fill-mask models on the Hub, which shows how entrenched domain BERTs remain.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext) · [Paper](https://arxiv.org/abs/2007.15779)
- **Family** (as declared on Hugging Face): others here built on it: [NeuML pubmedbert-base-splade](../retrieval-embeddings/sparse-retrieval-encoders.md#neuml-pubmedbert-base-splade)
- **Popularity:** 337 Hugging Face likes · 3,310,344 recent downloads · licence on record: mit

### DeBERTa-v3 (xsmall to large) and mDeBERTa-v3

**neural-model** · by Microsoft · 22M-434M; mDeBERTa 278M params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2021 · maintained

- **What it does:** Encoder with disentangled attention and ELECTRA-style replaced-token-detection pre-training; the checkpoints are meant for fine-tuning, not for the plain fill-mask pipeline.
- **Good at:** Top accuracy-per-parameter for fine-tuned classification, QA and multiple-choice heads; mDeBERTa for multilingual.
- **Weak at:** Slower than ModernBERT, 512-token window, fails on retrieval fine-tuning in a controlled comparison.
- **Research note (no link, unverified):** A 2025 controlled study found DeBERTa-v3 beat ModernBERT on overall benchmarks and sample efficiency (except retrieval), while ModernBERT trains and runs faster.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/deberta-v3-base) · [Paper](https://arxiv.org/abs/2504.08716)
- **Family** (as declared on Hugging Face): others here built on it: [FinerWeb quality classifier (line level)](../documents-text/readability-and-text-quality-scoring-readability-formulas-fineweb-edu-.md#finerweb-quality-classifier-line-level), [agentlans deberta-v3-base-readability-v2](../documents-text/readability-and-text-quality-scoring-readability-formulas-fineweb-edu-.md#agentlans-deberta-v3-base-readability-v2), [NLI cross-encoders (DeBERTa-v3, BART-MNLI, finecat-nli)](../agents-safety/hallucination-and-grounding-checks.md#nli-cross-encoders-deberta-v3-bart-mnli-finecat-nli), [PIGuard (formerly InjecGuard)](../tiny-tinyml-on-device/tiny-jailbreak-guard-classifiers.md#piguard-formerly-injecguard), [ProtectAI deberta-v3-base-prompt-injection-v2](../agents-safety/prompt-injection-detection.md#protectai-deberta-v3-base-prompt-injection-v2)
- **Popularity:** 462 Hugging Face likes · 1,901,466 recent downloads · licence on record: mit

### DistilBERT and DistilRoBERTa

**neural-model** · by Hugging Face · 67M / 82M params · needs about 0.25 GB of memory (estimate) · runs on cpu, nvidia, phone, browser · licence: Apache-2.0 · released 2019 · maintained

- **What it does:** Distilled BERT and RoBERTa that keep most of the accuracy at much lower latency.
- **Good at:** Cheap CPU and in-browser fine-tuning and inference.
- **Weak at:** Short context, old data.
- **What people say:** One practitioner was struck that BERT-style models like this can run locally on just a few GB of RAM with no GPU, and used a DistilRoBERTa emotion-classification fine-tune to build a tool that analyzes Reddit threads.
- **Links:** [Hugging Face](https://huggingface.co/distilbert/distilbert-base-uncased)
- **Family** (as declared on Hugging Face): others here built on it: [phishing-email-detection-distilbert_v2.4.1](../documents-text/phishing-and-spam-email-classification.md#phishing-email-detection-distilbert_v241), [DistilBERT NSFW text classifier](../long-tail-domains/kids-safe-text-filtering.md#distilbert-nsfw-text-classifier), [hansen-grooming-distilbert and PAN12-style detectors](../agents-safety/child-safety-grooming-and-personal-information-detection-roblox-pii-cl.md#hansen-grooming-distilbert-and-pan12-style-detectors), [NanoVDR](../retrieval-embeddings/visual-document-retrieval.md#nanovdr)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48801992)
- **Popularity:** 955 Hugging Face likes · 4,347,209 recent downloads · licence on record: apache-2.0

### Ettin encoders (17M to 1B)

**neural-model** · by Johns Hopkins CLSP · 17M, 32M, 68M, 150M, 400M, 1B params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: MIT · released 2025-07 · active

- **What it does:** Six encoder sizes (with matching decoder-only twins) trained on the same public data, architecture and recipe, 8K context, fill-mask by default; data and batch order are released.
- **Good at:** Clean small-size ladder, from 17M for mobile to 1B, with an open training recipe for domain adaptation.
- **Weak at:** English; the decoders needed Transformers main at release; performance claims are the authors' own.
- **What people say:** Ettin is already a base for downstream work: KR Labs' tiny hallucination detectors build on the 17M and 68M sizes, and a reranker family followed in 2026.
- **Links:** [Hugging Face](https://huggingface.co/jhu-clsp/ettin-encoder-150m)
- **Family** (as declared on Hugging Face): others here built on it: [ettin-reranker (17M / 32M / 68M / 150M)](../retrieval-embeddings/rerankers.md#ettin-reranker-17m--32m--68m--150m)
- **Discussion:** [1](https://huggingface.co/jhu-clsp/mmBERT-base/discussions/11)
- **Popularity:** 19 Hugging Face likes · 15,592 recent downloads · licence on record: mit

### EuroBERT (210m, 610m, 2.1B)

**neural-model** · by EuroBERT consortium · 210M / 610M / 2.1B params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-03 · maintained

- **What it does:** Multilingual encoder for 15 European and major world languages plus code and maths, 8,192-token context.
- **Good at:** European-language retrieval, classification and regression fine-tunes.
- **Weak at:** Needs trust_remote_code, transformers 4.48+ and ideally FlashAttention 2; no inference provider hosts it.
- **What people say:** Greeted on HN as a solid release with hope for retrieval and reranking variants; downstream groups use it for per-language hallucination detectors.
- **Links:** [Hugging Face](https://huggingface.co/EuroBERT/EuroBERT-210m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43319113)
- **Popularity:** 92 Hugging Face likes · 12,600 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “EuroBERT is a family of multilingual encoder models designed for a variety of tasks such as retrieval, classification and regression supporting 15 languages, mathematics and code, supporting sequences of up to 8,192 tokens.” [source](https://huggingface.co/EuroBERT/EuroBERT-210m)

### KenLM (n-gram language model)

**classical-method** · by Kenneth Heafield (community) · needs about 0.5 GB of memory (estimate) · runs on cpu, phone · licence: LGPL (per project; not auto-detected on the repo) · released 2011 · maintained

- **What it does:** Fast, memory-light n-gram language model used to score or rank how likely a word or sentence is, the classical way to do fill-in-the-blank and fluency scoring.
- **Good at:** Millisecond CPU scoring for spell-correction, ASR rescoring and data filtering.
- **Weak at:** No long-range context; needs a corpus to build.
- **What people say:** Praised as a fast, CPU-friendly n-gram model that is still used under speech recognition systems, and one commenter notes its models can be trained on disk on a plain CPU. Commenters say neural language models beat it on noisy data, while a user reported install trouble on macOS with an older Boost.
- **Links:** [Repo](https://github.com/kpu/kenlm)
- **Discussion:** [1](https://news.ycombinator.com/item?id=31306726) · [2](https://news.ycombinator.com/item?id=31166239) · [3](https://github.com/kpu/kenlm/issues/35)
- **Popularity:** 2,826 GitHub stars
- **Discussions that name it:** [1](https://github.com/kpu/kenlm/issues/421) · [2](https://github.com/kpu/kenlm/issues/430) · [3](https://github.com/kpu/kenlm/issues/107)

### Language-specific BERTs (CamemBERT, BERTimbau, BETO, Japanese BERT, ModernBERT-ja)

**neural-model** · by Inria; NeuralMind; Universidad de Chile; Tohoku NLP; SB Intuitions · 110M-315M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Mostly MIT or CC-BY-SA-4.0 (check each card) · released 2019 · maintained

- **What it does:** Monolingual encoders for French, Portuguese, Spanish and Japanese; the newest, modernbert-ja-310m (2025), carries ModernBERT's 8K context to Japanese.
- **Good at:** Better single-language accuracy than multilingual encoders when one exists for your language.
- **Weak at:** Coverage is uneven across languages; most are 512-token models.
- **What people say:** A 2026 Show HN builds Japanese furigana on ModernBERT plus the Sudachi tokenizer, showing the modern monolingual route; otherwise little fresh discussion.
- **Links:** [Hugging Face](https://huggingface.co/sbintuitions/modernbert-ja-310m)
- **Family** (as declared on Hugging Face): others here built on it: [fuseji-ja-pii-310m](../documents-text/pii-detection-and-scrubbing.md#fuseji-ja-pii-310m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48322203)
- **Popularity:** 33 Hugging Face likes · 33,742 recent downloads · licence on record: mit

### LFM2.5-Encoder (230M, 350M)

**neural-model** · by Liquid AI · 230M / 350M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: LFM Open License (listed as 'other' on the Hub) · released 2026-07 · active

- **What it does:** Bidirectional masked-LM encoders converted from Liquid's decoder models (non-causal convolutions), 8K context, 15 languages, built to stay fast on CPU for long inputs.
- **Good at:** High-volume classification, routing, PII detection and scoring on CPU; demos include masked-diffusion text generation.
- **Weak at:** Base models that need task fine-tuning; custom code; custom licence.
- **What people say:** The only on-topic remark is a skeptical one: a commenter says they can't see how a particular project differs from simply fine-tuning the LFM2.5 encoder. The other comment is an unrelated side-project pitch about efficient CPU NLP models and says nothing about this model.
- **Links:** [Hugging Face](https://huggingface.co/LiquidAI/LFM2.5-Encoder-350M) · [Home](https://huggingface.co/blog/LiquidAI/lfm2-5-encoders)
- **Family** (as declared on Hugging Face): fine-tuned from [LiquidAI/LFM2.5-350M-Base](https://huggingface.co/LiquidAI/LFM2.5-350M-Base); others here built on it: [LFM2.5-Encoder-350M-Diffusion](../mid-size-single-job-llms/diffusion-language-models.md#lfm25-encoder-350m-diffusion), [LFM2.5-Encoder-350M-PII-Detector](../agents-safety/child-safety-grooming-and-personal-information-detection-roblox-pii-cl.md#lfm25-encoder-350m-pii-detector), [Liquid AI d1 (omni-600M, 2B, 3B)](../agents-safety/decision-pick-one-of-n-encoders.md#liquid-ai-d1-omni-600m-2b-3b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49722874)
- **Popularity:** 157 Hugging Face likes · 6,036 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “LFM2.5-Encoder is built on the LFM2 hybrid backbone, which interleaves gated short-convolution blocks with grouped-query attention.” [source](https://huggingface.co/LiquidAI/LFM2.5-Encoder-350M)

### mmBERT (small, base)

**neural-model** · by Johns Hopkins CLSP · 140M / 307M (embeddings dominate) params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2025-07 · active

- **What it does:** ModernBERT-architecture multilingual encoder with the Gemma 2 tokenizer, trained on 3T+ tokens with language coverage widened in phases to 1,800+ languages; 8K context.
- **Good at:** Multilingual and low-resource-language fine-tunes where XLM-R's coverage ran out.
- **Weak at:** Large vocabulary inflates parameter count; fine-tuning recipes were thin at release.
- **What people say:** A user reports accuracy stuck near chance when dropping it into the standard BERT text-classification script; a maintainer says others fine-tune it successfully and points to the attention implementation and FlashAttention version.
- **Links:** [Hugging Face](https://huggingface.co/jhu-clsp/mmBERT-base)
- **Family** (as declared on Hugging Face): others here built on it: [Horizon-Labs hallucination-guard (small / base)](../agents-safety/hallucination-and-grounding-checks.md#horizon-labs-hallucination-guard-small--base), [Horizon-Labs and Tamarillo prompt-complexity routers](../agents-safety/model-routers.md#horizon-labs-and-tamarillo-prompt-complexity-routers), [Horizon-Labs phishing-scam-detector-base](../documents-text/phishing-and-spam-email-classification.md#horizon-labs-phishing-scam-detector-base), [Horizon-Labs prompt-injection-guard (small / base / large)](../agents-safety/prompt-injection-detection.md#horizon-labs-prompt-injection-guard-small--base--large), [Horizon-Labs punctuation-restoration (small, base) and multilingual-punctuation-truecase](../documents-text/punctuation-restoration.md#horizon-labs-punctuation-restoration-small-base-and-multilingual-punctuation-truecase), [Tamarillo groundedness-guard (tiny / small / base)](../agents-safety/hallucination-and-grounding-checks.md#tamarillo-groundedness-guard-tiny--small--base) and 5 more
- **Discussion:** [1](https://huggingface.co/jhu-clsp/mmBERT-base/discussions/11)
- **Popularity:** 290 Hugging Face likes · 354,710 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50106922) · [2](https://news.ycombinator.com/item?id=49787750)

### ModernBERT (base, large)

**neural-model** · by Answer.AI and LightOn · 149M / 395M params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2024-12 · active

- **What it does:** BERT-style encoder rebuilt with rotary positions, GeGLU, alternating local and global attention and unpadding; 8,192-token context, trained on about 2T tokens of English and code.
- **Good at:** The default modern base for English classification, retrieval, reranking and extraction fine-tunes, fast on GPUs and workable on CPU.
- **Weak at:** English plus code only; fine-tuning can be brittle and FlashAttention-sensitive; a controlled study found DeBERTa-v3 more sample-efficient on non-retrieval tasks.
- **What people say:** At launch HN readers welcomed it, noting encoder models account for most Hub downloads and asked about multilingual versions; a later paper reports ModernBERT variants failing to converge on a French QA task until learning rates were tuned.
- **Links:** [Hugging Face](https://huggingface.co/answerdotai/ModernBERT-base) · [Repo](https://github.com/AnswerDotAI/ModernBERT) · [Paper](https://arxiv.org/abs/2412.13663)
- **Family** (as declared on Hugging Face): others here built on it: [cve-cvss-vector-modernbert-base](../security-ops/cve-severity-and-exploit-prediction.md#cve-cvss-vector-modernbert-base), [gte-reranker-modernbert-base](../retrieval-embeddings/rerankers.md#gte-reranker-modernbert-base), [LettuceDetect (ModernBERT base and large)](../agents-safety/judges-and-reward-models.md#lettucedetect-modernbert-base-and-large), [LettuceDetect (ModernBERT, EuroBERT, mmBERT v2)](../agents-safety/hallucination-and-grounding-checks.md#lettucedetect-modernbert-eurobert-mmbert-v2), [IronJean ModernBERT WAF (v1 and v2)](../security-ops/web-attack-and-waf-request-classification-coraza-plus-owasp-crs-crowds.md#ironjean-modernbert-waf-v1-and-v2), [CaseLawModernBERT](../long-tail-domains/legal-text-models.md#caselawmodernbert) and 7 more
- **Discussion:** [1](https://news.ycombinator.com/item?id=42463315)
- **Popularity:** 1,786 GitHub stars · 1,134 Hugging Face likes · 2,703,322 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “ModernBERT is a modernized bidirectional encoder-only Transformer model (BERT-style) pre-trained on 2 trillion tokens of English and code data with a native context length of up to 8,192 tokens.” [source](https://huggingface.co/answerdotai/ModernBERT-base)
- **When to use it, from the project's page** (picked by a model, not rewritten): “ModernBERT’s native long context length makes it ideal for tasks that require processing long documents, such as retrieval, classification, and semantic search within large corpora.” “The model was trained on a large corpus of text and code, making it suitable for a wide range of downstream tasks, including code retrieval and hybrid (text + code) semantic search.” [source](https://huggingface.co/answerdotai/ModernBERT-base)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “ModernBERT’s training data is primarily English and code, so performance may be lower for other languages.” [source](https://huggingface.co/answerdotai/ModernBERT-base)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50552564) · [2](https://news.ycombinator.com/item?id=50102792)

### ModernBERT-Large-Instruct

**neural-model** · by Answer.AI · 395M params · needs about 0.9 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-01 · maintained

- **What it does:** ModernBERT-large lightly instruction-tuned on FLAN with an answer-token prediction head, so one encoder can answer multiple-choice and classification prompts zero-shot without a task head.
- **Good at:** Zero-shot multiple choice and classification with a single masked-token forward pass.
- **Weak at:** Instruction-tuned only lightly and with a fixed short prompt format; not a chat model.
- **Research note (no link, unverified):** About two thousand recent downloads; the model card positions it as a demonstration that encoders can do prompt-style tasks.
- **Links:** [Hugging Face](https://huggingface.co/answerdotai/ModernBERT-Large-Instruct)
- **Popularity:** 38 Hugging Face likes · 1,874 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “ModernBERT-Instruct-Large is a lightly instruction-tuned version of ModernBERT-large, trained using a mixed-objective (Answer Token Prediction & Dummy MLM) on 20M examples sampled from the FLAN collection.” [source](https://huggingface.co/answerdotai/ModernBERT-Large-Instruct)

### ModernBERT-large-zeroshot-v2.0

**neural-model** · by Moritz Laurer · 395M params · needs about 0.9 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-12 · maintained

- **What it does:** ModernBERT-large fine-tuned on NLI-style data for zero-shot text classification, a drop-in replacement for the older BART-MNLI zero-shot pipeline.
- **Good at:** Zero-shot labelling and routing on CPU or small GPUs without writing training data.
- **Weak at:** Slower than a task-specific fine-tune because every label is a separate pass.
- **What people say:** One commenter notes that this model can run on fairly modest hardware, likely without a GPU and with roughly 2GB of RAM on top of whatever else you are already hosting.
- **Links:** [Hugging Face](https://huggingface.co/MoritzLaurer/ModernBERT-large-zeroshot-v2.0)
- **Family** (as declared on Hugging Face): quantized from [answerdotai/ModernBERT-large](https://huggingface.co/answerdotai/ModernBERT-large)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50102792)
- **Popularity:** 79 Hugging Face likes · 10,609 recent downloads · licence on record: apache-2.0

### ModernCamemBERT and ModernGBERT (French and German ModernBERTs)

**neural-model** · by ALMAnaCH (Inria) and LSX (Univ. of Wuerzburg) · 136M (French base); 134M and 1B (German) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT (ModernCamemBERT); ModernGBERT listed as other on the Hub · released 2025-04 · active

- **What it does:** Monolingual ModernBERT-style encoders for French and German, trained from scratch with long context.
- **Good at:** Replacement for CamemBERT or GBERT when you want 8K context and faster inference in those languages.
- **Weak at:** Language specific; check the ModernGBERT licence terms on the card.
- **Research note (no link, unverified):** Tiny download counts so far; follow the pattern set by modernbert-ja and the Arabic AraNeoBERT uploads.
- **Links:** [Hugging Face](https://huggingface.co/almanach/moderncamembert-cv2-base)
- **Popularity:** 4 Hugging Face likes · 164 recent downloads · licence on record: mit

### NeoBERT

**neural-model** · by Chandar Lab (Mila) · 250M params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2025-02 · maintained

- **What it does:** English encoder pre-trained from scratch on RefinedWeb (2.1T tokens) with a modern architecture and 4,096-token context, positioned as a drop-in replacement for BERT-base.
- **Good at:** Embeddings and fine-tuning with a longer context than BERT.
- **Weak at:** Requires custom code, an exact xformers version and flash_attn for packing; English only.
- **Research note (no link, unverified):** Small fine-tuning write-ups exist; adoption is far below ModernBERT.
- **Links:** [Hugging Face](https://huggingface.co/chandar-lab/NeoBERT)
- **Popularity:** 200 Hugging Face likes · 107,415 recent downloads · licence on record: mit

### RoBERTa (base, large)

**neural-model** · by Meta AI · 125M / 355M params · needs about 0.35 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2019 · maintained

- **What it does:** BERT recipe retrained with more data, dynamic masking and no next-sentence loss.
- **Good at:** Stronger-than-BERT fine-tuning base for English classification and extractive QA.
- **Weak at:** 512 tokens; English; 2019-era data.
- **What people say:** A popular reference point in a 2025 text-diffusion write-up that frames RoBERTa fill-mask as one diffusion step.
- **Links:** [Hugging Face](https://huggingface.co/FacebookAI/roberta-base)
- **Family** (as declared on Hugging Face): others here built on it: [Style-Embedding](../documents-text/authorship-attribution-and-stylometry.md#style-embedding), [CIRCL CWE parent and attack-technique classifiers](../security-ops/cve-severity-and-exploit-prediction.md#circl-cwe-parent-and-attack-technique-classifiers), [CIRCL VLAI vulnerability models](../security-ops/threat-intel-extraction-security-ner-and-att-ck-mapping.md#circl-vlai-vulnerability-models), [Intel toxic-prompt-roberta and lmsys toxicchat-t5-large](../documents-text/toxicity-and-profanity-detection.md#intel-toxic-prompt-roberta-and-lmsys-toxicchat-t5-large), [TMR (Target Mining RoBERTa) detector](../documents-text/ai-text-slop-detection.md#tmr-target-mining-roberta-detector), [roberta-base-squad2](../documents-text/extractive-question-answering-legacy.md#roberta-base-squad2) and 1 more
- **Discussion:** [1](https://news.ycombinator.com/item?id=45644328)
- **Popularity:** 613 Hugging Face likes · 6,823,445 recent downloads · licence on record: mit

### XLM-RoBERTa (base, large)

**neural-model** · by Meta AI · 279M / 561M params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2019 · maintained

- **What it does:** RoBERTa trained on 100 languages; the long-standing multilingual encoder baseline.
- **Good at:** Cross-lingual classification, NER and QA fine-tunes.
- **Weak at:** Big embedding matrix and a 512-token limit; superseded by mmBERT and EuroBERT.
- **What people say:** Practitioners treat XLM-RoBERTa as a widely used multilingual encoder, noting it is still heavily downloaded on Hugging Face and that its tokenizer handles many languages with much less disparity than GPT-style tokenizers. People report fine-tuning the base model (even multi-task) on a consumer GPU like an RTX 2060 and distilling from fine-tuned versions, though one user found it far slower than fastText for out-of-the-box semantic search without better results on CPU.
- **Links:** [Hugging Face](https://huggingface.co/FacebookAI/xlm-roberta-base)
- **Family** (as declared on Hugging Face): others here built on it: [persian-embeddings](../retrieval-embeddings/language-specific-retrieval-models.md#persian-embeddings), [xlm-roberta-base-language-detection](../documents-text/language-identification.md#xlm-roberta-base-language-detection), [Polyglot Tagger (token-level language ID)](../documents-text/language-identification.md#polyglot-tagger-token-level-language-id), [CLaMP 3](../retrieval-embeddings/music-and-audio-embeddings-similarity.md#clamp-3)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41014137) · [2](https://news.ycombinator.com/item?id=35985960) · [3](https://news.ycombinator.com/item?id=29563538) · [4](https://news.ycombinator.com/item?id=26361210) · [5](https://news.ycombinator.com/item?id=26056067)
- **Popularity:** 894 Hugging Face likes · 7,543,191 recent downloads · licence on record: mit

### ALBERT (base-v2)

**neural-model** · by Google · 12M params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser · licence: Apache-2.0 · released 2019 · stale

- **What it does:** Parameter-shared BERT variant that is tiny on disk but not proportionally cheaper to run.
- **Good at:** Small checkpoint size for constrained downloads.
- **Weak at:** Compute is not smaller than BERT-base; largely replaced by DistilBERT/MiniLM.
- **What people say:** One thread asks why the model is small on disk but not proportionally cheaper to run, and a reply explains that its layer groups reuse parameters across repeated layers.
- **Links:** [Hugging Face](https://huggingface.co/albert/albert-base-v2)
- **Discussion:** [1](https://huggingface.co/albert/albert-base-v2/discussions/1)
- **Popularity:** 151 Hugging Face likes · 543,587 recent downloads · licence on record: apache-2.0

### AutoModelForMultipleChoice recipe (SWAG, RACE, CommonsenseQA fine-tunes)

**library** · by Hugging Face and community · 110M-355M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 (transformers); checkpoints vary · released 2019 · stale

- **What it does:** Scores each candidate answer jointly with the context and picks the highest, using a BERT/RoBERTa/DeBERTa backbone with a multiple-choice head; example community checkpoint roberta-large-finetuned-csqa.
- **Good at:** Closed-set decisions with a small CPU model once fine-tuned on in-domain options.
- **Weak at:** Needs task-specific training data; surpassed by LLMs scoring option letters or log-likelihoods.
- **Research note (no link, unverified):** Almost no fresh discussion; the modern pattern is evaluating answer options with an instruct LLM (lm-evaluation-harness style).
- **Links:** [Hugging Face](https://huggingface.co/danlou/roberta-large-finetuned-csqa)
- **Popularity:** 18,999 recent downloads · licence on record: mit

### ELECTRA (small, base, large) and MobileBERT

**neural-model** · by Google · 14M (small) / 110M (base); MobileBERT 25M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: Apache-2.0 · released 2020 · stale

- **What it does:** ELECTRA trains the encoder to detect replaced tokens instead of predicting masks, which is sample-efficient; MobileBERT is a thin, deep BERT built for phones.
- **Good at:** Strong small fine-tuned classifiers (ELECTRA-small/base) and on-device models (MobileBERT).
- **Weak at:** The discriminator is not a fill-mask model; no updates since 2021.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/google/electra-small-discriminator)
- **Popularity:** 41 Hugging Face likes · 140,935 recent downloads · licence on record: apache-2.0

### legal-bert, SciBERT, FinBERT (domain BERTs)

**neural-model** · by nlpaueb; AllenAI; Prosus · 110M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-SA-4.0 (legal-bert); FinBERT is CC-BY-NC-SA (non-commercial); SciBERT not tagged · released 2019 · stale

- **What it does:** BERT models pre-trained on legal corpora, scientific papers or financial text; FinBERT is a sentiment classifier on a financial BERT.
- **Good at:** In-domain vocabulary for law, science and finance tasks.
- **Weak at:** Licences vary; all 2019-2020 era.
- **Research note (no link, unverified):** Very high download counts for legal-bert and FinBERT show they stay in production pipelines.
- **Links:** [Hugging Face](https://huggingface.co/nlpaueb/legal-bert-base-uncased)
- **Popularity:** 327 Hugging Face likes · 1,117,456 recent downloads · licence on record: cc-by-sa-4.0

## Where to watch

- huggingface.co/models?pipeline_tag=fill-mask (trending)
- jhu-clsp, answerdotai, EuroBERT, chandar-lab, LiquidAI organisations
- Encoder-focused arXiv papers (ModernBERT vs DeBERTa studies)
- r/LocalLLaMA and r/MachineLearning threads on encoder revival
