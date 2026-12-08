# Entity linking and knowledge-graph triple extraction

*Family: [Documents & text](README.md) · 13 entries · maturity: moving-fast · researched 2026-12-02*

Links mentions in text to entries in a knowledge base such as Wikipedia, Wikidata or DBpedia, and extracts subject-relation-object triples to build knowledge graphs.

**Uses:** Building knowledge graphs from documents; Adding Wikidata IDs to news or archive text; Disambiguating names in search and RAG pipelines; Relation extraction for domain graphs

## State of play

ReLiK (ACL 2024) is the current small, fast retrieve-and-read system for entity linking and relation extraction, though its licence is non-commercial. Older entity linkers (BLINK, GENRE/mGENRE) are archived and CC-BY-NC or MIT; ReFinED (Apache-2.0) and SpEL (GPL-3.0) are efficient alternatives. For triples, REBEL and mREBEL are the long-standing seq2seq extractors (also non-commercial), while GLiNER-family relation models and fine-tuned small LLMs such as Triplex take schema-driven approaches. Practical stacks often mix spaCy NER, a Wikidata alias lookup and an LLM, since good open linkers need large indexes and are English-centric.

## What's still missing

Commercially licensed small entity linkers and triple extractors are scarce: ReLiK, REBEL, mGENRE, GLiREL and Triplex all carry non-commercial terms, leaving ReFinED (dormant) and OpenTapioca as permissive options.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [DBpedia Spotlight](#dbpedia-spotlight) | library | 10 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [GLiNER RelEx and GLiREL](#gliner-relex-and-glirel) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 (GLiNER); CC-BY-NC-SA-4.0 (GLiREL) | active |
| [mREBEL](#mrebel) | neural-model | 3 GB | ≤16 GB | cpu, nvidia | CC-BY-NC-SA-4.0 | maintained |
| [OpenTapioca](#opentapioca) | neural-model | 8 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [ReLiK](#relik) | neural-model | 4 GB | ≤16 GB | cpu, nvidia | CC-BY-NC-SA-4.0 (non-commercial); a few Hub repos tag Apache-2.0 | active |
| [Stanford CoreNLP](#stanford-corenlp) | library | 4 GB | ≤16 GB | cpu | GPL (v2 or later per README; GPL-3.0 per sidebar) | active |
| [BLINK](#blink) | neural-model | 8 GB | ≤16 GB | cpu, nvidia | MIT | superseded |
| [GENRE / mGENRE](#genre--mgenre) | neural-model | 4 GB | ≤16 GB | cpu, nvidia | CC-BY-NC-4.0 | superseded |
| [REBEL](#rebel) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | CC-BY-NC-SA-4.0 | stale |
| [ReFinED](#refined) | neural-model | 4 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |
| [spaCy Entity Linker (egerber)](#spacy-entity-linker-egerber) | library | 3 GB | ≤16 GB | cpu | MIT | stale |
| [SpEL](#spel) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | GPL-3.0 | stale |
| [Triplex](#triplex) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-NC-SA-4.0, waived for organisations under 5M USD annual revenue | stale |

## Entries

### DBpedia Spotlight

**library** · by DBpedia / InfAI · n/a (statistical; per-language models) params · needs about 10 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2011 · maintained

- **What it does:** Java service that annotates text with DBpedia resources, with public endpoints for ten languages and Docker images for self-hosting.
- **Good at:** Established multilingual DBpedia linking you can run offline.
- **Weak at:** Example launch uses a 10 GB Java heap; Java-8 build; older statistical approach.
- **What people say:** People use DBpedia Spotlight for entity linking and named entity recognition, including tagging work skills in HR text, and one team describes it as among the entity-linking tools it has evaluated. Users report that it fails on Java 10 with a JAXBContext error, refuses connections on localhost, and does not work for the Russian endpoint.
- **Links:** [Repo](https://github.com/dbpedia-spotlight/dbpedia-spotlight-model)
- **Discussion:** [1](https://news.ycombinator.com/item?id=16430734) · [2](https://news.ycombinator.com/item?id=44839642) · [3](https://github.com/dbpedia-spotlight/dbpedia-spotlight-model/issues/28) · [4](https://github.com/dbpedia-spotlight/dbpedia-spotlight-model/issues/25) · [5](https://github.com/dbpedia-spotlight/dbpedia-spotlight-model/issues/29)
- **Popularity:** 186 GitHub stars · licence on record: Apache-2.0

### GLiNER RelEx and GLiREL

**neural-model** · by Urchade Zaratiana / Fastino / Knowledgator / community · small to large encoders params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 (GLiNER); CC-BY-NC-SA-4.0 (GLiREL) · released 2024 · active

- **What it does:** GLiNER is a zero-shot NER framework; its RelEx architecture does joint entity and relation extraction, GLiREL does zero-shot relation classification between given entities, and an external GLinker project adds entity linking.
- **Good at:** Run-time label sets (you name the entity or relation types); CPU friendly.
- **Weak at:** GLiREL is non-commercial; relation extraction needs careful label wording; no built-in knowledge-base linking.
- **What people say:** Users report that reproducing the out-of-domain benchmark results falls short of the paper. Fine-tuning from the example notebook hit a shape error, inference on large dataframes is slow, and CPU inference is very slow even with more cores.
- **Links:** [Repo](https://github.com/urchade/GLiNER)
- **Discussion:** [1](https://github.com/urchade/GLiNER/issues/54) · [2](https://github.com/urchade/GLiNER/issues/184) · [3](https://github.com/urchade/GLiNER/issues/88) · [4](https://github.com/urchade/GLiNER/issues/155)
- **Popularity:** 4,328 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “GLiNER is a framework for training and deploying small Named Entity Recognition (NER) models with zero-shot capabilities.” [source](https://github.com/urchade/GLiNER)

### mREBEL

**neural-model** · by Babelscape · mBART/M2M100-based; large params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-NC-SA-4.0 · released 2023 · maintained

- **What it does:** Multilingual successor trained on REDFM (32 relation types over seven languages) and SREDFM (up to 400 relation types over 17 languages).
- **Good at:** Relation extraction beyond English.
- **Weak at:** Same licence limits; the README link to the smaller mREBELB400 checkpoint appears wrong.
- **What people say:** Users report that the pretrained REBEL-Large scores stayed at zero on CONLL04 in their runs, and that bart-base trained with the same script performed far worse. Others hit errors when saving a trained model for transformers and when training on non-English data.
- **Links:** [Repo](https://github.com/Babelscape/rebel)
- **Discussion:** [1](https://github.com/Babelscape/rebel/issues/10) · [2](https://github.com/Babelscape/rebel/issues/18) · [3](https://github.com/Babelscape/rebel/issues/47) · [4](https://github.com/Babelscape/rebel/issues/23)
- **Popularity:** 580 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “We present a new linearization approach and a reframing of Relation Extraction as a seq2seq task.” [source](https://github.com/Babelscape/rebel)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Use it as a standalone model or to bootstrap finetuning on your multilingual Relation Extraction datasets.” [source](https://github.com/Babelscape/rebel)

### OpenTapioca

**neural-model** · by Antonin Delpeuch · n/a (lightweight statistical model) params · needs about 8 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2019 · maintained

- **What it does:** Entity linker for Wikidata that stays synchronised with Wikidata edits and can be run locally with models published on Hugging Face.
- **Good at:** Fresh Wikidata coverage; NIF API.
- **Weak at:** Local setup is documented elsewhere and the Wikidata index is large; the maintainer appeals for funding for the public server.
- **What people say:** Users ask for pretrained index dumps so they can skip the long training step, and report HTTP errors when running the classifier training and the annotation UI. One user got it running in Docker after some setup work.
- **Links:** [Repo](https://github.com/opentapioca/opentapioca)
- **Discussion:** [1](https://github.com/opentapioca/opentapioca/issues/4) · [2](https://github.com/opentapioca/opentapioca/issues/11) · [3](https://github.com/opentapioca/opentapioca/issues/31) · [4](https://github.com/opentapioca/opentapioca/issues/44)
- **Popularity:** 263 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “OpenTapioca is a simple and fast Named Entity Linking system for Wikidata.” [source](https://github.com/opentapioca/opentapioca)
- **Discussions that name it:** [1](https://github.com/opentapioca/opentapioca/issues/33)

### ReLiK

**neural-model** · by SapienzaNLP · small, base, large and XL tiers (E5 retriever plus DeBERTa-v3 reader) params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-NC-SA-4.0 (non-commercial); a few Hub repos tag Apache-2.0 · released 2024 · active

- **What it does:** Retriever-reader system for entity linking, relation extraction and joint closed information extraction, with a FastAPI server, Docker images and CLI. Small variants run on modest GPUs and CPU.
- **Good at:** Fast linking against Wikipedia and Wikidata; joint entity and relation output; small variants.
- **Weak at:** Non-commercial licence on the repo; install problems on Python 3.13; fine-tuning issues; GPU FAISS needs conda.
- **What people say:** The issue tracker (12 open) is about install, dependency and Python 3.13 problems, fine-tuning questions and an unreliable to_dict output, rather than accuracy complaints.
- **Links:** [Repo](https://github.com/SapienzaNLP/relik) · [Paper](https://arxiv.org/abs/2408.00103)
- **Discussion:** [1](https://github.com/SapienzaNLP/relik/issues)
- **Popularity:** 521 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “ReLiK is a lightweight and fast model for Entity Linking and Relation Extraction.” [source](https://github.com/SapienzaNLP/relik)
- **Discussions that name it:** [1](https://github.com/SapienzaNLP/relik/issues/8) · [2](https://github.com/SapienzaNLP/relik/issues/7) · [3](https://github.com/SapienzaNLP/relik/issues/12) · [4](https://github.com/SapienzaNLP/relik/issues/15) · [5](https://github.com/SapienzaNLP/relik/issues/37)

### Stanford CoreNLP

**library** · by Stanford NLP · needs about 4 GB of memory (estimate) · runs on cpu · licence: GPL (v2 or later per README; GPL-3.0 per sidebar) · released 2010 · active

- **What it does:** Long-standing Java toolkit with tokenisation, tagging, NER, parsing, coreference and sentiment, widely used from Python through Stanza.
- **Good at:** Rule and statistical classics that run on CPU with no GPU; many languages.
- **Weak at:** GPL; Java dependency; docs partly out of sync (4.5.5 vs 4.6.0).
- **What people say:** Stanford CoreNLP is described as more accurate than alternatives but slower and heavier on memory because it runs on Java. People have used it in small NLP pipelines, and a pull request reports that replacing Java's math functions with a faster library cut processing time substantially.
- **Links:** [Repo](https://github.com/stanfordnlp/CoreNLP)
- **Discussion:** [1](https://news.ycombinator.com/item?id=9341710) · [2](https://news.ycombinator.com/item?id=9019871) · [3](https://github.com/stanfordnlp/CoreNLP/pull/458)
- **Popularity:** 10,130 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Stanford CoreNLP provides a set of natural language analysis tools written in Java.” [source](https://github.com/stanfordnlp/CoreNLP)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=8942946)

### BLINK

**neural-model** · by Meta AI · BERT bi-encoder plus cross-encoder params · needs about 8 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2019 · superseded

- **What it does:** Zero-shot entity linking with a bi-encoder retriever and cross-encoder reranker over a 2019 Wikipedia dump, with FAISS indexes.
- **Good at:** Established baseline with permissive licence.
- **Weak at:** Archived March 2024; Python 3.7 environment; large index.
- **Research note (no link, unverified):** Archived and read-only, so users should treat it as a baseline rather than a maintained tool.
- **Links:** [Repo](https://github.com/facebookresearch/BLINK)
- **Popularity:** 1,209 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “BLINK is an Entity Linking python library that uses Wikipedia as the target knowledge base.” “In a nutshell, BLINK uses a two stages approach for entity linking, based on fine-tuned BERT architectures.” “In the first stage, BLINK performs retrieval in a dense space defined by a bi-encoder that independently embeds the mention context and the entity descriptions.” [source](https://github.com/facebookresearch/BLINK)

### GENRE / mGENRE

**neural-model** · by Meta AI · BART / mBART params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-NC-4.0 · released 2020 · superseded

- **What it does:** Generates Wikipedia entity names with constrained beam search; mGENRE links entities across more than 100 languages.
- **Good at:** Multilingual linking without a separate index.
- **Weak at:** Non-commercial; archived July 2025; dependency on old fairseq.
- **Research note (no link, unverified):** Archived by its owner in July 2025.
- **Links:** [Repo](https://github.com/facebookresearch/GENRE)
- **Popularity:** 800 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “In a nutshell, (m)GENRE uses a sequence-to-sequence approach to entity retrieval (e.g., linking), based on fine-tuned BART architecture or mBART (for multilingual). (m)GENRE performs retrieval generating the unique entity name conditioned on the input text using constrained beam search to only generate valid identifiers.” [source](https://github.com/facebookresearch/GENRE)
- **Discussions that name it:** [1](https://github.com/facebookresearch/GENRE/issues/43) · [2](https://github.com/facebookresearch/GENRE/issues/53) · [3](https://github.com/facebookresearch/GENRE/issues/89) · [4](https://github.com/facebookresearch/GENRE/issues/77) · [5](https://github.com/facebookresearch/GENRE/issues/19)

### REBEL

**neural-model** · by Babelscape · about 0.4B (BART-large) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-NC-SA-4.0 · released 2021 · stale

- **What it does:** Seq2seq end-to-end relation extractor that generates triplets for over 200 Wikidata-style relation types, with a Hugging Face pipeline and a spaCy component.
- **Good at:** Open-domain triple extraction in English with one model call.
- **Weak at:** Non-commercial licence; output needs special-token parsing (the inference widget strips them); fixed relation set; no recent releases.
- **Research note (no link, unverified):** The model card warns that the hosted widget output cannot be parsed and points to code or the demo instead; it is popular on the Hub with a few hundred likes.
- **Links:** [Hugging Face](https://huggingface.co/Babelscape/rebel-large) · [Repo](https://github.com/Babelscape/rebel)
- **Popularity:** 580 GitHub stars · 241 Hugging Face likes · 5,227 recent downloads · licence on record: cc-by-nc-sa-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “In this paper, we show how Relation Extraction can be simplified by expressing triplets as a sequence of text and we present REBEL, a seq2seq model based on BART that performs end-to-end relation extraction for more than 200 different relation types.” [source](https://huggingface.co/Babelscape/rebel-large)
- **Discussions that name it:** [1](https://github.com/Babelscape/rebel/issues/10) · [2](https://github.com/Babelscape/rebel/issues/47) · [3](https://github.com/Babelscape/rebel/issues/23)

### ReFinED

**neural-model** · by Amazon Science · single Transformer; not stated params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2022 · stale

- **What it does:** Single-pass mention detection, fine-grained typing (1,000+ classes) and disambiguation against Wikipedia/Wikidata; a variant also tags numbers and dates.
- **Good at:** Speed on web-scale text; permissive licence; GPU optional (the README times AIDA test at about 30 seconds on CPU).
- **Weak at:** Last news entry is November 2022; English-only; 18 open issues.
- **Research note (no link, unverified):** The README claims it is cheap enough for web-scale processing; there is little recent discussion and the repo appears dormant.
- **Links:** [Repo](https://github.com/amazon-science/ReFinED)
- **Popularity:** 253 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “ReFinED is an entity linking (EL) system which links entity mentions in documents to their corresponding entities in Wikipedia or Wikidata (over 30M entities).” “In summary, ReFinED uses a Transformer model to perform mention detection, entity typing, and entity disambiguation for all mentions in a document in a single forward pass.” [source](https://github.com/amazon-science/ReFinED)
- **Discussions that name it:** [1](https://github.com/amazon-science/ReFinED/issues/19) · [2](https://github.com/amazon-science/ReFinED/issues/29) · [3](https://github.com/amazon-science/ReFinED/issues/26)

### spaCy Entity Linker (egerber)

**library** · by community (Emanuel Gerber) · n/a (1.3 GB Wikidata alias knowledge base) params · needs about 3 GB of memory (estimate) · runs on cpu · licence: MIT · released 2020 · stale

- **What it does:** spaCy component that matches candidate phrases against Wikidata aliases and picks a candidate with a max-prior rule.
- **Good at:** Easy Wikidata IDs and categories with no GPU.
- **Weak at:** The README calls it experimental and not for production; its own accuracy figure is about 70 percent; no context-based disambiguation.
- **Research note (no link, unverified):** The author states it is experimental; 15 open issues.
- **Links:** [Repo](https://github.com/egerber/spaCy-entity-linker)
- **Popularity:** 251 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Spacy Entity Linker is a pipeline for spaCy that performs Linked Entity Extraction with Wikidata on a given Document.” [source](https://github.com/egerber/spaCy-entity-linker)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The Entity Linker at the current state is still experimental and should not be used in production mode.” [source](https://github.com/egerber/spaCy-entity-linker)
- **Discussions that name it:** [1](https://github.com/egerber/spaCy-entity-linker/issues/14) · [2](https://github.com/egerber/spaCy-entity-linker/issues/23) · [3](https://github.com/egerber/spaCy-entity-linker/issues/10) · [4](https://github.com/egerber/spaCy-entity-linker/issues/13) · [5](https://github.com/egerber/spaCy-entity-linker/issues/4)

### SpEL

**neural-model** · by Shavarani and Sarkar · 128.9M base; 361.1M large params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: GPL-3.0 · released 2023 · stale

- **What it does:** Structured-prediction entity linker built on RoBERTa that classifies each token into a Wikipedia entity.
- **Good at:** Compute-efficient inference (roughly 0.1 to 0.3 seconds per document per the README).
- **Weak at:** GPL licence, no releases, small community.
- **Research note (no link, unverified):** No community threads found; 39 stars on the repo.
- **Links:** [Repo](https://github.com/shavarani/SpEL)
- **Popularity:** 39 GitHub stars · licence on record: GPL-3.0

### Triplex

**neural-model** · by SciPhi · 3.8B (Phi-3 fine-tune) params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-NC-SA-4.0, waived for organisations under 5M USD annual revenue · released 2024 · stale

- **What it does:** Phi-3 fine-tune that extracts subject-predicate-object triples given your list of entity types and predicates, with GGUF builds for llama.cpp, Ollama and LM Studio.
- **Good at:** Schema-guided knowledge-graph construction on a laptop.
- **Weak at:** Restrictive licence; cost and quality claims are the authors' own; needs trust_remote_code in Transformers.
- **Research note (no link, unverified):** Authors claim it undercuts GPT-4 on cost for KG building; I did not read independent evaluations.
- **Links:** [Hugging Face](https://huggingface.co/SciPhi/Triplex)
- **Popularity:** 317 Hugging Face likes · 1,995 recent downloads · licence on record: cc-by-nc-sa-4.0

## Where to watch

- github.com/SapienzaNLP
- github.com/Babelscape
- github.com/urchade/GLiNER
- r/LanguageTechnology
- r/KnowledgeGraph
