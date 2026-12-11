# Agent code-execution sandboxes and runtimes (E2B self-host, Daytona, microsandbox, Docker sandboxes, Jupyter kernels)

*Family: [Agent frameworks, MCP & local AI apps](README.md) · 13 entries · maturity: moving-fast · researched 2026-12-10*

Isolated places where an agent's generated code, shell commands or browser actions run, separated from the host by a container, a microVM or a process-level policy.

**Uses:** Run model-written Python or shell commands without giving them the host filesystem; Give a coding agent a disposable machine with its own kernel for each task; Keep state between code cells in a notebook-style agent session; Restrict what a coding CLI can write or reach on the network by default; Swap the execution backend of an agent framework between local, container and remote runs

## State of play

Running agent-written code in isolation is split between microVM runtimes and container-based sandboxes. Firecracker is the underlying monitor for several products, and newer open projects such as microsandbox, OpenSandbox and Arrakis wrap microVMs or containers behind SDKs. E2B publishes its core stack under Apache-2.0 for self-hosting, and the last open Daytona server release is AGPL-3.0 and no longer maintained. Containers remain the common default: Inspect, LLM Sandbox and the smolagents Docker executor all run code in Docker, and Podman and Kubernetes backends exist. Notebook-style execution relies on Jupyter kernels, but the kernel gateway package shows little recent release activity. Coding-agent CLIs ship their own host sandboxes, such as Codex on macOS, that restrict writes and network access rather than isolating a kernel.

## What's still missing

