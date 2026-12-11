# Local image-generation front ends and node editors (ComfyUI, Forge, InvokeAI, SwarmUI, SD.Next, Krita AI Diffusion)

*Family: [Generation: image, 3D & animation](README.md) · 9 entries · maturity: moving-fast · researched 2026-12-10*

These are the applications people open to run image models on their own computer: a browser or desktop interface that loads checkpoints, LoRAs and control models, then runs text-to-image, image-to-image and inpainting jobs.

**Uses:** Text-to-image and image-to-image generation with SD 1.5, SDXL and Flux-family checkpoints on a local GPU; Inpainting, outpainting and region edits on an existing picture; Building repeatable multi-step pipelines (upscale, face fix, second pass) as saved graphs; Painting with generative fill and live canvas inside an image editor such as Krita; Running a local model server that other tools or scripts can call over HTTP

## State of play

Two styles dominate local use. Node editors, chiefly ComfyUI, expose every step as a graph node and are the usual choice for new model families, because new model support often lands there first. Form-based interfaces such as InvokeAI, SwarmUI, SD.Next and Easy Diffusion hide the graph behind panels and presets, which suits people who want a canvas or a set of controls rather than a wiring diagram. Krita AI Diffusion puts a ComfyUI-based backend inside a paint program. The older AUTOMATIC1111 web UI is in maintenance mode, and the original lllyasviel Forge repository had little activity after mid-2025; community forks of both exist and are maintained to different degrees. Apple-silicon users commonly use native apps such as Draw Things or Mochi Diffusion instead of Python stacks. Model licences, not the front end licence, decide what outputs can be used commercially.

## What's still missing

