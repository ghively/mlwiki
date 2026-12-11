# Prompt programming and automatic prompt optimisation (DSPy, TextGrad, AdalFlow)

*Family: [Agent frameworks, MCP & local AI apps](README.md) · 10 entries · maturity: moving-fast · researched 2026-12-10*

Tools that treat a prompt as a program with typed inputs and outputs, then tune its instructions or examples against a metric instead of by hand.

**Uses:** Tune the instruction and few-shot examples of a local model's classifier against a labelled set.; Improve a multi-step extraction pipeline by optimising each module's prompt with a reflection model.; Get schema-valid JSON from a small model using Pydantic models with automatic retries.; Constrain generated text with a grammar or regex so a local model cannot emit invalid structure.; Compare prompt variants automatically before changing an agent in production.

## State of play

DSPy is the most widely used framework here, with optimisers such as MIPROv2, which searches instructions and demonstrations together, and GEPA, which reflects on failed traces and evolves candidate prompts. TextGrad and AdalFlow take a different route: they pass natural-language feedback backward through a workflow as if it were a gradient, and AdalFlow also covers prompt and few-shot tuning in one API. Constraint tools such as Guidance and LMQL control the output token by token, which helps small models that otherwise drift from a required format; LMQL's last PyPI release is from 2023. APE and OPRO are research methods rather than installable products, and both have a model propose and score candidate prompts. Each optimiser run makes many model calls, so on local hardware the cost is GPU time rather than API fees, and the quality of the evaluation metric matters more than the choice of optimiser.

## What's still missing

