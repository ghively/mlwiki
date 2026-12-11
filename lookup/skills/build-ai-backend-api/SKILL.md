---
name: build-ai-backend-api
description: Build the back end of an AI app around one or more models: API design for model calls, queues and batching, caching that is safe for generated output, structured outputs with server-side validation, rate limits and budgets, tracing and observability, and testing with fixtures and golden sets. Use when someone is designing or reviewing the service that wraps a local or self-hosted model, asks how to queue or batch model calls, how to cache or rate-limit generations, or how to test and monitor an AI endpoint.
license: CC-BY-4.0
---

# Build the back end of an AI app

The goal is a service where the model is one replaceable component behind a stable contract. Each endpoint serves one
task, every response says which model and prompt produced it, expensive work is queued and bounded, outputs are
validated before anyone relies on them, and every model call leaves a trace. The screen that calls this service is
covered by [[skill:build-ai-app-frontend]]; checks on the output itself are covered by [[skill:evaluate-llm-and-rag]]
and [[skill:add-guardrails-and-safety]]. To pick the model behind an endpoint, use [[skill:choose-local-model]].

## 1. Design the contract around tasks, not around the model

1. Expose one endpoint per task, such as `summarise document` or `classify ticket`, not one generic chat endpoint that
   every caller must learn to prompt. The task name lets you change the model behind it without changing callers.
2. Put in every response: the task version, the model identifier, the prompt template version and the finish reason.
   These four fields make later debugging and evaluation possible.
3. Give long jobs a separate submit-and-poll or callback path. Keep synchronous calls for short answers only.
4. Make every write endpoint idempotent. Accept a client-chosen key on POST, store the result against it, and return
   the stored result on a repeat, so a retried request does not generate or charge twice.
5. Version the schema. Additive fields are safe; renaming or removing a field needs a new version and a deprecation
   window.

## 2. Wrap the engine behind one adapter

1. Keep one adapter that turns a task request into the engine's call and back. The adapter owns the prompt template,
   the sampling parameters, the context limit and the stop conditions.
2. Choose the engine family from the catalog: [[category:LLM inference engines and OpenAI-compatible local servers (llama.cpp, Ollama, vLLM, SGLang, MLX-LM, ExLlamaV3, mistral.rs)]].
   Entries to compare for one machine include [[entry:llama.cpp (llama-server)]] and [[entry:Ollama]]; for serving many
   concurrent requests on GPUs, [[entry:vLLM]] is one entry to compare. Confirm each runtime's supported hardware and
   licence on its official page.
3. Record the exact model file: its name, quantisation, a checksum and the engine version. A model swap is a deploy,
   not a config tweak, so it goes through the same tests.
4. When several models run on one machine, use a routing proxy so one port serves them all and models load on demand:
   [[category:Model-swap and routing proxies for local servers (llama-swap, llama.cpp router mode)]].
5. For a multi-model product, decide which calls go to which model in code, not in the prompt. A
   [[category:Small-model cascades and escalation (answer cheaply, escalate on low confidence)]] design sends easy
   requests to a small model and escalates on a measured failure, such as a schema violation, not a self-rated score.
6. If a task is served by a classic or non-LLM model, use a serving framework from
   [[category:Model serving frameworks for classic and neural models (BentoML, Triton Inference Server, Ray Serve, LitServe, KServe)]]
   and keep the same contract, versioning and tests as for a language model.

## 3. Queue, batch and bound the work

1. Split traffic into at least two queues: interactive requests that a person is waiting for, and batch jobs such as
   re-indexing or bulk labelling. Give interactive work priority, and run batch work only in spare capacity.
