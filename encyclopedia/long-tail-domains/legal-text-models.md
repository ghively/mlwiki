# Legal text models

*Family: [Long-tail domains](README.md) · 23 entries · maturity: moving-fast · researched 2026-12-02*

Reads, classifies, searches and extracts facts from contracts, statutes and case law.

**Uses:** Contract clause finding and review; Legal research retrieval and reranking; Case outcome and issue classification; Citation extraction and verification; Legal named-entity extraction

## State of play

The proven small tools are encoders: LEGAL-BERT (35M small and 110M base), LexLM, CaseLaw-BERT, InLegalBERT and multilingual legal XLM-R, almost all from 2020 to 2022 under CC-BY-SA or MIT, plus 2025 ModernBERT-based models (CaseLawModernBERT, Free Law Project's embedding models) that handle long documents. For generation, Saul-7B (MIT) is the best known open legal LLM that fits in 16 GB, while Lawma (135M to 8B) is a narrow classifier fine-tune on Supreme Court and Court of Appeals data. Classical tools remain important and underrated: eyecite (BSD-2) finds legal citations with rules and a reporter database, and LexNLP and spaCy-based Blackstone and OpenNyAI pipelines extract entities and clauses. Most recent activity is community fine-tunes of Qwen3 or Gemma for a single country's law (Turkish, Indian, German, Spanish). Open problems: reliable citation-grounded answers, long contracts, and jurisdictions beyond the US and EU. Larger community legal chat models such as a Turkish 27B Q4 GGUF are about 16 GB or more and non-commercial, so they were left out as over budget.

## What's still missing

No open, well-maintained small model that does citation-grounded legal question answering; few open contract-clause models after CUAD-era work; coverage outside the US, EU and India is mostly single-author fine-tunes.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [CaseLawModernBERT](#caselawmodernbert) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [eyecite](#eyecite) | classical-method | 0.1 GB | ≤16 GB | cpu | BSD-2-Clause | active |
| [Free Law Project ModernBERT embeddings and caselaw tagger](#free-law-project-modernbert-embeddings-and-caselaw-tagger) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | CC0-1.0 (embeddings); Apache-2.0 (tagger) | active |
| [Lawma (135M, 360M, 3B, 8B)](#lawma-135m-360m-3b-8b) | neural-model | 0.4 GB | ≤16 GB | nvidia, cpu, apple | MIT (8B) | maintained |
| [Legal rerankers and retrieval benchmarks (LegalBenchRAG Ettin-150M reranker, MLEB)](#legal-rerankers-and-retrieval-benchmarks-legalbenchrag-ettin-150m-reranker-mleb) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [OpenNyAI legal NER pipeline](#opennyai-legal-ner-pipeline) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 (model); MIT (code) | maintained |
| [Qwen3-32B (Q4_K_M)](#qwen3-32b-q4_k_m) | neural-model | 21.5 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Qwen3.5-27B (Q4_K_M)](#qwen35-27b-q4_k_m) | neural-model | 18 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [AdaptLLM law-chat and law-LLM](#adaptllm-law-chat-and-law-llm) | neural-model | 4 GB | ≤16 GB | nvidia, apple, cpu | Llama 2 licence | superseded |
| [Blackstone (spaCy)](#blackstone-spacy) | neural-model | 0.2 GB | ≤16 GB | cpu | Apache-2.0 | stale |
| [CaseHOLD legalbert (Harvard case-law pretraining)](#casehold-legalbert-harvard-case-law-pretraining) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple | not stated in Hugging Face metadata | stale |
| [flair ner-german-legal](#flair-ner-german-legal) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | not declared on the card | stale |
| [InLegalBERT and InCaseLawBERT](#inlegalbert-and-incaselawbert) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple | MIT | stale |
| [Italian-Legal-BERT](#italian-legal-bert) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia | AFL-3.0 | stale |
| [LEGAL-BERT family (small, base, contracts, ECHR, EURLEX)](#legal-bert-family-small-base-contracts-echr-eurlex) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple, browser | CC-BY-SA-4.0 | stale |
| [legal-pegasus](#legal-pegasus) | neural-model | 2.5 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [Legal-XLM-R and Legal-XLM-Longformer](#legal-xlm-r-and-legal-xlm-longformer) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia | Creative Commons (variant not specified in metadata) | stale |
| [LexLM (legal-roberta and legal-longformer)](#lexlm-legal-roberta-and-legal-longformer) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-SA-4.0 | stale |
| [LexNLP](#lexnlp) | library | 0.5 GB | ≤16 GB | cpu | AGPL-3.0 | stale |
| [Open Australian Legal LLM](#open-australian-legal-llm) | neural-model | 3.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | stale |
| [Pile of Law legalbert-large](#pile-of-law-legalbert-large) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | not declared in Hugging Face metadata; check the Pile of Law dataset terms | stale |
| [roberta-base-cuad](#roberta-base-cuad) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | not declared on the card | stale |
| [Saul-7B (SaulLM)](#saul-7b-saullm) | neural-model | 4.5 GB | ≤16 GB | nvidia, apple, cpu | MIT | stale |

## Entries

### CaseLawModernBERT

**neural-model** · by AI Law Society Lab · 150M (base) and large params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-02 · active

- **What it does:** ModernBERT adapted to US case law with long-context support; base and large versions, updated in 2026.
- **Good at:** Long judicial opinions and a permissive licence; a modern architecture for fine-tuning.
- **Weak at:** New with few downloads and little documentation.
- **Research note (no link, unverified):** Small adoption so far (tens to hundreds of downloads).
- **Links:** [Hugging Face](https://huggingface.co/ai-law-society-lab/CaseLawModernBERT-base)
- **Family** (as declared on Hugging Face): fine-tuned from [ModernBERT (base, large)](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#modernbert-base-large)
- **Popularity:** 1 Hugging Face likes · 49 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “CaseLawModernBERT-base is a legal domain-adapted version of ModernBERT-base, further pre-trained on US court opinions using the masked language modeling objective.” [source](https://huggingface.co/ai-law-society-lab/CaseLawModernBERT-base)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Pre-trained only on US court opinions; performance on non-US legal text (e.g., European Court of Human Rights) may be lower than the base ModernBERT checkpoint.” [source](https://huggingface.co/ai-law-society-lab/CaseLawModernBERT-base)

### eyecite

**classical-method** · by Free Law Project · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: BSD-2-Clause · released 2020 · active

- **What it does:** Finds and resolves legal citations in any text using rules and a reporter database, including short cites and supra references; used by CourtListener.
- **Good at:** Fast, exact, explainable citation extraction; the foundation for any citation checker or hallucination detector.
- **Weak at:** US-style citations only; no understanding of what a citation means.
- **What people say:** Hacker News shows MCP servers that verify legal citations against CourtListener, a direct use case for this kind of tool. Maintained continuously through December 2026.
- **Links:** [Repo](https://github.com/freelawproject/eyecite) · [Home](https://pypi.org/project/eyecite/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49083380)
- **Popularity:** 307 GitHub stars · licence on record: BSD-2-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “Annotation _: Annotate citation-laden text with custom markup surrounding each citation, using a fast diffing algorithm.” [source](https://github.com/freelawproject/eyecite)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It is used, among other things, to process millions of legal documents in the collections of CourtListener _ and Harvard's Caselaw Access Project _, and has been developed in collaboration with both projects.” [source](https://github.com/freelawproject/eyecite)
- **Discussions that name it:** [1](https://github.com/freelawproject/eyecite/pull/241) · [2](https://github.com/freelawproject/eyecite/pull/122) · [3](https://github.com/freelawproject/eyecite/pull/120) · [4](https://github.com/freelawproject/eyecite/pull/58) · [5](https://github.com/freelawproject/eyecite/pull/61)

### Free Law Project ModernBERT embeddings and caselaw tagger

**neural-model** · by Free Law Project · 149M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC0-1.0 (embeddings); Apache-2.0 (tagger) · released 2025-03 · active

- **What it does:** ModernBERT sentence embeddings fine-tuned on court opinions at 512 and 8192 token lengths for legal retrieval, plus a token classifier that tags case-law document blocks.
- **Good at:** CC0 legal embeddings from the nonprofit behind CourtListener; the 512 model has tens of thousands of downloads.
- **Weak at:** US court opinions only.
- **Research note (no link, unverified):** The 512-token embedder is the most downloaded of the recent legal embedders on the Hub; the same group also publishes eyecite and OCR models.
- **Links:** [Hugging Face](https://huggingface.co/freelawproject/modernbert-embed-base_finetune_512)
- **Family** (as declared on Hugging Face): fine-tuned from [ModernBERT-embed-base](../retrieval-embeddings/text-embeddings.md#modernbert-embed-base)
- **Popularity:** 8 Hugging Face likes · 43,532 recent downloads · licence on record: cc0-1.0

### Lawma (135M, 360M, 3B, 8B)

**neural-model** · by Social Foundations lab (ricdomolm) · 135M / 360M / 3B / 8B params · needs about 0.4 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: MIT (8B) · released 2024-07 · maintained

- **What it does:** Llama 3 and smaller models fine-tuned on 260 legal classification tasks from the Supreme Court and Songer Court of Appeals databases, answering multiple-choice labels only.
- **Good at:** The card claims the 8B model beats GPT-4 on most of these specific classification tasks, showing specialisation pays off; tiny variants run on CPU.
- **Weak at:** Only for the legal classification tasks it was trained on; it is not a general chat or drafting model.
- **Research note (no link, unverified):** The authors themselves recommend using it only for those tasks.
- **Links:** [Hugging Face](https://huggingface.co/ricdomolm/lawma-8b) · [Paper](https://arxiv.org/abs/2407.16615)
- **Popularity:** 18 Hugging Face likes · 464 recent downloads · licence on record: mit

### Legal rerankers and retrieval benchmarks (LegalBenchRAG Ettin-150M reranker, MLEB)

**neural-model** · by community (lxyuan, Isaacus) · 149M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-09 · active

- **What it does:** A small cross-encoder reranker trained on legal retrieval data, plus the MLEB benchmark that ranks legal embedding models across US, UK, Australian, Singapore and Irish documents.
- **Good at:** Cheap reranking for a local contract or case-law RAG stack.
- **Weak at:** New single-author model with few downloads.
- **What people say:** The MLEB author, a lawyer-engineer, said existing legal retrieval datasets lacked domain expertise, which is why he built his own.
- **Links:** [Hugging Face](https://huggingface.co/lxyuan/LegalBenchRAG-Ettin-150M-Reranker) · [Home](https://huggingface.co/blog/isaacus/introducing-mleb)
- **Family** (as declared on Hugging Face): fine-tuned from [cross-encoder/ettin-reranker-150m-v1](https://huggingface.co/cross-encoder/ettin-reranker-150m-v1)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45715623)
- **Popularity:** 3 Hugging Face likes · 77 recent downloads · licence on record: apache-2.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The model supports English text only.” “A high score does not mean that a passage is legally correct.” [source](https://huggingface.co/lxyuan/LegalBenchRAG-Ettin-150M-Reranker)

### OpenNyAI legal NER pipeline

**neural-model** · by OpenNyAI · transformer spaCy pipeline params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 (model); MIT (code) · released 2022-09 · maintained

- **What it does:** A spaCy pipeline for Indian court judgments that tags entities (judges, courts, statutes, provisions) and splits rhetorical roles.
- **Good at:** Ready-made structured extraction for Indian legal documents.
- **Weak at:** India only.
- **What people say:** Users report that NER run over whole judgments tags every statute and provision mentioned, which can be noisy when only a summary is needed. Setup and import errors came up when running the example code.
- **Links:** [Hugging Face](https://huggingface.co/opennyaiorg/en_legal_ner_trf) · [Repo](https://github.com/OpenNyAI/Opennyai)
- **Discussion:** [1](https://github.com/OpenNyAI/Opennyai/issues/2) · [2](https://github.com/OpenNyAI/Opennyai/issues/4) · [3](https://github.com/OpenNyAI/Opennyai/issues/1)
- **Popularity:** 103 GitHub stars · 19 Hugging Face likes · 229 recent downloads · licence on record: apache-2.0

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
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50449829) · [2](https://news.ycombinator.com/item?id=50110478)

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

### AdaptLLM law-chat and law-LLM

**neural-model** · by AdaptLLM (Microsoft Research) · 6.7B params · needs about 4 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Llama 2 licence · released 2023-12 · superseded

- **What it does:** Llama-2-7B models adapted to legal text by reading-comprehension style continued pretraining.
- **Good at:** An early example of domain adaptation with community GGUF builds.
- **Weak at:** Llama 2 base is old and licence is restrictive.
- **Research note (no link, unverified):** Superseded by newer general models; a handful of downloads now.
- **Links:** [Hugging Face](https://huggingface.co/AdaptLLM/law-chat)
- **Popularity:** 47 Hugging Face likes · 138 recent downloads · licence on record: llama2

### Blackstone (spaCy)

**neural-model** · by ICLR&D · small spaCy model params · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2019 · stale

- **What it does:** A spaCy pipeline for UK legal text that tags case names, citations, statutes and legal terms.
- **Good at:** Light CPU-only UK legal entity tagging and a model template.
- **Weak at:** Alpha-quality and the repo has not been updated since 2024.
- **Research note (no link, unverified):** Still starred about seven hundred times but treated as a historical project.
- **Links:** [Repo](https://github.com/ICLRandD/Blackstone)
- **Popularity:** 703 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Blackstone is a spaCy model and library for processing long-form, unstructured legal text.” [source](https://github.com/ICLRandD/Blackstone)
- **Discussions that name it:** [1](https://github.com/ICLRandD/Blackstone/issues/28) · [2](https://github.com/ICLRandD/Blackstone/issues/9) · [3](https://github.com/ICLRandD/Blackstone/issues/10)

### CaseHOLD legalbert (Harvard case-law pretraining)

**neural-model** · by Stanford RegLab (casehold) · 110M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: not stated in Hugging Face metadata · released 2021-07 · stale

- **What it does:** A BERT pretrained on the Harvard Law case corpus from the CaseHOLD benchmark paper, for US case-law understanding.
- **Good at:** US court-opinion language and the CaseHOLD multiple-choice task.
- **Weak at:** Unstated licence and 2021 vintage.
- **Research note (no link, unverified):** Moderate use (hundreds of downloads).
- **Links:** [Hugging Face](https://huggingface.co/casehold/legalbert)
- **Popularity:** 37 Hugging Face likes · 885 recent downloads

### flair ner-german-legal

**neural-model** · by Flair (Humboldt University) · ~125M-class tagger params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: not declared on the card · released 2022-03 · stale

- **What it does:** Named-entity tagger for German court decisions and laws (judges, courts, laws, case numbers).
- **Good at:** German legal entity extraction, rare among open models.
- **Weak at:** Narrow entity set; old Flair version dependency.
- **Research note (no link, unverified):** A few thousand monthly downloads.
- **Links:** [Hugging Face](https://huggingface.co/flair/ner-german-legal)
- **Popularity:** 25 Hugging Face likes · 2,934 recent downloads

### InLegalBERT and InCaseLawBERT

**neural-model** · by Law and AI group (IIT Kharagpur) · 110M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2022-09 · stale

- **What it does:** Encoders pretrained on Indian court judgments and statutes for Indian legal tasks.
- **Good at:** Indian legal text with a permissive licence.
- **Weak at:** Indian law only; users need to fine-tune before use.
- **Research note (no link, unverified):** Hub users commonly ask how to use it and are told they must fine-tune on a downstream task before it gives predictions.
- **Links:** [Hugging Face](https://huggingface.co/law-ai/InLegalBERT)
- **Popularity:** 112 Hugging Face likes · 5,277 recent downloads · licence on record: mit

### Italian-Legal-BERT

**neural-model** · by dlicari · 110M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia · licence: AFL-3.0 · released 2022-07 · stale

- **What it does:** BERT trained on Italian civil-law text for Italian legal classification and retrieval.
- **Good at:** Italian legal text where multilingual models are weak.
- **Weak at:** Small and old; no instruction following.
- **Research note (no link, unverified):** Dozens of likes; few hundred downloads a month.
- **Links:** [Hugging Face](https://huggingface.co/dlicari/Italian-Legal-BERT)
- **Popularity:** 61 Hugging Face likes · 467 recent downloads · licence on record: afl-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “ITALIAN-LEGAL-BERT is based on bert-base-italian-xxl-cased with additional pre-training of the Italian BERT model on Italian civil law corpora.” [source](https://huggingface.co/dlicari/Italian-Legal-BERT)

### LEGAL-BERT family (small, base, contracts, ECHR, EURLEX)

**neural-model** · by Ilias Chalkidis, AUEB (nlpaueb) · 35M (small) / 110M (base) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: CC-BY-SA-4.0 · released 2020 · stale

- **What it does:** BERT models pretrained on 12 GB of English legal text from legislation, court cases and contracts, with a light 35M small version and domain variants including contracts.
- **Good at:** Fine-tuning for legal classification and embeddings on CPU; the base model passes a million downloads, by far the most used legal encoder.
- **Weak at:** 2020-era 512-token BERT, English only and share-alike licence; much weaker than an LLM at the Lawma-style classification tasks.
- **What people say:** Hub discussions are practical: loading errors with sentence-transformers and missing tokenizer files, showing it is used as a base for custom classifiers.
- **Links:** [Hugging Face](https://huggingface.co/nlpaueb/legal-bert-small-uncased)
- **Discussion:** [1](https://huggingface.co/nlpaueb/legal-bert-base-uncased/discussions/6)
- **Popularity:** 25 Hugging Face likes · 18,245 recent downloads · licence on record: cc-by-sa-4.0

### legal-pegasus

**neural-model** · by nsi319 · ~570M params · needs about 2.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022-03 · stale

- **What it does:** PEGASUS summariser fine-tuned on US legal documents (SEC and court text).
- **Good at:** Abstractive summaries of long legal documents without a large LLM.
- **Weak at:** Outdated beside small instruct LLMs; can hallucinate details.
- **Research note (no link, unverified):** Few hundred monthly downloads.
- **Links:** [Hugging Face](https://huggingface.co/nsi319/legal-pegasus)
- **Popularity:** 15 Hugging Face likes · 352 recent downloads · licence on record: mit

### Legal-XLM-R and Legal-XLM-Longformer

**neural-model** · by Joel Niklaus et al. · 184M (base) and larger params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia · licence: Creative Commons (variant not specified in metadata) · released 2022-12 · stale

- **What it does:** Multilingual legal encoders trained on the 24-language MultiLegalPile corpus, with a long-context Longformer version.
- **Good at:** Cross-lingual EU-style legal classification and retrieval; a sentence-transformers derivative has the most downloads.
- **Weak at:** Dated and licence variant is vague.
- **Research note (no link, unverified):** The legal SBERT derivative on the Hub passes a hundred thousand downloads, so sentence embeddings built on it are the form people actually use.
- **Links:** [Hugging Face](https://huggingface.co/joelniklaus/legal-xlm-roberta-base)
- **Popularity:** 2 Hugging Face likes · 388 recent downloads · licence on record: cc
- **When to use it, from the project's page** (picked by a model, not rewritten): “Examples of such tasks include sequence classification, token classification, or question answering.” [source](https://huggingface.co/joelniklaus/legal-xlm-roberta-base)

### LexLM (legal-roberta and legal-longformer)

**neural-model** · by Ilias Chalkidis et al. · 125M (base) to 355M (large) params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-SA-4.0 · released 2022-11 · stale

- **What it does:** RoBERTa and Longformer models pretrained on a large multinational legal corpus, aimed at longer legal documents.
- **Good at:** Long legal documents and multi-jurisdiction pretraining.
- **Weak at:** Share-alike licence; superseded by ModernBERT-based models.
- **Research note (no link, unverified):** Low download counts compared with LEGAL-BERT.
- **Links:** [Hugging Face](https://huggingface.co/lexlms/legal-roberta-base)
- **Popularity:** 6 Hugging Face likes · 697 recent downloads · licence on record: cc-by-sa-4.0

### LexNLP

**library** · by LexPredict · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 · released 2018 · stale

- **What it does:** A rule- and ML-based Python library that extracts dates, amounts, parties, courts and citations from contracts and filings.
- **Good at:** Classical contract field extraction with no GPU.
- **Weak at:** AGPL licence and not updated since May 2024.
- **Research note (no link, unverified):** Appears in legal NLP tool lists.
- **Links:** [Repo](https://github.com/LexPredict/lexpredict-lexnlp)
- **Popularity:** 802 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://github.com/LexPredict/lexpredict-lexnlp/issues/37) · [2](https://github.com/LexPredict/lexpredict-lexnlp/issues/8) · [3](https://github.com/LexPredict/lexpredict-lexnlp/issues/5) · [4](https://github.com/LexPredict/lexpredict-lexnlp/issues/52)

### Open Australian Legal LLM

**neural-model** · by Isaacus (Umar Butler) · 1.56B params · needs about 3.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2023-11 · stale

- **What it does:** A GPT-2-based generative model trained on the Open Australian Legal Corpus, with smaller GPT-2 and DistilGPT-2 versions and 4-bit and 8-bit builds.
- **Good at:** A small, permissively licensed domain model for Australian legal text.
- **Weak at:** Old architecture and small scale; not instruction-tuned for questions.
- **Research note (no link, unverified):** Small usage (about a hundred downloads).
- **Links:** [Hugging Face](https://huggingface.co/isaacus/open-australian-legal-llm)
- **Family** (as declared on Hugging Face): fine-tuned from [openai-community/gpt2-xl](https://huggingface.co/openai-community/gpt2-xl)
- **Popularity:** 14 Hugging Face likes · 132 recent downloads · licence on record: apache-2.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Finally, it is worth noting that the model may lack knowledge of Victorian, Northern Territory and Australian Capital Territory law as licensing restrictions had prevented their inclusion in the training data.” [source](https://huggingface.co/isaacus/open-australian-legal-llm)

### Pile of Law legalbert-large

**neural-model** · by Stanford (Henderson et al.) · ~335M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: not declared in Hugging Face metadata; check the Pile of Law dataset terms · released 2022-04 · stale

- **What it does:** BERT-large pretrained from scratch on the 256 GB Pile of Law corpus of US court opinions, contracts, statutes and agency documents.
- **Good at:** Domain pretraining on a very large, varied legal corpus.
- **Weak at:** Older architecture with a 512-token limit and no recent updates; US-centric.
- **Research note (no link, unverified):** Several dozen Hub likes; used as a baseline in legal NLP papers.
- **Links:** [Hugging Face](https://huggingface.co/pile-of-law/legalbert-large-1.7M-2)
- **Popularity:** 76 Hugging Face likes · 687 recent downloads
- **How it works, from the project's page** (picked by a model, not rewritten): “Pile of Law BERT large 2 is a transformers model with the BERT large model (uncased) architecture pretrained on the Pile of Law, a dataset consisting of ~256GB of English language legal and administrative text for language model pretraining.” [source](https://huggingface.co/pile-of-law/legalbert-large-1.7M-2)

### roberta-base-cuad

**neural-model** · by marshmellow77 (community) · 125M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: not declared on the card · released 2022-03 · stale

- **What it does:** RoBERTa fine-tuned as extractive question answering on the CUAD contract-clause dataset, finding where a clause type appears in a contract.
- **Good at:** Highlighting clauses such as termination or governing law without generation.
- **Weak at:** Window-based extraction, community model with tiny usage.
- **Research note (no link, unverified):** Little adoption (dozens of monthly downloads); here as a pointer to the CUAD-style approach.
- **Links:** [Hugging Face](https://huggingface.co/marshmellow77/roberta-base-cuad)
- **Popularity:** 37 recent downloads

### Saul-7B (SaulLM)

**neural-model** · by Equall (with Mistral base) · 7.2B params · needs about 4.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT · released 2024-02 · stale

- **What it does:** A Mistral-7B model continued-pretrained on legal text and instruction-tuned, the best-known open legal LLM that fits in a 16 GB GPU; community GGUF files exist. The 54B and 141B versions do not fit and are out of scope.
- **Good at:** Legal drafting and explanation prompts with a permissive licence and quantised builds.
- **Weak at:** Based on a 2023 Mistral so it lags newer general models; template quirks; for GDPR analysis one user got a list of every article that could apply.
- **What people say:** Users ask how it compares with newer reasoning models and report chat-template problems, needing the Llama-2 style template; others ask for GGUF or safetensors versions. Lawma's authors found Saul scored far below a fine-tuned classifier on their legal classification tasks.
- **Links:** [Hugging Face](https://huggingface.co/Equall/Saul-7B-Instruct-v1)
- **Discussion:** [1](https://huggingface.co/Equall/Saul-7B-Instruct-v1/discussions/10) · [2](https://huggingface.co/Equall/Saul-7B-Instruct-v1/discussions/9)
- **Popularity:** 124 Hugging Face likes · 945 recent downloads · licence on record: mit

## Where to watch

- huggingface.co/nlpaueb
- huggingface.co/freelawproject
- huggingface.co/isaacus
- huggingface.co/Equall
- LexGLUE and LegalBench benchmarks
- CourtListener and Free Law Project
- r/LegalTech and r/LocalLLaMA legal threads
- SaulLM-54B (too large for this band at Q4)
