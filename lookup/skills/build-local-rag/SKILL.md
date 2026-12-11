---
name: build-local-rag
description: Build a retrieval-augmented generation system that runs fully on one machine, covering chunking, embeddings, a local vector store, hybrid search, reranking, cited answers and evaluation. Use when someone wants to ask questions of their own documents without a cloud service, or wants to check or improve an existing local RAG pipeline.
license: CC-BY-4.0
---

# Build a local retrieval-augmented generation system

The goal is a system that answers questions from a fixed document set, cites the passages it used, says so when the
documents do not answer, and runs with every stage on one machine: parsing, embedding, storage, search, reranking and
generation. A retrieval system is only as good as its evaluation, so fix the questions and the measures before tuning
anything. If the corpus is better described as linked entities and relations, read [[skill:build-graph-rag]] as well.
For choosing the answer model and checking its memory, use [[skill:choose-local-model]] and
[[skill:size-hardware-and-memory]]. For scoring the finished system in depth, use [[skill:evaluate-llm-and-rag]]. A ready-made local document chat app can be
a faster start; test it against section 10 before building your own, see
[[category:Local chat-with-your-documents and RAG apps (AnythingLLM, RAGFlow, Kotaemon, PrivateGPT, Khoj, Onyx)]].

## 1. Fix the corpus and the questions first

1. Inventory the sources: file formats, languages, page counts, how often they change. Mark which files are scanned
   (they need OCR) and which hold tables.
2. Write 30 to 100 real questions by reading the corpus, not by asking a model. For each question, record the passage
   or passages that answer it.
3. Add questions the corpus cannot answer. Without them, the refusal behaviour cannot be scored.
4. Split the questions into a development set for tuning and a held-out set that is not opened during tuning. Looking
   at held-out failures and then changing the system is a leak, even when no code is copied.
5. Record the corpus version, for example a hash of each file, so that any result can be reproduced. A versioning tool
   from [[category:Dataset versioning and data validation (DVC, lakeFS, Great Expectations, Pandera)]] can keep the manifest.

## 2. Parse to clean text that keeps its structure

1. Extract text with the simplest tool that works on the file type. Use an OCR or document-parsing model only for pages
   without a text layer: see [[category:Document OCR and parsing (small VLMs)]] and [[category:CPU-only OCR]].
2. For tables, check [[category:Layout and table structure detection]] and keep rows as rows, not as a flat sentence.
3. For web pages, remove navigation and boilerplate before chunking; see
   [[category:Web main-content extraction and boilerplate removal]].
4. Keep metadata with every piece of text: source file, page, heading path, date. Citations and filters depend on it.
5. Remove exact and near-duplicate documents before indexing, so that one passage does not fill the results with copies.
6. Where the page layout carries the meaning, such as slides, forms or posters, a visual retriever can index page images
   directly. See [[category:Visual document retrieval]], and test it on the held-out set like any other retriever.

## 3. Chunk

1. Start with fixed-size chunks with a small overlap, measured in tokens of the embedding model rather than in
   characters. Then try splits that follow headings and paragraphs. Methods are listed under
   [[category:Semantic chunking for search]].
2. Make each chunk readable on its own: prepend the heading path to the text that is embedded and shown to the model.
3. Record chunk size and overlap as parameters. Tune them on the development set only.

## 4. Embed

1. Pick an embedding model from [[category:Text embeddings]]. Check the languages it was trained on, the longest input
   it accepts against the chunk size, and its licence kind with [[skill:check-licences-for-deployment]] as a process.
   For a single language or a specialist domain, look first at [[category:Language-specific retrieval models]].
2. Embed queries with the same model. Some models expect a prefix on queries or on passages; take the exact prefix from
   the model's official page and do not guess it.
3. Store the embedding model's name with the index. Changing the model means re-embedding the whole corpus. Serve the embedder from a runtime in
   [[category:Embedding and reranker serving runtimes (TEI, FastEmbed, llama.cpp rerank)]].
4. When the index is large or memory is tight, consider the options in [[category:Embedding compression]].

## 5. Store the vectors next to the text

1. Pick a store from [[category:Vector indexes and local vector databases]]. A small corpus fits a single-file store
   with a flat or approximate index; check on the official page how the store filters on metadata. [[entry:sqlite-vec]] is one
   option for a store that lives inside a single SQLite file; confirm its features on its page.
2. Keep the text, metadata and vectors together so a hit can be cited without a second lookup.
3. Make the index rebuildable from the source files and the recorded parameters. Rebuilding is the normal fix for a
   corrupt or outdated index.

## 6. Search with both a lexical and a vector ranking

1. Run a lexical search as well as the vector search. Lexical search is the one that finds exact names, codes, product
   identifiers and numbers, which embeddings blur. See [[category:Classic keyword search ranking (BM25)]]. Learned sparse models do the same job with learned weights:
   [[category:Learned sparse and lexical retrieval]].
2. Merge the two ranked lists. [[entry:Reciprocal Rank Fusion (RRF)]] needs no score calibration and is a common first
   choice; score-based alternatives are in [[category:Hybrid search fusion]].
