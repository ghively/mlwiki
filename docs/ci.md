# CI and delivery

Three workflows. One checks every pull request and push to `main`. The other two (daily research and build-out) produce changes, and those have to pass a gate too.

## On every change (`.github/workflows/ci.yml`)

```mermaid
flowchart LR
  P[push or pull request] --> L[Lint]
  P --> T[Tests and coverage]
  P --> B[Generated pages match the data]
  P --> S[Search quality gate]
  P --> D[Dependency audit]
  P -. pull requests .-> C[Content gate]
```

| Job | What it catches |
|---|---|
| Lint | Mistakes and unused code |
| Tests and coverage | Broken behaviour, including prompt-injection paths, the publish step run against a throwaway remote, and a real client that starts the MCP server over stdio. The two examples under `docs/examples/` run as well. Coverage is posted on the run page |
| Generated pages match the data | Hand edits to generated pages, or data committed without rebuilding |
| Search quality gate | A change that makes search worse: the test questions are scored and must stay above a floor |
| Dependency audit | Known vulnerabilities in the pinned packages. One is ignored, with the reason and when to stop ignoring it, in the workflow |
| Content gate | Unsafe text, unsafe links, unknown fields, removed entries or secrets in a pull request |

The search floor uses the index built without embeddings, so it runs quickly. The full comparison with embeddings is in [lookup/RESULTS.md](../lookup/RESULTS.md).

## Research runs (`.github/workflows/daily-research.yml`)

The workflow is scheduled once a day at 08:17 UTC and can also be started by hand. It is waiting for its two secrets and has not completed a run yet.

This is the delivery side: an agent writes content, and content reaches `main` only through `tools/validate.py`.

| Practice | How |
|---|---|
| Least privilege | The research job cannot write; the publish job holds no model key |
| Gated auto-merge | Content goes through a pull request that merges only if validation passes |
| Failure alerting | A failed run opens an issue, or comments on the one that is already open |
| No secrets, no run | A scheduled run without `ANTHROPIC_API_KEY` or `BUDGET_USD` is skipped with a notice, and opens no issue |
| Reproducible builds | Hash-pinned packages, commit-pinned actions, weekly Dependabot updates |
| Cheap rehearsal | A dry run builds and prices the work without sending anything |

The build-out workflow (`.github/workflows/build-out.yml`, started by hand; its daily schedule is paused) uses the same split of permissions and the same gate. It has no alert job: a failed or held build-out run opens no issue.

The publish job runs the content gate on the agent's content itself. Lint, tests and the search gate do not run on content that merges itself: its commit says `[skip ci]`, because the pull request is merged seconds after it opens, before a CI run for it can be set up. A pull request held for a person has no such mark. The publish job also refuses a commit id from the first job that is not already on `main`, or that has older checks than `main`.
