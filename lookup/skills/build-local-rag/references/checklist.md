# Done-when checklist: build a local RAG system

## Corpus and questions

- [ ] The sources are inventoried by format, language, page count and update rate. Scanned and table-heavy files are marked.
- [ ] 30 to 100 questions were written from the corpus, each with the passage or passages that answer it.
- [ ] Questions the corpus cannot answer are included.
- [ ] The questions are split into a development set and a held-out set, and the held-out set was not opened during tuning.
- [ ] The corpus version is recorded, for example as a hash of each file.

## Parsing and chunking

- [ ] Text layers are used where present, and OCR runs only on pages without one.
- [ ] Tables keep their rows, and web boilerplate is removed before chunking.
- [ ] Each chunk keeps its source, page, heading path and date, and the heading path is part of the embedded text.
- [ ] Exact and near-duplicate documents are removed before indexing.
- [ ] Chunk size and overlap are recorded as parameters.

## Embedding, storage and search

- [ ] The embedding model's name is stored with the index. Queries use the same model, with the prefix from its official page.
- [ ] The index can be rebuilt from the source files and the recorded parameters.
- [ ] A lexical ranking runs alongside the vector ranking, and the two lists are merged.
- [ ] The number of candidates is larger than the number of passages sent to the model.

## Generation and grounding

- [ ] The prompt holds the instructions, then numbered passages with source and page, then the question.
- [ ] Citation numbers are mapped back to sources in code, and a citation with no passage behind it is rejected.
- [ ] The answer model was tested with unanswerable questions and refused them.
- [ ] Each claim was checked against its cited passage, and the three failure kinds are counted separately.

## Evaluation and operation

- [ ] Retrieval and generation were measured separately on the held-out set, and the counts are reported.
- [ ] Each failure is sorted into one bucket: parsing, chunking, retrieval, rerank, generation or citation.
- [ ] Every query logs the retrieved identifiers, the scores, the reranked order and the final answer.
- [ ] The held-out set is re-run after any change to the corpus, parser, chunker, embedding model, index or prompt.
