# Pre-flight checklist for the AI back end

Work through this list before the service takes live traffic, or before the design is reported.

## Contract and engine

- [ ] Each endpoint serves one task, with a task name and a task version.
- [ ] Every response carries the task version, model identifier, prompt version and finish reason.
- [ ] Write endpoints accept a client key and return the stored result on a repeat.
- [ ] The engine, model file and prompt template are pinned and rolled back together.

## Queues and cache

- [ ] Interactive and batch work use separate queues.
- [ ] Concurrency caps come from a load test, and the queue has a bound.
- [ ] Cache keys include task version, model identifier, prompt version and sampling settings.
- [ ] No cache entry holding personal data is shared across tenants.

## Output safety and limits

- [ ] Every output is validated in code against the schema.
- [ ] Validation retries are capped, and each failure is logged with its input hash.
- [ ] Model-written arguments pass an allow-list before any tool call runs.
- [ ] Limits apply per caller, in requests and in tokens or compute seconds.
- [ ] Output and context lengths have hard maximums for each task.

## Failure and observability

- [ ] Only transient failures are retried, and only for idempotent operations.
- [ ] Health checks exercise the model, not only the web server.
- [ ] Each model call and tool call is traced, with redaction before export.
- [ ] Dashboards show error classes, latency percentiles, queue wait and validation failures.
- [ ] Alerts fire on a sustained window and link to a runbook step.

## Tests and report

- [ ] Unit, contract, golden-set, load and fault tests were run, with results recorded.
- [ ] The report states what was not checked: real traffic, real GPU memory and untested tools.
