# Screen and GUI parsing

*Family: [Vision](README.md) · 23 entries · maturity: moving-fast · researched 2026-12-02*

Reads a screenshot and returns the clickable parts (buttons, fields, icons, text) as boxes and labels, or goes further and returns the pixel to click for an instruction.

**Uses:** Computer-use and browser agents; UI test automation; Accessibility tools and screen readers; Turning screens into structured data for a language model

## State of play

Two designs coexist. Parsers (OmniParser, IBM's ScreenParser, classic UIED) detect elements and label them so a separate language model can decide what to do. End-to-end grounding or agent VLMs (UI-TARS-1.5, Holo1.5, GUI-Actor, ShowUI, OS-Atlas, UGround, UI-Venus, MAI-UI, Microsoft's Fara1.5) take a screenshot and an instruction and output coordinates or actions directly; in the last year the best of these are 2B to 9B and fit a consumer GPU. Microsoft retrained OmniParser's icon detector in July 2026 and re-licensed it MIT, removing its old AGPL (Ultralytics) catch. Practitioners say general VLMs know what to click but often miss the exact pixel, which is why grounding-tuned models exist, and OmniParser users report setup and speed problems on Mac CPUs. The non-neural alternatives are still strong: OS accessibility trees give exact elements for free where apps expose them, and OCR (Tesseract, PaddleOCR) handles text.

## What's still missing

