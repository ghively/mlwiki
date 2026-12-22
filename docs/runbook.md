# Runbook

## A run was skipped

The `configured` job found no `ANTHROPIC_API_KEY` or `BUDGET_USD` secret; its notice says which. Add both, then start the workflow by hand. If the budget days have passed, set `started` in `agent/state.json` to today first.

## A run failed (an issue was opened)

1. Open the run and find the failed job.
2. **research failed:** the publish job still records any batch that was submitted. Fix the cause; the next run collects it. Batch results stay available for 29 days.
3. **publish failed with "validation failed":** a pull request is open. Read the listed problems. Fix the data on that branch and merge, or close it.
4. **publish could not push:** download the `research-result` artifact and commit its `agent/state.json` by hand, so the batch id is not lost.
   **publish failed with "the agent state failed its check":** nothing was pushed. Read the problems `tools/validate.py --state-only` listed, check the artifact's `agent/state.json` by hand, and commit it only if it is the agent's own (a batch id and spend shares, nothing else).

   **publish failed with "the checks on main changed":** `tools/` or the agent's code was updated while the run was going. Nothing was pushed. Save the state as above, then start the workflow again.

5. **publish was skipped or found no commit id:** GitHub drops a job output that contains a secret's text. The workflows pass the commit id in a dotted form to avoid this. Recover as in step 4.

Keep secret values long and distinctive: GitHub masks a secret wherever its characters appear in logs.

## Roll back bad content

Revert the squash commit of that day's pull request. Do not revert state commits, or the budget record will be wrong.

## Stop spending

Disable the "Daily research" workflow in the Actions tab. A batch already submitted is still billed.

## Pause only the community-feedback pass

Add `--max-voices 0` to the `agent/daily.py` call in the workflow.

## Repository settings this relies on

- Secret `ANTHROPIC_API_KEY`.
- Secret `BUDGET_USD` (real runs refuse to start without it). Use a secret, not a variable: variables are printed in run logs.
- Actions: "Allow GitHub Actions to create and approve pull requests".
- Secret scanning and push protection on.
- On a public repository (or a paid plan), add a rule on `main` that blocks force pushes and deletion. Do not require pull requests: the agent pushes its state to `main`.

## Building out entries

"Build-out" writes a detailed guide for every traditional method, library and tool, plus the top 10 of each category. Only discussion links are published until the written guides, and separately the copied commands, pass a spot check ([fact-checking.md](fact-checking.md)).

1. Refresh popularity: `GITHUB_TOKEN=... python3 agent/signals.py`, rebuild, commit. GitHub limits requests per hour, so rerun until nothing is left to retry.
2. The "Entry build-out" workflow is started by hand (Actions → "Entry build-out"); its daily schedule is paused. A catch-up run collects the finished batch, then sends up to 2000 entries that still have no guide. Collect any submitted batch within 29 days, while its results are kept.
3. What the release gate allows goes to a pull request through the same checks as the daily run; the writer's full output stays in the run's `buildout-result` artifact. If the `OPENROUTER_API_KEY` secret is set, the second model checks what was just collected. Turn `hold` on to publish nothing.
4. Download the artifact, put `research/held/` in place, run `agent/buildout.py check`, then have reviewer agents check a random sample ([rubric](spot-check-rubric.md)). The bar is at most 1 seriously wrong entry in 20.
   Community views are judged only on the machine that ran `submit`, where the fetched comments are cached; they are not uploaded.
5. Only if it passes, add the rules version to `SPOT_CHECKED` in `agent/safety.py` (or set `COMMANDS_RELEASED` for commands and examples) and republish. Raise `RULES` in `agent/buildout.py` whenever the writing rules change.
6. While a build-out pull request is open, nothing new is submitted.

Run summaries show spend as a share of the budget only.
