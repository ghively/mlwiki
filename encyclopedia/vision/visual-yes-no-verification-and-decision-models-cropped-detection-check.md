# Visual yes/no verification and decision models (cropped-detection checks, false-alarm filtering, typed answers over image state)

*Family: [Vision](README.md) · 12 entries · maturity: early · researched 2026-12-02*

Looks at a crop or a frame and answers a narrow question, mostly yes/no or a typed value, such as 'is this really a person?' or 'is the garage door open?' to confirm or throw away a detector's output.

**Uses:** Filtering camera false alarms before alerting someone; Checking that a detected object is really the class claimed; Reading state: door open, light on, bin full; Gating expensive actions behind a visual confirmation

## State of play

There is no dedicated open 'verifier' model class; people assemble this from three parts. First, a small VLM (Qwen3-VL 2B/4B, Moondream, SmolVLM2, PaliGemma) asked a yes/no question on a crop. Second, a tiny supervised crop classifier trained on your own true/false-positive crops, which is faster and more consistent than a VLM. Third, structured output (JSON schema or grammar-constrained decoding in llama.cpp, Ollama or Outlines) so the answer is a parseable yes/no or enum. Home-automation tools (Frigate, LLM Vision, Viseron) glue these into NVR pipelines. Open questions: calibrated confidence from a small VLM, and avoiding long, narrative answers when you wanted a bool.

## What's still missing

