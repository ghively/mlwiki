# Encoder base models

*Family: [Documents & text](README.md) · 15 entries · maturity: moving-fast · researched 2026-12-02*

Encoder-only (BERT-style) transformers that you fine-tune for classification, tagging, retrieval and reranking, instead of prompting a large generative model.

**Uses:** text classification and intent routing; named-entity recognition and token tagging; embedding and reranker backbones; guardrail and fact-check classifiers; low-resource and regional-language NLP

## State of play

BERT, RoBERTa, DistilBERT and DeBERTa-v3 are still the default fine-tuning bases and are by far the most downloaded, but a 'modern encoder' generation arrived from late 2024: ModernBERT (long context, RoPE, alternating local/global attention), then Ettin (paired encoder/decoder suite at six sizes, 17M to 1B), EuroBERT (15 European and major world languages), NeoBERT (English, deeper-narrower design) and mmBERT (1800+ languages, small and base). Most of these are MIT or Apache-2.0 and fit comfortably on a consumer GPU or even CPU for inference. Regional and domain spin-offs follow the ModernBERT recipe (Japanese, German, French, clinical). Older regional families (AfroXLMR for African languages, IndicBERT v2 for Indian languages) remain the practical choice where the new multilingual models are not proven yet. Open problems: the new models often need flash-attention or trust_remote_code to behave, long-context training/resume tooling is rough, and for structured tasks like NER and POS tagging the new multilingual encoders are described by their own authors as roughly on par with XLM-R rather than clearly better.

## What's still missing