No small permissively licensed model gives pixel-accurate grounding on desktop apps with tiny icons; OmniParser-style parsers still need a separate planner; speed on CPU-only machines is poor.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [advnt-screen-parser](#advnt-screen-parser) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia | AGPL-3.0 | active |
| [AgentCPM-GUI (8B)](#agentcpm-gui-8b) | neural-model | 6 GB | ≤16 GB | nvidia, apple | Apache-2.0 | maintained |
| [Fara1.5 (4B / 9B)](#fara15-4b--9b) | neural-model | 3 GB | ≤16 GB | nvidia, apple, cpu | MIT | active |
| [Florence-2 (base 0.23B / large 0.77B)](#florence-2-base-023b--large-077b) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple, browser | MIT | maintained |
| [GUI-Actor (2B / 3B / 7B)](#gui-actor-2b--3b--7b) | neural-model | 2 GB | ≤16 GB | nvidia, apple | MIT | maintained |
| [Holo1.5 (3B / 7B)](#holo15-3b--7b) | neural-model | 3 GB | ≤16 GB | nvidia, apple, cpu | 7B Apache-2.0; 3B inherits the Qwen research licence; 72B non-commercial | maintained |
| [Magma-8B](#magma-8b) | neural-model | 9 GB | ≤16 GB | nvidia | MIT | maintained |
| [MAI-UI (2B / 8B)](#mai-ui-2b--8b) | neural-model | 2 GB | ≤16 GB | nvidia, apple | Apache-2.0 | active |
| [OmniParser (V2 / V3 detector)](#omniparser-v2--v3-detector) | neural-model | 3 GB | ≤16 GB | nvidia, cpu, apple | MIT (icon detector v3 and caption models); older Ultralytics detectors AGPL-3.0 | maintained |
| [OpenCUA-32B](#opencua-32b) | neural-model | 20 GB | 32 GB class | nvidia, apple | see model card | maintained |
| [OpenCUA-7B](#opencua-7b) | neural-model | 9 GB | ≤16 GB | nvidia, apple | MIT | maintained |
| [OS accessibility trees (AT-SPI, UI Automation, AXUIElement)](#os-accessibility-trees-at-spi-ui-automation-axuielement) | classical-method | 10 MB | ≤16 GB | cpu | built into the OS | active |
| [PaddleOCR / Tesseract (text layer)](#paddleocr--tesseract-text-layer) | library | 0.2 GB | ≤16 GB | cpu, nvidia, phone | Apache-2.0 | active |
| [Qwen3-VL as a general screen reader](#qwen3-vl-as-a-general-screen-reader) | neural-model | 2 GB | ≤16 GB | nvidia, apple, amd, cpu | Apache-2.0 | maintained |
| [Qwen3-VL-32B-Instruct (Q4_K_M)](#qwen3-vl-32b-instruct-q4_k_m) | neural-model | 22 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 (check card) | active |
| [ScreenParser (docling-project)](#screenparser-docling-project) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 on the card (built on Ultralytics YOLO11, normally AGPL-3.0 - check) | active |
| [ShowUI-2B](#showui-2b) | neural-model | 2 GB | ≤16 GB | nvidia, apple, cpu | MIT | maintained |
| [UI-TARS-1.5 (7B) and UI-TARS 2B-SFT](#ui-tars-15-7b-and-ui-tars-2b-sft) | neural-model | 5 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | maintained |
| [UI-Venus 1.5 (2B / 8B) and UI-Venus-2 (9B)](#ui-venus-15-2b--8b-and-ui-venus-2-9b) | neural-model | 2 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [CogAgent-9B (20241220)](#cogagent-9b-20241220) | neural-model | 9 GB | ≤16 GB | nvidia | Custom (other) | stale |
| [OS-Atlas (4B / 7B)](#os-atlas-4b--7b) | neural-model | 3 GB | ≤16 GB | nvidia, apple | Apache-2.0 | stale |
| [UGround-V1 (2B / 7B)](#uground-v1-2b--7b) | neural-model | 2 GB | ≤16 GB | nvidia, apple | Apache-2.0 | stale |
| [UIED (UI Element Detection)](#uied-ui-element-detection) | classical-method | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | stale |

## Entries

### advnt-screen-parser

**neural-model** · by arthuryeti · unknown (object detector) params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia · licence: AGPL-3.0 · released 2026-11 · active

- **What it does:** Object-detection model for screen elements uploaded in late November 2026.
- **Good at:** Another open detector option.
- **Weak at:** No documented training data or evaluation was read; AGPL; zero downloads at time of research.
- **Research note (no link, unverified):** Brand new.
- **Links:** [Hugging Face](https://huggingface.co/arthuryeti/advnt-screen-parser)
- **Family** (as declared on Hugging Face): quantized from [Ultralytics/YOLO11](https://huggingface.co/Ultralytics/YOLO11)
- **Popularity:** 5 Hugging Face likes · licence on record: agpl-3.0

### AgentCPM-GUI (8B)

**neural-model** · by OpenBMB · 8B params · needs about 6 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2025-05 · maintained

- **What it does:** On-device GUI agent for operating Android apps, tuned with reinforcement fine-tuning for efficient task execution.
- **Good at:** Mobile app control with compact action outputs.
- **Weak at:** Android-focused; 8B is heavy for actual phones.
- **What people say:** Users report install trouble, with the DeepSpeed build failing, and the stack does not support Apple Silicon Macs. Training users see an RFT run stall at low GPU utilization, and others note that the thought text sometimes disagrees with the predicted tap point.
- **Links:** [Repo](https://github.com/OpenBMB/AgentCPM-GUI)
- **Discussion:** [1](https://github.com/OpenBMB/AgentCPM-GUI/issues/26) · [2](https://github.com/OpenBMB/AgentCPM-GUI/issues/7) · [3](https://github.com/OpenBMB/AgentCPM-GUI/issues/64) · [4](https://github.com/OpenBMB/AgentCPM-GUI/issues/6)
- **Popularity:** 1,438 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Built on MiniCPM-V with 8 billion parameters, it accepts smartphone screenshots as input and autonomously executes user-specified tasks.” [source](https://github.com/OpenBMB/AgentCPM-GUI)

### Fara1.5 (4B / 9B)

**neural-model** · by Microsoft Research · 4B / 9.4B (27B also exists but is too large) params · needs about 3 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT · released 2026-05 · active

- **What it does:** Vision-only web computer-use agent fine-tuned from Qwen3.5; it reads browser screenshots and emits click, type, scroll and search tool calls, and is trained to stop and ask before payments, sign-ins or other irreversible steps.
- **Good at:** End-to-end web tasks from screenshots alone; MIT; small models with GGUF builds.
- **Weak at:** Must be used with Microsoft's harness (Magentic-Lite or the fara CLI); web-browser focused.
- **What people say:** Windows users have hit problems running it, including a headful launch that tried to start Xvfb and a vllm dependency that failed to build; fixes for the Windows path were merged. One commenter reports a GGUF build of the model running well in a third-party chat app.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/Fara1.5-9B) · [Repo](https://github.com/microsoft/fara)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3.5 small family (0.8B, 2B, 4B, 9B) and Qwen3-4B-Instruct-2507](../agents-safety/tool-function-calling-small-llms.md#qwen35-small-family-08b-2b-4b-9b-and-qwen3-4b-instruct-2507)
- **Discussion:** [1](https://github.com/microsoft/fara/pull/19) · [2](https://github.com/microsoft/fara/pull/40) · [3](https://github.com/microsoft/fara/issues/21) · [4](https://github.com/microsoft/fara/issues/86)
- **Popularity:** 6,262 GitHub stars · 61 Hugging Face likes · 6,596 recent downloads · licence on record: mit

### Florence-2 (base 0.23B / large 0.77B)

**neural-model** · by Microsoft · 231M / 770M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: MIT · released 2024-06 · maintained

- **What it does:** Small vision foundation model for captioning, detection and grounding; the OmniParser captioner is a fine-tune of it.
- **Good at:** Tiny, fast, MIT; good starting point for UI-element captioning or detection fine-tunes.
- **Weak at:** Not a GUI agent by itself; needs fine-tuning for screens.
- **What people say:** Practitioners praise Florence-2 as surprisingly capable for its size and easy to fine-tune for a specific document type. One commenter found its captions more descriptive than LLaVA's, while another notes the base model is small enough for a browser demo but not very smart.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/Florence-2-base) · [Paper](https://arxiv.org/abs/2311.06242)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42978179) · [2](https://news.ycombinator.com/item?id=41774036) · [3](https://news.ycombinator.com/item?id=47659383)
- **Popularity:** 421 Hugging Face likes · 21,332,930 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “Florence-2 is an advanced vision foundation model that uses a prompt-based approach to handle a wide range of vision and vision-language tasks.” [source](https://huggingface.co/microsoft/Florence-2-base)

### GUI-Actor (2B / 3B / 7B)

**neural-model** · by Microsoft · 2B / 3.8B / 8.4B params · needs about 2 GB of memory (estimate) · runs on nvidia, apple · licence: MIT · released 2025-06 · maintained

- **What it does:** Coordinate-free GUI grounding: instead of generating pixel numbers, an attention head points at the target region; a 2B verifier model re-checks candidates.
- **Good at:** Avoids the pixel-coordinate errors that plague generic VLMs; MIT; sizes from 2B.
- **Weak at:** Grounding only (no agent loop); needs Qwen2-VL/2.5-VL runtime.
- **What people say:** A 2026 grounding paper lists it as a coordinate-free specialist compared with UI-TARS-1.5-7B.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/GUI-Actor-3B-Qwen2.5-VL) · [Repo](https://github.com/microsoft/GUI-Actor)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen2.5-VL-3B](../vision/video-question-answering-small-video-llms.md#qwen25-vl-3b)
- **Discussion:** [1](https://arxiv.org/pdf/2610.05185)
- **Popularity:** 424 GitHub stars · 12 Hugging Face likes · 908 recent downloads · licence on record: mit

### Holo1.5 (3B / 7B)

**neural-model** · by H Company · 3.8B / 8.3B (72B also exists but is too large) params · needs about 3 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: 7B Apache-2.0; 3B inherits the Qwen research licence; 72B non-commercial · released 2025-09 · maintained

- **What it does:** Qwen2.5-VL-based models specialised in UI localisation and UI question answering across web, desktop and mobile, aimed at computer-use agents such as Surfer-H.
- **Good at:** Accurate element localisation for its size; 7B is fully Apache-2.0.
- **Weak at:** Licences differ by size; smaller community than UI-TARS.
- **What people say:** Hacker News post at release; the 7B appears in grounding comparison papers alongside UI-TARS-1.5-7B.
- **Links:** [Hugging Face](https://huggingface.co/Hcompany/Holo1.5-7B) · [Repo](https://github.com/hcompai/hai-cookbook)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen2.5-VL 3B / 7B](../vision/small-vision-language-models-image-chat.md#qwen25-vl-3b--7b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45247631)
- **Popularity:** 82 GitHub stars · 95 Hugging Face likes · 614 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45247632)

### Magma-8B

**neural-model** · by Microsoft · 8.9B params · needs about 9 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2025-02 · maintained

- **What it does:** Multimodal agent foundation model for UI navigation and robot manipulation, using set-of-mark and trace-of-mark prompting.
- **Good at:** UI action prediction and robotics in one model.
- **Weak at:** Older than the UI-TARS and Qwen3-VL family; custom code.
- **Research note (no link, unverified):** Several community UI-agent Spaces use it alongside OmniParser.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/Magma-8B) · [Paper](https://arxiv.org/abs/2502.13130)
- **Popularity:** 419 Hugging Face likes · 873 recent downloads · licence on record: mit

### MAI-UI (2B / 8B)

**neural-model** · by Alibaba Tongyi · 2.1B / 8.8B params · needs about 2 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2025-12 · active

- **What it does:** Foundation GUI agents that add user interaction and MCP tool calls to navigation and use a device-cloud routing design; 32B and 235B siblings exist but are too large.
- **Good at:** Agent loop plus grounding; served with vLLM; GGUF builds.
- **Weak at:** Training and deployment pipeline is heavy; community validation is light.
- **Research note (no link, unverified):** Nearly 200 Hub likes for the 8B.
- **Links:** [Hugging Face](https://huggingface.co/Tongyi-MAI/MAI-UI-8B)
- **Popularity:** 194 Hugging Face likes · 17,095 recent downloads · licence on record: apache-2.0

### OmniParser (V2 / V3 detector)

**neural-model** · by Microsoft · YOLOv9-E detector plus Florence-2-based captioner (about 0.25B) params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: MIT (icon detector v3 and caption models); older Ultralytics detectors AGPL-3.0 · released 2024-10 · maintained

- **What it does:** Pure-vision screen parser: finds interactable regions, captions them with a small vision model, adds OCR text, and returns a structured element list that any LLM can reason over; OmniTool wires it to a Windows 11 VM.
- **Good at:** Turns any screenshot into a labelled list for a text-only or tool-calling LLM; small enough for a laptop GPU; the repo now states MIT for both detector and captioner.
- **Weak at:** Slow on CPU (users on M3 Macs waited hours); Chinese OCR errors and install snags (PaddleOCR pins, Florence-2 fix); the pipeline needs a separate reasoning model.
- **What people say:** The two Hacker News launch threads were warm but practical. GitHub issues are mostly install and speed: several users report no output on a MacBook M3 and one on Windows says they waited 12 hours, while OmniTool VM boot problems dominate the comment counts.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/OmniParser-v2.0) · [Repo](https://github.com/microsoft/OmniParser) · [Paper](https://arxiv.org/abs/2408.00203) · [Home](https://microsoft.github.io/OmniParser/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43061423) · [2](https://news.ycombinator.com/item?id=41948433) · [3](https://github.com/microsoft/OmniParser/issues/187) · [4](https://github.com/microsoft/OmniParser/issues/27)
- **Popularity:** 25,666 GitHub stars · 1,358 Hugging Face likes · 3,791 recent downloads · licence on record: mit
- **When to use it, from the project's page** (picked by a model, not rewritten): “OmniParser is intended to be used on various screenshots, which includes both PC and Phone, and also on various applications.” [source](https://huggingface.co/microsoft/OmniParser-v2.0)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46130230) · [2](https://news.ycombinator.com/item?id=45077363) · [3](https://news.ycombinator.com/item?id=45076835) · [4](https://news.ycombinator.com/item?id=43990311) · [5](https://news.ycombinator.com/item?id=43969412)

### OpenCUA-32B

**neural-model** · by XLANG Lab · 32B params · needs about 20 GB of memory (estimate) · runs on nvidia, apple · licence: see model card · released 2025-08 · maintained

- **What it does:** Computer-use agent that reads screenshots and emits actions. Official weights are bf16 (about 64 GB); the 20 GB figure assumes a community Q4 build, none seen by me.
- **Good at:** Open GUI agent at 32B.
- **Weak at:** No official quant; Q4 estimate unverified.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/xlangai/OpenCUA-32B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen2.5-VL-32B-Instruct](../mid-size-single-job-llms/mid-size-vision-language-models.md#qwen25-vl-32b-instruct)
- **Popularity:** 29 Hugging Face likes · 258 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “OpenCUA models (OpenCUA-7B, OpenCUA-32B, and OpenCUA-72B) are end-to-end computer-use foundation models that can produce executable actions in the computer environments with great planning and grounding capabilities.” [source](https://huggingface.co/xlangai/OpenCUA-32B)

### OpenCUA-7B

**neural-model** · by XLANG Lab (HKU) · 8.3B params · needs about 9 GB of memory (estimate) · runs on nvidia, apple · licence: MIT · released 2025-08 · maintained

- **What it does:** Open computer-use agent and GUI grounding model fine-tuned from Qwen2.5-VL-7B on the AgentNet dataset.
- **Good at:** Open data and recipe; grounding plus action planning.
- **Weak at:** Needs quantising for 16 GB; custom code.
- **Research note (no link, unverified):** About 460K downloads.
- **Links:** [Hugging Face](https://huggingface.co/xlangai/OpenCUA-7B) · [Paper](https://arxiv.org/abs/2508.09123)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen2.5-VL 3B / 7B](../vision/small-vision-language-models-image-chat.md#qwen25-vl-3b--7b)
- **Popularity:** 34 Hugging Face likes · 10,598 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “OpenCUA models (OpenCUA-7B, OpenCUA-32B, and OpenCUA-72B) are end-to-end computer-use foundation models that can produce executable actions in the computer environments with great planning and grounding capabilities.” [source](https://huggingface.co/xlangai/OpenCUA-7B)

### OS accessibility trees (AT-SPI, UI Automation, AXUIElement)

**classical-method** · by OS vendors · needs about 10 MB of memory (estimate) · runs on cpu · licence: built into the OS · released unknown · active

- **What it does:** Operating-system APIs that expose the real element tree (role, name, state, bounds) of an app without looking at pixels.
- **Good at:** Exact, cheap and reliable where an app implements it; no model needed.
- **Weak at:** Games, canvases, remote desktops and Electron apps often expose little; trees can be huge.
- **Research note (no link, unverified):** Agent builders combine it with vision parsing because pure-vision models misread small controls.

### PaddleOCR / Tesseract (text layer)

**library** · by PaddlePaddle / Tesseract community · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: Apache-2.0 · released 2014-08 · active

- **What it does:** OCR engines that supply the text and boxes in most screen-parsing pipelines, including OmniParser.
- **Good at:** Fast, accurate text extraction; 100+ languages in PaddleOCR; Apache-2.0.
- **Weak at:** Do not understand icons or layout; Chinese edge cases and version pinning cause issues in OmniParser.
- **What people say:** PaddleOCR (about 94k GitHub stars) and Tesseract (about 78k) are the defaults; OmniParser contributors had to patch PaddleOCR 2.9+ argument changes.
- **Links:** [Repo](https://github.com/PaddlePaddle/PaddleOCR) · [Home](https://github.com/tesseract-ocr/tesseract)
- **Discussion:** [1](https://github.com/microsoft/OmniParser/pull/349)
- **Popularity:** 93,646 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46698066) · [2](https://news.ycombinator.com/item?id=45744557)

### Qwen3-VL as a general screen reader

**neural-model** · by Alibaba Qwen · 2B to 8B params · needs about 2 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-10 · maintained

- **What it does:** General multimodal model that people use out of the box to describe screens and suggest the next action; for a locally hosted agent it is the usual fallback when no GUI-tuned model is installed.
- **Good at:** Reads screens, tables and small text well and understands instructions.
- **Weak at:** Pixel-exact click coordinates are unreliable without grounding-specific tuning.
- **What people say:** A Hacker News user uploading Citrix screenshots says it knows what to click but struggles to return accurate pixel coordinates.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct)
- **Family** (as declared on Hugging Face): others here built on it: [UnifiedReward (2.0, Edit, Think, Flex)](../generation-image-3d-animation/generated-image-preference-and-reward-scorers-pickscore-imagereward-hp.md#unifiedreward-20-edit-think-flex), [Qwen3-VL-Embedding-8B (bf16)](../retrieval-embeddings/text-embeddings.md#qwen3-vl-embedding-8b-bf16), [Qwen3-VL-Reranker-8B (bf16)](../retrieval-embeddings/rerankers.md#qwen3-vl-reranker-8b-bf16), [TimeLens (7B and 8B)](../vision/video-moment-retrieval-and-highlight-detection.md#timelens-7b-and-8b), [Qwen3-VL-8B-Instruct (bf16)](../vision/small-vision-language-models-image-chat.md#qwen3-vl-8b-instruct-bf16)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46094606)
- **Popularity:** 1,229 Hugging Face likes · 3,831,491 recent downloads · licence on record: apache-2.0

### Qwen3-VL-32B-Instruct (Q4_K_M)

**neural-model** · by Alibaba Qwen · 32B params · needs about 22 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 (check card) · released 2025-10 · active

- **What it does:** General VLM with trained GUI-agent and screen-reading skills.
- **Good at:** Screen understanding plus grounding.
- **Weak at:** Not a dedicated action model.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Qwen3-VL-32B-Instruct-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen/Qwen3-VL-32B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct)
- **Popularity:** 31 Hugging Face likes · 28,606 recent downloads · licence on record: apache-2.0

### ScreenParser (docling-project)

**neural-model** · by IBM Research and ETH Zurich · about 25M (YOLO11-L) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 on the card (built on Ultralytics YOLO11, normally AGPL-3.0 - check) · released 2026-02 · active

- **What it does:** YOLO11-L detector with 55 UI element classes (button, navigation bar, table, chart, text input and more) trained at 1280 px on over a million web screenshots (ScreenParse v2).
- **Good at:** Dense, many-class element detection for web pages with an open dataset behind it.
- **Weak at:** Web-centric, not mobile or desktop apps; licence statement versus YOLO11 base needs checking.
- **Research note (no link, unverified):** Small adoption so far (about a thousand downloads).
- **Links:** [Hugging Face](https://huggingface.co/docling-project/ScreenParser) · [Paper](https://arxiv.org/abs/2602.14276)
- **Popularity:** 16 Hugging Face likes · 3,620 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “ScreenParser is a YOLO-based UI element detector fine-tuned on ScreenParse, a large-scale dataset of web page screenshots with dense UI annotations across 55 UI element classes.” “ScreenParser is a YOLO11-Large model fine-tuned at 1280px resolution on ScreenParse v2.” [source](https://huggingface.co/docling-project/ScreenParser)

### ShowUI-2B

**neural-model** · by Show Lab (NUS) · 2B (Qwen2-VL base) params · needs about 2 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT · released 2024-11 · maintained

- **What it does:** CVPR 2025 vision-language-action model for GUI agents with UI-guided token selection to cut compute; Q4 GGUF builds exist.
- **Good at:** Very small and fast for grounding and navigation on web and mobile screens.
- **Weak at:** Older than 2026 releases; MIT.
- **What people say:** Reproduction reports are mostly negative: evaluation on Mind2Web and AITW scores come out well below the reported figures, with many format-wrong warnings. A GGUF build on Hugging Face inference endpoints produced odd output, and the test notebook hit a runtime error in generate.
- **Links:** [Hugging Face](https://huggingface.co/showlab/ShowUI-2B) · [Repo](https://github.com/showlab/ShowUI)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2-VL-2B-Instruct](https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct)
- **Discussion:** [1](https://github.com/showlab/ShowUI/issues/65) · [2](https://github.com/showlab/ShowUI/issues/68) · [3](https://github.com/showlab/ShowUI/issues/51) · [4](https://github.com/showlab/ShowUI/issues/43)
- **Popularity:** 1,934 GitHub stars · 284 Hugging Face likes · 2,206 recent downloads · licence on record: mit

### UI-TARS-1.5 (7B) and UI-TARS 2B-SFT

**neural-model** · by ByteDance Seed · 8.3B (7B) / 2.4B (2B) params · needs about 5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2025-04 · maintained

- **What it does:** Native GUI agent VLM that reads a screenshot and emits grounded actions with its own reasoning; the 7B is the most downloaded open GUI model, with GGUF builds, and a desktop app exists.
- **Good at:** Strong open baseline for both grounding and multi-step agent control; 7B quantises to about 5 GB; Apache-2.0.
- **Weak at:** Repos archived in 2026, so no further updates; later models such as Holo1.5 and UI-Venus report stronger grounding.
- **What people say:** Over 600 likes and 228k recent downloads for the 7B. Comparison papers use it as the small open baseline against newer grounding models such as GUI-Actor and Holo1.5.
- **Links:** [Hugging Face](https://huggingface.co/ByteDance-Seed/UI-TARS-1.5-7B) · [Repo](https://github.com/bytedance/UI-TARS) · [Home](https://seed-tars.com/1.5/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43719311) · [2](https://news.ycombinator.com/item?id=42806473)
- **Popularity:** 11,705 GitHub stars · 626 Hugging Face likes · 228,360 recent downloads · licence on record: apache-2.0

### UI-Venus 1.5 (2B / 8B) and UI-Venus-2 (9B)

**neural-model** · by inclusionAI (Ant Group) · 2.4B to 9B params · needs about 2 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** End-to-end GUI agent family covering grounding and navigation, with dense 2B/8B, a 30B-A3B MoE and a newer 9B with bartowski GGUF builds.
- **Good at:** Recent, claims state-of-the-art grounding for its size class; small 2B member.
- **Weak at:** The 30B-A3B member exceeds the size limit; vendor benchmark claims only.
- **What people say:** Users report that the 7B Navi variant formats actions less consistently than the 72B version, and some struggle to reproduce the paper's AndroidControl scores. Others ask whether the models cover desktop actions, since the action space looks mobile-only.
- **Links:** [Hugging Face](https://huggingface.co/inclusionAI/UI-Venus-1.5-2B) · [Repo](https://github.com/inclusionAI/UI-Venus)
- **Discussion:** [1](https://github.com/inclusionAI/UI-Venus/issues/17) · [2](https://github.com/inclusionAI/UI-Venus/issues/9) · [3](https://github.com/inclusionAI/UI-Venus/issues/3)
- **Popularity:** 1,082 GitHub stars · 43 Hugging Face likes · 3,452 recent downloads · licence on record: apache-2.0

### CogAgent-9B (20241220)

**neural-model** · by Zhipu AI (zai-org) · 13.9B listed on the Hub params · needs about 9 GB of memory (estimate) · runs on nvidia · licence: Custom (other) · released 2024-12 · stale

- **What it does:** GUI agent VLM built on GLM-4V-9B that reads screenshots and emits actions.
- **Good at:** Bilingual English and Chinese GUI tasks.
- **Weak at:** Non-standard licence; older; the Hub shows 13.9B stored parameters so it needs quantising.
- **Research note (no link, unverified):** Low download count (about 18K) next to UI-TARS, which suggests most people moved on.
- **Links:** [Hugging Face](https://huggingface.co/zai-org/cogagent-9b-20241220) · [Paper](https://arxiv.org/abs/2312.08914)
- **Family** (as declared on Hugging Face): fine-tuned from [zai-org/glm-4v-9b](https://huggingface.co/zai-org/glm-4v-9b)
- **Popularity:** 55 Hugging Face likes · 502 recent downloads · licence on record: other

### OS-Atlas (4B / 7B)

**neural-model** · by OS-Copilot (Shanghai AI Lab) · 4.1B / 8.3B params · needs about 3 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2024-11 · stale

- **What it does:** Foundation action models for GUI grounding across web, desktop and mobile, trained on a large cross-platform element dataset.
- **Good at:** Multi-platform grounding data and recipe.
- **Weak at:** Repo last pushed April 2025; superseded by newer grounding models.
- **Research note (no link, unverified):** Mostly cited in later comparison papers.
- **Links:** [Hugging Face](https://huggingface.co/OS-Copilot/OS-Atlas-Base-7B) · [Repo](https://github.com/OS-Copilot/OS-Atlas)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2-VL-7B-Instruct](https://huggingface.co/Qwen/Qwen2-VL-7B-Instruct)
- **Popularity:** 462 GitHub stars · 41 Hugging Face likes · 562 recent downloads · licence on record: apache-2.0

### UGround-V1 (2B / 7B)

**neural-model** · by OSU NLP Group · 2.2B / 8.3B params · needs about 2 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2025-01 · stale

- **What it does:** Universal visual grounding model that converts a text description of a screen element into its coordinates, used with a separate planner LLM.
- **Good at:** Pairs with any planner model; GGUF builds exist.
- **Weak at:** Grounding only; older.
- **Research note (no link, unverified):** Referenced in agent papers.
- **Links:** [Hugging Face](https://huggingface.co/osunlp/UGround-V1-2B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2-VL-2B](https://huggingface.co/Qwen/Qwen2-VL-2B)
- **Popularity:** 11 Hugging Face likes · 1,350 recent downloads · licence on record: apache-2.0

### UIED (UI Element Detection)

**classical-method** · by Mulong Xie · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2020-02 · stale

- **What it does:** Detects GUI elements with old-fashioned computer vision (edge and connected-component analysis plus text detection) rather than a neural detector.
- **Good at:** No GPU or training; deterministic boxes on clean UIs.
- **Weak at:** Struggles with gradients, images and dark-mode themes; unmaintained since 2023.
- **Research note (no link, unverified):** Cited as a pre-neural baseline in later GUI work.
- **Links:** [Repo](https://github.com/MulongXie/UIED)
- **Popularity:** 556 GitHub stars · licence on record: Apache-2.0

## Where to watch

- microsoft/OmniParser releases
- Hugging Face image-text-to-text models tagged GUI or computer-use
- ScreenSpot-Pro and OSWorld-G leaderboards (for new model names only)
- ByteDance Seed, H Company, inclusionAI, Tongyi and Microsoft Research orgs
- docling-project/screenparse dataset
