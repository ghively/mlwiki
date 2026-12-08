# Orchestration

Scripts for Claude Code's workflow tool, which runs many agents under deterministic control flow. They are kept as a historical record of how the first catalog was built, and are not part of the daily job or the CI lint. File paths are passed in as `args`. Scope has since widened: the first pass used a 16 GB limit, and `band-32gb.js` added the 32 GB class.

| Script | Shape |
|---|---|
| `deep-research.js` | For each group of categories: research, then an independent hunt for misses. Then a completeness critic proposes new categories, which are researched too. `args`: `out`, `date`, `chunks`. |
| `band-32gb.js` | One agent per family looking only for 16 to 28 GB models. |
| `voices-backfill.js` | Small-model agents write community feedback. `args`: `dir`, `freeChunks`, `webChunks`, `start`, `maxAgents` (default 10). |
| `voices_gather.py`, `voices_merge.py` | Free comment collection before, and link-checked merging after. Both take the working folder as their argument. |