Hosted-first projects make self-hosting hard to confirm: E2B self-hosting needs Linux with KVM and a Terraform-based cloud deployment. Licence traps: the Daytona server is AGPL-3.0, Open Interpreter's licence sources conflict, Arrakis is AGPL-3.0, and Nightona describes its own licence. Docker Sandboxes was left out because it is a Docker product whose open-source status was not confirmed. Pyodide, a browser WebAssembly runtime under MPL-2.0, was not added because no loading link was checked. No recent single-machine Firecracker tool was confirmed.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Codex CLI sandbox](#codex-cli-sandbox) | tool-app | ? | ? | cpu, apple | Apache-2.0 (npm package metadata for the Codex CLI) | active |
| [E2B infrastructure (self-hosted runtime)](#e2b-infrastructure-self-hosted-runtime) | tool-app | ? | ? | cpu | Apache-2.0 for the runtime and control plane (per search summary of the project's open-source page); SDKs are MIT | active |
| [Firecracker](#firecracker) | tool-app | ? | ? | cpu | Apache-2.0 | maintained |
| [Inspect sandbox plugins](#inspect-sandbox-plugins) | library | ? | ? | cpu, nvidia, apple | MIT for Inspect core; plugin licences not checked | active |
| [LLM Sandbox](#llm-sandbox) | library | ? | ? | cpu, nvidia, apple | unknown (PyPI metadata does not state it; check the LICENSE file) | active |
| [microsandbox](#microsandbox) | tool-app | ? | ? | cpu, apple | Apache-2.0 | active |
| [Nightona](#nightona) | tool-app | ? | ? | cpu | AGPL-3.0 (self-described in its README) | maintained |
| [OpenSandbox](#opensandbox) | tool-app | ? | ? | cpu, nvidia | Apache-2.0 | active |
| [smolagents executors](#smolagents-executors) | library | ? | ? | cpu, nvidia, apple | unknown (PyPI metadata does not state it; check the LICENSE file) | maintained |
| [Arrakis](#arrakis) | tool-app | ? | ? | cpu | AGPL-3.0 (per search summary) | stale |
| [Daytona](#daytona) | tool-app | ? | ? | cpu | AGPL-3.0 for the last open server release (one source names GPL, which conflicts); Python and TypeScript SDKs are Apache-2.0 | stale |
| [Jupyter kernel gateway](#jupyter-kernel-gateway) | tool-app | ? | ? | cpu, nvidia, apple | BSD (PyPI classifier; exact clause not read) | stale |
| [Open Interpreter](#open-interpreter) | tool-app | ? | ? | cpu, nvidia, apple | unknown: older sources say AGPL-3.0 for the Python project, and one 2026 review says the newer Rust codebase is Apache-2.0; not confirmed on a loaded page | stale |

## Entries

### Codex CLI sandbox

**tool-app** · by OpenAI · memory need unknown · runs on cpu, apple · licence: Apache-2.0 (npm package metadata for the Codex CLI) · released unknown · active

- **What it does:** Sandbox built into the Codex CLI that limits file writes and network access by default; the official docs name Seatbelt on macOS, and the Linux mechanism is described differently across sources.
- **Good at:** The workspace-write mode keeps network access off until it is enabled in the config.
- **Weak at:** Linux mechanism and config format conflict between the mirrored docs pages, so confirm against the current official reference. This is a host policy, not a kernel boundary.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://developers.openai.com/codex/concepts/sandboxing)

### E2B infrastructure (self-hosted runtime)

**tool-app** · by E2B · memory need unknown · runs on cpu · licence: Apache-2.0 for the runtime and control plane (per search summary of the project's open-source page); SDKs are MIT · released 2023-08 · active

- **What it does:** Sandbox infrastructure that starts Firecracker-based microVMs for agent code, with a control plane, snapshots and SDKs.
- **Good at:** Documented self-hosting path for teams with Linux hosts that expose KVM; Python and JavaScript SDKs.
- **Weak at:** The self-hosted stack is heavy: Terraform deployment, object storage, ClickHouse and Redis. Mirror pages disagree on which cloud is fully supported, so check the current repository before relying on it.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/e2b-dev/infra) · [Home](https://pypi.org/project/e2b/)

### Firecracker

**tool-app** · by AWS (open-sourced) · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2018-11 · maintained

- **What it does:** Virtual machine monitor on KVM that boots lightweight microVMs and is the base of several agent sandbox products.
- **Good at:** Small device model with few emulated devices, which keeps the attack surface narrow.
- **Weak at:** Needs a Linux host with KVM and does not provide a sandbox API by itself, so products built on it need their own orchestration.
- **What people say:** Users ask how Firecracker differs from gVisor and Ignite, and how to build a custom kernel and ext4 root filesystem for a microVM. One question asks whether Firecracker can replace Docker in GitLab CI.
- **Links:** [Home](https://aws.amazon.com/fr/blogs/opensource/firecracker-open-source-secure-fast-microvm-serverless/)
- **Discussion:** [1](https://stackoverflow.com/questions/56996602) · [2](https://stackoverflow.com/questions/53938944) · [3](https://stackoverflow.com/questions/59549662)

### Inspect sandbox plugins

**library** · by UK AI Security Institute · memory need unknown · runs on cpu, nvidia, apple · licence: MIT for Inspect core; plugin licences not checked · released 2024-04 · active

- **What it does:** Sandbox layer of Inspect AI that runs an agent's shell and file tool calls inside Docker, Kubernetes, Proxmox, Vagrant or cloud sandboxes, with the evaluator outside the sandbox.
- **Good at:** Built-in Docker sandbox needs no extra package, and commands are issued from outside the sandbox, which the institute describes as its design.
- **Weak at:** The docs table marks Proxmox and Vagrant as not built in, and the cloud sandboxes (Daytona and Modal) need provider accounts.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://inspect.aisi.org.uk/)

### LLM Sandbox

**library** · by vndee · memory need unknown · runs on cpu, nvidia, apple · licence: unknown (PyPI metadata does not state it; check the LICENSE file) · released 2024-07 · active

- **What it does:** Python library that runs LLM-generated code in disposable containers on Docker, Kubernetes or Podman backends.
- **Good at:** Choice of container backends and language support for Python, JavaScript, Java, C++ and Go according to its docs.
- **Weak at:** Container isolation shares the host kernel, unlike the microVM options in this category. The licence was not read.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://pypi.org/project/llm-sandbox/) · [Home](https://vndee.github.io/llm-sandbox/)

### microsandbox

**tool-app** · by superradcompany · memory need unknown · runs on cpu, apple · licence: Apache-2.0 · released 2025-04 · active

- **What it does:** Runs untrusted code in lightweight microVMs built on libkrun, each with its own kernel, started from standard OCI images, with SDKs for several languages.
- **Good at:** Hardware-level isolation through KVM on Linux or Hypervisor.framework on macOS; ships an MCP server and agent skills for coding agents.
- **Weak at:** An earlier README labelled the project beta and warned of breaking changes, and no independent security audit was found.
- **What people say:** Commenters praise microsandbox. One uses its Go SDK on a Raspberry Pi 5 to spin up disposable sandboxes for agent sessions, and another builds filesystem images from Dockerfiles so that secrets stay inside the VM.
- **Links:** [Home](https://pypi.org/project/microsandbox/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48694457) · [2](https://news.ycombinator.com/item?id=49477706)

### Nightona

**tool-app** · by Nightona (community fork) · memory need unknown · runs on cpu · licence: AGPL-3.0 (self-described in its README) · released unknown · maintained

- **What it does:** Self-described community fork of the last open Daytona release, meant to keep the open server running.
- **Good at:** The README describes Docker Compose and Helm chart paths for running the full local stack.
- **Weak at:** Only its README was found, served through a CDN mirror, with no independent review, release history or third-party coverage. Check the repository before relying on it.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://cdn.jsdelivr.net/gh/nightona-co/nightona@main/README.md)

### OpenSandbox

**tool-app** · by OpenSandbox project · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 · released 2025-12 · active

- **What it does:** Self-hosted control plane and SDKs that give agents isolated sandboxes for code, commands, files and browsers. The project describes itself as an Agentic AI Foundation project.
- **Good at:** Docker is the ready runtime and the project says Kubernetes is the scale path; SDKs cover Python, TypeScript, Java, Go, C# and a CLI.
- **Weak at:** The server package lists Kubernetes as planned rather than ready, so Docker is the tested path for now.
- **What people say:** One commenter suggests OpenSandbox as a similar alternative, and another's feature comparison table of local agent sandboxes includes it.
- **Links:** [Repo](https://pypi.org/project/opensandbox/) · [Home](https://open-sandbox.ai)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49254688) · [2](https://news.ycombinator.com/item?id=47464670)

### smolagents executors

**library** · by Hugging Face · memory need unknown · runs on cpu, nvidia, apple · licence: unknown (PyPI metadata does not state it; check the LICENSE file) · released 2024-12 · maintained

- **What it does:** Local Python executor for code written by smolagents agents, with optional E2B and Docker executors chosen through the executor_type setting.
- **Good at:** The same agent can run locally, in E2B or in Docker by changing one setting.
- **Weak at:** The docs say local execution carries inherent risk and that only remote options give robust isolation. Docs for different versions show different setup steps.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://pypi.org/project/smolagents/) · [Home](https://huggingface.co/docs/smolagents/en/reference/python_executors)

### Arrakis

**tool-app** · by abshkbh (solo developer) · memory need unknown · runs on cpu · licence: AGPL-3.0 (per search summary) · released 2025-04 · stale

- **What it does:** Self-hostable service that runs code and GUI sessions inside microVMs, with a REST API, a Python SDK and an MCP server.
- **Good at:** Snapshots and rollback of a running sandbox, including GUI state.
- **Weak at:** Sources disagree on the hypervisor (cloud-hypervisor versus Firecracker), and recent activity was not checked, so the status is provisional. The status is inferred from the lack of any recent release found, not from a checked release log.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://ai.engineer/talks/arrakis-how-to-build-an-ai-sandbox-from-scratch)

### Daytona

**tool-app** · by Daytona · memory need unknown · runs on cpu · licence: AGPL-3.0 for the last open server release (one source names GPL, which conflicts); Python and TypeScript SDKs are Apache-2.0 · released 2025-04 · stale

- **What it does:** Sandbox platform that creates development environments and agent sandboxes from container images and exposes them through a client SDK.
- **Good at:** Mature SDK surface, and Inspect and Harbor both list Daytona as a sandbox provider.
- **Weak at:** The public open-source repository is no longer maintained, and the AGPL-3.0 server terms apply to anyone who runs or changes it. The hosted service is the main path.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://pypi.org/project/daytona/) · [Home](https://www.daytona.io/docs)

### Jupyter kernel gateway

**tool-app** · by Jupyter project · memory need unknown · runs on cpu, nvidia, apple · licence: BSD (PyPI classifier; exact clause not read) · released 2015-11 · stale

- **What it does:** Web server that starts Jupyter kernels and passes code execution requests from clients to them, which gives code agents stateful Python sessions.
- **Good at:** Familiar kernel model with state kept between cells, and it works with the standard Jupyter client libraries.
- **Weak at:** Not a security boundary: kernels run with the host's permissions unless they are wrapped in a container. The last PyPI release is from 2024-03.
- **What people say:** Users ask how to send code for execution to the kernel gateway over websocket, and how to pass and validate POST bodies in an endpoint served from a notebook.
- **Links:** [Home](https://pypi.org/project/jupyter-kernel-gateway/)
- **Discussion:** [1](https://stackoverflow.com/questions/48063156) · [2](https://stackoverflow.com/questions/50103156)

### Open Interpreter

**tool-app** · by Open Interpreter · memory need unknown · runs on cpu, nvidia, apple · licence: unknown: older sources say AGPL-3.0 for the Python project, and one 2026 review says the newer Rust codebase is Apache-2.0; not confirmed on a loaded page · released 2023-08 · stale

- **What it does:** Chat tool that lets a language model write and run code on the local machine, with an optional safe mode that scans generated code.
- **Good at:** Works with local model servers and offers a safe mode that scans generated code using semgrep, with an option to stop automatic execution.
- **Weak at:** The docs call safe mode experimental with no safety guarantee and point to Docker for real isolation. The last PyPI release is from 2024-10.
- **What people say:** One commenter uses its Python version as a general terminal helper. Another describes asking it to decrypt a file and run the needed command.
- **Links:** [Home](https://docs.openinterpreter.com/safety/safe-mode)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49124625) · [2](https://news.ycombinator.com/item?id=43298893)

## Where to watch

- <https://www.daytona.io/docs>
- <https://open-sandbox.ai>
- <https://developers.openai.com/codex/concepts/sandboxing>
- <https://pypi.org/project/microsandbox/>
- <https://pypi.org/project/e2b/>