There is no standard metric for prompt quality, so results depend entirely on the evaluation set written for each task. Most optimiser results are reported with cloud models, and documentation for small local models is thin. Several constraint and optimiser projects are only lightly maintained, and LMQL and PromptWizard have not released since 2023. Licence details were not confirmed for Guidance, LMQL and PromptWizard.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AdalFlow](#adalflow) | library | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [DSPy](#dspy) | library | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [GEPA](#gepa) | library | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [Guidance](#guidance) | library | ? | ? | cpu, nvidia, amd, apple | unknown | active |
| [Instructor](#instructor) | library | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [APE (Automatic Prompt Engineer)](#ape-automatic-prompt-engineer) | classical-method | ? | ? | cpu, nvidia, amd, apple | unknown | superseded |
| [LMQL](#lmql) | library | ? | ? | cpu, nvidia, amd, apple | unknown | stale |
| [OPRO (Large Language Models as Optimizers)](#opro-large-language-models-as-optimizers) | classical-method | ? | ? | cpu, nvidia, amd, apple | unknown | superseded |
| [PromptWizard](#promptwizard) | library | ? | ? | cpu, nvidia, amd, apple | MIT | stale |
| [TextGrad](#textgrad) | library | ? | ? | cpu, nvidia, amd, apple | MIT | stale |

## Entries

### AdalFlow

**library** · by SylphAI · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2024-07 · active

- **What it does:** A PyTorch-style library in which prompts and few-shot examples are parameters that an optimiser tunes, covering chatbot, retrieval and agent pipelines. Its paper describes the LLM-AutoDiff method.
- **Good at:** One API for zero-shot prompt tuning and few-shot tuning across chat, retrieval and agent workflows.
- **Weak at:** Fewer third-party examples than DSPy in the sources checked.
- **What people say:** One commenter reports building an open-source product on AdalFlow, with automatic prompt optimization planned. Another says a method discussed in the thread was implemented in AdalFlow.
- **Links:** [Repo](https://pypi.org/pypi/adalflow/json) · [Paper](https://arxiv.org/abs/2501.16673) · [Home](https://adalflow.sylph.ai)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42966648) · [2](https://news.ycombinator.com/item?id=42861816)

### DSPy

**library** · by Stanford (DSPy project) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2024-04 · active

- **What it does:** A framework that writes a model pipeline as declarative modules with typed signatures, then compiles it by optimising instructions and examples against a metric. Optimisers include MIPROv2, and GEPA is available in the same package.
- **Good at:** Repeatable tuning of multi-step pipelines against a metric; models can be swapped with less prompt rewriting.
- **Weak at:** Learning curve for the module and signature model, and optimiser runs make many model calls.
- **What people say:** One commenter, who says they helped create DSPy, calls a recent security application of DSPy with GEPA the most exciting of their work. Another describes DSPy as working like a compiler: a task is defined as a typed signature with examples or a metric, and the framework manages how it is run. A third says they were long skeptical of the group's approach of using LLMs to optimize LLMs.
- **Links:** [Repo](https://pypi.org/pypi/dspy/json) · [Paper](https://arxiv.org/abs/2310.03714) · [Home](https://dspy.ai)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50777696) · [2](https://news.ycombinator.com/item?id=50602301) · [3](https://news.ycombinator.com/item?id=50343731)

### GEPA

**library** · by gepa-ai project · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2025-08 · active

- **What it does:** A prompt optimiser that reflects in natural language on evaluation traces and keeps a Pareto set of candidate prompts. It ships inside DSPy and as a standalone package on PyPI.
- **Good at:** Improves a prompt from a modest number of labelled examples by reading its failures.
- **Weak at:** Needs a reflection model and a scoring function, and results depend on how good those are.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://pypi.org/pypi/gepa/json) · [Paper](https://arxiv.org/abs/2507.19457) · [Home](https://gepa-ai.github.io/gepa)

### Guidance

**library** · by guidance-ai · memory need unknown · runs on cpu, nvidia, amd, apple · licence: unknown · released 2022-11 · active

- **What it does:** A template language that interleaves fixed text with generation and constrains the output with grammars or regular expressions, so a model writes only valid structure.
- **Good at:** Guaranteeing output structure from a local model at decode time.
- **Weak at:** Licence not confirmed; template syntax is a separate language to learn.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://pypi.org/pypi/guidance/json) · [Home](https://pypi.org/project/guidance/)

### Instructor

**library** · by 567 Labs · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2023-07 · active

- **What it does:** Wraps a model client so responses are parsed into Pydantic models, and validation errors trigger automatic retries. Cross-listed from the structured-output category.
- **Good at:** Reliable typed outputs from any OpenAI-compatible local server.
- **Weak at:** Not an optimiser; it enforces shape but does not tune the prompt.
- **What people say:** One commenter reports using Instructor to force model output into a predefined Pydantic model, and says the output is guaranteed to fit that model.
- **Links:** [Repo](https://pypi.org/pypi/instructor/json) · [Home](https://python.useinstructor.com/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46349308)

### APE (Automatic Prompt Engineer)

**classical-method** · by academic (paper authors) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: unknown · released 2022-11 · superseded

- **What it does:** A method in which a model proposes many instruction candidates for a task, then scores them on examples and keeps the best. It is the basis of later automatic instruction search.
- **Good at:** Simple idea that works with any model that can be prompted.
- **Weak at:** Research method rather than a maintained package; later optimisers such as MIPROv2 and GEPA are generally used instead.
- **What people say:** No community discussion linked yet.
- **Links:** [Paper](https://arxiv.org/abs/2211.01910)

### LMQL

**library** · by unknown · memory need unknown · runs on cpu, nvidia, amd, apple · licence: unknown · released 2023-03 · stale

- **What it does:** A query language that mixes Python with constraints such as regular expressions and types inside text generation, for local or hosted models.
- **Good at:** Expressing constrained generation as readable queries.
- **Weak at:** Latest PyPI release is from October 2023, and its docs host did not resolve.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://pypi.org/pypi/lmql/json) · [Home](https://lmql.ai)

### OPRO (Large Language Models as Optimizers)

**classical-method** · by academic (paper authors) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: unknown · released 2023-09 · superseded

- **What it does:** A method in which a model reads the history of past prompts and their scores, then writes better candidates in natural language.
- **Good at:** Explains the search in plain language, which makes it easy to audit.
- **Weak at:** Research method without a standard package; quality depends on the scoring set.
- **What people say:** No community discussion linked yet.
- **Links:** [Paper](https://arxiv.org/abs/2309.03409)

### PromptWizard

**library** · by unknown · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2023-10 · stale

- **What it does:** A package that generates, mutates and evaluates candidate prompts for a task with an LLM, and writes results to a JSON file.
- **Good at:** Automatic generation and scoring of prompt candidates from a task description.
- **Weak at:** Latest PyPI release is from November 2023; its documentation was not reviewed.
- **What people say:** One commenter cites the paper's cost comparison and says the best choice depends on the problem.
- **Links:** [Repo](https://pypi.org/pypi/promptwizard/json)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44185426)

### TextGrad

**library** · by Zou group (Stanford) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2024-06 · stale

- **What it does:** Frames model feedback as textual gradients that flow backward through a computation graph to update prompts and other text variables.
- **Good at:** Optimising a whole chain of prompts with a single feedback signal.
- **Weak at:** Depends on a strong feedback model; the latest PyPI release is from March 2025.
- **What people say:** One commenter argues that automated optimizers such as TextGrad or DSPy are the real way to engineer prompts. Another says they are studying TextGrad's papers for a similar project.
- **Links:** [Repo](https://pypi.org/pypi/textgrad/json) · [Paper](https://arxiv.org/abs/2406.07496)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45134956) · [2](https://news.ycombinator.com/item?id=44179464)

## Where to watch

- <https://dspy.ai>
- <https://gepa-ai.github.io/gepa>
- <https://adalflow.sylph.ai>
- <https://arxiv.org/abs/2507.19457>
