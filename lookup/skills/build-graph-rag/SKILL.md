---
name: build-graph-rag
description: Decide whether a knowledge graph helps retrieval over plain RAG, then build one, covering schema-derived versus LLM-extracted graphs, entity resolution, community summaries and hybrid retrieval with graph expansion. Use when a corpus has many linked entities or relations, when questions span several documents, or when a graph-based retrieval design needs review.
license: CC-BY-4.0
---

# Build a graph RAG system

The goal is to find out whether the questions need relations between passages, and if they do, to build the smallest
graph that supplies them. The graph is an addition to a working retrieval system, not a replacement: retrieval starts
from ordinary hybrid search and then follows edges. Build the plain system first with [[skill:build-local-rag]], then
add the graph and measure the difference on the same questions. For the answer model and its memory, see
[[skill:choose-local-model]] and [[skill:size-hardware-and-memory]].

## 1. Decide whether a graph helps

1. Plain retrieval answers questions whose answer sits in one passage. A graph helps when the answer needs a chain
   across passages or documents: which systems depend on a given component, every item from one supplier, what changed
   after a given event.
2. Test before building. Write 30 to 50 questions and label each by the number of linked passages it needs: one, two,
   or more. If few questions need two or more, stay with hybrid retrieval. Before counting relations, profile the
   corpus fields with [[skill:explore-and-profile-data]].
3. Count the cost. An extracted graph needs a model call for every chunk, and each extraction error becomes an edge that
   every later query can follow.

## 2. Choose where the graph comes from

1. **Schema-derived**: nodes and edges come from fields the data already holds, such as category, owner, date or
   supplier. No model guesses them, so the graph is exact and reproducible, but it holds only the relations the schema
   encodes. The lookup server in this repository is an example: its edges link each entry to others in its category and
   to others by the same maker, and they come straight from the catalog fields. The `related_models(` tool returns one
   entry with those neighbours, and `model_lineage(` returns its base-model and fine-tune links. Together they are a
   quick way to inspect what a schema-derived edge connects.
2. **LLM-extracted**: a model reads text and returns entities and relations. The tasks are described under
   [[category:Named-entity and relation extraction]], [[category:Schema-driven structured information extraction]] and
   [[category:Entity linking and knowledge-graph triple extraction]]. This captures relations no schema holds, but every
   output needs validation.
3. **Hybrid**: schema fields for the stable structure, extraction for the free-text relations. Keep the two kinds of edge
   distinguishable in the store.
4. Whichever source is used, store on each edge its origin (schema or extraction name and version) and the identifier of
   the passage it came from. A user must be able to check any edge against its passage.

## 3. Write the schema before any extraction

1. List the node types, the edge types, and which node types each edge type may join. Keep the list in one file under
   version control.
2. Keep the list short. A graph with many edge types is hard to validate and hard to explain to a user.
3. Make the extraction prompt and the parser use the same list. Reject any edge whose type is not in the list instead of
   storing it as free text.

## 4. Resolve entities

1. The same thing appears under many names. Merge in three steps: exact rules first (normalised names, identifiers,
   known aliases), then fuzzy matching with [[category:Fuzzy string matching and text clean-up utilities]], then a
   probabilistic or human decision for ambiguous pairs. [[category:Record linkage and entity resolution (Splink, dedupe, recordlinkage)]]
   describes the probabilistic step.
2. Measure precision on a sample. Label 50 pairs that were merged and 50 near-pairs that were kept apart. A wrong merge
   joins unrelated facts and is worse than a missed merge, so set the threshold by the merged pairs.
3. Keep the alias table as data. A wrong merge should be fixable by editing the table and rebuilding, not by changing
   code.

## 5. Build the graph and check its shape

1. Store nodes, edges and their source identifiers in a plain store, for example a single-file SQLite database or a
   property-graph store chosen from [[category:Classic graph algorithms and community detection (NetworkX, igraph, rustworkx, Leiden)]]
   for analysis.
2. Check the shape before using it: nodes with no edges, edges with no source passage, and hubs. A hub is a node with
   very many neighbours, such as a generic company or a common product type; expansion through a hub pulls in
   everything, so cap or down-weight it.
3. Spot-check 30 random edges against their passages and record how many are supported, as counts.

## 6. Summarise communities for broad questions

1. Group the nodes into communities with a community-detection method. Leiden is a published method with several
   implementations; see [[entry:Leiden algorithm]].
2. Write one summary per community from its member facts and their source passages. Summaries answer broad questions,
   such as the main themes of a corpus, that no single passage holds.
3. Store which facts and passages each summary used. Regenerate a summary when its membership changes, and retire the
   old one.
