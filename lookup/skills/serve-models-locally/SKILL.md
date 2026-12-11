---
name: serve-models-locally
description: Serve a language model, embedding model or classic model on your own hardware behind an API, covering runtime choice, OpenAI-compatible servers, batching, concurrency limits, health checks and monitoring. Use when someone wants to host a model for an app or team, expose a local model over HTTP, replace a cloud model API with a local one, or plan capacity for a local service.
license: CC-BY-4.0
---

# Serve models locally behind an API

The goal is a service that answers the same questions as the model did in a test, under the load it will see, and
that tells its operator when it stops doing so. Serving adds four things a notebook does not have: a runtime that
loads and schedules the model, a limit on concurrent work, a health signal, and a record of what happened per request.
Choose the model first with [[skill:choose-local-model]], size the memory with [[skill:size-hardware-and-memory]], and
check the licences of the server software and the model with [[skill:check-licences-for-deployment]].

## 1. Write the service requirements

Before choosing software, fix these, with numbers where possible:

- **What is served**: a generative language model, an embedding model, a reranker, a speech model, a vision model, or
  a classic model such as a tabular or forecasting model. Several at once is common; plan each separately.
- **Who calls it**: one developer, a team, or an app's users. Multi-user traffic needs admission control and
  authentication; a single developer does not.
- **Latency and throughput**: the response time that counts as acceptable, and the requests per minute at peak.
- **Request shape**: typical and maximum input length, output length, whether responses stream, and whether requests
  are interactive or batch.
- **Data sensitivity**: whether requests carry personal or confidential data. That decides logging, retention and
  network exposure.
- **Availability**: whether the service may be down for a restart, and how long a model load may take.

## 2. Choose the runtime for the model family

1. **Generative language models**: use an inference engine with an OpenAI-compatible server. The list is in
   [[category:LLM inference engines and OpenAI-compatible local servers (llama.cpp, Ollama, vLLM, SGLang, MLX-LM, ExLlamaV3, mistral.rs)]].
   Desktop launchers in [[category:Local LLM desktop front ends and launchers (LM Studio, Jan, GPT4All, KoboldCpp, llamafile, SillyTavern)]]
   suit one person at a desk, not a shared service.
2. **Vision-language models**: check the image-token and projector settings the runtime expects:
   [[category:Local VLM runtimes and image-token budgeting (mmproj, ubatch, vision flags)]].
3. **Embedding and reranking models**: use a dedicated embedding runtime. The catalog lists them under
   [[category:Embedding and reranker serving runtimes (TEI, FastEmbed, llama.cpp rerank)]], for example
   [[entry:Text Embeddings Inference (TEI)]].
4. **Speech models**: use a speech server with the audio API shape the client expects:
   [[category:Local speech servers and OpenAI-compatible audio APIs (Speaches, Wyoming, Kokoro-FastAPI, whisper.cpp server)]].
5. **Classic and neural models that are not language models**: a general serving framework, or a small web service
   around the model in its own language. See
   [[category:Model serving frameworks for classic and neural models (BentoML, Triton Inference Server, Ray Serve, LitServe, KServe)]].
6. **Across hardware types**: a general inference runtime compiles one model for several devices; see
   [[category:General neural-network inference runtimes and compilers (ONNX Runtime, OpenVINO, TensorRT, TVM, IREE, ncnn, MNN)]].
7. **Several models on one machine**: a routing proxy can start and stop models behind one address:
   [[category:Model-swap and routing proxies for local servers (llama-swap, llama.cpp router mode)]]. Switching models
   costs load time and memory, so plan for it.

Before committing, check the server's licence (some server software is copyleft or source-available), that the runtime
reads the quantization format of the chosen file, and that the version can be pinned.

## 3. Use the OpenAI-compatible interface with care

- The compatible interface guarantees a request and response shape. It does not guarantee the same output quality,
  tool-call behaviour, stop handling or streaming format across runtimes or model families.
- Test each endpoint the product uses: plain completion, chat, streaming, tool calls, structured output, and embeddings
  if used. Check the response on a fixed set of prompts, not on one example.