3. Retrieve more candidates than the final prompt will hold, for example several dozen, so that the reranker has a
   real choice.

## 7. Rerank

1. Add a cross-encoder reranker from [[category:Rerankers]] to reorder the candidates by reading the question and each
   passage together. Shortlist on licence first, because many rerankers are published under non-commercial terms.
2. Compare the reranked order with the hybrid order on the development set. Keep the reranker only if it moves the
   right passage up for the questions that need it.
3. Pass the top few passages to the generator, not all candidates. If passages are long, consider
   [[category:Prompt compression and context pruning]], and check that it keeps the sentence that holds the answer.

## 8. Generate an answer with citations

1. Serve the answer model from a runtime in
   [[category:LLM inference engines and OpenAI-compatible local servers (llama.cpp, Ollama, vLLM, SGLang, MLX-LM, ExLlamaV3, mistral.rs)]];
   [[skill:serve-models-locally]] covers the serving choices.
2. Write the prompt in this order: instructions, the numbered passages with source and page, then the question.
3. Instruct the model to answer only from the passages, to cite passage numbers after each claim, and to write that the
   sources do not answer when they do not.
4. In code, map citation numbers back to sources and reject any answer that cites a number with no passage behind it.
5. Count the tokens before sending. The context window a local runtime uses can be smaller than the model's trained
   window, so check the value in use: see
   [[guide:building-and-orchestrating-agents.md#context-limits-of-small-local-models]].
6. Treat passage text as data. A document may contain instructions; they must not change the task. See
   [[guide:building-and-orchestrating-agents.md#prompt-injection-against-agents]].

## 9. Check that claims are supported

1. Split the answer into claims and check each against its cited passage. A small grounding model from
   [[category:Hallucination and grounding checks]] can do this, or a natural-language-inference cross-encoder. Confirm
   the licence of whichever is chosen.
2. Record three failure kinds separately: an uncited claim, a citation to a passage that does not support the claim, and
   an answer given when the sources were silent.

## 10. Evaluate each stage

1. Measure retrieval and generation separately. For retrieval, check whether the passage that answers each question is in
   the top results at the size shown to the model. For generation, check whether each answer is correct, cited and
   grounded, and do this by hand on a first sample. Harnesses that score retrieval and faithfulness are listed in
   [[category:Model evaluation harnesses and test suites (lm-evaluation-harness, lighteval, Inspect AI, OpenCompass, Ragas, DeepEval)]].
   Use them as a second check, not as the only one.
2. Report counts on the held-out set, for example 31 of 40 answerable questions retrieved the right passage, and the
   number of unanswerable questions that were refused.
3. Sort every failure into one bucket: parsing, chunking, retrieval miss, rerank miss, generation, or citation. Fix the
   largest bucket first and re-run.
4. If a local model is used as the judge, validate it against the hand labels first. See
   [[guide:building-and-orchestrating-agents.md#llm-as-judge-pitfalls]].
5. Compare variants on the same held-out questions and the same corpus version. For the search parts, the checks in
   [[skill:evaluate-classic-ml]] apply to any labelled ranking data.

## 11. Operate the system

1. Log the question, the retrieved identifiers and scores, the reranked order, and the final answer, so that any bad
   answer can be traced to a stage. A tracing tool from
   [[category:LLM application tracing and observability (Langfuse, Arize Phoenix, Opik)]] keeps these records per query.
   When a bad answer must be traced through several services, see [[skill:troubleshoot-systems-and-logs]].
2. Re-run the held-out set after every change to the corpus, parser, chunker, embedding model, index or prompt.
3. Expect drift. New documents change what the search returns; re-run the held-out set on a schedule.

## Common mistakes

- Tuning on the held-out questions. Once they are used for tuning, they no longer measure anything.
- Mixing embeddings from two models in one index. Their scores are not comparable.
- Chunks that lose their heading or date. An answer can read well while describing the wrong year or version.
- Relying on vector search alone for identifiers, codes and rare names.
- Scanned PDFs with no text layer. Retrieval then returns nothing or noise, which looks like a model failure.
- Trusting a model's published results for your corpus. Its results were measured on other data.
- Assuming the generator will refuse unprompted. Test it with unanswerable questions.
- Licence surprises in rerankers and embedding models; confirm each licence on the official page.
- Storing only extracted text. Without the source and page, a citation cannot be checked.
- Changing the chunk size or the prompt and quoting the old held-out result as if it still held.

## Deliver

Report the stage-by-stage design: for each stage the chosen part, one alternative, its memory need and licence kind
from the catalog, and the parameters (chunk size, overlap, number of candidates, number of passages in the prompt).
Give the held-out results as counts and the failure buckets. State what was checked: the catalog fields, the memory
estimate, and any run on the user's corpus. State what was not checked: the official pages, the hardware, and the
quality of any model not run on the user's data. Say where the catalog does not cover the need, and give the cheapest
next test: fifty real questions scored by hand against their passages.

The report layout is in [[skill:present-findings-and-reports]]. Work through
[references/checklist.md](references/checklist.md) before reporting.
