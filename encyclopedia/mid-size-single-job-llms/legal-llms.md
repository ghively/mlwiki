# Legal LLMs

*Family: [Mid-size single-job LLMs](README.md) · 16 entries · maturity: unsolved · researched 2026-12-10*

Language models tuned for legal text to classify court documents, summarise and draft with legal vocabulary, or answer questions about statutes and cases.

**Uses:** Classifying court opinions and filings; Contract and clause review drafts; Jurisdiction-specific legal Q and A; Citation extraction and legal search (with classical tools)

## State of play

The generative legal LLM landscape stalled after 2024. Equall's SaulLM-7B (MIT) and the larger SaulLM-54B and 141B are still the best-known, but the big ones do not fit 16 GB and the 7B uses a February 2023 knowledge cutoff, per its authors. The 2026 activity is jurisdiction-specific: Chinese LegalOne-8B (MIT) and LegalEvolver for criminal judgment prediction, a Spanish legal and administrative ALIA 7B, and many one-person fine-tunes for India, Turkey, Pakistan, Indonesia and Vietnam. For classification, Lawma 8B shows a small fine-tuned model beating general chat models on court-document tasks, and encoders like Legal-BERT remain more downloaded than any legal LLM. Recent academic work (an AACL 2026 short paper on legal natural language inference) finds general open models such as Gemma 4 26B and Qwen3.6 35B usable zero-shot, but still behind a supervised baseline on accuracy, and those sizes are beyond 16 GB.

## What's still missing

