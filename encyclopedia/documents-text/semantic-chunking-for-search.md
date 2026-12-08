# Semantic chunking for search

*Family: [Documents & text](README.md) · 17 entries · maturity: moving-fast · researched 2026-12-02*

Splits documents into retrieval-sized pieces at meaningful boundaries (sentences, paragraphs, topic shifts or document structure) before they are embedded and indexed for search or RAG.

**Uses:** RAG and vector-search indexing; paragraph and sentence restoration for speech-to-text output; structure-aware splitting of PDFs, Markdown and code; building context-aware chunk embeddings; pre-processing transcripts and books

## State of play

Chunking has gone from a text-splitter detail to a small ecosystem. Lightweight libraries lead (Chonkie, semchunk, and structure-aware chunkers in Docling and Unstructured), with embedding-similarity breakpoints (LangChain's SemanticChunker, which lives in the now-archived langchain-experimental repo, and LlamaIndex's SemanticSplitter) as the best-known 'semantic' option. Neural boundary models are the new wave: SaT/wtpsplit for sentence and paragraph segmentation across 85 languages, Chonky (DistilBERT, ModernBERT or mmBERT paragraph splitters), and tiny token-classifier chunkers such as bert-chunker-3 (22.6M). Late chunking (embed the whole long text with a long-context embedder, then pool per chunk) and small-LM perplexity methods (Meta-Chunking, LumberChunker) change what 'chunk' means. Evidence on whether semantic chunking beats plain recursive splitting is mixed: a 2024 study concludes the extra compute is not justified by consistent gains, and Hacker News replies to neural chunkers repeatedly ask for RAG benchmarks and report splits that cut related text apart. Open problems are an agreed evaluation, conversational and noisy text, and multilingual models.

## What's still missing

