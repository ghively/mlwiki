# Model evaluation harnesses and test suites (lm-evaluation-harness, lighteval, Inspect AI, OpenCompass, Ragas, DeepEval)

*Family: [Runtimes, tooling & serving](README.md) · 14 entries · maturity: moving-fast · researched 2026-12-10*

Runs fixed test sets or custom checks against a model or an application and reports what happened, so a change can be compared with a previous run.

**Uses:** Checking a local language model against a standard task list before swapping it in; Running a multimodal test suite on a vision-language checkpoint; Scoring a local retrieval pipeline for faithfulness with a local judge model; Regression tests for prompts that run in continuous integration; Comparing two quantized versions of one model on the same tasks

## State of play

Language-model harnesses such as lm-evaluation-harness, lighteval and OpenCompass cover large task catalogues and run against local checkpoints or a local serving backend. Multimodal evaluation has its own group, led by lmms-eval and VLMEvalKit. Application-level tools (promptfoo, DeepEval, Ragas, TruLens) test prompts and retrieval pipelines, often with a language model as judge. Inspect AI covers multi-step and agent-style runs with sandboxed tools. Local use usually means pointing the runner at a server that exposes an OpenAI-style API, or loading the checkpoint directly with transformers. Several projects changed their command sets in 2025 and 2026, and some have slowed their release cadence.

## What's still missing

