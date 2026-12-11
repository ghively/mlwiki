---
name: choose-local-model
description: Pick small local models or classic methods for a job from the mlwiki catalog, checking memory, hardware and licence. Use when someone asks which model or tool to run locally for a task or pipeline.
license: MIT
---

# Choose a local model

1. Split the job into steps, including a checking step.
2. For each step, call the mlwiki `find_models` tool with the job in plain words and the memory limit (for example `max_gb: 8`).
3. For pipelines, call `category_map` once and pick categories per step; read them with `category_entries`.
4. Shortlist two or three entries per step. Prefer `active` or `maintained` entries that list your hardware in `runs_on`.
5. Open each shortlisted entry's official page and confirm licence and size before recommending it. See `references/checks.md`.
6. Say what was not checked and what the catalog does not cover.