No agreed benchmark for chunking quality and no small multilingual neural chunker that handles conversational or noisy transcripts; LLM-driven chunkers (for example ZeroEntropy's 70B-based zchunk) are too large for the 16 GB scope.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [bert-chunker-3 and 3.5](#bert-chunker-3-and-35) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, apple, phone | MIT | active |
| [Chonkie](#chonkie) | library | 0.2 GB | ≤16 GB | cpu, nvidia, apple, phone | MIT | active |
| [Chonky](#chonky) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [Docling HierarchicalChunker and HybridChunker](#docling-hierarchicalchunker-and-hybridchunker) | library | 0.5 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [LangChain text splitters (Recursive, Markdown-header)](#langchain-text-splitters-recursive-markdown-header) | library | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [Late chunking](#late-chunking) | classical-method | 0.6 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 (reference code); embedder licences vary (jina-embeddings-v3 is non-commercial) | active |
| [LlamaIndex SemanticSplitterNodeParser](#llamaindex-semanticsplitternodeparser) | library | 0.3 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [Meta-Chunking (lmchunker)](#meta-chunking-lmchunker) | library | 2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [Model2Vec static embeddings (potion)](#model2vec-static-embeddings-potion) | neural-model | 50 MB | ≤16 GB | cpu, phone, browser | MIT | active |
| [NLTK (punkt sentence splitter, TextTiling)](#nltk-punkt-sentence-splitter-texttiling) | classical-method | 0.1 GB | ≤16 GB | cpu, phone | Apache-2.0 | maintained |
| [semchunk](#semchunk) | library | 0.1 GB | ≤16 GB | cpu, phone | MIT | active |
| [spaCy sentence segmentation](#spacy-sentence-segmentation) | library | 0.2 GB | ≤16 GB | cpu, phone | MIT | active |
| [text-splitter (Rust, Python bindings)](#text-splitter-rust-python-bindings) | library | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [Unstructured (chunk_by_title)](#unstructured-chunk_by_title) | library | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [wtpsplit (SaT and WtP)](#wtpsplit-sat-and-wtp) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [LangChain SemanticChunker](#langchain-semanticchunker) | library | 0.3 GB | ≤16 GB | cpu, nvidia, apple | MIT | stale |
| [pySBD](#pysbd) | classical-method | 50 MB | ≤16 GB | cpu, phone | MIT | stale |

## Entries

### bert-chunker-3 and 3.5

**neural-model** · by tim1900 (community) · 22.6M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: MIT · released 2025-02 · active

- **What it does:** MiniLM-based token classifier that scores each token for 'a new chunk starts here', slid over documents in 255-token windows with a prob_threshold dial; English and Chinese; 3.5 (Jan 2026) is the newer release.
- **Good at:** A very small chunker for messy text with a tunable granularity, labelled by an LLM during training.
- **Weak at:** Short windows, experimental max-chunk-size mode, small community, no inference provider.
- **Research note (no link, unverified):** No community threads found; the card positions it as an alternative to the Kamradt embedding-similarity chunker.
- **Links:** [Hugging Face](https://huggingface.co/tim1900/bert-chunker-3)
- **Popularity:** 6 Hugging Face likes · 2,098 recent downloads · licence on record: mit

### Chonkie

**library** · by Chonkie Inc (YC X25) · n/a (optional embedders) params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: MIT · released 2024-11 · active

- **What it does:** Lightweight chunking library with token, fast (SIMD), sentence, recursive, semantic, late, neural, code, table and LLM-driven ('slumber') chunkers; semantic chunking can use tiny model2vec static embeddings or sentence-transformers; about 49 MB installed with extras opt-in.
- **Good at:** One small dependency that covers most chunking strategies, with a self-hostable REST API and JS/TS version.
- **Weak at:** Semantic chunkers still cost embeddings and there is no head-to-head retrieval benchmark against alternatives; YC-backed with a hosted cloud product.
- **What people say:** Launch HN commenters report it is great to use and ask how it will make money and whether it runs in Node or Bun; a Medium comparison argues LangChain's SemanticChunker over-merges. In the Chonky thread one commenter initially mistook Chonky for Chonkie.
- **Links:** [Repo](https://github.com/chonkie-inc/chonkie)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44225930) · [2](https://news.ycombinator.com/item?id=43652968)
- **Popularity:** 4,858 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46502188) · [2](https://news.ycombinator.com/item?id=49075234)

### Chonky

**neural-model** · by mirth (community) · 66M (DistilBERT), 150M and 396M (ModernBERT), 140M (mmBERT-small) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2025-04 · active

- **What it does:** Fine-tuned encoders that predict paragraph breaks in raw text (ParagraphSplitter), with English models at 512-1024 tokens and a multilingual mmBERT-small model; a MarkupRemover strips HTML or Markdown first.
- **Good at:** Restoring paragraph boundaries in unformatted text such as speech-to-text output, on CPU.
- **Weak at:** Quality varies by dataset and is weak on Chinese; trained on books, so conversational text is a stretch.
- **What people say:** HN responses were mixed: requests for RAG benchmarks and README output examples, a pointer to wtpsplit as the more benchmarked alternative, and one tester who found splits cutting related passages apart. Another commenter sees promise for unformatted Whisper output.
- **Links:** [Hugging Face](https://huggingface.co/mirth/chonky_modernbert_base_1) · [Repo](https://github.com/mirth/chonky)
- **Family** (as declared on Hugging Face): fine-tuned from [ModernBERT (base, large)](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#modernbert-base-large)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43652968) · [2](https://news.ycombinator.com/item?id=45703196)
- **Popularity:** 421 GitHub stars · 8 Hugging Face likes · 30,459 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/mirth/chonky/pull/3)

### Docling HierarchicalChunker and HybridChunker

**library** · by IBM Research · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2024-11 · active

- **What it does:** Structure-aware chunking on a parsed DoclingDocument: one chunk per element, then a tokenizer-aware pass that splits oversize chunks, merges small peers sharing headings, and repeats table headers.
- **Good at:** Respecting headings, lists and tables, sized to your embedding model's tokenizer.
- **Weak at:** Needs the document converted through Docling first.
- **What people say:** Docling is compared with MarkItDown in HN; the chunkers themselves have little separate discussion.
- **Links:** [Repo](https://github.com/docling-project/docling) · [Home](https://docling-project.github.io/docling/concepts/chunking/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42410803)
- **Popularity:** 71,363 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/docling-project/docling/issues/287)

### LangChain text splitters (Recursive, Markdown-header)

**library** · by LangChain · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2023 · active

- **What it does:** The default non-semantic splitters in much RAG code: RecursiveCharacterTextSplitter and MarkdownHeaderTextSplitter, which split on a hierarchy of separators or headings with overlap.
- **Good at:** Fast, deterministic, dependable baseline that respects structure.
- **Weak at:** Ignores meaning; chunk boundaries can land mid-argument.
- **What people say:** Practitioners often keep LangChain's RecursiveCharacterTextSplitter even when they dislike the rest of the library, calling it the best splitter they have used, though its code is hard to read. One warns that overlapping windows add repetition and suggests a custom recursive splitter instead.
- **Links:** [Repo](https://github.com/langchain-ai/langchain)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41194287) · [2](https://news.ycombinator.com/item?id=36318532)
- **Popularity:** 150,323 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=36807794)

### Late chunking

**classical-method** · by Jina AI · n/a (embedder such as jina-embeddings-v2-base-en, 137M, 8K context) params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 (reference code); embedder licences vary (jina-embeddings-v3 is non-commercial) · released 2024-09 · active

- **What it does:** Run the whole document through a long-context embedding model first, then average token vectors per chunk so each chunk embedding carries surrounding context; also a LateChunker in Chonkie.
- **Good at:** Fixes chunks that lose meaning when embedded alone, without extra LLM calls.
- **Weak at:** Needs a long-context embedder and whole-document inference; gains depend on the embedder.
- **What people say:** HN notes it originates from ColBERT-style late interaction; one reply suggests a simpler route of storing both chunk and sentence embeddings and pruning to relevant sentences at query time.
- **Links:** [Repo](https://github.com/jina-ai/late-chunking) · [Paper](https://arxiv.org/abs/2409.04701)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41598404)
- **Popularity:** 542 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42451377) · [2](https://news.ycombinator.com/item?id=42226704) · [3](https://github.com/jina-ai/late-chunking/issues/18)

### LlamaIndex SemanticSplitterNodeParser

**library** · by LlamaIndex · n/a (needs an embedder) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2024-01 · maintained

- **What it does:** Embedding-similarity chunker in LlamaIndex that breaks between sentence groups whose similarity drops below a percentile threshold.
- **Good at:** A drop-in semantic chunker in the LlamaIndex stack.
- **Weak at:** Same embedding cost and unproven-gain caveats as the other embedding-breakpoint methods.
- **Links:** [Repo](https://github.com/run-llama/llama_index)
- **Popularity:** 53,122 GitHub stars · licence on record: MIT

### Meta-Chunking (lmchunker)

**library** · by IAAR-Shanghai · n/a (uses a small causal LM) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-10 · maintained

- **What it does:** Uses a small language model's perplexity or a binary margin-sampling judgement between sentences to find logical boundaries, plus an optional rewrite step; wraps LumberChunker and Dense X Retrieval.
- **Good at:** Variable-size chunks that follow logical flow, using a small causal LM rather than an embedder.
- **Weak at:** Slower than embedding or rule chunkers; research-grade code.
- **What people say:** A user who installed the lmchunker package said it saves a lot of effort by bundling the chunking methods. Other users hit friction: a ModuleNotFoundError when run outside the repo directory, a CUDA out-of-memory error in the Gradio demo, and questions about swapping in an API model or a local embedding model.
- **Links:** [Repo](https://github.com/IAAR-Shanghai/Meta-Chunking)
- **Discussion:** [1](https://github.com/IAAR-Shanghai/Meta-Chunking/issues/9) · [2](https://github.com/IAAR-Shanghai/Meta-Chunking/issues/12) · [3](https://github.com/IAAR-Shanghai/Meta-Chunking/issues/1) · [4](https://github.com/IAAR-Shanghai/Meta-Chunking/issues/4)
- **Popularity:** 279 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Meta-Chunking leverages the capabilities of LLMs to flexibly partition documents into logically coherent, independent chunks.” [source](https://github.com/IAAR-Shanghai/Meta-Chunking)
- **Discussions that name it:** [1](https://github.com/IAAR-Shanghai/Meta-Chunking/issues/5) · [2](https://github.com/IAAR-Shanghai/Meta-Chunking/issues/2)

### Model2Vec static embeddings (potion)

**neural-model** · by Minish Lab · 2M-128M params · needs about 50 MB of memory (estimate) · runs on cpu, phone, browser · licence: MIT · released 2024-10 · active

- **What it does:** Distilled static (lookup-table) embeddings such as potion-base-8M and potion-multilingual-128M that run orders of magnitude faster than transformer embedders on CPU; used by Chonkie's semantic chunker.
- **Good at:** Making embedding-based boundary detection almost free.
- **Weak at:** Weaker semantic fidelity than full transformers; HN thread reports distilling ModernBERT into a static model did not work.
- **What people say:** A 2025 HN post from the authors says distilling ModernBERT into a static model does not work, showing the limits of the trick.
- **Links:** [Hugging Face](https://huggingface.co/minishlab/potion-base-8M) · [Repo](https://github.com/MinishLab/model2vec)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42863617)
- **Popularity:** 2,300 GitHub stars · 87 Hugging Face likes · 1,154,026 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46636719) · [2](https://news.ycombinator.com/item?id=49894988)

### NLTK (punkt sentence splitter, TextTiling)

**classical-method** · by NLTK Project · needs about 0.1 GB of memory (estimate) · runs on cpu, phone · licence: Apache-2.0 · released 2001 · maintained

- **What it does:** Punkt is an unsupervised sentence boundary detector; TextTiling is Hearst's 1990s method that finds topic shifts from vocabulary change between blocks of text.
- **Good at:** Free, deterministic topic segmentation and sentence splitting with no neural model.
- **Weak at:** Dated heuristics; best on long expository text.
- **What people say:** Commenters value NLTK more as a teaching resource than as a go-to library, since it shows how NLP algorithms are written, while a specialised tool usually does a given task better. One says they learned a lot from its frequency distributions and classifiers.
- **Links:** [Repo](https://github.com/nltk/nltk)
- **Discussion:** [1](https://news.ycombinator.com/item?id=9901005) · [2](https://news.ycombinator.com/item?id=9900241)
- **Popularity:** 14,776 GitHub stars · licence on record: Apache-2.0

### semchunk

**library** · by Isaacus (Umar Butler) · needs about 0.1 GB of memory (estimate) · runs on cpu, phone · licence: MIT · released 2023 · active

- **What it does:** Non-neural chunker that recursively splits on a hierarchy (newlines, whitespace, sentence ends, clause marks, word joiners) and merges back up to a token limit, with any tokenizer and optional overlap and offsets; also a Rust port.
- **Good at:** Fast, dependency-light, token-exact chunks that respect natural boundaries; already used inside Docling.
- **Weak at:** Boundaries are punctuation-based, not meaning-based.
- **Research note (no link, unverified):** Its README says Docling and other tools use it and that it is downloaded millions of times a month; no forum thread read.
- **Links:** [Repo](https://github.com/isaacus-dev/semchunk)
- **Popularity:** 671 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/isaacus-dev/semchunk/issues/1) · [2](https://github.com/isaacus-dev/semchunk/issues/17) · [3](https://github.com/isaacus-dev/semchunk/issues/6)

### spaCy sentence segmentation

**library** · by Explosion · n/a (rule-based sentencizer or small parser) params · needs about 0.2 GB of memory (estimate) · runs on cpu, phone · licence: MIT · released 2015 · active

- **What it does:** Rule-based sentencizer or dependency-parser-based sentence splitting inside the spaCy pipeline.
- **Good at:** Accurate sentence boundaries on clean prose within a pipeline you already run.
- **Weak at:** Struggles on unpunctuated ASR text; no topic awareness.
- **What people say:** Commenters say spaCy's neural pipeline segments sentences better than its rule-based approach, at a cost in speed. One commenter describes spaCy's sentence segmentation as better than the alternatives they tried.
- **Links:** [Repo](https://github.com/explosion/spaCy)
- **Discussion:** [1](https://news.ycombinator.com/item?id=22681247) · [2](https://news.ycombinator.com/item?id=32225660)
- **Popularity:** 34,112 GitHub stars · licence on record: MIT

### text-splitter (Rust, Python bindings)

**library** · by Ben Brandt · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2023 · active

- **What it does:** Rust crate with Python bindings that splits text and Markdown or code into chunks by characters or tokens along semantic boundaries (sentences, paragraphs, headings).
- **Good at:** Very fast structural chunking with token-aware sizes.
- **Weak at:** Boundary detection is rule-based, not meaning-based.
- **Research note (no link, unverified):** Actively maintained and used under other chunkers; no forum thread read.
- **Links:** [Repo](https://github.com/benbrandt/text-splitter)
- **Popularity:** 646 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “This crate provides methods for splitting longer pieces of text into smaller chunks, aiming to maximize a desired chunk size, but still splitting at semantically sensible boundaries whenever possible.” [source](https://github.com/benbrandt/text-splitter)
- **Discussions that name it:** [1](https://github.com/benbrandt/text-splitter/issues/605) · [2](https://github.com/benbrandt/text-splitter/issues/223) · [3](https://github.com/benbrandt/text-splitter/issues/507)

### Unstructured (chunk_by_title)

**library** · by Unstructured.io · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2022 · active

- **What it does:** Document ETL library that partitions files into typed elements and offers title-aware and size-limited chunking over them.
- **Good at:** Mixed-format ingestion (PDF, HTML, Office, email) with element-aware chunks.
- **Weak at:** Heavy optional dependencies; commercial platform alongside the open source.
- **Links:** [Repo](https://github.com/Unstructured-IO/unstructured)
- **Popularity:** 15,812 GitHub stars · licence on record: Apache-2.0

### wtpsplit (SaT and WtP)

**neural-model** · by Benjamin Minixhofer et al. · SaT 1-12 layers (about 70M-280M) params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2023 · active

- **What it does:** Segment any Text: small multilingual models (85 languages) that split text into sentences or, with a flag, paragraphs; length-constrained splitting and LoRA adapters for styles like legal text, tweets and code-switching; ONNX for CPU.
- **Good at:** The best-documented neural sentence and paragraph segmenter, robust to missing punctuation; good before embedding noisy ASR text.
- **Weak at:** Relies on capitalisation in cased scripts; gives segments, not topic-aware chunks; mobile porting has been awkward.
- **What people say:** A maintainer confirms the models rely on casing and that training with case corruption from an existing checkpoint would take under a TPU-day; an older issue shows a user struggling to run the ONNX model on Android.
- **Links:** [Hugging Face](https://huggingface.co/segment-any-text/sat-3l-sm) · [Repo](https://github.com/segment-any-text/wtpsplit)
- **Discussion:** [1](https://github.com/segment-any-text/wtpsplit/issues/101) · [2](https://github.com/segment-any-text/wtpsplit/issues/26)
- **Popularity:** 1,386 GitHub stars · 14 Hugging Face likes · 514,552 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43673879) · [2](https://news.ycombinator.com/item?id=43671297) · [3](https://github.com/segment-any-text/wtpsplit/issues/130)

### LangChain SemanticChunker

**library** · by LangChain · n/a (needs an embedder) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2024-01 · stale

- **What it does:** Embeds groups of sentences, measures distance between neighbours and splits where distance exceeds a percentile, standard-deviation or interquartile threshold (the Kamradt method).
- **Good at:** Easiest 'semantic' chunker inside a LangChain pipeline with any local embedder.
- **Weak at:** Lives in langchain-experimental, whose repo is marked archived and no longer maintained; one blog argues it over-merges; costs an embedding per sentence group.
- **What people say:** A comparison article claims it merges adjacent windows too eagerly; the repository itself now carries a 'no longer maintained' notice.
- **Links:** [Repo](https://github.com/langchain-ai/langchain-experimental)
- **Discussion:** [1](https://medium.com/@Chirag_writes/chonkie-rethinking-document-chunking-part-i-3a12cc1991b7)
- **Popularity:** 103 GitHub stars · licence on record: MIT

### pySBD

**classical-method** · by Nipun Sadvilkar · needs about 50 MB of memory (estimate) · runs on cpu, phone · licence: MIT · released 2020 · stale

- **What it does:** Rule-based sentence boundary disambiguation that works out of the box across several languages.
- **Good at:** Fast, no-model sentence splitting that handles abbreviations and edge cases.
- **Weak at:** No updates since Aug 2024; rule coverage uneven by language.
- **Research note (no link, unverified):** No recent discussion found.
- **Links:** [Repo](https://github.com/nipunsadvilkar/pySBD)
- **Popularity:** 943 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/nipunsadvilkar/pySBD/pull/70) · [2](https://github.com/nipunsadvilkar/pySBD/issues/39) · [3](https://github.com/nipunsadvilkar/pySBD/issues/76)

## Where to watch

- github.com/chonkie-inc/chonkie
- github.com/segment-any-text/wtpsplit
- arXiv papers on chunking evaluation (for example 'Is Semantic Chunking Worth the Computational Cost?')
- r/Rag and r/LocalLLaMA chunking threads
- Docling, Unstructured and semchunk releases