Results from different harnesses only compare when prompts, few-shot settings and answer parsing match, which is often not the case. Judge-based metrics depend on a judge model that is reliable; small local judges are weak judges. Some task suites need gated datasets or hosted APIs. Licences differ inside multimodal harnesses (lmms-eval) and dataset licences are separate from tool licences. Little guidance exists for evaluating a classic model and a neural model with one tool.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Arize Phoenix](#arize-phoenix) | tool-app | ? | ? | cpu | Elastic-2.0 (source-available) | active |
| [DeepEval](#deepeval) | library | ? | ? | cpu, nvidia | Apache-2.0 | active |
| [EvalScope](#evalscope) | library | ? | ? | cpu, nvidia | Apache-2.0 (per secondary listings; primary LICENSE not fetched) | active |
| [Evidently](#evidently) | library | ? | ? | cpu | Apache-2.0 | active |
| [HELM (Holistic Evaluation of Language Models)](#helm-holistic-evaluation-of-language-models) | library | ? | ? | cpu, nvidia | Apache-2.0 | active |
| [Inspect AI](#inspect-ai) | library | ? | ? | cpu, nvidia | MIT | active |
| [lm-evaluation-harness](#lm-evaluation-harness) | library | ? | ? | cpu, nvidia | MIT | active |
| [lmms-eval](#lmms-eval) | library | ? | ? | cpu, nvidia | MIT for the core pipeline; Apache-2.0 for multimodal tasks and models (per an older LICENSE file; check the current one) | active |
| [OpenCompass](#opencompass) | tool-app | ? | ? | cpu, nvidia | Apache-2.0 | active |
| [promptfoo](#promptfoo) | tool-app | ? | ? | cpu | MIT | active |
| [Ragas](#ragas) | library | ? | ? | cpu, nvidia | Apache-2.0 | active |
| [TruLens](#trulens) | library | ? | ? | cpu, nvidia | MIT | active |
| [VLMEvalKit](#vlmevalkit) | tool-app | ? | ? | cpu, nvidia | Apache-2.0 (per secondary listings of the repository) | active |
| [lighteval](#lighteval) | library | ? | ? | cpu, nvidia | MIT | stale |

## Entries

### Arize Phoenix

**tool-app** · by Arize AI · memory need unknown · runs on cpu · licence: Elastic-2.0 (source-available) · released 2023-01 · active

- **What it does:** Local app for tracing LLM and agent runs over OpenTelemetry and running evaluation templates on the collected traces.
- **Good at:** Runs as a local web app with a trace and dataset UI; OpenTelemetry-based collection; evaluation templates can use a local judge.
- **Weak at:** Elastic licence restricts offering it as a managed service; judge-based evaluations still need a capable model.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://arize.com/docs/phoenix/)

### DeepEval

**library** · by Confident AI · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 · released 2023-08 · active

- **What it does:** Test-style LLM evaluation framework that runs metrics such as answer relevance, hallucination and tool-use checks inside a pytest-like workflow, with a local judge option.
- **Good at:** Fits unit-test and continuous-integration workflows; many prebuilt metrics; can run against a local judge endpoint.
- **Weak at:** Some features are designed around a companion hosted service, which is optional; metric quality depends on the judge model used locally.
- **What people say:** One question asks how to run DeepEval with free or local models. The reporter says a local Llama 3.1 8B model returns invalid JSON on many questions, and that a hosted free tier hits rate limits because DeepEval makes several calls per question.
- **Links:** [Home](https://deepeval.com)
- **Discussion:** [1](https://stackoverflow.com/questions/79939816)

### EvalScope

**library** · by ModelScope community · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 (per secondary listings; primary LICENSE not fetched) · released 2024-07 · active

- **What it does:** Evaluation and benchmarking framework for language and some multimodal models, with built-in dataset suites and report generation.
- **Good at:** Broad built-in suite list; one command to run and report; works with local checkpoints.
- **Weak at:** Licence confirmed only from secondary sources; part of the documentation is in Chinese.
- **What people say:** No community discussion linked yet.

### Evidently

**library** · by Evidently AI · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2020-11 · active

- **What it does:** Library and local dashboards for data drift, data quality and model performance reports on tabular and text data, covering both classic and neural models.
- **Good at:** Classic ML monitoring (tabular drift, classification and regression quality) as well as LLM output checks; reports can be exported as HTML.
- **Weak at:** API changed between major versions; dashboards need the local service running.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/evidentlyai/evidently) · [Home](https://pypi.org/project/evidently/)
- **Popularity:** 8,094 GitHub stars · licence on record: Apache-2.0

### HELM (Holistic Evaluation of Language Models)

**library** · by Stanford CRFM · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 · released 2022-11 · active

- **What it does:** Framework that runs scenarios across several aspects of model behaviour, such as accuracy, robustness and fairness, and writes a comparison report.
- **Good at:** Multi-metric view of one model; reproducible run specifications; can run locally against Hugging Face models.
- **Weak at:** Heavy per full run; many scenarios are large; less suited to quick iterative checks than single-task runners.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://crfm.stanford.edu/helm/)

### Inspect AI

**library** · by UK AI Security Institute · memory need unknown · runs on cpu, nvidia · licence: MIT · released 2024-04 · active

- **What it does:** Python framework for writing evaluations as tasks built from a dataset, solver steps and scorers, run from a command line with a browsable log viewer; supports tool use and multi-step agent-style runs.
- **Good at:** Agent-style and multi-turn evaluations; sandboxed tool execution; detailed run logs; a plugin model for local model servers.
- **Weak at:** Heavier to learn than single-task runners; writing custom tasks needs Python; sandboxed tools may need a container runtime.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/UKGovernmentBEIS/inspect_ai) · [Home](https://inspect.aisi.org.uk/)
- **Popularity:** 3,404 GitHub stars · licence on record: MIT

### lm-evaluation-harness

**library** · by EleutherAI · memory need unknown · runs on cpu, nvidia · licence: MIT · released 2021-09 · active

- **What it does:** Command-line harness that runs a large catalogue of language-model tasks from one config, against local Hugging Face-format checkpoints or a local serving backend, and writes per-task results.
- **Good at:** Very large task catalogue; reproducible YAML task configs; widely used as a common reference runner.
- **Weak at:** Setup for many tasks needs care; results depend on prompt templates and few-shot settings, so runs only compare when configs match; some tasks download large or gated datasets.
- **What people say:** One commenter says it measures output quality, which speed tools such as llama-bench do not, but that it is not built around local runtimes such as Ollama. Others use it to score local or served models, often alongside vLLM.
- **Links:** [Repo](https://github.com/EleutherAI/lm-evaluation-harness) · [Home](https://pypi.org/project/lm_eval/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49166309) · [2](https://news.ycombinator.com/item?id=48912824) · [3](https://news.ycombinator.com/item?id=47433883) · [4](https://news.ycombinator.com/item?id=39986471)

### lmms-eval

**library** · by LMMs-Lab (EvolvingLMMs-Lab) · memory need unknown · runs on cpu, nvidia · licence: MIT for the core pipeline; Apache-2.0 for multimodal tasks and models (per an older LICENSE file; check the current one) · released 2024-03 · active

- **What it does:** Evaluation harness for multimodal models that handle images, video and audio, organised like lm-evaluation-harness with many multimodal task definitions.
- **Good at:** Wide multimodal task coverage; runs local open vision-language checkpoints; familiar config style for people who use lm-evaluation-harness.
- **Weak at:** Licence is split across parts of the code; many tasks need large dataset downloads; setup differs per task.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/EvolvingLMMs-Lab/lmms-eval) · [Home](https://www.lmms-lab.com/)

### OpenCompass

**tool-app** · by OpenCompass team (Shanghai AI Laboratory) · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 · released 2023-09 · active

- **What it does:** Evaluation platform that runs many language and multimodal datasets from one configuration, including judge-model and subjective-evaluation paths, with optional vLLM or LMDeploy acceleration.
- **Good at:** Broad dataset coverage; multimodal and judge-based evaluation in one toolkit; documented ways to add models and datasets.
- **Weak at:** Large install with many dependencies; configuration system takes time to learn; documentation is split across Chinese and English pages.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/open-compass/opencompass) · [Home](https://opencompass.readthedocs.io/)

### promptfoo

**tool-app** · by promptfoo · memory need unknown · runs on cpu · licence: MIT · released 2023-05 · active

- **What it does:** Config-driven command-line tool that compares prompts, models and outputs with assertions and LLM-based graders, and runs red-team style scans; also cross-listed under safety testing.
- **Good at:** Config files that fit continuous integration; side-by-side comparisons; works with local model endpoints that speak the OpenAI API format.
- **Weak at:** Needs a Node.js toolchain; complex reasoning checks need custom graders; first public release date not verified.
- **What people say:** One Stack Overflow question asks how to keep literal double curly braces in a prompt from being replaced by promptfoo's template variables.
- **Links:** [Home](https://www.promptfoo.dev)
- **Discussion:** [1](https://stackoverflow.com/questions/79599765)

### Ragas

**library** · by Ragas project · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 · released 2023-05 · active

- **What it does:** Metrics and test-set generation for retrieval-augmented generation pipelines, such as faithfulness and context relevance, usually computed with an LLM used as judge.
- **Good at:** Focused on RAG and agent pipelines; metrics can use a local judge model served over an OpenAI-compatible API.
- **Weak at:** Metric results depend on the judge model; judge calls are slow on modest local hardware; the API changed across 0.x releases.
- **What people say:** Users ask whether Ragas can run without an OpenAI key, since the default evaluation asks for one, and how to use local models instead. One thread reports a ModuleNotFoundError for ragas.metrics.critique after the import path changed.
- **Links:** [Home](https://docs.ragas.io)
- **Discussion:** [1](https://stackoverflow.com/questions/77940468) · [2](https://stackoverflow.com/questions/79512981)

### TruLens

**library** · by TruEra · memory need unknown · runs on cpu, nvidia · licence: MIT · released 2020-12 · active

- **What it does:** Library that traces LLM application calls and evaluates them with feedback functions such as groundedness and answer relevance, viewed in a local dashboard.
- **Good at:** Local dashboard for traces and feedback; instrumentation for common app frameworks; feedback functions can use a local judge.
- **Weak at:** Overlaps with Phoenix and DeepEval; many integrations are optional extras; first release date not verified.
- **What people say:** One Stack Overflow question reports that importing trulens_eval fails with a Pydantic error, while the llama-index part of the same tutorial code works.
- **Links:** [Home](https://trulens.org/getting_started/)
- **Discussion:** [1](https://stackoverflow.com/questions/78113462)

### VLMEvalKit

**tool-app** · by OpenCompass team · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 (per secondary listings of the repository) · released 2024-07 · active

- **What it does:** Toolkit that runs vision-language models over many image and video benchmarks from one entry point, using generation-based answers with optional answer extraction by a language model.
- **Good at:** Large model and task coverage; new models are added as configuration entries; handles data preparation and distributed inference.
- **Weak at:** Installation and dataset downloads are heavy; some tasks need a judge model that has to be set up separately.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/open-compass/VLMEvalKit) · [Paper](https://arxiv.org/abs/2407.11691)

### lighteval

**library** · by Hugging Face · memory need unknown · runs on cpu, nvidia · licence: MIT · released 2023-10 · stale

- **What it does:** Hugging Face evaluation toolkit with a command-line entry point that runs tasks over local transformers models, vLLM, or hosted endpoints.
- **Good at:** Close fit with the Hugging Face Hub and datasets; supports custom task definitions.
- **Weak at:** The command set and backend list have changed between versions; the latest PyPI release is from late 2025, so check the repository for current activity.
- **What people say:** One Stack Overflow question reports errors when running a custom-task evaluation with lighteval on Windows, with the same failure on Python 3.10 and 3.11.
- **Links:** [Hugging Face](https://huggingface.co/docs/lighteval/index) · [Repo](https://github.com/huggingface/lighteval) · [Home](https://huggingface.co/docs/lighteval/index)
- **Discussion:** [1](https://stackoverflow.com/questions/79681038)

## Where to watch

- <https://pypi.org/project/lm_eval/>
- <https://huggingface.co/docs/lighteval/index>
- <https://inspect.aisi.org.uk/>
- <https://opencompass.readthedocs.io/>
- <https://docs.ragas.io>
- <https://deepeval.com>
- <https://www.promptfoo.dev/docs/>
- <https://arxiv.org/abs/2407.11691>