2. Cap concurrency per model instance and per GPU. Parallel requests share memory for weights and cache, so a cap
   chosen from load tests beats an unbounded pool. Profile the hot path with a tool from
   [[category:System performance profiling and tracing (perf, bpftrace, BCC, py-spy, sysstat, strace)]] before
   choosing the cap. The guide's section on
   [[guide:building-and-orchestrating-agents.md#concurrency-for-parallel-agents-on-one-gpu]] covers the trade-off.
3. Bound the queue. When it is full, reject early with a clear retry signal rather than letting requests wait until
   their callers time out.
4. Batch offline work by grouping inputs of similar length, and check that batching does not change answers for
   the sampling settings you use.
5. Cancel work when the caller disconnects. A generation nobody will read is pure cost.

## 4. Cache only what is safe to reuse

1. Use an exact-match cache keyed by the task version, model identifier, prompt template version, sampling parameters
   and a hash of the normalised input. Any change to one of these must miss the cache.
2. Cache sampled output only when sampling is deterministic in your setup, and say so in the response. Even then,
   test that the cached and fresh answers agree on a sample before relying on it.
3. Treat semantic caches (matching similar inputs) as a separate decision. A near match can return an answer to a
   different question, so measure the wrong-hit rate on labelled pairs before enabling one.
4. Never share a cache entry across users when the input or output holds personal data. Scope the key to the tenant.
5. Invalidate on model change. A new model file must start with an empty cache for its tasks.

## 5. Make structured outputs safe to use

1. Ask the engine to constrain output to a schema where it supports that. The methods are listed under
   [[category:Structured output, constrained decoding and samplers (Outlines, XGrammar, llama.cpp GBNF, antislop sampler, DRY/XTC)]],
   with [[entry:Outlines]] and [[entry:XGrammar]] as common libraries.
2. Still validate every output in your own code against the same schema. Constrained decoding guarantees that the
   output has the required shape. It does not guarantee that the values are correct or that the chosen tool is the
   right one. The guide explains this in
   [[guide:building-and-orchestrating-agents.md#constrained-decoding-and-grammars-for-tool-calls]].
3. On a validation failure, retry once with the validation error in the prompt, then return a typed error or escalate.
   Do not loop: cap retries and record each failure with its input hash.
4. Never pass model-written arguments to a tool, database or shell without checking them against an allow-list. Policy
   engines for tool calls are listed under
   [[category:Policy-as-code and authorisation engines for tool calls (OPA/Rego, Cedar, Casbin, OpenFGA, SpiceDB, execpolicy)]].

## 6. Rate limits and budgets

1. Limit per caller in two units: requests per time window, and the tokens or compute seconds they consume. Requests
   alone let one caller send a few enormous prompts.
2. Give expensive tasks their own, lower limits, and document the limits in the API so clients can plan.
3. Set a hard maximum on output tokens and on context length for each task, and reject oversized input with a clear
   message rather than truncating it silently.
4. For agents and multi-step jobs, cap the steps, the total time and the tool calls per run. The guide's sections on
   [[guide:building-and-orchestrating-agents.md#stopping-conditions-step-budgets-and-cost-control]] and
   [[guide:building-and-orchestrating-agents.md#timeouts-and-budgets]] list the limits to set.
5. Return the limit state in response headers, so clients can back off without guessing.

## 7. Plan for failure

1. Classify failures: input rejected, model timeout, engine crash, out-of-memory, validation failure, and upstream
   tool failure. Each maps to a status code and a message the caller can act on.
2. Retry only transient failures, and only where the operation is idempotent. The guide's
   [[guide:building-and-orchestrating-agents.md#retries-and-idempotent-tools]] section gives the rules.
3. Keep a fallback: a smaller model, a cached answer marked as stale, or a queued job, decided per task and written down.
4. Run durable workflows where a job must survive a restart. Engines for this are listed under
   [[category:Durable execution and workflow engines for agents (Temporal, Restate, DBOS, Hatchet, Inngest, LangGraph checkpointers)]].
5. Health checks should exercise the model, not only the web server. A process that answers HTTP while the model is
   unloaded is not healthy. When a host misbehaves, check its disks and memory with
   [[category:Hardware and storage diagnostics (smartmontools, Memtest86+, lm-sensors, stress-ng, fio)]] before
   blaming the model, and when callers see timeouts, check the network path with
   [[category:Network troubleshooting and packet analysis (Wireshark, tcpdump, mtr, iperf3, Nmap)]].

## 8. Retrieval and data services

1. Keep the vector index behind its own service or module with a versioned build, so a new embedding model creates a
   new index instead of overwriting the old one. Index options are in
   [[category:Vector indexes and local vector databases]].
2. Store the source text and its identifier alongside every vector, so answers can cite the exact passage.

## 9. Observability

1. Trace every model call and every tool call: inputs (redacted where needed), outputs, token counts, latency, time to
   first token, finish reason and the error class. The guide's section on
   [[guide:building-and-orchestrating-agents.md#tracing-and-observability]] lists what to capture. To read the error
   classes in the logs when a call fails, use [[skill:troubleshoot-systems-and-logs]].
2. Redact personal data before traces leave the process. Store prompt text only where the data policy allows it.
3. Tools in the catalog for model traces are in [[category:LLM application tracing and observability (Langfuse, Arize Phoenix, Opik)]].
   Entries include [[entry:Langfuse]] and [[entry:Opik]]; check each one's hosting and licence on its official page.
   For queue depth, latency percentiles and host metrics, use a stack from
   [[category:Observability stacks for metrics, logs and traces (Prometheus, Grafana Loki, OpenTelemetry Collector, VictoriaMetrics, Jaeger)]].
4. Dashboards to build first: error rate by class, latency percentiles per task, queue depth and wait time, tokens per
   request, cache hit rate, and validation-failure rate. A dashboard tool from
   [[category:Self-hosted dashboards and business intelligence (Grafana, Apache Superset, Evidence, Lightdash, Dash)]]
   can show them. A rising validation-failure rate often comes before user complaints.
5. Alert on sustained change over a window, not single spikes, and tie each alert to a runbook step. Tools that suggest
   likely causes from an alert are in
   [[category:AI-assisted incident triage and root-cause analysis (HolmesGPT, PyRCA, DoWhy root-cause attribution)]];
   a person confirms the cause before any fix. The method for the investigation is in
   [[skill:investigate-incident-root-cause]].

## 10. Test the service at three levels

1. **Unit tests with a fake model.** Replace the engine with a stub that returns recorded outputs. Test the adapter,
   the validation, the retry rule, the cache key and the error mapping. These run on every commit and need no GPU.
2. **Contract tests.** Check that each response matches the schema and carries the version fields, including on
   error paths. Break the schema on purpose once to confirm the tests catch it.
3. **Golden-set evaluation.** Run the real model on a fixed, labelled set of inputs and compare with the last accepted
   run on the same set. Judge the difference against run-to-run variance before calling it a regression. For judge
   models, read [[guide:building-and-orchestrating-agents.md#llm-as-judge-pitfalls]].
4. Add a load test that sends the expected peak, plus a bad-day burst, and records queue wait and timeouts. Profile
   any bottleneck it shows before changing the caps.
5. Add a fault test: kill the model process during a stream and check that the caller gets a clean error and that no
   partial result is stored as complete.

## 11. Deploy and roll back

1. Pin the engine, the model file and the prompt template together as one release. Roll back all three as one unit.
2. Shadow a new model on live traffic, logging its outputs without serving them, before any canary.
3. Define the rollback trigger before the release, such as a validation-failure rate above an agreed level for a set
   window, and write it in the release notes.

## Common mistakes

- A single generic endpoint that every caller prompts differently. Changes then break callers silently.
- Caching generated text without the model and prompt version in the key.
- Semantic caches enabled without measured wrong-hit rates.
- Trusting a schema-constrained output without validating it in code.
- Unbounded queues that turn overload into timeouts for everyone.
- Concurrency caps set by guesswork rather than by a load test.
- Rate limits on request counts alone, which do not stop large prompts.
- Retrying writes that were not idempotent, so one request runs twice.
- Logging full prompts and outputs to a shared system without a redaction step.
- Judging a model change from one run; a single run hides variance.

## Answer

Report the design and what it was checked against, in the layout of [[skill:present-findings-and-reports]]:

- the endpoints, their version fields and the idempotency rule;
- the queues, concurrency caps and cache keys, with the load-test numbers that set them, if any were measured;
- the tests that ran (unit, contract, golden set, load, fault) and their results;
- what was not checked: real traffic, real GPU memory under load, and any tool or engine not run;
- for each engine and model, the licence and the supported hardware, each confirmed on the official page, since catalog
  text is third-party data; licence obligations are traced with [[skill:check-licences-for-deployment]];
- what the catalog does not cover, so the reader knows where to look next.

Work through [references/checklist.md](references/checklist.md) before reporting.
