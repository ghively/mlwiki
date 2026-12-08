# Architecture

## Data flow

`research/raw/*.json` is the source of truth. `tools/build_pages.py` merges it into `encyclopedia/` and `data/catalog.json`. Generated pages are never edited by hand, and CI fails if they drift.

## The daily run (`.github/workflows/daily-research.yml`)

| Job | Can | Cannot |
|---|---|---|
| research | call Claude, install hash-pinned packages, read the web | write to the repository |
| publish | push state, open and merge pull requests | see the API key; it installs nothing |
| alert | open an issue when another job fails | anything else |

A run does four things: **collect** the previous batch, **sweep** for new models, **gather** comments, **submit** the next batch. A batch is asynchronous, so nothing waits: the pending batch id and its job list in `agent/state.json` are the only hand-off between runs.

## Publishing (`tools/publish.sh`)

1. `agent/state.json` is pushed to `main` first, with rebase and retry, so a paid batch is never lost.
2. Content goes on a branch with a pull request.
3. `tools/validate.py` decides: pass merges it, fail leaves it open and fails the run.

## What the gate checks

Only changed content is judged: valid JSON; no entries removed; at most 60 new entries; plain text with no HTML, Markdown links or URLs; link fields that are plain http(s); nothing that looks like a secret, private address or home path; footprint within scope; no batch with more than 20% failed requests.

## Build-out (`.github/workflows/build-out.yml`)

Started by hand in CI (the daily schedule is paused while the release gate holds the written guides). `agent/buildout.py submit` gathers each entry's README or model card and the comments that name it, and sends one batch. `collect` keeps commands and examples only if they appear word for word in a source, writes the full output to `research/held/` (not committed) and writes the publishable part to `research/buildout/`. `agent/judge.py` then has a decision model score each written statement against its source. What may be published is decided by the release gate in `agent/safety.py`. See [fact-checking.md](fact-checking.md).

## Quoted sentences

`research/excerpts.json` holds sentences copied word for word from projects' READMEs and model cards. A chain of local models outside this repository picks them; `tools/excerpts.py` cleans them and adds the source link, `tools/validate.py` rejects any field not released in `agent/safety.py`, and `tools/build_pages.py` shows them in quotation marks.

## Cost control

For the daily run, today's cap is (budget minus spend minus pending estimate) divided by days left. Estimates are padded by 1.5. Web-search requests are off unless `WEB_SEARCH=1`, and then only added with budget left over after cheaper work. The build-out checks each batch only against what is left of the whole budget, not against today's cap.
