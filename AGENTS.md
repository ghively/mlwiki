# Working in mlwiki (for AI agents and contributors)

This file is the operating manual for anyone, human or agent, who works in this repository.
`CLAUDE.md` points here. Read it fully before changing anything.

## What this repo is

**The Small Specialist Model Encyclopedia**: every kind of small AI model and classic ML method
that runs locally. A GitHub Actions agent is scheduled to extend it once a day (it is waiting for its two secrets and has not
completed a run here yet), and a maintainer can also start a run by hand.

### Scope rules (apply to every entry)

- **Local only.** The model or method must run on one machine. Footprint is at most **28 GB**,
  and a common quantization counts. There are two tiers: **≤16 GB** (core) and the
  **32 GB class** (16–28 GB, which fits a 32 GB unified-memory machine or a 24 GB GPU).
  The build drops anything larger.
- **Open only.** No cloud, closed or API-only models.
- **No benchmark numbers, leaderboard ranks or scores.** Describe capability in plain words and
  report what practitioners say.
- **Traditional ML and non-neural methods belong here too.** That includes statistics,
  classic computer vision, signal processing, search and solvers.
- **Never invent facts or URLs.** Use only links that were actually opened or returned by an API
  or a search. When something is unknown, write `null` or "unknown".
- **Nothing personal.** No names of maintainers' machines, hostnames, IPs, local paths, private
  notes or "my setup" remarks. Entries are generic and public-safe. Before every commit, grep the
  diff for personal references.

## Layout and data flow

```
research/chunks.json        original category groups (slug, family, categories)
research/raw/*.json         SOURCE OF TRUTH: one JSON file per research pass (format: research/README.md)
  <chunk>.json              first pass + hunt per group
  new-*.json                categories added by the gap hunt
  band32-*.json             16-28 GB pass, one file per family
  daily-YYYY-MM.json        new models added by the daily agent (family stored per category)
tools/build_pages.py        merges research/raw -> encyclopedia/ + data/catalog.json (stdlib only)
encyclopedia/               GENERATED pages: never edit by hand
data/catalog.json           GENERATED merged catalog (the agent also reads it)
agent/daily.py              the daily research agent
agent/buildout.py           detailed entry guides, caught up by CI runs started by hand
agent/judge.py              decision model that fact-checks the guides
agent/safety.py             sanitising, and the release gate for build-outs
agent/signals.py            popularity figures from GitHub and Hugging Face
agent/quotes.py             discussion links and quotes that name an entry
agent/localsearch.py        search used to find those discussions
agent/seed.py               adds a missing topic from a hand-picked list (research/seeds/)
tools/validate.py           the gate a change must pass
tools/publish.sh            the publish step of the workflows
tools/excerpts.py           picks sentences to quote from project pages
tools/links.py              reads declared model family links
lookup/                     search index, MCP server, retrieval test, and skills/ (workflow skills it serves)
research/excerpts.json      sentences quoted word for word from projects' pages (tools/excerpts.py; released fields in agent/safety.py)
research/family.json        model family links declared on Hugging Face (tools/links.py, free; rebuild pages after)
research/buildout/          published part of the guides
research/held/              the writer's full output (not committed)
agent/state.json            agent state: budget start date, share-of-budget ledger, pending batch (committed)
agent/requirements.txt      anthropic, fastembed, numpy
.github/workflows/daily-research.yml   runs the agent, rebuilds, commits
```

**To change content, edit `research/raw/*.json` and then run `python3 tools/build_pages.py`**
from the repo root. Commit the source and the generated output together.

### How the build merges

- Files load alphabetically, except that `band32-*` and `daily-*` load last, so they never
  reorder the families.
- A category's family comes from `category.family`, then the file's `family`, then
  `research/chunks.json`.
- Duplicate entries within a category are merged by a normalized name key: the first value wins,
  and later files only fill empty fields. To change an existing value, edit it in the file where
  it first appears.
- Entries with `footprint_gb > 28` are dropped. A tier is assigned from `footprint_gb`.

## The daily agent (`agent/daily.py`)

Publishing, validation and the job split are described in [docs/architecture.md](docs/architecture.md); threats in [SECURITY.md](SECURITY.md).

It runs through `daily-research.yml` (08:17 UTC each day, or started by hand; to pause it, remove the schedule line in the workflow).
Without the `ANTHROPIC_API_KEY` and `BUDGET_USD` secrets the run is skipped.
Each run does four steps:

