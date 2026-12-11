# Design decisions

| Decision | Why | Trade-off |
|---|---|---|
| Batch API, one batch a day | Half price, and nothing needs an answer now | Results arrive a day later |
| Free sources and a local embedding model before any paid call | Spend only on judging and writing | Comment search by name returns noise for common words |
| Small model triages, mid model writes | Triage is classification; writing needs care | Two prices to maintain |
| Text is published only when it cites a link the model was given | Cheap guard against invented feedback | Proves provenance of the link, not support for the claim |
| State goes straight to `main`, content through a pull request | A held pull request must not lose a paid batch | `main` receives bot commits |
| Held content is not retried automatically | A human should look first | If left open, later runs may pay for the same entries again |
| A decision model judges the writer | A different kind of model, cheap enough to score every statement | Hosted and closed; misses real errors |
| Copied commands are held too | "Copied word for word" is not "works": many docs are stale | Entries carry no install line |
| Written guides are published only after a spot check passes | The judge alone missed 5 of 11 seriously wrong entries | Most of a paid batch is currently unused |
| No benchmark numbers | They go stale and mislead out of context | Less comparable |
| Obsolete entries are removed only by a human-reviewed change, with code checks on each removal | The bot gate blocks all removals, and an old model is still useful to readers who look for it by name | Each removal needs a newer successor in the same category; the list is in [removed-entries.md](removed-entries.md) |

## What went wrong

- **A crash could look like success.** The agent was piped into `tee` without `pipefail`. The workflow now runs under `bash` with `pipefail`.
- **A rejected push could lose a paid batch.** State is now pushed first, with rebase and retry.
- **The bot wrote straight to `main` unchecked.** Replaced by the validation gate and pull requests.
- **A backfill was launched with 297 agents at once.** It was stopped after 89. The work was valid, but nobody had seen the size before launch. Backfills now run in steps of about 10 agents, and the count is stated first.
- **A secret broke publishing.** GitHub drops a job output that contains a secret's text. A commit id happened to, and the publish job was skipped without an alert. The paid batch was recovered from the run's saved files; the id is now passed in a form that cannot be dropped, and a missing one fails loudly.
- **A compiled cache file was committed.** There was no `.gitignore`.
- **A full batch was sent before the planned repeat check.** The check then failed. Nothing wrong was published, because collecting and publishing are separate steps and a release gate now enforces it in code.
- **A small model was asked for long free-form guides.** It overreached despite written rules. Rules in a prompt are requests; only checks in code are guarantees.
- **Older copies of an entry could shadow newer ones**, because results were merged by file name. Writing a batch now removes older copies.

## Lookup

| Decision | Why | Trade-off |
|---|---|---|
| Build the graph from fields, with no language model | The data is already structured; free and repeatable | No relationships beyond what the data records |
| One SQLite file, built locally | Portable, no service to run, nothing large committed daily | First build with embeddings takes a few minutes |
| Publish the retrieval test, including the loss | A claim about a graph should be measured | The test is small and written by the builder |
| Serve the guides and workflow skills from the same index, and link skills to the catalog with `[[...]]` markers checked in code | An agent goes from a step to the right category or section in one call; a marker that points nowhere fails CI | Skills were drafted by AI agents: the checker guarantees links and format, not that the advice is right |
| Test search on 3,000 "silver" questions taken from each category's unindexed `uses` field | 30 hand-written questions hid that the graph's category boost was too strong | The silver phrasing favours keyword search; neither test set is neutral |
| Sort licences into six kinds by pattern, and keep lineage only from model-card base-model fields | Planning tools (`check_licences`, `fit_stack`, `model_lineage`) need a kind, not free text | A pattern can misread an unusual licence: every answer says to confirm on the official page |
| Encode whole jobs (diagnose, troubleshoot, present) as playbooks of steps that name categories, and fill each step from the catalog at query time | The right tools depend on the data and the question; a fixed list goes stale, a list of categories does not | The order of steps is common practice from cited sources, not a measured result |
| Count a guide's mention of a category or entry only for distinctive names | Matching every short name linked guides to "static" or "legacy" by chance | Fewer `mentions` edges (about 100) |
| Keep graph search without PageRank or a cross-encoder reranker | Both were measured: each lowered the first-hit rate on the gold questions, and the reranker adds seconds per query on CPU | Both found a right category in the top five slightly more often on silver questions ([RESULTS.md](../lookup/RESULTS.md)) |