No open modern (ModernBERT-style) encoder for most non-European, non-Japanese languages other than mmBERT; African and Indic languages still rely on 2022-era models. Fine-tuning recipes and continued-pretraining tooling are thin.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AfroXLMR (mini, small, base, large)](#afroxlmr-mini-small-base-large) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | maintained |
| [BioClinical-ModernBERT](#bioclinical-modernbert) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | maintained |
| [DeBERTa-v3 (small, base) and mDeBERTa-v3](#deberta-v3-small-base-and-mdeberta-v3) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | maintained |
| [Ettin encoders (17M to 1B)](#ettin-encoders-17m-to-1b) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | MIT | active |
| [EuroBERT (210m, 610m, 2.1B)](#eurobert-210m-610m-21b) | neural-model | 0.7 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 (model weights; the GitHub repo licence is not machine-detected) | maintained |
| [IndicBERT v2](#indicbert-v2) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | maintained |
| [mmBERT (small, base)](#mmbert-small-base) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | active |
| [ModernBERT (base, large)](#modernbert-base-large) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [ModernBERT-ja (SB Intuitions)](#modernbert-ja-sb-intuitions) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | active |
| [ModernCamemBERT](#moderncamembert) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | maintained |
| [ModernGBERT (134M, 1B)](#moderngbert-134m-1b) | neural-model | 0.35 GB | ≤16 GB | cpu, nvidia, amd, apple | research-only RAIL-M (not an OSI open licence) | maintained |
| [NeoBERT](#neobert) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | maintained |
| [RoBERTa base](#roberta-base) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | maintained |
| [XLM-RoBERTa base](#xlm-roberta-base) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | maintained |
| [BERT base and DistilBERT](#bert-base-and-distilbert) | neural-model | 0.15 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser | Apache-2.0 | superseded |

## Entries

### AfroXLMR (mini, small, base, large)

**neural-model** · by Davlan (David Adelani) and Masakhane collaborators · 118M (mini), 278M (base), 560M (large) params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2022-04 · maintained

- **What it does:** XLM-RoBERTa adapted by multilingual adaptive fine-tuning to 17 African languages plus English, French and Arabic, with several vocabulary-reduced variants.
- **Good at:** NER, sentiment and other classification in Hausa, Igbo, Yoruba, Swahili, Amharic, Zulu, Xhosa, Somali and related languages; the base for several MasakhaNER and AfriSenti models.
- **Weak at:** Older architecture (512 token context, no long-context tricks); covers about 20 languages, far fewer than newer massive multilingual encoders.
- **Research note (no link, unverified):** The Hub shows steady downloads and many community fine-tunes for African-language NER and sentiment, so it is the common starting point for that niche.
- **Links:** [Hugging Face](https://huggingface.co/Davlan/afro-xlmr-base)
- **Popularity:** 8 Hugging Face likes · 7,038 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “AfroXLMR-base was created by MLM adaptation of XLM-R-base model on 17 African languages (Afrikaans, Amharic, Hausa, Igbo, Malagasy, Chichewa, Oromo, Naija, Kinyarwanda, Kirundi, Shona, Somali, Sesotho, Swahili, isiXhosa, Yoruba, and isiZulu) covering the major African language families and 3 high-resource languages (Arabic, French, and English).” [source](https://huggingface.co/Davlan/afro-xlmr-base)

### BioClinical-ModernBERT

**neural-model** · by Thomas Sounack et al. · 150M (base) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2025-05 · maintained

- **What it does:** ModernBERT continued-pretrained on biomedical and clinical text; ModernBERT maintainers link its tutorial as the model for domain continued pretraining.
- **Good at:** Clinical and biomedical NER and classification with long notes.
- **Weak at:** Domain-specific; check data-use terms for your own clinical text.
- **What people say:** ModernBERT maintainers point people who want to continue pretraining on their own data to this project's tutorial.
- **Links:** [Hugging Face](https://huggingface.co/thomas-sounack/BioClinical-ModernBERT-base)
- **Family** (as declared on Hugging Face): fine-tuned from [ModernBERT (base, large)](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#modernbert-base-large)
- **Discussion:** [1](https://github.com/AnswerDotAI/ModernBERT/issues/245)
- **Popularity:** 37 Hugging Face likes · 7,420 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “BioClinical ModernBERT is a domain-adapted encoder that builds on ModernBERT base and large, incorporating long-context processing and substantial improvements in speed and performance for biomedical and clinical NLP.” [source](https://huggingface.co/thomas-sounack/BioClinical-ModernBERT-base)

### DeBERTa-v3 (small, base) and mDeBERTa-v3

**neural-model** · by Microsoft · about 140M to 280M depending on variant params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2022 · maintained

- **What it does:** BERT-family encoder with disentangled attention and ELECTRA-style replaced-token-detection pretraining; mDeBERTa is the multilingual version.
- **Good at:** Strong accuracy per parameter on classification and NLI fine-tuning; the long-time Kaggle favourite; heavily used for zero-shot NLI classifiers.
- **Weak at:** 512-token style context, slower per token than flash-attention-friendly modern encoders, and finicky in half precision.
- **Research note (no link, unverified):** The ModernBERT blog compares its speed against DeBERTa (claims about twice as fast); practitioners still pick DeBERTa-v3 when accuracy on short text matters more than speed or length.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/deberta-v3-base)
- **Family** (as declared on Hugging Face): others here built on it: [FinerWeb quality classifier (line level)](../documents-text/readability-and-text-quality-scoring-readability-formulas-fineweb-edu-.md#finerweb-quality-classifier-line-level), [agentlans deberta-v3-base-readability-v2](../documents-text/readability-and-text-quality-scoring-readability-formulas-fineweb-edu-.md#agentlans-deberta-v3-base-readability-v2), [NLI cross-encoders (DeBERTa-v3, BART-MNLI, finecat-nli)](../agents-safety/hallucination-and-grounding-checks.md#nli-cross-encoders-deberta-v3-bart-mnli-finecat-nli), [PIGuard (formerly InjecGuard)](../tiny-tinyml-on-device/tiny-jailbreak-guard-classifiers.md#piguard-formerly-injecguard), [ProtectAI deberta-v3-base-prompt-injection-v2](../agents-safety/prompt-injection-detection.md#protectai-deberta-v3-base-prompt-injection-v2)
- **Popularity:** 462 Hugging Face likes · 1,901,466 recent downloads · licence on record: mit

### Ettin encoders (17M to 1B)

**neural-model** · by Johns Hopkins CLSP · 17M, 32M, 68M, 150M, 400M, 1B params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: MIT · released 2025-07 · active

- **What it does:** A suite of English encoders and matching decoders trained with identical data, architecture and recipe (ModernBERT-style) so you can compare architectures fairly; the six encoder sizes cover tiny to 1B.
- **Good at:** Picking exactly the size you need for classification, embedding or reranker fine-tuning; open training data and intermediate checkpoints; tiny 17M and 32M sizes for CPU or edge.
- **Weak at:** English only; smaller community and tooling than ModernBERT or BERT; the model card's own claims of beating ModernBERT come from the authors.
- **What people say:** Used by others as a base for rerankers and embedding models (cross-encoder rerankers at 17M, 32M and 68M exist on the Hub). ModernBERT maintainers reference Ettin's pre-chunking data preparation when explaining how they trained.
- **Links:** [Hugging Face](https://huggingface.co/jhu-clsp/ettin-encoder-150m) · [Repo](https://github.com/JHU-CLSP/ettin-encoder-vs-decoder) · [Paper](https://arxiv.org/abs/2507.11412)
- **Family** (as declared on Hugging Face): others here built on it: [ettin-reranker (17M / 32M / 68M / 150M)](../retrieval-embeddings/rerankers.md#ettin-reranker-17m--32m--68m--150m)
- **Discussion:** [1](https://github.com/AnswerDotAI/ModernBERT/issues/248)
- **Popularity:** 94 GitHub stars · 19 Hugging Face likes · 15,592 recent downloads · licence on record: mit

### EuroBERT (210m, 610m, 2.1B)

**neural-model** · by EuroBERT consortium (Nicolas-BZRD et al.) · 210M, 610M, 2.1B (counts include embeddings; the 210m page shows 310M) params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 (model weights; the GitHub repo licence is not machine-detected) · released 2025-02 · maintained

- **What it does:** Multilingual encoder for 15 languages (English, French, German, Spanish, Chinese, Italian, Russian, Polish, Portuguese, Japanese, Vietnamese, Dutch, Arabic, Turkish, Hindi) plus maths and code, up to 8,192 tokens.
- **Good at:** Retrieval, classification and regression in major European and world languages, long inputs.
- **Weak at:** Needs trust_remote_code; only 15 languages; the Hub parameter count differs from the model name, which confuses people.
- **What people say:** A user asked why the 210m page lists 310M parameters; a maintainer replied the count includes embeddings and head, and the non-embedding part is roughly 110M. Other threads ask for ONNX versions and QA/token-classification heads, suggesting people want easier downstream use.
- **Links:** [Hugging Face](https://huggingface.co/EuroBERT/EuroBERT-210m) · [Repo](https://github.com/Nicolas-BZRD/EuroBERT) · [Paper](https://arxiv.org/abs/2503.05500)
- **Discussion:** [1](https://huggingface.co/EuroBERT/EuroBERT-210m/discussions/23)
- **Popularity:** 73 GitHub stars · 92 Hugging Face likes · 12,600 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/Nicolas-BZRD/EuroBERT/issues/3) · [2](https://github.com/Nicolas-BZRD/EuroBERT/issues/9)

### IndicBERT v2

**neural-model** · by AI4Bharat · about 278M params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2022-11 · maintained

- **What it does:** Multilingual BERT-style encoder pretrained on Indian-language corpora covering 23 Indian languages plus English, with variants trained with extra translation-language-modelling objectives.
- **Good at:** Fine-tuning for Indic classification, NER and QA; covers scripts and languages (Assamese, Bodo, Dogri, Konkani, Santali, Manipuri) that general models skip.
- **Weak at:** 512-token BERT-era design; older than mmBERT and EuroBERT-style recipes; the original v1 ALBERT repo is gated.
- **What people say:** A user wants to continue training IndicBERT v2 on languages outside its 24-language list and asked how to set language codes for that. Another reports that access to the monolingual datasets is denied.
- **Links:** [Hugging Face](https://huggingface.co/ai4bharat/IndicBERTv2-MLM-only) · [Repo](https://github.com/AI4Bharat/IndicBERT)
- **Discussion:** [1](https://github.com/AI4Bharat/IndicBERT/issues/1) · [2](https://github.com/AI4Bharat/IndicBERT/issues/17)
- **Popularity:** 125 GitHub stars · 11 Hugging Face likes · 28,506 recent downloads · licence on record: mit

### mmBERT (small, base)

**neural-model** · by Johns Hopkins CLSP · 140M (small), 307M (base) total params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2025-08 · active

- **What it does:** Massively multilingual ModernBERT-architecture encoder trained over three phases with annealed language learning, adding languages progressively up to more than 1,800 and extending context to 8,192 tokens.
- **Good at:** Fine-tuning for classification, retrieval and reranking in many languages, including low-resource ones; faster and longer-context than XLM-R.
- **Weak at:** On structured tasks such as NER and POS tagging the authors say it is about the same as XLM-R, likely due to tokenizer differences; fine-tuning can silently fail without the right attention backend.
- **What people say:** A user whose classification run stalled at chance level asked for official fine-tuning recipes; the authors suggested the attention backend and a specific flash-attention install, and pointed to the ModernBERT and Ettin repos for continued pretraining. Community fine-tunes already exist for NER, intent and jailbreak classification and hallucination detection.
- **Links:** [Hugging Face](https://huggingface.co/jhu-clsp/mmBERT-base) · [Repo](https://github.com/JHU-CLSP/mmBERT) · [Paper](https://arxiv.org/abs/2509.06888) · [Home](https://huggingface.co/blog/mmbert)
- **Family** (as declared on Hugging Face): others here built on it: [Horizon-Labs hallucination-guard (small / base)](../agents-safety/hallucination-and-grounding-checks.md#horizon-labs-hallucination-guard-small--base), [Horizon-Labs and Tamarillo prompt-complexity routers](../agents-safety/model-routers.md#horizon-labs-and-tamarillo-prompt-complexity-routers), [Horizon-Labs phishing-scam-detector-base](../documents-text/phishing-and-spam-email-classification.md#horizon-labs-phishing-scam-detector-base), [Horizon-Labs prompt-injection-guard (small / base / large)](../agents-safety/prompt-injection-detection.md#horizon-labs-prompt-injection-guard-small--base--large), [Horizon-Labs punctuation-restoration (small, base) and multilingual-punctuation-truecase](../documents-text/punctuation-restoration.md#horizon-labs-punctuation-restoration-small-base-and-multilingual-punctuation-truecase), [Tamarillo groundedness-guard (tiny / small / base)](../agents-safety/hallucination-and-grounding-checks.md#tamarillo-groundedness-guard-tiny--small--base) and 5 more
- **Discussion:** [1](https://huggingface.co/jhu-clsp/mmBERT-base/discussions/11)
- **Popularity:** 170 GitHub stars · 290 Hugging Face likes · 354,710 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49787750) · [2](https://news.ycombinator.com/item?id=50106922)

### ModernBERT (base, large)

**neural-model** · by Answer.AI, LightOn and collaborators · 149M (base), 395M (large) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2024-12 · active

- **What it does:** English-and-code encoder with 8,192-token native context, rotary position embeddings, alternating local/global attention and unpadding, meant as a drop-in replacement for BERT-style backbones.
- **Good at:** Long documents, retrieval/reranking backbones, classification and entity extraction after fine-tuning; efficient on modest GPUs.
- **Weak at:** Out of the box it only fills masked words, so it must be fine-tuned; English and code only; best speed needs Flash Attention 2 on a supporting GPU.
- **What people say:** The release blog pitches it as a slot-in BERT replacement and says you must fine-tune it for downstream tasks. In the training repo's issues, people doing continued pretraining report that resuming is painful (dataloader 'spinning' on resume took many hours for one user) and the maintainers point big pretraining jobs to the training repo.
- **Links:** [Hugging Face](https://huggingface.co/answerdotai/ModernBERT-base) · [Repo](https://github.com/AnswerDotAI/ModernBERT) · [Paper](https://arxiv.org/abs/2412.13663) · [Home](https://huggingface.co/blog/modernbert)
- **Family** (as declared on Hugging Face): others here built on it: [cve-cvss-vector-modernbert-base](../security-ops/cve-severity-and-exploit-prediction.md#cve-cvss-vector-modernbert-base), [gte-reranker-modernbert-base](../retrieval-embeddings/rerankers.md#gte-reranker-modernbert-base), [LettuceDetect (ModernBERT base and large)](../agents-safety/judges-and-reward-models.md#lettucedetect-modernbert-base-and-large), [LettuceDetect (ModernBERT, EuroBERT, mmBERT v2)](../agents-safety/hallucination-and-grounding-checks.md#lettucedetect-modernbert-eurobert-mmbert-v2), [IronJean ModernBERT WAF (v1 and v2)](../security-ops/web-attack-and-waf-request-classification-coraza-plus-owasp-crs-crowds.md#ironjean-modernbert-waf-v1-and-v2), [CaseLawModernBERT](../long-tail-domains/legal-text-models.md#caselawmodernbert) and 7 more
- **Discussion:** [1](https://github.com/AnswerDotAI/ModernBERT/issues/246) · [2](https://github.com/AnswerDotAI/ModernBERT/issues/245)
- **Popularity:** 1,786 GitHub stars · 1,134 Hugging Face likes · 2,703,322 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “ModernBERT is a modernized bidirectional encoder-only Transformer model (BERT-style) pre-trained on 2 trillion tokens of English and code data with a native context length of up to 8,192 tokens.” [source](https://huggingface.co/answerdotai/ModernBERT-base)
- **When to use it, from the project's page** (picked by a model, not rewritten): “ModernBERT’s native long context length makes it ideal for tasks that require processing long documents, such as retrieval, classification, and semantic search within large corpora.” “The model was trained on a large corpus of text and code, making it suitable for a wide range of downstream tasks, including code retrieval and hybrid (text + code) semantic search.” [source](https://huggingface.co/answerdotai/ModernBERT-base)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “ModernBERT’s training data is primarily English and code, so performance may be lower for other languages.” [source](https://huggingface.co/answerdotai/ModernBERT-base)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50552564) · [2](https://news.ycombinator.com/item?id=50355108) · [3](https://news.ycombinator.com/item?id=50102792)

### ModernBERT-ja (SB Intuitions)

**neural-model** · by SB Intuitions · 130M, 310M (also 30M and 70M variants exist) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2025-02 · active

- **What it does:** Japanese ModernBERT trained on a Japanese-heavy corpus with long context.
- **Good at:** Japanese classification, retrieval and fill-mask fine-tuning.
- **Weak at:** Japanese-centric; limited English and code.
- **Research note (no link, unverified):** Hub downloads show real use (tens of thousands for the 310M model).
- **Links:** [Hugging Face](https://huggingface.co/sbintuitions/modernbert-ja-130m)
- **Family** (as declared on Hugging Face): others here built on it: [Japanese toxicity classifiers (tsubu-ai ModernBERT-ja 70m and 130m, japan-opendata ja-toxicity-guard)](../documents-text/toxicity-and-profanity-detection.md#japanese-toxicity-classifiers-tsubu-ai-modernbert-ja-70m-and-130m-japan-opendata-ja-toxicity-guard)
- **Popularity:** 51 Hugging Face likes · 15,614 recent downloads · licence on record: mit

### ModernCamemBERT

**neural-model** · by Almanach (Inria) · about 136M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2025-04 · maintained

- **What it does:** French ModernBERT-style encoder; a downstream NER fine-tune (CATIE-AQ Moderncamembert_4entities) also exists.
- **Good at:** French classification and NER.
- **Weak at:** French only; small download counts so less proven.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/almanach/moderncamembert-cv2-base)
- **Popularity:** 4 Hugging Face likes · 164 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “ModernCamemBERT is a French language model pretrained on a large corpus of 1T tokens of High-Quality French text.” [source](https://huggingface.co/almanach/moderncamembert-cv2-base)

### ModernGBERT (134M, 1B)

**neural-model** · by LSX, University of Wuerzburg · 134M, 1B params · needs about 0.35 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: research-only RAIL-M (not an OSI open licence) · released 2025-05 · maintained

- **What it does:** German ModernBERT-architecture encoders pretrained on German web text with 8,192 context.
- **Good at:** German classification and retrieval research.
- **Weak at:** Licence blocks commercial use; German only.
- **Research note (no link, unverified):** Note the research-only licence before building on it.
- **Links:** [Hugging Face](https://huggingface.co/LSX-UniWue/ModernGBERT_1B) · [Paper](https://arxiv.org/abs/2505.13136)
- **Popularity:** 11 Hugging Face likes · 644 recent downloads · licence on record: other

### NeoBERT

**neural-model** · by Chandar Lab (Mila / Polytechnique Montreal) · 245M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2025-02 · maintained

- **What it does:** English encoder pretrained from scratch on RefinedWeb with a modern architecture, positioned as a plug-and-play replacement for base-size encoders with a longer context window.
- **Good at:** Embedding and fine-tuning experiments at base size; used as a base for rerankers and NER experiments.
- **Weak at:** Requires trust_remote_code and xformers (plus flash-attn for unpadding); fewer integrations than ModernBERT; English only.
- **What people say:** Hub discussions are mostly integration fixes: missing sequence-classification and token-classification heads, gradient-checkpointing support, NaN outputs, and tokenizer unused-token handling.
- **Links:** [Hugging Face](https://huggingface.co/chandar-lab/NeoBERT) · [Repo](https://github.com/chandar-lab/NeoBERT) · [Paper](https://arxiv.org/abs/2502.19587)
- **Discussion:** [1](https://huggingface.co/chandar-lab/NeoBERT/discussions)
- **Popularity:** 110 GitHub stars · 200 Hugging Face likes · 107,415 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “NeoBERT is a next-generation encoder model for English text representation, pre-trained from scratch on the RefinedWeb dataset.” [source](https://huggingface.co/chandar-lab/NeoBERT)
- **Discussions that name it:** [1](https://github.com/chandar-lab/NeoBERT/issues/5) · [2](https://github.com/chandar-lab/NeoBERT/issues/3)

### RoBERTa base

**neural-model** · by Meta AI (FacebookAI) · 125M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2019 · maintained

- **What it does:** BERT retrained longer on more data with dynamic masking; still a common English base for text classifiers.
- **Good at:** Solid English classification and tagging baselines with huge ecosystem support.
- **Weak at:** 512 tokens; superseded in recipe by modern encoders.
- **Research note (no link, unverified):** Remains among the most-downloaded encoders on the Hub.
- **Links:** [Hugging Face](https://huggingface.co/FacebookAI/roberta-base)
- **Family** (as declared on Hugging Face): others here built on it: [Style-Embedding](../documents-text/authorship-attribution-and-stylometry.md#style-embedding), [CIRCL CWE parent and attack-technique classifiers](../security-ops/cve-severity-and-exploit-prediction.md#circl-cwe-parent-and-attack-technique-classifiers), [CIRCL VLAI vulnerability models](../security-ops/threat-intel-extraction-security-ner-and-att-ck-mapping.md#circl-vlai-vulnerability-models), [Intel toxic-prompt-roberta and lmsys toxicchat-t5-large](../documents-text/toxicity-and-profanity-detection.md#intel-toxic-prompt-roberta-and-lmsys-toxicchat-t5-large), [TMR (Target Mining RoBERTa) detector](../documents-text/ai-text-slop-detection.md#tmr-target-mining-roberta-detector), [roberta-base-squad2](../documents-text/extractive-question-answering-legacy.md#roberta-base-squad2) and 1 more
- **Popularity:** 613 Hugging Face likes · 6,823,445 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44608537) · [2](https://news.ycombinator.com/item?id=38710470)

### XLM-RoBERTa base

**neural-model** · by Meta AI (FacebookAI) · 279M params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2019 · maintained

- **What it does:** Multilingual masked-language-model encoder over 100 languages that has been the default multilingual fine-tuning base for years.
- **Good at:** Reliable multilingual classification and NER with huge tooling support, ONNX exports and many ready-made fine-tunes.
- **Weak at:** 512-token context; older training data; much of its parameter budget is a large embedding table.
- **What people say:** Practitioners describe it as a solid multilingual base for fine-tuning: one user fine-tunes a multi-task XLM-RoBERTa base on a consumer RTX 2060. Others distill it into much smaller models (including ALBERT-based ones) for syntax tasks like POS tagging and parsing, reporting almost no accuracy loss and fast CPU inference. Its tokenizer is cited as handling many languages more evenly than GPT-style tokenizers, but out of the box for semantic search one user found it far slower than fastText without better results.
- **Links:** [Hugging Face](https://huggingface.co/FacebookAI/xlm-roberta-base)
- **Family** (as declared on Hugging Face): others here built on it: [persian-embeddings](../retrieval-embeddings/language-specific-retrieval-models.md#persian-embeddings), [xlm-roberta-base-language-detection](../documents-text/language-identification.md#xlm-roberta-base-language-detection), [Polyglot Tagger (token-level language ID)](../documents-text/language-identification.md#polyglot-tagger-token-level-language-id), [CLaMP 3](../retrieval-embeddings/music-and-audio-embeddings-similarity.md#clamp-3)
- **Discussion:** [1](https://news.ycombinator.com/item?id=26361210) · [2](https://news.ycombinator.com/item?id=25989590) · [3](https://news.ycombinator.com/item?id=25317634) · [4](https://news.ycombinator.com/item?id=35985960) · [5](https://news.ycombinator.com/item?id=29563538)
- **Popularity:** 894 Hugging Face likes · 7,543,191 recent downloads · licence on record: mit

### BERT base and DistilBERT

**neural-model** · by Google; Hugging Face (DistilBERT) · 110M (BERT base), 67M (DistilBERT) params · needs about 0.15 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser · licence: Apache-2.0 · released 2018 · superseded

- **What it does:** The original bidirectional encoder and its distilled, smaller and faster version; still the most downloaded encoders on the Hub.
- **Good at:** Simple baselines, tiny deployments (DistilBERT), browser or phone inference via ONNX, enormous tooling and tutorials.
- **Weak at:** 512-token limit, old pretraining data and architecture; newer encoders are meant to replace them.
- **Research note (no link, unverified):** ModernBERT, Ettin and NeoBERT are all marketed as drop-in replacements for these; their Hub download counts are still far above the newcomers.
- **Links:** [Hugging Face](https://huggingface.co/google-bert/bert-base-uncased)
- **Family** (as declared on Hugging Face): others here built on it: [Caller-dialogue scam classifiers (BothBosu)](../speech-audio/voice-moderation-and-scam-call-detection.md#caller-dialogue-scam-classifiers-bothbosu), [Hub community log-anomaly classifiers (BERT-family fine-tunes)](../security-ops/log-anomaly-detection.md#hub-community-log-anomaly-classifiers-bert-family-fine-tunes), [followsci bert-ai-text-detector](../documents-text/ai-text-slop-detection.md#followsci-bert-ai-text-detector), [Hub BERT DGA fine-tunes](../security-ops/dga-and-malicious-domain-detection.md#hub-bert-dga-fine-tunes)
- **Popularity:** 2,839 Hugging Face likes · 32,002,728 recent downloads · licence on record: apache-2.0

## Where to watch

- huggingface.co/jhu-clsp
- huggingface.co/answerdotai
- github.com/AnswerDotAI/ModernBERT
- huggingface.co/EuroBERT
- huggingface.co/chandar-lab
- r/LocalLLaMA and r/MachineLearning for new encoder releases
- EuroEval leaderboard Space on the Hub