1. **collect**: if `state.json.pending` holds a batch that has ended, it reads the results,
   applies them, and books the real cost from the reported token usage including web searches.
   If the batch is still running, the run stops and does not stack a second batch.
2. **sweep** (free): it finds trending Hugging Face models from the last 7 days with at least
   10 likes and at most 30B parameters that are not already in the catalog. It then picks the
   top 5 candidate categories with **bge-small-en-v1.5 via fastembed** on the runner's CPU.
3. **gather** (free): for entries that have no `community_links` and no `voices_checked`, it
   pulls comments from the Hacker News Algolia API and GitHub issues. Core-tier, active neural
   models go first.
4. **submit**: it sends one **Message Batch** (50% off), sized to fit today's budget:
   - `n*` requests: Haiku 5.5 judges each new model and drafts its entry, with structured JSON
     output. Accepted entries go to `daily-YYYY-MM.json`.
   - `v*` requests: Sonnet 5.5 writes `people_say` from the gathered comments. Links are kept
     only if they were among the supplied URLs.
   - `w*` requests: off unless `WEB_SEARCH=1`. Then Sonnet 5.5 with `web_search` (max 2 uses)
     handles entries that had no free comments, as long as budget remains. Links are kept only if
     they came back in the search results.
   - Every entry that was looked at gets a `voices_checked` date, so it is not retried every day.

### Budget

- There is a fixed budget. The amount is private: it is the `BUDGET_USD` repository secret, and
  the repo and logs only ever show shares of it. Never write the figure into a file, log or commit.
- The daily run spreads what is left evenly over the days left in `BUDGET_DAYS`, and never submits
  more than today's share, or a tenth of the whole budget, whichever is less. Cost estimates are padded. The build-out (`agent/buildout.py`) and
  `agent/seed.py` only check a batch against what is left of the whole budget.
- The models are set by the `VOICE_MODEL` and `TRIAGE_MODEL` environment variables, and the
  batch prices by the `PRICE` table.
- When a model or price changes, update `PRICE` with the batch rate, which is half the list price.
- There is no time-of-day discount. Batching is the cheap path. Never switch to synchronous calls
  for bulk work.

### What you can and cannot do without secrets

The workflows use three repository secrets: `ANTHROPIC_API_KEY`, `BUDGET_USD` and the optional
`OPENROUTER_API_KEY`, which the build-out workflow uses to run the judge when it is set. Forks and pull requests never receive secrets. The workflow also runs only on the
upstream repository.

You can do all of this without any secret:

- `python3 tools/build_pages.py` rebuilds everything.
- `pip install -r agent/requirements.txt && python agent/daily.py --dry-run` runs the sweep, the
  category matching and the gathering. It builds the full batch and prints its size and estimated
  cost, but sends nothing and does not read the key. Set `GITHUB_TOKEN` (any token, including the
  one Actions provides) to include GitHub issues. Without it, those are skipped. Without
  `BUDGET_USD` the cost is shown as a share of a placeholder budget. It needs network access.
- `--max-voices N` and `--max-new N` limit the work for quick tests.
- Edit research JSON, prompts, the schema or the build, then open a pull request.

Only a maintainer can do these:

- trigger a real run: Actions, then "Daily research", then "Run workflow". This spends money.
- change the secret
- reset the budget by editing `state.json` (`started`, `spent_share`)

**Never hand-edit `state.json.pending`** while a batch is in flight. Doing so loses that batch's
results and cost record.

### Improving the agent: guidelines

- Keep free work, meaning public APIs and local models, in front of paid work. Every paid request
  should be work only a language model can do.
- Prefer one batch per day. Keep the prompts short and the system prompts stable, since the
  system prompt is cached.
- Validate model output in code. Use structured output schemas, and keep only URLs the model was
  given or that search returned.
- Always test with `--dry-run` first and report the printed estimate in your pull request.
- If you add a data source, it must be free, legal to call from CI and not need a personal
  account. Reddit's JSON API blocks unauthenticated datacenter requests, which is why it is not
  used.

## Checklist before every commit

1. `python3 tools/build_pages.py` ran with no errors, and the counts it printed look right.
   `python3 -m unittest discover -s tests` passes.
2. No benchmark numbers were added.
3. Every footprint is ≤28 GB, or `null`.
4. The privacy grep of the diff is clean: no personal names, hosts, IPs, local paths or secrets.
5. The generated files are committed together with the source change.
6. If you changed `lookup/skills/`, `python3 tools/check_skills.py --links` passes.
