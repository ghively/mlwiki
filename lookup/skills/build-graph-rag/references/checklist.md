# Done-when checklist: build a graph RAG system

## Decide

- [ ] Thirty to fifty questions are labelled by the number of linked passages each needs.
- [ ] The counts show that enough questions need two or more passages to justify a graph.
- [ ] The cost of extraction, per chunk, is estimated before any build starts.

## Schema and edges

- [ ] Node types and edge types are listed in one file under version control.
- [ ] Each edge type states which node types it may join.
- [ ] Every edge stores its origin and the identifier of its source passage.
- [ ] The extraction parser rejects any edge type that is not in the schema.

## Entities

- [ ] Merges follow three steps: exact rules, fuzzy matching, then a decision for ambiguous pairs.
- [ ] Fifty merged pairs and fifty kept-apart near-pairs were labelled, and the precision is recorded as counts.
- [ ] The alias table is data, and a bad merge is fixed by editing it.

## Graph shape

- [ ] Nodes with no edges, edges with no passage and the largest hubs are listed.
- [ ] Expansion through hubs is capped or down-weighted.
- [ ] Thirty random edges were checked against their passages, with the supported count recorded.

## Retrieval and evaluation

- [ ] Expansion has a cap on candidates, and the edge types it follows are restricted.
- [ ] The graph and plain systems answer the same held-out questions, reported by question group.
- [ ] The graph diff between versions was reviewed before the evaluation was trusted.
- [ ] The share of top results that come from one community was counted.

## Operation

- [ ] The graph can be rebuilt from source, and each answer logs the edges and summaries it used.
- [ ] The schema, the alias table and the extraction prompt are under version control together.