- Pin the chat template and tool-call parser to the model family and version. The guide cites the vLLM tool-calling
  documentation, which says a constrained call is guaranteed to parse, not to be a good call; see
  [[guide:building-and-orchestrating-agents.md#serving-the-model]].
- For output that must follow a schema, use constrained decoding where the runtime supports it:
  [[category:Structured output, constrained decoding and samplers (Outlines, XGrammar, llama.cpp GBNF, antislop sampler, DRY/XTC)]].
- Set a maximum output length on every request. A server default that is too large holds memory and a concurrency slot
  for the whole generation.

## 4. Set context limits and reject bad requests at the edge

1. Set the maximum context length on the server deliberately. Match it to the memory budget from the sizing step.
2. Reject inputs longer than that limit at the gateway, with a clear error. Do not rely on silent truncation, which
   changes answers without telling the caller.
3. Set a maximum request body size and a maximum number of images or audio clips per request.
4. Validate the request fields your own code depends on before they reach the runtime.

## 5. Batch and limit concurrency

Engines that batch requests raise throughput by running several sequences together, but each one holds its own KV
cache. More concurrency is not free.

1. Find the runtime's settings for parallel sequences, queue length and per-request timeout. Read the default for the
   pinned version, because defaults have changed between releases. The trade-offs for parallel agents on one GPU are in
   [[guide:building-and-orchestrating-agents.md#concurrency-for-parallel-agents-on-one-gpu]].
2. Run a load test at increasing concurrency: 1, 2, 4, 8, and so on, with realistic prompts and output lengths. Record
   throughput and the 95th percentile of latency at each step.
3. Choose the concurrency cap just below the point where latency climbs steeply and throughput stops rising. Use the
   queue, not the model, to absorb the excess, and reject requests once the queue is too long. If latency climbs
   before the queue explains it, profile the server process with
   [[category:System performance profiling and tracing (perf, bpftrace, BCC, py-spy, sysstat, strace)]].
4. Give interactive traffic and batch traffic separate queues, so a large batch job does not delay a chat user.
5. Set a timeout on every request and on the whole queue wait. A caller that has given up should not hold a slot.
   Check whether the runtime frees a slot when a client disconnects during streaming.
6. Re-run the load test after any change to model, quantization, context length or hardware.

For classic models, batching is usually per request: group inputs when the model allows it, and keep the batch size
small enough that one slow item does not block the rest.

## 6. Health checks

Use three checks, not one:

- **Liveness**: the process is running and accepting connections.
- **Readiness**: the model has loaded, and a short fixed request returns the expected shape within a set time. Loading a
  large model can take minutes, so readiness must wait for it rather than fail during the load.
- **Canary answer**: a small prompt whose correct answer is known, run on a schedule, with a check on the answer's
  form. A fluent answer does not prove the model is healthy; a wrong or empty one can come from a bad quantization or a
  changed template.

Also check queue length, memory headroom and the error rate on the same schedule. When a check fails for some callers
and not others, the cause is often on the network path; the tools are in
[[category:Network troubleshooting and packet analysis (Wireshark, tcpdump, mtr, iperf3, Nmap)]]. Work through the
symptom in the order given by [[skill:troubleshoot-systems-and-logs]].

## 7. Monitor what happened, per request

Log, for every request, without the raw content unless the data policy allows it:

- model name, version and file hash, quantization, runtime version;
- input tokens, output tokens, and how many were truncated or rejected;
- queue wait, time to first token, and total time;
- status and error class; whether the stream finished or was cut off;
- the caller identity or client class, for rate limits and audits.

Watch these, with alerts on sustained change rather than single spikes: error rate, 95th-percentile latency, queue
wait, memory headroom, and output length (a sudden change often means a template or prompt change). Collect the metrics and logs in a stack such as
[[category:Observability stacks for metrics, logs and traces (Prometheus, Grafana Loki, OpenTelemetry Collector, VictoriaMetrics, Jaeger)]],
and show them on a dashboard from
[[category:Self-hosted dashboards and business intelligence (Grafana, Apache Superset, Evidence, Lightdash, Dash)]].
The catalogue lists Grafana under AGPL-3.0, so read its licence before running it for other people. When a failure
needs a look at heat, memory errors or disk health, use
[[category:Hardware and storage diagnostics (smartmontools, Memtest86+, lm-sensors, stress-ng, fio)]]. For tracing
across an application, see
[[category:LLM application tracing and observability (Langfuse, Arize Phoenix, Opik)]]. For classic models whose inputs
change over time, watch the input distribution as well as the outputs:
[[category:Data and model drift monitoring (Evidently, NannyML, alibi-detect, frouros)]].

## 8. Protect the endpoint

- Bind the server to localhost or a private network. Put authentication, rate limits and TLS in a gateway in front of it.
- Do not expose the runtime's administration or model-management endpoints to callers.
- Rate-limit per client, and cap the total concurrency the gateway sends downstream.
- If the outputs drive actions, treat them as untrusted input to the next step. See
  [[skill:add-guardrails-and-safety]].
- Do not cache responses across users when the answers may contain personal data.

## 9. Update and roll back safely

1. Pin the runtime version and the model file by hash. Record both in the deployment.
2. Before switching a model or runtime, run the same evaluation set on the old and new versions. See
   [[skill:evaluate-llm-and-rag]] for language models and [[skill:evaluate-classic-ml]] for classic models.
3. Roll out to a small share of traffic first, watch the monitors, then switch fully.
4. Keep the previous model file and runtime until the new one has run through a full traffic cycle.

## Common mistakes

- Treating the OpenAI-compatible surface as proof that behaviour matches the hosted service.
- Setting no output limit, so one long generation holds memory for everyone.
- Choosing concurrency by memory alone. Latency often rises well before memory runs out.
- Health checks that pass while the model is loading, or that only test that the port is open.
- Silent truncation of long inputs.
- Sharing one queue between interactive and batch traffic.
- Exposing the runtime directly to the internet or to all users of a network.
- Updating the runtime or template without repeating the evaluation.
- Ignoring the licence of the server software, which can be copyleft or source-available even when the model is permissive.

## Answer

Report the service as a short specification: the model and its file hash, the quantization, the runtime and version,
the endpoints and their request limits, the concurrency cap and queue length with the load-test numbers that set
them, the health checks, the monitored signals and their alert thresholds, and the access controls.

Then say:

- what was checked (the load test at the stated hardware and prompts, the endpoint tests, the canary answer);
- what was not checked (production traffic patterns, failure of the hardware under sustained heat or power limits,
  and any runtime feature not tested);
- which numbers need repeating after any change, and when;
- the owner of each alert and what to do when it fires. When an alert grows into an incident, follow
  [[skill:investigate-incident-root-cause]]. Tools that suggest likely causes are in
  [[category:AI-assisted incident triage and root-cause analysis (HolmesGPT, PyRCA, DoWhy root-cause attribution)]],
  and their output still needs checking against the logs.

The report layout is in [[skill:present-findings-and-reports]]. The checks to run before sign-off are in
[references/checklist.md](references/checklist.md).
