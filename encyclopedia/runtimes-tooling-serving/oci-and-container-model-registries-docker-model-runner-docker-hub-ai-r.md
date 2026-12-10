# OCI and container model registries (Docker Model Runner, Docker Hub ai/, RamaLama)

*Family: [Runtimes, tooling & serving](README.md) · 7 entries · maturity: moving-fast · researched 2026-12-02*

Package model weights as OCI artifacts so ordinary container registries can store, version and distribute them, and run them with container-style tooling.

**Uses:** pull a model with the same auth and mirroring as container images; ship models to Kubernetes and CI; run models in rootless containers; version models together with datasets and code

## State of play

Docker Model Runner (DMR) stores models as OCI artifacts on Docker Hub (a curated ai/ namespace), GHCR or any OCI registry, and runs them with llama.cpp, vLLM or Diffusers; the artifact format keeps one uncompressed raw file per layer so it can be memory-mapped. RamaLama takes the opposite approach, running models inside rootless Podman or Docker containers and pulling from Hugging Face, ModelScope, Ollama or OCI registries. A CNCF-hosted ModelPack spec and the KitOps ModelKit format compete to be the vendor-neutral standard, and Docker has said it wants to harmonise with ModelPack. Open problems are that runtime config, LoRA adapters and multimodal projectors are not yet part of the Docker artifact, that the formats are still changing, and that Windows crash reports on DMR dominate its issue list.

## What's still missing

