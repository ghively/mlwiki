#!/usr/bin/env bash
# Publish one agent run. Runs in the job that may write to the repo, which installs no packages.
#   1. agent/state.json (batch id, spend) goes straight to main: a paid batch must never be lost.
#      Its shape is checked first (tools/validate.py --state-only); a state file that fails is not pushed.
#   2. Content goes through a pull request. It merges itself only if tools/validate.py passes.
# HOLD=true stops after step 1: the content stays in the run's artifact until someone has checked it.
set -euo pipefail
cd "$(dirname "$0")/.."

kind="${KIND:-daily}"
stamp="$(date -u +%F)-${GITHUB_RUN_ID:-local}-${GITHUB_RUN_ATTEMPT:-1}"
branch="agent/$kind-$stamp"
report="$(mktemp)"

push_main() {
  for attempt in 1 2 3 4 5; do
    git pull -q --rebase --autostash origin main && git push -q origin HEAD:main && return 0
    sleep $((attempt * ${PUSH_BACKOFF:-1}))
  done
  echo "could not push to main" >&2
  return 1
}

ledger_base="$(git rev-parse HEAD)"   # the ledger as it was before this run's batches were recorded
state=(agent/state.json)
if [ -f agent/buildout_state.json ]; then state+=(agent/buildout_state.json); fi
if [ -n "$(git status --porcelain -- "${state[@]}")" ]; then
  if ! python3 tools/validate.py --state-only; then
    echo "::error::the agent state failed its check: nothing was pushed, and the run's artifact keeps it" >&2
    exit 4
  fi
  git add "${state[@]}"
  git commit -qm "Agent state $stamp"
  push_main
fi

if [ "${HOLD:-}" = true ]; then
  echo "content held: nothing published"
  exit 0
fi

python3 tools/build_pages.py
valid=yes
python3 tools/validate.py --agent --base HEAD --ledger-base "$ledger_base" >"$report" 2>&1 || valid=no
cat "$report"

git add -A research encyclopedia data
if [ -f README.md ]; then git add README.md; fi
if git diff --cached --quiet; then
  echo "no content changes"
  exit 0
fi
git switch -qc "$branch"
# A pull request that merges itself is gone before GitHub can set up its CI run, which then shows as failed.
# The content gate has already run above, so ask for no run. A held pull request keeps CI.
skip=()
if [ "$valid" = yes ]; then skip=(-m "[skip ci]"); fi
git commit -qm "${kind^} research $stamp" "${skip[@]}"
git push -q origin "$branch"

body="$(printf 'Automated content from the daily research agent.\n\n```\n%s\n```\n' "$(head -c 20000 "$report"; [ -f run.log ] && grep -E '^(collected|batch|submitted|spent)' run.log || true)")"
gh pr create --base main --head "$branch" --title "${kind^} research $stamp" --body "$body"
if [ "$valid" = yes ]; then
  gh pr merge "$branch" --squash --delete-branch
else
  echo "::warning::validation failed: the pull request is held for a human"
  exit 3
fi
