# Architecture

## Data flow

`research/raw/*.json` is the source of truth. `tools/build_pages.py` merges it into `encyclopedia/` and `data/catalog.json`. Generated pages are never edited by hand, and CI fails if they drift.

## The daily run (`.github/workflows/daily-research.yml`)

| Job | Can | Cannot |
|---|---|---|
| configured | see whether the two secrets are set | see their values, read or write the repository |
| research | call Claude, install hash-pinned packages, read the web | write to the repository |
| publish | push state, open and merge pull requests | see the API key; it installs nothing |
| alert | open or comment on its own issue when another job fails | anything else |

A run does four things: **collect** the previous batch, **sweep** for new models, **gather** comments, **submit** the next batch. A batch is asynchronous, so nothing waits: the pending batch id and its job list in `agent/state.json` are the only hand-off between runs.

## Publishing (`tools/publish.sh`)

1. `agent/state.json` is pushed to `main` first, with rebase and retry, so a paid batch is never lost. Before that push, `tools/validate.py --state-only` checks its shape: only the agent's own fields, with the right types, plain batch ids and no secrets, and a spend record that has only grown. A state file that fails is not pushed, and the run fails.
2. Content goes on a branch with a pull request.
3. `tools/validate.py` decides: pass merges it, fail leaves it open and fails the run.

## What the gate checks

Only changed content is judged: valid JSON; only known fields, each entry and category once per file; no entries removed; at most 60 new entries; plain text with no HTML, Markdown links or URLs, in entries, in page headings and in category text (what it does, state of play, what's missing, uses, where to watch); link fields that are plain http(s); nothing that looks like a secret, private address or home path; footprint within scope; no batch with more than 20% failed requests; the agent state in the shape described above.

The agent's own pull request is held to more (`--agent`): it may add entries to categories that exist, and in an entry that is already there it may change only the community feedback. The check compares the built catalog, so it does not matter which file a change came from.

The page builder also treats all of this text as untrusted when it renders it: HTML is escaped, and Markdown links, brackets and bare web and mail addresses are neutralised, headings included, so text can never become a link.

## Build-out (`.github/workflows/build-out.yml`)

Started by hand in CI (the daily schedule is paused while the release gate holds the written guides). `agent/buildout.py submit` gathers each entry's README or model card and the comments that name it, and sends one batch. `collect` keeps commands and examples only if they appear word for word in a source, writes the full output to `research/held/` (not committed) and writes the publishable part to `research/buildout/`. `agent/judge.py` then has a decision model score each written statement against its source. What may be published is decided by the release gate in `agent/safety.py`. See [fact-checking.md](fact-checking.md).

## Quoted sentences

`research/excerpts.json` holds sentences copied word for word from projects' READMEs and model cards. A chain of local models outside this repository picks them; `tools/excerpts.py` cleans them and adds the source link, `tools/validate.py` rejects any field not released in `agent/safety.py`, and `tools/build_pages.py` shows them in quotation marks.

## Cost control

For the daily run, today's cap is (budget minus spend minus pending estimate) divided by days left, and never more than a tenth of the whole budget. Estimates are padded by 1.5. Web-search requests are off unless `WEB_SEARCH=1`, and then only added with budget left over after cheaper work. The build-out checks each batch only against what is left of the whole budget, not against today's cap.