The registry story is still split between Docker's media types, ModelPack and KitOps; there is no widely adopted, runtime-neutral way to ship runtime config, LoRA adapters and multimodal projectors alongside a GGUF.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Docker Hub ai/ model catalog](#docker-hub-ai-model-catalog) | tool-app | 0.3 GB | ≤16 GB | cpu, nvidia, amd, apple | per-model licences carried as a licence layer in each artifact | active |
| [Docker Model Runner (DMR)](#docker-model-runner-dmr) | tool-app | 1 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 (the model-runner repo) | active |
| [KitOps / ModelKit](#kitops--modelkit) | tool-app | ? | ? | cpu | Apache-2.0 | active |
| [ModelPack specification](#modelpack-specification) | library | ? | ? | cpu | Apache-2.0 | active |
| [ORAS](#oras) | tool-app | ? | ? | cpu | Apache-2.0 | active |
| [Podman AI Lab](#podman-ai-lab) | tool-app | 2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [RamaLama](#ramalama) | tool-app | 2 GB | ≤16 GB | cpu, nvidia, amd, apple, npu | MIT | active |

## Entries

### Docker Hub ai/ model catalog

**tool-app** · by Docker · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: per-model licences carried as a licence layer in each artifact · released 2025 · active

- **What it does:** A curated namespace on Docker Hub of ready-to-run quantised models such as small SmolLM and Qwen variants, pulled with tags like ai/smollm2:360M-Q4_K_M.
- **Good at:** One-command pulls of small, pre-quantised GGUF models with predictable tags.
- **Weak at:** Curated rather than exhaustive; most people still pull from Hugging Face directly.
- **Research note (no link, unverified):** Docker says it intends to keep a first-class AI catalog on Hub.
- **Links:** [Paper](https://www.docker.com/blog/oci-artifacts-for-ai-model-packaging/) · [Home](https://docs.docker.com/ai/model-runner/)

### Docker Model Runner (DMR)

**tool-app** · by Docker · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 (the model-runner repo) · released 2025-03 · active

- **What it does:** Docker CLI plugin and API (docker model pull/run) that pulls models from Docker Hub, any OCI registry or Hugging Face and serves them through llama.cpp, vLLM (NVIDIA only) or Diffusers.
- **Good at:** Fits existing Docker workflows, Compose files and registry access controls; also available as a standalone dmr binary.
- **Weak at:** The API is unauthenticated, so anything that can reach it can pull and run models; on Mac and Windows engines run in a sandbox rather than a container; default context is small unless set.
- **What people say:** The main issue thread on Windows and WSL2 is a pile of 'llama.cpp terminated unexpectedly' crashes with differing causes. A maintainer reply there says model-runner is being deprecated in favour of a successor repo; the research could not confirm that elsewhere, so treat it as unverified.
- **Links:** [Repo](https://github.com/docker/model-runner) · [Home](https://docs.docker.com/ai/model-runner/)
- **Discussion:** [1](https://github.com/docker/model-runner/issues/479)
- **Popularity:** 670 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Designed for developers, Docker Model Runner streamlines the process of pulling, running, and serving large language models (LLMs) and other AI models directly from Docker Hub or any OCI-compliant registry.” [source](https://github.com/docker/model-runner)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47089908) · [2](https://news.ycombinator.com/item?id=48530275)

### KitOps / ModelKit

**tool-app** · by KitOps (CNCF project, Jozu) · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2024-02 · active

- **What it does:** CLI (kit) that bundles weights, datasets, code, prompts and config into a versioned ModelKit stored in any OCI registry, pullable layer by layer; also supports the ModelPack format.
- **Good at:** Treating a whole ML project (not just weights) as one signed, versioned OCI artifact.
- **Weak at:** Policy, scanning and audit features belong to the separate commercial Jozu Hub.
- **What people say:** Commenters describe KitOps as a CNCF project that packages models, datasets and code as OCI artifacts. One says its advantage over plain Docker is that only the dataset or model needed has to be pulled, and one who explored it praises its local dev mode and Python SDK.
- **Links:** [Repo](https://github.com/kitops-ml/kitops)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43680735) · [2](https://news.ycombinator.com/item?id=42807185)
- **Popularity:** 1,455 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “KitOps is a CNCF open source tool for packaging, versioning, and securely sharing AI/ML projects.” [source](https://github.com/kitops-ml/kitops)
- **When to use it, from the project's page** (picked by a model, not rewritten): “As part of the Kubernetes AI/ML technology stack, KitOps is the preferred solution for packaging, versioning, and managing AI assets in security-conscious enterprises, governments, and cloud operators who need to self-host AI models and agents.” “Teams in regulated industries use KitOps to scan and gate models before they reach production.” [source](https://github.com/kitops-ml/kitops)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41974322)

### ModelPack specification

**library** · by CNCF (ModelPack, LF Projects) · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2024-08 · active

- **What it does:** A vendor-neutral spec for packaging, distributing and running AI models in cloud-native environments on top of the OCI image spec, treating model files as opaque binaries so a model can be an OCI volume source in Kubernetes.
- **Good at:** Aims to be the shared standard so tools stop inventing media types.
- **Weak at:** No stated adoption by runtimes on its own page; the page names Harbor, Hugging Face, KitOps, Kubeflow, Ollama and ORAS only as hoped-for integrations.
- **What people say:** Docker's packaging post names ModelPack only as something to harmonise with.
- **Links:** [Repo](https://github.com/modelpack/model-spec)
- **Discussion:** [1](https://www.docker.com/blog/oci-artifacts-for-ai-model-packaging/)
- **Popularity:** 242 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The Cloud Native Computing Foundation's (CNCF) ModelPack project is a vendor-neutral, open source specification standard to package, distribute and run AI models in a cloud native environments.” [source](https://github.com/modelpack/model-spec)
- **Discussions that name it:** [1](https://github.com/modelpack/model-spec/issues/54) · [2](https://github.com/modelpack/model-spec/pull/184)

### ORAS

**tool-app** · by ORAS project (CNCF) · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2018-12 · active

- **What it does:** General OCI registry client for pushing and pulling arbitrary artifacts (including model files) to and from container registries.
- **Good at:** Plain, registry-agnostic transport for any file type.
- **Weak at:** No model awareness; you define the layout and metadata yourself.
- **What people say:** Commenters say storing arbitrary artifacts in OCI registries is now well supported, and point to ORAS as the tool for it. One built an OpenTofu state backend on ORAS, citing fewer moving parts than a separate state service.
- **Links:** [Repo](https://github.com/oras-project/oras)
- **Discussion:** [1](https://news.ycombinator.com/item?id=37226785) · [2](https://news.ycombinator.com/item?id=47269205)
- **Popularity:** 2,522 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/oras-project/oras/pull/1199) · [2](https://github.com/oras-project/oras/pull/1483) · [3](https://github.com/oras-project/oras/pull/1514) · [4](https://github.com/oras-project/oras/pull/1163) · [5](https://github.com/oras-project/oras/pull/1767)

### Podman AI Lab

**tool-app** · by Podman Desktop (Red Hat ecosystem) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2023-12 · active

- **What it does:** Podman Desktop extension for working with LLMs locally using containers: model catalog, playgrounds and recipe applications.
- **Good at:** Container-native desktop route for people already on Podman.
- **Weak at:** Small community compared with LM Studio or Ollama.
- **Links:** [Repo](https://github.com/containers/podman-desktop-extension-ai-lab)
- **Popularity:** 304 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Podman AI Lab is an open source extension for Podman Desktop to work with LLMs (Large Language Models) on a local environment.” “Podman AI Lab uses Podman machines to run inference servers for LLM models and AI applications.” [source](https://github.com/containers/podman-desktop-extension-ai-lab)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Podman AI Lab ships with a so-called Recipes Catalog that helps you navigate a number of core AI use cases and problem domains such as Chat Bots, Code Generators and Text Summarizers.” [source](https://github.com/containers/podman-desktop-extension-ai-lab)
- **Discussions that name it:** [1](https://github.com/containers/podman-desktop-extension-ai-lab/pull/1353) · [2](https://github.com/containers/podman-desktop-extension-ai-lab/pull/2949) · [3](https://github.com/containers/podman-desktop-extension-ai-lab/pull/771) · [4](https://github.com/containers/podman-desktop-extension-ai-lab/pull/204) · [5](https://github.com/containers/podman-desktop-extension-ai-lab/pull/1849)

### RamaLama

**tool-app** · by containers (Red Hat ecosystem, community) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, npu · licence: MIT · released 2024-07 · active

- **What it does:** Detects your GPU, pulls a matching container image and runs models in rootless Podman or Docker containers with no network access for run; engines are llama.cpp, vLLM and MLX (Mac, no container).
- **Good at:** Safer by default sandboxing; handles many accelerators (CUDA, ROCm, Vulkan, Intel, Ascend, Moore Threads); several transports including Hugging Face, ModelScope and OCI.
- **Weak at:** README warns to expect breaking changes; the Ollama transport is slated for removal; needs a container engine for several commands.
- **What people say:** One long Fedora issue describes a chat session crashing after a handful of prompts and later producing garbage output on a Gemma 3 4B model, with fixes found through runtime flags.
- **Links:** [Repo](https://github.com/containers/ramalama)
- **Discussion:** [1](https://github.com/containers/ramalama/issues/1914)
- **Popularity:** 3,124 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47790142) · [2](https://news.ycombinator.com/item?id=47790084) · [3](https://news.ycombinator.com/item?id=46196716)

## Where to watch

- docker/model-runner
- containers/ramalama
- modelpack/model-spec
- kitops-ml/kitops
- Docker Hub ai/ namespace
- r/docker and r/selfhosted
