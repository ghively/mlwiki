# Agent evaluation harnesses and trajectory tooling (tau-bench, Inspect agents, AgentDojo, OpenHands evaluation, trajectory replay)

*Family: [Agent frameworks, MCP & local AI apps](README.md) · 14 entries · maturity: moving-fast · researched 2026-12-10*

Harnesses, benchmark environments and run-recording tools that let a team run a tool-using agent on fixed tasks, record what it did and check the result.

**Uses:** Compare agent or model changes on the same fixed task set before shipping them; Run an agent's shell or browser actions inside containers so a failing run cannot touch the host; Test whether an agent can be tricked by hostile text in the data it reads; Score coding-agent patches with the official SWE-bench container checks; Keep run logs and traces so a failed trajectory can be replayed and inspected

## State of play

Agent evaluation has moved from single-prompt benchmarks to multi-step harnesses that run tools inside containers and log every action. Inspect AI from the UK AI Security Institute separates the model loop from sandboxes, and Harbor from the Terminal-Bench team runs third-party coding agents inside task containers. Software-engineering evaluation still relies on the official SWE task harness, with OpenHands providing a wrapper around it. AgentDojo is the most-cited open tool for prompt-injection evaluation of tool-calling agents, and it checks utility and attack outcomes against the environment state. Web and desktop environments such as BrowserGym, AppWorld, OSWorld and WebArena supply the state that agents act on, but each has its own setup and licence position. Trajectory tooling is thinner: trace platforms such as Arize Phoenix and Langfuse capture runs and support experiments, while most harnesses keep their own log formats.

## What's still missing