No open, purpose-built small 'verifier' model with calibrated confidence; this is mostly assembled from general VLMs or custom crop classifiers. Overlaps heavily with the small-VLM and VQA categories already in the catalog.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Frigate GenAI review](#frigate-genai-review) | tool-app | 6 GB | ≤16 GB | cpu, nvidia, amd, npu | MIT | active |
| [llama.cpp grammar-constrained output (GBNF)](#llamacpp-grammar-constrained-output-gbnf) | library | 0.1 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | active |
| [LLM Vision (Home Assistant)](#llm-vision-home-assistant) | tool-app | 4 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [Moondream (query / detect skills)](#moondream-query--detect-skills) | neural-model | 2.5 GB | ≤16 GB | cpu, nvidia, apple, amd | Apache-2.0 | active |
| [ocr-decision-0.8b](#ocr-decision-08b) | neural-model | 1.7 GB | ≤16 GB | nvidia, cpu | apache-2.0 | active |
| [Ollama structured outputs](#ollama-structured-outputs) | tool-app | 0.1 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | active |
| [Outlines](#outlines) | library | 0.1 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [PaliGemma 2 (fine-tuned for yes/no)](#paligemma-2-fine-tuned-for-yesno) | neural-model | 4 GB | ≤16 GB | nvidia, apple | Gemma terms (gated) | maintained |
| [Qwen3-VL (2B / 4B) as verifier](#qwen3-vl-2b--4b-as-verifier) | neural-model | 3 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 | active |
| [SmolVLM2 (256M / 500M / 2.2B)](#smolvlm2-256m--500m--22b) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple, browser, phone | Apache-2.0 | maintained |
| [Ultralytics YOLO classification (crop verifier)](#ultralytics-yolo-classification-crop-verifier) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, phone, npu | AGPL-3.0 (enterprise licence available) | active |
| [Viseron](#viseron) | tool-app | 1 GB | ≤16 GB | cpu, nvidia, npu | MIT | active |

## Entries

### Frigate GenAI review

**tool-app** · by Frigate (open source NVR) · n/a (calls a local VLM) params · needs about 6 GB of memory (estimate) · runs on cpu, nvidia, amd, npu · licence: MIT · released 2019-01 · active

- **What it does:** Frigate's NVR can send object snapshots or review items to a local or cloud vision model for descriptions, chat and semantic search; supports Ollama, llama.cpp and OpenAI-compatible local servers.
- **Good at:** Summarising and describing detections from your own cameras with a local VLM.
- **Weak at:** The documentation describes descriptions and threat-level style summaries, not a dedicated false-positive filter; over-specific prompts can skew results.
- **What people say:** Docs recommend Qwen3-VL (4B example) and Gemma-family models and warn that 7B models want at least 8 GB and not CPU.
- **Links:** [Repo](https://github.com/blakeblackshear/frigate) · [Home](https://docs.frigate.video/configuration/genai/genai_config)
- **Discussion:** [1](https://docs.frigate.video/configuration/genai/genai_config)
- **Popularity:** 38,170 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “A complete and local NVR designed for Home Assistant with AI object detection.” [source](https://github.com/blakeblackshear/frigate)

### llama.cpp grammar-constrained output (GBNF)

**library** · by ggml-org · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2023-03 · active

- **What it does:** Lets a local VLM be forced to output only 'yes' or 'no' or a JSON enum with a grammar or schema.
- **Good at:** Guarantees parseable answers.
- **Weak at:** Does not make the answer more correct.
- **Research note (no link, unverified):** The GitHub tracker is the main public discussion.
- **Links:** [Repo](https://github.com/ggml-org/llama.cpp)
- **Popularity:** 137,067 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “The llama.cpp project is built on top of the ggml library.” [source](https://github.com/ggml-org/llama.cpp)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45346771) · [2](https://news.ycombinator.com/item?id=46653342)

### LLM Vision (Home Assistant)

**tool-app** · by valentinfrlch (community) · n/a (calls a VLM) params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-05 · active

- **What it does:** Home Assistant integration that sends images, video or Frigate events to a multimodal model (Ollama, Open WebUI, LocalAI or any OpenAI-compatible server) and returns text or sensor values.
- **Good at:** Turning 'is the car in the driveway?' questions into automations.
- **Weak at:** Its README does not describe structured yes/no output; much of the tracker is about cloud-provider errors.
- **Research note (no link, unverified):** The busiest threads are provider quota errors and blueprint problems rather than local-model quality.
- **Links:** [Repo](https://github.com/valentinfrlch/ha-llmvision)
- **Popularity:** 1,541 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “LLM Vision is a Home Assistant integration that uses multimodal large language models to analyze images, videos, live camera feeds, and Frigate events.” [source](https://github.com/valentinfrlch/ha-llmvision)

### Moondream (query / detect skills)

**neural-model** · by Moondream (m87-labs) · 1.9B params · needs about 2.5 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: Apache-2.0 · released 2024-03 · active

- **What it does:** Tiny VLM that answers visual questions and can return boxes, so a crop plus 'is this a dog? answer yes or no' is a typical use.
- **Good at:** Cheap per-frame checks on edge hardware.
- **Weak at:** Not calibrated; verbose answers unless constrained.
- **What people say:** Praised as a capable tiny VLM that can point, count, draw bounding boxes and reason about visual grounding, and one user calls it a beast. One reply says it is not as smart as frontier models but handles this kind of visual task. A GitHub issue asks for multi-image support in Moondream2.
- **Links:** [Hugging Face](https://huggingface.co/vikhyatk/moondream2) · [Repo](https://github.com/m87-labs/moondream)
- **Family** (as declared on Hugging Face): superseded by [moondream/moondream3-preview](https://huggingface.co/moondream/moondream3-preview)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48594235) · [2](https://news.ycombinator.com/item?id=48458089) · [3](https://news.ycombinator.com/item?id=48715538) · [4](https://news.ycombinator.com/item?id=49988784) · [5](https://github.com/m87-labs/moondream/issues/56)
- **Popularity:** 10,181 GitHub stars · 1,442 Hugging Face likes · 2,261,981 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50095781)

### ocr-decision-0.8b

**neural-model** · by davanstrien (built on OmniJev/OneJev1.6-0.8B, Qwen3.5-0.8B base) · 0.85B params · needs about 1.7 GB of memory (estimate) · runs on nvidia, cpu · licence: apache-2.0 · released 2026-11 · active

- **What it does:** Answers yes/no and multiple-choice questions about a page image and an optional OCR or PDF text transcription in one forward pass, without generating text. Used for pre-OCR page triage, checking embedded PDF text layers, and flagging hallucinated text, omissions and repetition loops in OCR output.
- **Good at:** Fast routing decisions on pages (blank, tables, equations, script, handwriting) and checking whether an existing transcription matches the page, with low per-page latency that allows many checks per page.
- **Weak at:** Catching omissions of only one or two lines on dense pages; default threshold is miscalibrated on dense prose, so users must set thresholds on their own validation sample.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/davanstrien/ocr-decision-0.8b)
- **Family** (as declared on Hugging Face): fine-tuned from [OmniJev/OneJev1.6-0.8B](https://huggingface.co/OmniJev/OneJev1.6-0.8B)
- **Popularity:** 36 Hugging Face likes · 369 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Pre-OCR triage & routing: detect blank pages, rotation, tables, figures, equations, handwriting, blackletter/Fraktur, script, and document type before choosing an OCR or extraction pipeline.” [source](https://huggingface.co/davanstrien/ocr-decision-0.8b)

### Ollama structured outputs

**tool-app** · by Ollama · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2023-06 · active

- **What it does:** Local model runner that supports JSON-schema constrained responses with vision models.
- **Good at:** Easy local VLM serving for Frigate or LLM Vision.
- **Weak at:** Model-specific vision support and quantisation quirks.
- **Research note (no link, unverified):** The GitHub tracker is the main public discussion.
- **Links:** [Repo](https://github.com/ollama/ollama)
- **Popularity:** 188,919 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49628636) · [2](https://news.ycombinator.com/item?id=44871641) · [3](https://news.ycombinator.com/item?id=44651850) · [4](https://news.ycombinator.com/item?id=43111708)

### Outlines

**library** · by dottxt · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2023-03 · active

- **What it does:** Structured-generation library (schemas, regex, choice) that constrains a model to typed answers.
- **Good at:** Typed outputs such as bool, enum and numeric values from Transformers or vLLM VLMs.
- **Weak at:** Adds integration work.
- **Research note (no link, unverified):** The GitHub tracker is the main public discussion.
- **Links:** [Repo](https://github.com/dottxt-ai/outlines)
- **Popularity:** 16,032 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Outlines guarantees structured outputs during generation — directly from any LLM.” [source](https://github.com/dottxt-ai/outlines)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9995097)

### PaliGemma 2 (fine-tuned for yes/no)

**neural-model** · by Google · 3B params · needs about 4 GB of memory (estimate) · runs on nvidia, apple · licence: Gemma terms (gated) · released 2024-12 · maintained

- **What it does:** Designed to be fine-tuned on narrow tasks; a binary-answer fine-tune on your own crops is a known recipe.
- **Good at:** A specialised yes/no verifier after fine-tuning.
- **Weak at:** Base checkpoints need training; gated.
- **What people say:** Used in a locally run Chrome image-description tool, which the author reports takes about 30 seconds per image on CPU. Also used as the vision part of a robot-arm project, and recommended as a VLM that can handle bounding boxes; one comment notes that fine-tuning tends to keep the model's earlier detection abilities.
- **Links:** [Hugging Face](https://huggingface.co/google/paligemma2-3b-pt-448)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47952901) · [2](https://news.ycombinator.com/item?id=42454048) · [3](https://news.ycombinator.com/item?id=42813653) · [4](https://news.ycombinator.com/item?id=40931881)
- **Popularity:** 60 Hugging Face likes · 5,927 recent downloads · licence on record: gemma

### Qwen3-VL (2B / 4B) as verifier

**neural-model** · by Alibaba Qwen · 2.1B / 4.4B params · needs about 3 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 · released 2025-10 · active

- **What it does:** Small instruct VLMs good enough to answer yes/no or return a JSON field about an image crop.
- **Good at:** Reliable instruction following and JSON output at small sizes; widely quantised.
- **Weak at:** Per-image latency is much higher than a classifier.
- **What people say:** Named by Frigate's documentation as a recommended local model.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct) · [Repo](https://github.com/QwenLM/Qwen3-VL)
- **Family** (as declared on Hugging Face): others here built on it: [Zero-To-CAD-Qwen3-VL-2B](../long-tail-domains/text-to-cad.md#zero-to-cad-qwen3-vl-2b), [FireRed-OCR](../documents-text/document-ocr-and-parsing-small-vlms.md#firered-ocr), [InternVLA-A1-3B](../robotics-games-simulation/robot-vision-language-action-policies.md#internvla-a1-3b), [Qwen3-VL-Embedding (2B / 8B)](../retrieval-embeddings/multimodal-embeddings-text-image-audio.md#qwen3-vl-embedding-2b--8b), [Qwen3-VL-Reranker-2B](../retrieval-embeddings/rerankers.md#qwen3-vl-reranker-2b), [Qwen3-VL-2B NABirds LoRA (vision-language fine-tune)](../science-bio-medical/bird-photo-classification.md#qwen3-vl-2b-nabirds-lora-vision-language-fine-tune) and 2 more
- **Discussion:** [1](https://docs.frigate.video/configuration/genai/genai_config)
- **Popularity:** 20,289 GitHub stars · 508 Hugging Face likes · 1,054,943 recent downloads · licence on record: apache-2.0

### SmolVLM2 (256M / 500M / 2.2B)

**neural-model** · by Hugging Face · 0.26B-2.2B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple, browser, phone · licence: Apache-2.0 · released 2025-02 · maintained

- **What it does:** Very small VLM family that fits on-device; usable for simple yes/no state checks.
- **Good at:** Smallest practical VLM for edge verification.
- **Weak at:** Weak on subtle or small details.
- **What people say:** Used as the number-recognition stage in a Roboflow sports-tracking notebook, and described as very fast thanks to its small size, which suits real-time video surveillance. Also mentioned as an interesting option next to CLIP for semantic search.
- **Links:** [Repo](https://github.com/huggingface/smollm)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46294477) · [2](https://news.ycombinator.com/item?id=43943706) · [3](https://news.ycombinator.com/item?id=44429236)
- **Popularity:** 3,970 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46766571)

### Ultralytics YOLO classification (crop verifier)

**neural-model** · by Ultralytics · ~2M-60M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, phone, npu · licence: AGPL-3.0 (enterprise licence available) · released 2023-01 · active

- **What it does:** Train a small image classifier on cropped true and false detections and run it as a second stage after the detector.
- **Good at:** Millisecond-level, consistent decisions once trained on your own data.
- **Weak at:** Needs labelled crops for each deployment; AGPL.
- **What people say:** Reported to give good results when fine-tuned for image classification and detection, with accuracy depending mainly on the quality of the labelled data.
- **Links:** [Repo](https://github.com/ultralytics/ultralytics)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39948279)
- **Popularity:** 63,976 GitHub stars · licence on record: AGPL-3.0

### Viseron

**tool-app** · by roflcoopter · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, npu · licence: MIT · released 2020-08 · active

- **What it does:** Self-hosted local NVR with object detection, image classification and face recognition components that can be chained.
- **Good at:** Fully local pipelines where a second classifier can confirm or reject a detection.
- **Weak at:** Smaller community than Frigate.
- **Research note (no link, unverified):** The GitHub tracker is the main public discussion.
- **Links:** [Repo](https://github.com/roflcoopter/viseron)
- **Popularity:** 3,749 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Self-hosted, local only NVR and AI Computer Vision software.” [source](https://github.com/roflcoopter/viseron)
- **When to use it, from the project's page** (picked by a model, not rewritten): “With features such as object detection, motion detection, face recognition and more, it gives you the power to keep an eye on your home, office or any other place you want to monitor.” [source](https://github.com/roflcoopter/viseron)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41782891) · [2](https://news.ycombinator.com/item?id=41778011) · [3](https://news.ycombinator.com/item?id=34408242)

## Where to watch

- docs.frigate.video
- github.com/valentinfrlch/ha-llmvision
- r/homeassistant
- r/LocalLLaMA
- github.com/blakeblackshear/frigate/discussions