Setup is still a Python and CUDA or ROCm exercise on Windows and Linux, and custom node packs can conflict with each other or with a new model release. Custom-node repositories vary widely in licence and upkeep, so each one needs checking separately. Several apps are free to run but their own code licence is not always stated clearly on the project page; check the LICENSE file before bundling one. Front ends that depend on A1111 or Forge code can lag behind new model architectures.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ComfyUI](#comfyui) | tool-app | ? | ? | nvidia, amd, apple, cpu | GPL-3.0 | active |
| [ComfyUI-Manager](#comfyui-manager) | tool-app | ? | ? | nvidia, amd, apple, cpu | GPL-3.0-only | active |
| [Draw Things](#draw-things) | tool-app | ? | ? | apple, phone | freeware (licence not stated) | active |
| [Easy Diffusion](#easy-diffusion) | tool-app | ? | ? | nvidia, amd, cpu, apple | unknown | active |
| [InvokeAI](#invokeai) | tool-app | ? | ? | nvidia, amd, apple | Apache-2.0 | active |
| [Krita AI Diffusion](#krita-ai-diffusion) | tool-app | ? | ? | nvidia, amd, apple, cpu | GPL-3.0 | maintained |
| [Mochi Diffusion](#mochi-diffusion) | tool-app | ? | ? | apple | GPL-3.0 | maintained |
| [SD.Next](#sdnext) | tool-app | ? | ? | nvidia, amd, cpu | unknown | maintained |
| [SwarmUI](#swarmui) | tool-app | ? | ? | nvidia, amd | MIT | active |

## Entries

### ComfyUI

**tool-app** · by comfyanonymous and contributors · memory need unknown · runs on nvidia, amd, apple, cpu · licence: GPL-3.0 · released 2023 · active

- **What it does:** A node-based graph interface and inference engine for diffusion models. Each step is a node, and a whole workflow can be saved as a file and reloaded. It is the engine that several other front ends wrap, and the official site describes it as open source and free to run on your own computer.
- **Good at:** Fine control over every step of a pipeline, early support for new model families, and a very large ecosystem of custom nodes and saved workflows.
- **Weak at:** Steep learning curve for beginners, large graphs become hard to read, and custom node packs can break an install.
- **What people say:** Commenters use ComfyUI as a back end: one runs headless workflows through its API and has an AI assistant write the workflow JSON, and another runs it on a separate GPU machine. Another says open image models are quite good but need more setup than hosted tools.
- **Links:** [Hugging Face](https://huggingface.co/Comfy-Org) · [Home](https://docs.comfy.org/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50755824) · [2](https://news.ycombinator.com/item?id=50754064) · [3](https://news.ycombinator.com/item?id=50811289)

### ComfyUI-Manager

**tool-app** · by ltdrdata · memory need unknown · runs on nvidia, amd, apple, cpu · licence: GPL-3.0-only · released 2025-04 · active

- **What it does:** An add-on for ComfyUI that installs, updates and disables custom nodes and model files from inside the ComfyUI interface. It is distributed as a package and is the usual way people add node packs to a ComfyUI install.
- **Good at:** Lets users install and update node packs without using a terminal, and shows which packs are missing for a loaded workflow.
- **Weak at:** Installing many packs can leave dependency conflicts, and it depends on the ComfyUI version in use.
- **What people say:** Commenters say it makes new workflows easy to start by installing the custom nodes a loaded workflow needs, though it does not fully automate that step. One notes that recent security levels stop a public instance from accepting remote installs by default.
- **Links:** [Home](https://pypi.org/project/comfyui-manager/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=38468010) · [2](https://news.ycombinator.com/item?id=38876970) · [3](https://news.ycombinator.com/item?id=40626735)

### Draw Things

**tool-app** · by Draw Things, Inc. · memory need unknown · runs on apple, phone · licence: freeware (licence not stated) · released unknown · active

- **What it does:** A native app for iPhone, iPad and Mac that generates images and runs some model training on the device. Its free edition runs offline once models are downloaded, and an optional paid tier adds cloud compute.
- **Good at:** Works offline on Apple devices with a simple interface, including on phones.
- **Weak at:** The app code is not open source as far as this page shows, and advanced workflows are fewer than in node editors.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://drawthings.ai/)

### Easy Diffusion

**tool-app** · by easydiffusion project · memory need unknown · runs on nvidia, amd, cpu, apple · licence: unknown · released unknown · active

- **What it does:** A one-click installer and browser interface for running Stable Diffusion models on Windows, macOS and Linux. Its project blog describes ongoing work to move the engine to a native implementation with fewer Python dependencies.
- **Good at:** Simple installation and a short learning curve for people who want a browser UI without a node graph.
- **Weak at:** Fewer advanced controls than ComfyUI or InvokeAI, and the licence is not stated on the home page.
- **What people say:** Commenters value Easy Diffusion for its near one-click setup, with one saying they avoided the dependency trouble they hit elsewhere and got better images out of the box with the same models. Others report using it day to day for SDXL on modest VRAM.
- **Links:** [Home](https://easydiffusion.github.io/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42383586) · [2](https://news.ycombinator.com/item?id=37745036) · [3](https://news.ycombinator.com/item?id=36893069) · [4](https://news.ycombinator.com/item?id=36833353)

### InvokeAI

**tool-app** · by invoke-ai · memory need unknown · runs on nvidia, amd, apple · licence: Apache-2.0 · released unknown · active

- **What it does:** A self-hosted creative engine for image generation with a unified canvas, a model manager and an optional node-based workflow editor. It runs locally on Windows, macOS and Linux and is aimed at people who paint, edit and generate in one place.
- **Good at:** Canvas-style editing with inpainting and outpainting, a built-in model manager, and a node editor for more advanced work.
- **Weak at:** Fewer community extensions than ComfyUI, and new model families sometimes arrive later.
- **What people say:** Commenters describe InvokeAI's canvas-style interface as the easiest route for outpainting, regional and inpainting work. One user reports using it, alongside lemonade-server, for practical tasks such as rendering concept images for a renovation.
- **Links:** [Home](https://invoke-ai.github.io/InvokeAI/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49274809) · [2](https://news.ycombinator.com/item?id=48734580)

### Krita AI Diffusion

**tool-app** · by Acly · memory need unknown · runs on nvidia, amd, apple, cpu · licence: GPL-3.0 · released unknown · maintained

- **What it does:** A plugin for the open-source paint program Krita that adds generative tools such as text-to-image, inpainting and live painting. The plugin can install and launch a local ComfyUI server, or connect to one that is already running.
- **Good at:** Keeps generative steps inside a normal layered paint workflow, and can use the local ComfyUI engine without requiring graph editing.
- **Weak at:** Quality and speed depend on the ComfyUI backend and the model chosen; hardware requirements are not restated on the handbook page.
- **What people say:** One commenter calls the Krita AI Diffusion plugin a fun tool to use with ComfyUI managed through StabilityMatrix. Another advises against using it in commercial work, without giving a reason.
- **Links:** [Repo](https://github.com/Acly/krita-ai-diffusion) · [Home](https://docs.interstice.cloud/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46579560) · [2](https://news.ycombinator.com/item?id=44886958)
- **Popularity:** 10,986 GitHub stars · licence on record: GPL-3.0

### Mochi Diffusion

**tool-app** · by community · memory need unknown · runs on apple · licence: GPL-3.0 · released unknown · maintained

- **What it does:** A native macOS app that runs Stable Diffusion models in Apple's Core ML format on Apple silicon. Models must be in Core ML form, either downloaded or converted by the user; the app does not bundle them.
- **Good at:** Native Mac performance on Apple silicon with a simple interface and no Python setup.
- **Weak at:** Only macOS, and models must be prepared in Core ML format, which limits which newer model families are available.
- **What people say:** One commenter on an M1 MacBook reports Mochi Diffusion can match Automatic1111 image quality, but needs more time and memory than on Nvidia hardware.
- **Links:** [Home](https://apps.apple.com/app/id1666309574)
- **Discussion:** [1](https://news.ycombinator.com/item?id=37757327)

### SD.Next

**tool-app** · by vladmandic · memory need unknown · runs on nvidia, amd, cpu · licence: unknown · released unknown · maintained

- **What it does:** A web UI and server for Stable Diffusion-family image and video models that started as a fork of the AUTOMATIC1111 interface and has been independent since 2024. It supports several hardware backends, including NVIDIA, AMD, Intel and ONNX-based paths, and a large set of model families.
- **Good at:** Wide model coverage and several hardware backends in one interface, with a documented API.
- **Weak at:** Many options can overwhelm new users, and the licence is not confirmed on this page, so check the repository LICENSE file.
- **What people say:** Commenters describe SD.Next as an A1111 fork with a cleaned-up UI and a diffusers backend. One prefers its inpainting controls and notes it sometimes gets newer model support before A1111, while another says it runs on an older AMD card with memory-saving flags. One commenter worries the move to diffusers could break A1111 extensions.
- **Links:** [Home](https://vladmandic.github.io/sdnext-docs/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=38514246) · [2](https://news.ycombinator.com/item?id=38086434) · [3](https://news.ycombinator.com/item?id=37258573)

### SwarmUI

**tool-app** · by mcmonkeyprojects · memory need unknown · runs on nvidia, amd · licence: MIT · released unknown · active

- **What it does:** A web interface that puts a form-based generator on top of a backend it can install for you, most often ComfyUI. It can also use an AUTOMATIC1111 instance as its backend, and it handles image and some video and audio models through the same interface.
- **Good at:** Gives simple controls for common tasks while still exposing ComfyUI workflows, and can manage its own backend install.
- **Weak at:** Its feature set follows the backend it uses, and the installer pulls in other projects with their own licences.
- **What people say:** Commenters call SwarmUI an easy way to run ComfyUI-backed generation, with one saying it makes sharing workflows with less technical friends simple. Another praises its built-in SAM2 masking for inpainting, and one user reports it as the easiest way to run locally on a high-VRAM machine.
- **Links:** [Repo](https://github.com/mcmonkeyprojects/SwarmUI) · [Home](https://swarmui.net)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43000758) · [2](https://news.ycombinator.com/item?id=41683746) · [3](https://news.ycombinator.com/item?id=41142528)

## Where to watch

- <https://docs.comfy.org/>
- <https://github.com/mcmonkeyprojects/SwarmUI>
- <https://invoke-ai.github.io/InvokeAI/>
- <https://vladmandic.github.io/sdnext-docs/CHANGELOG>
- <https://github.com/Acly/krita-ai-diffusion/releases>