4. The approach that popularised this pattern extracts entities, groups them and summarises each group. Libraries that
   implement variants of it are listed under
   [[category:Graph RAG and RAG pipeline libraries (LightRAG, Microsoft GraphRAG, nano-graphrag, HippoRAG, txtai)]].
   Read the official documentation of any library before adopting it, and confirm its licence on its page. The original
   paper describes the method: https://arxiv.org/abs/2404.16130

## 7. Retrieve with graph expansion

1. Run hybrid search, lexical and vector, to find seed passages and seed nodes.
2. Follow edges from the seed nodes to neighbours within one or two hops. Restrict the edge types to those the question
   needs.
3. Score the neighbours. Combine each neighbour's distance from the seeds with the seed's own score, so that expansion
   adds context without pushing the direct hits out of the top results.
4. Cap the total number of candidates. Expansion grows quickly through hubs.
5. Rerank the candidates with a model from [[category:Rerankers]], then return both the passages and the edges that led
   to them, so that the answer can cite both.
6. For broad questions, retrieve community summaries first, then open the member passages of the best summaries.
7. Some agent-memory frameworks store graphs and retrieve through them. Read their official pages before relying on
   them; [[category:Agent memory and context-engineering frameworks (Letta, mem0, Zep Graphiti, Cognee, LangMem, A-MEM)]]
   lists them.

## 8. Generate and cite

1. Give the model the passages with identifiers and the edges used, with the same numbered-citation rule as
   [[skill:build-local-rag]].
2. Tell the model that edges are hints about where to look and that only passages count as evidence.
3. Check each claim against its cited passage with a grounding model from
   [[category:Hallucination and grounding checks]].

## 9. Evaluate against plain retrieval

1. Use the same held-out questions for the plain system and the graph system. Label each question by the number of
   passages it needs, and report results for each group separately. Graph expansion often helps the multi-passage group
   and can add noise to single-passage questions, so an overall figure can hide the effect.
2. Measure, as counts: whether the passage that answers each question is in the results; whether each answer is correct
   and cited; and how many expanded results were relevant.
3. Check the first result and the top results together. Expansion that concentrates on a few communities makes every
   result that follows depend on one choice; when that choice is wrong, the whole list suffers. Count how many of the
   top ten results come from the same community, and check each of them.
4. Judge answers with care. If a model judges them, validate it against hand labels first; see
   [[guide:building-and-orchestrating-agents.md#llm-as-judge-pitfalls]].
5. Diff the graph between versions. A new extraction prompt or merge rule changes edges, and the change must be seen
   before the evaluation is trusted. Compare edge counts by type, and list a sample of the changed edges with their
   passages.

## 10. Operate

1. Rebuild the graph from source when extraction, schema or merge rules change. Incremental updates are safe only when
   the merge state is shown to be unchanged.
2. Log, for every answer, which edges and summaries were used.
3. Keep the schema file, the alias table and the extraction prompt under version control with the code that reads them.

## Common mistakes

- Building a graph before measuring that the questions need relations.
- Extraction errors that become permanent edges. Every edge needs a source passage.
- Entity merges that join unrelated things, especially common names and short acronyms.
- Hub nodes that pull the whole corpus into every expansion.
- Community summaries written from the graph alone. They then repeat extraction errors with more confidence; write them
  from the passages.
- Unstable extraction, where the same passage gives different edges on each run. Fix the seed and the output format.
- Small local models producing malformed output. Constrain the output format with the methods in
  [[category:Structured output, constrained decoding and samplers (Outlines, XGrammar, llama.cpp GBNF, antislop sampler, DRY/XTC)]].
- Relation edges that look authoritative in a user interface. Show their origin and passage.
- Ranking by edges without saying so. The lookup server's neighbour view uses category and maker edges, and its lineage
  view uses base-model and fine-tune links; say which edge type drives any ranking you build.

## Answer

Report the decision first: whether the questions needed relations, with the labelled counts behind it. Then give the
graph design: the source of each edge type, the schema, the entity-resolution rule with its sample precision as counts,
the community method, and the expansion rule with its caps. Give the comparison with plain retrieval on the same held-out
questions, split by question group, with counts. State what was checked (the schema, the graph shape, the spot-checked
edges) and what was not (extraction quality at scale, the licence of any library, the behaviour on the user's full
corpus). Say where the catalog does not cover the need, and give the cheapest next test: thirty multi-passage questions
answered by hand from the graph alone.

Lay out the report with [[skill:present-findings-and-reports]], and work through
[references/checklist.md](references/checklist.md) before reporting.