No single open harness covers web, desktop, terminal and security tasks together, and each uses its own task format and container setup. Licence traps: Arize Phoenix is under Elastic-2.0, which bars offering it as a managed service; the licences of OSWorld, WebArena and Terminal-Bench were not confirmed on a loaded page; benchmark task data can carry terms separate from the code. Several tools lean on hosted model APIs or cloud sandboxes in their examples, and local OpenAI-compatible support was confirmed for none of them when checked. A common trajectory replay format was not found beyond each harness's own logs.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AgentDojo](#agentdojo) | library | ? | ? | cpu, nvidia, apple | MIT | maintained |
| [AppWorld](#appworld) | library | ? | ? | cpu, nvidia, apple | Apache-2.0 | maintained |
| [Arize Phoenix](#arize-phoenix) | tool-app | ? | ? | cpu, nvidia, apple | Elastic-2.0 (source-available, not OSI open source) | active |
| [BrowserGym](#browsergym) | library | ? | ? | cpu, nvidia, apple | Apache-2.0 | maintained |
| [Harbor](#harbor) | library | ? | ? | cpu, apple | Apache-2.0 | active |
| [Inspect AI](#inspect-ai) | library | ? | ? | cpu, nvidia, apple | MIT | active |
| [Langfuse](#langfuse) | library | ? | ? | cpu, nvidia, apple | MIT (Python SDK package metadata; server licence not checked here) | active |
| [OpenHands benchmarks evaluation harness](#openhands-benchmarks-evaluation-harness) | library | ? | ? | cpu, nvidia, apple | MIT | active |
| [OSWorld](#osworld) | library | ? | ? | cpu, nvidia | unknown (not confirmed on a loaded page) | maintained |
| [SWE-bench harness](#swe-bench-harness) | library | ? | ? | cpu, nvidia, apple | MIT | maintained |
| [tau2-bench](#tau2-bench) | library | ? | ? | cpu | MIT (from a search snippet of the repository; not confirmed on a loaded page) | maintained |
| [Terminal-Bench](#terminal-bench) | library | ? | ? | cpu, apple | unknown (not confirmed on a loaded page) | maintained |
| [WebArena](#webarena) | tool-app | ? | ? | cpu, nvidia, apple | unknown (not confirmed on a loaded page) | maintained |
| [AgentOps](#agentops) | library | ? | ? | cpu | MIT (PyPI classifier) | stale |

## Entries

### AgentDojo

**library** · by ETH Zurich SPY Lab · memory need unknown · runs on cpu, nvidia, apple · licence: MIT · released 2024-06 · maintained

- **What it does:** Benchmark environment that tests whether tool-using agents finish tasks safely when the data they read contains hostile prompt injections.
- **Good at:** Utility and security checks are computed over the environment state rather than by another model, and the framework is built to take new tasks, attacks and defences.
- **Weak at:** The built-in tasks cover email, banking and travel style environments, so other domains need new code. A NIST fork adds an Inspect bridge.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/ethz-spylab/agentdojo) · [Paper](https://arxiv.org/abs/2406.13352) · [Home](https://agentdojo.spylab.ai)
- **Popularity:** 1,095 GitHub stars · licence on record: MIT

### AppWorld

**library** · by Stony Brook NLP · memory need unknown · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-07 · maintained

- **What it does:** Controllable simulated world of apps and people in which coding agents act through app APIs to finish everyday tasks, reset between runs.
- **Good at:** Repeatable, controllable state that suits comparing agents on the same tasks.
- **Weak at:** Focused on API-driven agents rather than screen-based ones.
- **What people say:** No community discussion linked yet.
- **Links:** [Paper](https://arxiv.org/abs/2407.18901) · [Home](https://appworld.dev/)

### Arize Phoenix

**tool-app** · by Arize AI · memory need unknown · runs on cpu, nvidia, apple · licence: Elastic-2.0 (source-available, not OSI open source) · released 2023-01 · active

- **What it does:** Self-hostable tracing and evaluation tool for LLM and agent applications, built on OpenTelemetry-style instrumentation, with datasets and experiments drawn from traces.
- **Good at:** Self-hosting with Docker Compose or Helm, and evaluation of runs captured as traces.
- **Weak at:** Elastic-2.0 bars offering it as a managed service, and a third-party comparison says online evaluations sit on the paid tier.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://pypi.org/project/arize-phoenix/) · [Home](https://arize.com/docs/phoenix/)

### BrowserGym

**library** · by ServiceNow · memory need unknown · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-03 · maintained

- **What it does:** Gym-style Python environment that drives Chromium through Playwright and gives web agents multimodal observations and a standard action space.
- **Good at:** One interface for several web benchmarks, paired with AgentLab in the ServiceNow ecosystem; the paper says it is compatible with WebArena, MiniWoB and WebShop.
- **Weak at:** Needs Chromium and Playwright set up locally. WorkArena, which runs on this environment, is built on the ServiceNow platform.
- **What people say:** One Stack Overflow question from 2025 reports that installing browsergym failed while scipy was built from source, with OpenBLAS not found.
- **Links:** [Paper](https://arxiv.org/pdf/2403.07718) · [Home](https://pypi.org/project/browsergym/)
- **Discussion:** [1](https://stackoverflow.com/questions/79552035)

### Harbor

**library** · by Terminal-Bench team · memory need unknown · runs on cpu, apple · licence: Apache-2.0 · released 2025-11 · active

- **What it does:** Framework that runs third-party agents such as Claude Code, OpenHands and Codex CLI inside sandboxed task environments and collects the results.
- **Good at:** Listed as the official harness for Terminal-Bench 2.0, with local Docker runs and cloud sandbox providers selectable by a flag.
- **Weak at:** Package listings differ between versions and the official docs site was not reached from here, so the current interface may differ from what the listings describe.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://pypi.org/project/harbor/0.1.12/)

### Inspect AI

**library** · by UK AI Security Institute · memory need unknown · runs on cpu, nvidia, apple · licence: MIT · released 2024-04 · active

- **What it does:** Python framework that runs LLM and agent evaluations as tasks with solvers, scorers and sandboxes for the tools an agent calls.
- **Good at:** Sandboxed tool execution through pluggable sandboxes, with Docker built in and Kubernetes, Proxmox, Vagrant and cloud options; bridging of third-party agent frameworks.
- **Weak at:** Sandboxes other than built-in Docker need extra packages or infrastructure, and the cloud sandboxes need provider accounts.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://inspect.aisi.org.uk/)

### Langfuse

**library** · by Langfuse · memory need unknown · runs on cpu, nvidia, apple · licence: MIT (Python SDK package metadata; server licence not checked here) · released 2023-07 · active

- **What it does:** Python SDK for tracing, datasets, experiments and LLM-as-a-judge evaluation, which talks to a Langfuse server that can be self-hosted.
- **Good at:** Tracing and evaluation experiments in one tool, with prompt management.
- **Weak at:** Running the self-hosted server is heavier than using the SDK alone, and that server's licence was not read.
- **What people say:** One 2025 question reports that the Langfuse dashboard graph for multi-agent LangGraph traces groups agents together and draws overlapping or missing arrows, and asks whether this is a bug or a trace-format problem.
- **Links:** [Home](https://pypi.org/project/langfuse/)
- **Discussion:** [1](https://stackoverflow.com/questions/79771469)

### OpenHands benchmarks evaluation harness

**library** · by OpenHands · memory need unknown · runs on cpu, nvidia, apple · licence: MIT · released 2024-08 · active

- **What it does:** Evaluation harness for the OpenHands coding agent that runs software-engineering task sets in containers, saves the agent output and passes it to the official evaluator of the SWE task harness.
- **Good at:** Joins agent runs to the official scoring step of the SWE task harness, with per-benchmark configuration.
- **Weak at:** Much of the documentation found was a third-party mirror, and the V0 and V1 layouts differ, so older guides may be out of date. Trajectory storage format docs were not found.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/OpenHands/benchmarks) · [Home](https://pypi.org/project/openhands-ai/)

### OSWorld

**library** · by XLANG Lab, University of Hong Kong and partners · memory need unknown · runs on cpu, nvidia · licence: unknown (not confirmed on a loaded page) · released 2024-04 · maintained

- **What it does:** Desktop environment on Ubuntu, Windows and macOS in which agents carry out open-ended computer tasks, each checked by its own execution script.
- **Good at:** Execution-based checks per task make results reproducible, and the project has since published updated and verified variants.
- **Weak at:** Each task needs a full virtual desktop, and some Google Drive tasks need manual setup according to the project's description.
- **What people say:** No community discussion linked yet.
- **Links:** [Paper](https://arxiv.org/abs/2404.07972) · [Home](https://os-world.github.io)

### SWE-bench harness

**library** · by SWE-bench project · memory need unknown · runs on cpu, nvidia, apple · licence: MIT · released 2023-11 · maintained

- **What it does:** Official Python evaluation harness that builds per-task containers and checks candidate code patches against each repository's tests. Tool only; this entry carries no scores.
- **Good at:** Reproducible container evaluation of model-written patches under the official procedure.
- **Weak at:** Needs Docker and a large amount of disk for the per-task images, and runs are slow on modest hardware.
- **What people say:** One commenter built a simple A/B comparison tool on top of the official harness, running it in Docker on a few bundled Lite tasks.
- **Links:** [Home](https://swebench.com)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48585494)

### tau2-bench

**library** · by Sierra Research · memory need unknown · runs on cpu · licence: MIT (from a search snippet of the repository; not confirmed on a loaded page) · released 2025-06 · maintained

- **What it does:** Simulation harness that runs a tool-using agent against a simulated user in airline, retail and telecom customer service domains, with policies, tools and scripted tasks.
- **Good at:** Clear domain structure of policy, tools and tasks, and a CLI with a result viewer.
- **Weak at:** The simulated user also needs a model, and the documented examples use hosted model names, so local OpenAI-compatible support was not confirmed. Results from versions below 1.0.1 are not comparable with later ones, and the successor project has been renamed in its README.
- **What people say:** One commenter argues tau2-bench is flawed, since a perfect score is impossible unless its tasks end up in training data, and points to an open issue on the repository.
- **Links:** [Repo](https://github.com/sierra-research/tau2-bench) · [Paper](https://arxiv.org/abs/2506.07982)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46118413)

### Terminal-Bench

**library** · by Terminal-Bench team · memory need unknown · runs on cpu, apple · licence: unknown (not confirmed on a loaded page) · released 2026-01 · maintained

- **What it does:** Benchmark of hard command-line tasks in which an agent works in a container and a test script then checks the resulting state.
- **Good at:** Tasks come from real terminal work and are checked by container state rather than by a model's judgement.
- **Weak at:** Results depend on the agent, model and harness together, so one harness's numbers do not carry over to another. The licence and task-data terms were not confirmed.
- **What people say:** Commenters question the benchmark. One links an external review calling it flawed, another finds the score spread odd, with large models scoring far above small ones, and a third suspects frontier models were tuned for it.
- **Links:** [Paper](https://arxiv.org/abs/2601.11868) · [Home](https://www.tbench.ai/news/announcement)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50752407) · [2](https://news.ycombinator.com/item?id=50750319) · [3](https://news.ycombinator.com/item?id=50813319)

### WebArena

**tool-app** · by WebArena authors · memory need unknown · runs on cpu, nvidia, apple · licence: unknown (not confirmed on a loaded page) · released 2023-07 · maintained

- **What it does:** Self-hosted set of four web applications in Docker containers (shopping, forums, code hosting and content management) with gym-style APIs for web agents.
- **Good at:** Reproducible self-hosted websites, and the project notes a machine image with the sites preinstalled.
- **Weak at:** Needs Docker and several site containers. Recent maintenance activity and the licence were not checked.
- **What people say:** One commenter says WebArena is easier to game than a newer benchmark built with sites that resist automation.
- **Links:** [Repo](https://github.com/web-arena-x/webarena) · [Paper](https://arxiv.org/abs/2307.13854v2)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48179665)

### AgentOps

**library** · by AgentOps AI · memory need unknown · runs on cpu · licence: MIT (PyPI classifier) · released 2023-08 · stale

- **What it does:** Python SDK for recording and inspecting AI agent sessions, which PyPI describes as an observability and devtool platform for agents.
- **Good at:** Quick session recording and a dashboard view of agent runs.
- **Weak at:** Whether the service can run fully on a local machine was not confirmed, so treat it as cloud-first until checked. The last PyPI release is from 2025-08.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://pypi.org/project/agentops/)

## Where to watch

- <https://inspect.aisi.org.uk/>
- <https://arxiv.org/abs/2506.07982>
- <https://swebench.com>
- <https://pypi.org/project/harbor/0.1.12/>
- <https://agentdojo.spylab.ai>