No major lab has released a small open legal LLM since SaulLM-7B (2024) and Lawma; the strong legal models are 54B and larger or closed. Recent 2026 work uses general models (Gemma 4 26B, Qwen3.6 35B) that do not fit 16 GB. For a 16 GB machine the practical stack is a general 8B to 12B model plus retrieval and classical tools such as citation extractors.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ALIA-es-legal-administrative-7B-Instruct](#alia-es-legal-administrative-7b-instruct) | neural-model | 4.7 GB | ≤16 GB | cpu, nvidia, apple, amd | Apache-2.0 | active |
| [Country-specific community legal fine-tunes (India, Turkey, Pakistan, Indonesia, Vietnam)](#country-specific-community-legal-fine-tunes-india-turkey-pakistan-indonesia-vietnam) | neural-model | 2.5 GB | ≤16 GB | cpu, nvidia, apple, amd | varies by repo | active |
| [Euler-Legal-Embedding-V1](#euler-legal-embedding-v1) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | maintained |
| [eyecite](#eyecite) | library | 0.1 GB | ≤16 GB | cpu | BSD-2-Clause | active |
| [LEGAL-BERT (base and small)](#legal-bert-base-and-small) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, amd, apple, browser, phone | CC-BY-SA-4.0 | maintained |
| [LegalEvolver-Qwen3-8B](#legalevolver-qwen3-8b) | neural-model | 5.5 GB | ≤16 GB | cpu, nvidia, apple, amd | not stated on the card | active |
| [LegalOne-8B (and LegalOne-R1-8B)](#legalone-8b-and-legalone-r1-8b) | neural-model | 5.5 GB | ≤16 GB | cpu, nvidia, apple, amd | MIT | active |
| [LegalParam](#legalparam) | neural-model | 2.2 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 tag (gated download) | active |
| [Mizan-27B Turkish Legal LLM (Q4_K_M GGUF)](#mizan-27b-turkish-legal-llm-q4_k_m-gguf) | neural-model | 19.9 GB | 32 GB class | cpu, nvidia, amd, apple | cc-by-nc-4.0 | active |
| [qwen-32B-legal (Q4_K_M)](#qwen-32b-legal-q4_k_m) | neural-model | 21.5 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | maintained |
| [calme-2.3-legalkit-8b](#calme-23-legalkit-8b) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, amd, apple | Llama 3.1 licence | stale |
| [Lawma 8B (also 360M and 135M)](#lawma-8b-also-360m-and-135m) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, apple, amd | MIT | stale |
| [LexNLP](#lexnlp) | library | 0.2 GB | ≤16 GB | cpu | AGPL-3.0 | stale |
| [Llama-3.2-Taiwan-Legal-3B-Instruct](#llama-32-taiwan-legal-3b-instruct) | neural-model | 2.3 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | Llama 3.2 community licence | stale |
| [open-australian-legal-llm (GPT-2 XL) and open-australian-legal-gpt2](#open-australian-legal-llm-gpt-2-xl-and-open-australian-legal-gpt2) | neural-model | 3.2 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 (corpus has its own licences) | stale |
| [SaulLM-7B-Instruct](#saullm-7b-instruct) | neural-model | 4.7 GB | ≤16 GB | cpu, nvidia, apple, amd | MIT | stale |

## Entries

### ALIA-es-legal-administrative-7B-Instruct

**neural-model** · by SINAI (University of Jaen) with Barcelona Supercomputing Center · 7B params · needs about 4.7 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: Apache-2.0 · released 2026-06 · active

- **What it does:** Salamandra-7B continued-pretrained on Spanish legal and administrative text and instruction-tuned on synthetic data; a Spanish legal embeddings model from the same group exists.
- **Good at:** Spanish legal and administrative questions under Apache-2.0.
- **Weak at:** Provided for research and education; may be legally inaccurate; verify against official sources.
- **Research note (no link, unverified):** The card carries a clear disclaimer that it is not legal advice.
- **Links:** [Hugging Face](https://huggingface.co/SINAI/ALIA-es-legal-administrative-7B-Instruct)
- **Family** (as declared on Hugging Face): fine-tuned from [SINAI/ALIA-es-legal-administrative-7B-Base](https://huggingface.co/SINAI/ALIA-es-legal-administrative-7B-Base)
- **Popularity:** 5 Hugging Face likes · 257 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “ALIA Spanish Legal and Administrative 7B Instruct Model is an instruction-tuned language model specialized in the legal and administrative domain for Spanish.” “The model has been instruction-tuned using the ALIA-es-legal-administrative-synthetic-instructions dataset, enabling it to assist users with legal and administrative queries in Spanish.” [source](https://huggingface.co/SINAI/ALIA-es-legal-administrative-7B-Instruct)

### Country-specific community legal fine-tunes (India, Turkey, Pakistan, Indonesia, Vietnam)

**neural-model** · by community · 0.6B to 12B params · needs about 2.5 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: varies by repo · released 2025-2026 · active

- **What it does:** Dozens of small LoRA or full fine-tunes of Qwen3, Gemma 4 and SaulLM for national legal Q and A, for example Turkish Legal QA Qwen3 (0.6B to 4B), Gemma-Vidhi-12B Indian legal, Pakistan-Legal-Saul-7b, Indonesian legal Qwen3.5-4B; some publish GGUF or MLX builds.
- **Good at:** Local-language legal drafts and Q and A where no vendor model exists.
- **Weak at:** No independent evaluation, tiny download counts, and unclear training data and licences.
- **Research note (no link, unverified):** Many repos were uploaded the same day, with only dozens to hundreds of downloads; the data seen supports only that this activity exists.
- **Links:** [Hugging Face](https://huggingface.co/sinanelms/Qwen3-4B-Turkish-Legal-QA-v1-GGUF)
- **Family** (as declared on Hugging Face): quantized from [sinanelms/Qwen3-4B-Turkish-Legal-QA-v1](https://huggingface.co/sinanelms/Qwen3-4B-Turkish-Legal-QA-v1)
- **Popularity:** 1,224 recent downloads · licence on record: apache-2.0

### Euler-Legal-Embedding-V1

**neural-model** · by Mira190 (community) · 8B (Qwen3-Embedding-8B fine-tune) params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-10 · maintained

- **What it does:** Embedding model tuned for legal retrieval, listed with MTEB results, multilingual.
- **Good at:** Legal-document search and RAG where general embeddings fall short.
- **Weak at:** 8B embedder is heavy for CPU-only search; single-author project.
- **Research note (no link, unverified):** 17 likes and several thousand downloads.
- **Links:** [Hugging Face](https://huggingface.co/Mira190/Euler-Legal-Embedding-V1)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-Embedding-8B](../retrieval-embeddings/text-embeddings.md#qwen3-embedding-8b)
- **Popularity:** 17 Hugging Face likes · 799 recent downloads · licence on record: apache-2.0

### eyecite

**library** · by Free Law Project · n/a (rule and regex based) params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: BSD-2-Clause · released 2020 · active

- **What it does:** Finds and resolves legal citations in any block of text using rules and a reporters database; the classic non-neural tool for case-law linking.
- **Good at:** Exact citation extraction a language model would hallucinate or miss.
- **Weak at:** US-focused citations; not a reasoning tool.
- **Research note (no link, unverified):** Actively maintained (pushed 2026-12-01).
- **Links:** [Repo](https://github.com/freelawproject/eyecite)
- **Popularity:** 307 GitHub stars · licence on record: BSD-2-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “Annotation _: Annotate citation-laden text with custom markup surrounding each citation, using a fast diffing algorithm.” [source](https://github.com/freelawproject/eyecite)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It is used, among other things, to process millions of legal documents in the collections of CourtListener _ and Harvard's Caselaw Access Project _, and has been developed in collaboration with both projects.” [source](https://github.com/freelawproject/eyecite)
- **Discussions that name it:** [1](https://github.com/freelawproject/eyecite/pull/241) · [2](https://github.com/freelawproject/eyecite/pull/122) · [3](https://github.com/freelawproject/eyecite/pull/120) · [4](https://github.com/freelawproject/eyecite/pull/58) · [5](https://github.com/freelawproject/eyecite/pull/61)

### LEGAL-BERT (base and small)

**neural-model** · by NLP group, Athens University of Economics and Business · 110M / 35M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, browser, phone · licence: CC-BY-SA-4.0 · released 2020 · maintained

- **What it does:** BERT models pre-trained on 12 GB of English legislation, cases and contracts for fill-mask, classification and NER fine-tuning.
- **Good at:** Cheap, fast legal classification and clause search encoders; by far the most downloaded 'legal' model on the Hub.
- **Weak at:** Not generative; English; 2020 tech.
- **What people say:** Legal-domain BERT was described as sufficient for law well before ChatGPT, with LEGAL-BERT given as the example.
- **Links:** [Hugging Face](https://huggingface.co/nlpaueb/legal-bert-base-uncased)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39278682)
- **Popularity:** 327 Hugging Face likes · 1,117,456 recent downloads · licence on record: cc-by-sa-4.0

### LegalEvolver-Qwen3-8B

**neural-model** · by Renmin University of China (research group) · 8B params · needs about 5.5 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: not stated on the card · released 2026-11 · active

- **What it does:** Qwen3-8B trained for agentic Chinese criminal legal judgment prediction (law article, charge, prison-term category) with retrieval of legal evidence and rubric-guided self-evolution.
- **Good at:** Structured judgment prediction with retrieval, a research-grade agentic pipeline.
- **Weak at:** Narrow task and language; no licence declared; research artefact.
- **Research note (no link, unverified):** GGUFs were uploaded by mradermacher within days.
- **Links:** [Hugging Face](https://huggingface.co/yxy919/LegalEvolver-Qwen3-8B) · [Repo](https://github.com/yxy-919/LegalEvolver)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-8B](../general-purpose-local-llms/general-purpose-small-chat-and-reasoning-llms-1-14b.md#qwen3-8b)
- **Popularity:** 3 GitHub stars · 512 recent downloads
- **When to use it, from the project's page** (picked by a model, not rewritten): “This release supports research in legal retrieval and judgment prediction using Chinese criminal-case benchmarks.” [source](https://huggingface.co/yxy919/LegalEvolver-Qwen3-8B)

### LegalOne-8B (and LegalOne-R1-8B)

**neural-model** · by CSHaitao (Tsinghua legal AI group) · 8B params · needs about 5.5 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: MIT · released 2026-01 · active

- **What it does:** Chinese-language legal LLM family with a reasoning R1 version; GGUFs from mradermacher. The Hub metadata lists a 1.7B base although the file has 8.2B parameters.
- **Good at:** Chinese legal text under an MIT licence.
- **Weak at:** Chinese only; inconsistent model-card metadata; few reports.
- **Research note (no link, unverified):** The repo has no discussions; usage shows only in downloads of third-party quants.
- **Links:** [Hugging Face](https://huggingface.co/CSHaitao/LegalOne-8B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3-1.7B-Base](https://huggingface.co/Qwen/Qwen3-1.7B-Base)
- **Popularity:** 10 Hugging Face likes · 8,756 recent downloads · licence on record: mit

### LegalParam

**neural-model** · by BharatGen · 2.9B params · needs about 2.2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 tag (gated download) · released 2025-09 · active

- **What it does:** Indian legal assistant built on the Param-1 2.9B base, English and Hindi, for Q&A, summarisation and multi-turn use.
- **Good at:** Indian-law Q&A in English and Hindi at a small footprint.
- **Weak at:** Gated, needs custom code; no independent evaluation.
- **Research note (no link, unverified):** Only about 11 likes; two Hub Spaces demo it.
- **Links:** [Hugging Face](https://huggingface.co/bharatgenai/LegalParam)
- **Family** (as declared on Hugging Face): fine-tuned from [bharatgenai/Param-1-2.9B-Instruct](https://huggingface.co/bharatgenai/Param-1-2.9B-Instruct)
- **Popularity:** 11 Hugging Face likes · 64 recent downloads · licence on record: apache-2.0

### Mizan-27B Turkish Legal LLM (Q4_K_M GGUF)

**neural-model** · by AlicanKiraz0 (community) · 27B params · needs about 19.9 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: cc-by-nc-4.0 · released 2026-08 · active

- **What it does:** A Turkish legal-domain model built on Qwen3.6-27B and distributed as a Q4_K_M GGUF file.
- **Good at:** Turkish legal text at a size that fits a 24 GB GPU or a 32 GB unified-memory machine.
- **Weak at:** The licence is non-commercial. This review did not check its legal output against Turkish sources.
- **What people say:** One thread reports that the GGUF failed to load in LM Studio with a missing-tensor error, and the maintainer says a corrected file was published on the main branch. Users ask what data the fine-tune used, and the discussion gives only a brief description.
- **Links:** [Hugging Face](https://huggingface.co/AlicanKiraz0/Mizan-27B-Turkish-Legal-LLM-Q4_K_M-GGUF)
- **Discussion:** [1](https://huggingface.co/AlicanKiraz0/Mizan-27B-Turkish-Legal-LLM-Q4_K_M-GGUF/discussions/1) · [2](https://huggingface.co/AlicanKiraz0/Mizan-27B-Turkish-Legal-LLM-Q4_K_M-GGUF/discussions/3)

### qwen-32B-legal (Q4_K_M)

**neural-model** · by community (Nina2811aw) · 32B params · needs about 21.5 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2026-03 · maintained

- **What it does:** Qwen 32B legal fine-tune; Q4_K_M GGUF is 19.9 GB.
- **Good at:** Legal-text question answering.
- **Weak at:** Low download count, unclear training data and no published evaluation.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/Nina2811aw/qwen-32B-legal)
- **Popularity:** 23 recent downloads · licence on record: apache-2.0

### calme-2.3-legalkit-8b

**neural-model** · by MaziyarPanahi (community) · 8B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Llama 3.1 licence · released 2024-08 · stale

- **What it does:** French-oriented legal chat model built on Llama-3.1-8B with the LegalKit data, with GGUF builds.
- **Good at:** French legal text.
- **Weak at:** Old; no independent testing.
- **Research note (no link, unverified):** 23 likes, tens of downloads for the base weights and about 1K for the GGUF.
- **Links:** [Hugging Face](https://huggingface.co/MaziyarPanahi/calme-2.3-legalkit-8b)
- **Family** (as declared on Hugging Face): fine-tuned from [Llama 3.1 8B Instruct](../general-purpose-local-llms/general-purpose-small-chat-and-reasoning-llms-1-14b.md#llama-31-8b-instruct)
- **Popularity:** 23 Hugging Face likes · 66 recent downloads · licence on record: llama3.1

### Lawma 8B (also 360M and 135M)

**neural-model** · by Social Foundations (Max Planck / Princeton) · 8B (small 360M and 135M variants) params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: MIT · released 2024-07 · stale

- **What it does:** Llama-3-8B-Instruct fine-tuned on 260 legal classification tasks from Supreme Court and Courts of Appeals databases (over 2B tokens), plus tiny variants.
- **Good at:** Labelling court documents against fixed schemas; the authors found it clearly ahead of prompting general chat models and of SaulLM-7B on those tasks.
- **Weak at:** A classifier, not a general legal assistant; US-court-specific.
- **Research note (no link, unverified):** The paper's argument is that fine-tuning a small open model beats prompting a commercial one for legal classification.
- **Links:** [Hugging Face](https://huggingface.co/ricdomolm/lawma-8b) · [Repo](https://github.com/socialfoundations/lawma) · [Paper](https://arxiv.org/abs/2407.16615)
- **Popularity:** 36 GitHub stars · 18 Hugging Face likes · 464 recent downloads · licence on record: mit

### LexNLP

**library** · by LexPredict · n/a (rules plus classic ML) params · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 · released 2018 · stale

- **What it does:** Python library of rule-based and statistical extractors for contracts and legal documents: dates, amounts, parties, citations, definitions.
- **Good at:** Deterministic contract field extraction.
- **Weak at:** Last pushed May 2024; AGPL.
- **Links:** [Repo](https://github.com/LexPredict/lexpredict-lexnlp)
- **Popularity:** 802 GitHub stars · licence on record: AGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “A sentence parser that is aware of common legal abbreviations like LLC. or F.3d.” [source](https://github.com/LexPredict/lexpredict-lexnlp)
- **Discussions that name it:** [1](https://github.com/LexPredict/lexpredict-lexnlp/issues/37) · [2](https://github.com/LexPredict/lexpredict-lexnlp/issues/8) · [3](https://github.com/LexPredict/lexpredict-lexnlp/issues/5)

### Llama-3.2-Taiwan-Legal-3B-Instruct

**neural-model** · by lianghsun (community) · 3B params · needs about 2.3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: Llama 3.2 community licence · released 2024-09 · stale

- **What it does:** Traditional-Chinese Taiwanese law instruction model on Llama-3.2-3B, with GGUF quants.
- **Good at:** Taiwan statute Q&A in Traditional Chinese.
- **Weak at:** Old base; narrow.
- **Research note (no link, unverified):** 13 likes; one of the few small legal models for a non-English jurisdiction.
- **Links:** [Hugging Face](https://huggingface.co/lianghsun/Llama-3.2-Taiwan-Legal-3B-Instruct)
- **Family** (as declared on Hugging Face): fine-tuned from [lianghsun/Llama-3.2-Taiwan-3B](https://huggingface.co/lianghsun/Llama-3.2-Taiwan-3B); superseded by [lianghsun/Llama-3.2-Taiwan-Legal-3B-Instruct-v2024.11.13](https://huggingface.co/lianghsun/Llama-3.2-Taiwan-Legal-3B-Instruct-v2024.11.13)
- **Popularity:** 13 Hugging Face likes · licence on record: llama3.2

### open-australian-legal-llm (GPT-2 XL) and open-australian-legal-gpt2

**neural-model** · by Isaacus / Umar Butler · 1.56B params · needs about 3.2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 (corpus has its own licences) · released 2023-11 · stale

- **What it does:** GPT-2 XL trained on the Open Australian Legal Corpus, an early example of a jurisdiction-specific legal model.
- **Good at:** Australian legal text completion.
- **Weak at:** Base-style completion model, no chat or instruction tuning.
- **Research note (no link, unverified):** Still the top Australian legal model on the Hub but untouched since 2023.
- **Links:** [Hugging Face](https://huggingface.co/isaacus/open-australian-legal-llm)
- **Family** (as declared on Hugging Face): fine-tuned from [openai-community/gpt2-xl](https://huggingface.co/openai-community/gpt2-xl)
- **Popularity:** 14 Hugging Face likes · 132 recent downloads · licence on record: apache-2.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Finally, it is worth noting that the model may lack knowledge of Victorian, Northern Territory and Australian Capital Territory law as licensing restrictions had prevented their inclusion in the training data.” [source](https://huggingface.co/isaacus/open-australian-legal-llm)

### SaulLM-7B-Instruct

**neural-model** · by Equall (MICS, CentraleSupelec) · 7B params · needs about 4.7 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: MIT · released 2024-03 · stale

- **What it does:** Mistral-7B continued-pretrained on a large English legal corpus and instruction-tuned for legal tasks; the SaulLM-54B and 141B siblings are Mixtral-based and too large.
- **Good at:** Legal vocabulary and drafting in English under a permissive licence.
- **Weak at:** Knowledge cutoff February 2023 per the authors; chat-template questions; one user finds it just lists articles for GDPR analysis; no update since 2024.
- **What people say:** A user trying GDPR violation analysis says it mostly returned the whole list of possibly violated articles and asked how it compares with newer reasoning models. Other threads concern quantisation, prompt format and the training cutoff.
- **Links:** [Hugging Face](https://huggingface.co/Equall/Saul-7B-Instruct-v1) · [Paper](https://arxiv.org/abs/2403.03883)
- **Discussion:** [1](https://huggingface.co/Equall/Saul-7B-Instruct-v1/discussions/10) · [2](https://huggingface.co/Equall/Saul-7B-Instruct-v1/discussions/8)
- **Popularity:** 124 Hugging Face likes · 945 recent downloads · licence on record: mit

## Where to watch

- huggingface.co/Equall
- huggingface.co/ricdomolm
- huggingface.co/SINAI
- huggingface.co/CSHaitao
- github.com/HazyResearch/legalbench
- github.com/freelawproject
- aclanthology.org (legal NLP track)
- r/LegalTech
- r/LocalLLaMA
