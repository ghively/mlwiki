# Visual grounding and pointing (referring expressions to boxes or points)

*Family: [Vision](README.md) · 16 entries · maturity: moving-fast · researched 2026-12-10*

Takes an image plus a phrase such as 'the red mug left of the laptop' and returns the box or the pixel point(s) where it is.

**Uses:** Pointing a robot or a UI agent at a named object; Turning a text prompt into boxes for auto-labelling; Finding a person or object described in a sentence; Counting by pointing at each instance; Cropping a region before a second model looks at it

## State of play

Two families coexist. Dedicated grounding detectors (Grounding DINO and its MMDetection re-trainings) are small, run on CPU or a modest GPU and give boxes for short noun phrases. General small vision-language models (Qwen3-VL, Molmo and MolmoPoint, Florence-2, PaliGemma 2, Moondream, Rex-Omni) emit boxes or points as text or special tokens and handle longer, relational phrases. The recent shift is toward points (Molmo, MolmoPoint, Rex-Omni's 'next point prediction') because they are cheap to emit and good for counting and GUI clicking. Output format is model-specific (inline text boxes, normalised 0-1000 coordinates, special tokens), so swapping models usually means rewriting the parser. Open gaps are long-referring-expression reliability in the sub-4B range and any ONNX/TensorRT export story for the DETR-style grounders.

## What's still missing

UI/GUI grounding models are covered under screen parsing. No tiny (<1B) model is good at long relational referring phrases; the DETR-style grounders have no maintained ONNX/TensorRT export.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Florence-2 (base / large)](#florence-2-base--large) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | maintained |
| [Grounding DINO (tiny / base)](#grounding-dino-tiny--base) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | maintained |
| [MM Grounding DINO](#mm-grounding-dino) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, amd | Apache-2.0 | maintained |
| [Molmo-7B-D](#molmo-7b-d) | neural-model | 6 GB | ≤16 GB | nvidia, apple, amd | Apache-2.0 | maintained |
| [Molmo3 (4B and 8B)](#molmo3-4b-and-8b) | neural-model | 20.9 GB | 32 GB class | nvidia, apple | Apache-2.0 | active |
| [MolmoPoint (8B image, GUI-8B, Vid-4B)](#molmopoint-8b-image-gui-8b-vid-4b) | neural-model | 6 GB | ≤16 GB | nvidia, apple | Apache-2.0 | active |
| [Moondream (moondream2)](#moondream-moondream2) | neural-model | 2.5 GB | ≤16 GB | cpu, nvidia, apple, amd | Apache-2.0 | active |
| [PaliGemma 2 (3B)](#paligemma-2-3b) | neural-model | 4 GB | ≤16 GB | nvidia, apple, cpu | Gemma terms (gated; accept licence on HF) | maintained |
| [Qwen3-VL (2B / 4B / 8B)](#qwen3-vl-2b--4b--8b) | neural-model | 3 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 | active |
| [Qwen3-VL-32B-Instruct (Q4_K_M)](#qwen3-vl-32b-instruct-q4_k_m) | neural-model | 22 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 (check card) | active |
| [Qwen3.6-27B (Q4_K_M)](#qwen36-27b-q4_k_m) | neural-model | 19 GB | 32 GB class | nvidia, apple, amd, cpu | see model card | active |
| [Rex-Omni](#rex-omni) | neural-model | 4 GB | ≤16 GB | nvidia, apple | Other (IDEA research licence; check before commercial use) | active |
| [RexSeek](#rexseek) | neural-model | 8 GB | ≤16 GB | nvidia | Other (IDEA research licence) | maintained |
| [Ferret](#ferret) | neural-model | 8 GB | ≤16 GB | nvidia | Research / non-commercial (check repo; built on LLaMA-family weights) | stale |
| [Kosmos-2](#kosmos-2) | neural-model | 3.5 GB | ≤16 GB | cpu, nvidia, apple | MIT | stale |
| [Shikra](#shikra) | neural-model | 8 GB | ≤16 GB | nvidia | Non-commercial (LLaMA-based) | superseded |

## Entries

### Florence-2 (base / large)

**neural-model** · by Microsoft · 0.23B / 0.77B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2024-06 · maintained

- **What it does:** Tiny multi-task vision model with task tokens for phrase grounding, detection, captioning, OCR and region-to-segmentation.
- **Good at:** Runs on almost anything, quick phrase grounding and detection, easy fine-tune.
- **Weak at:** Ignores complicated relational phrases; needs trust_remote_code custom code that breaks across transformers versions.
- **What people say:** Practitioners find Florence-2 surprisingly capable for document-style work and easy to fine-tune for a specific document type despite its small size. It is preferred over LLaVA for open-set descriptions, which it makes more descriptive, and is recommended with SAM for detailed masks. The base model is considered too small to be very smart, as seen in a browser demo.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/Florence-2-large) · [Repo](https://github.com/microsoft/unilm) · [Paper](https://arxiv.org/abs/2311.06242)
- **Family** (as declared on Hugging Face): others here built on it: [X-VLA](../robotics-games-simulation/robot-vision-language-action-policies.md#x-vla)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42978179) · [2](https://news.ycombinator.com/item?id=41774036) · [3](https://news.ycombinator.com/item?id=44429237) · [4](https://news.ycombinator.com/item?id=47659383)
- **Popularity:** 22,254 GitHub stars · 1,863 Hugging Face likes · 258,946 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “Florence-2 is an advanced vision foundation model that uses a prompt-based approach to handle a wide range of vision and vision-language tasks.” [source](https://huggingface.co/microsoft/Florence-2-large)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Florence-2 can interpret simple text prompts to perform tasks like captioning, object detection, and segmentation.” [source](https://huggingface.co/microsoft/Florence-2-large)

### Grounding DINO (tiny / base)

**neural-model** · by IDEA-Research · 172M (tiny) to ~233M (base) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2023-03 · maintained

- **What it does:** Open-set detector that takes a text prompt (class names or a phrase) and returns boxes; available in Hugging Face transformers.
- **Good at:** Short noun-phrase prompts, zero-shot box proposals, being the teacher in labelling pipelines.
- **Weak at:** Long relational phrases, speed (it is a heavy DETR with a text encoder), and export to ONNX/TensorRT.
- **What people say:** Very widely used as the grounding half of Grounded-SAM style pipelines. People trying to speed it up with TensorRT or ONNX report a long, painful thread about the multi-modal inputs and unsupported operators.
- **Links:** [Hugging Face](https://huggingface.co/IDEA-Research/grounding-dino-tiny) · [Repo](https://github.com/IDEA-Research/GroundingDINO) · [Paper](https://arxiv.org/abs/2303.05499)
- **Discussion:** [1](https://github.com/IDEA-Research/GroundingDINO/issues/46)
- **Popularity:** 10,784 GitHub stars · 124 Hugging Face likes · 641,558 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Grounding DINO extends a closed-set object detection model with a text encoder, enabling open-set object detection.” [source](https://huggingface.co/IDEA-Research/grounding-dino-tiny)
- **When to use it, from the project's page** (picked by a model, not rewritten): “You can use the raw model for zero-shot object detection (the task of detecting things in an image out-of-the-box without labeled data).” [source](https://huggingface.co/IDEA-Research/grounding-dino-tiny)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48642418) · [2](https://news.ycombinator.com/item?id=48641233) · [3](https://news.ycombinator.com/item?id=47015920)

### MM Grounding DINO

**neural-model** · by OpenMMLab (community port on HF: openmmlab-community) · 172M-344M params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, amd · licence: Apache-2.0 · released 2024-01 · maintained

- **What it does:** An open re-training of Grounding DINO on public grounding data with tiny/base/large checkpoints, also ported into transformers.
- **Good at:** A fully open training recipe and checkpoints you can fine-tune; fits when you want to retrain the grounder.
- **Weak at:** Same limits as the original: noun-phrase oriented, no native points.
- **Research note (no link, unverified):** Downloaded in the hundreds of thousands on HF; chosen mainly when people want the open recipe rather than the original weights.
- **Links:** [Hugging Face](https://huggingface.co/openmmlab-community/mm_grounding_dino_large_all) · [Paper](https://arxiv.org/abs/2401.02361)
- **Popularity:** 22 Hugging Face likes · 54,000 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “You can use the raw model for zero-shot object detection.” [source](https://huggingface.co/openmmlab-community/mm_grounding_dino_large_all)

### Molmo-7B-D

**neural-model** · by Allen Institute for AI (Ai2) · 8B params · needs about 6 GB of memory (estimate) · runs on nvidia, apple, amd · licence: Apache-2.0 · released 2024-09 · maintained

- **What it does:** Open vision-language model trained on a point-annotation dataset; answers 'point to X' with pixel points and can count by pointing.
- **Good at:** Pointing and counting with plain-text point tags; fully open data.
- **Weak at:** Needs 4-bit quantisation to fit small cards; custom code; superseded by MolmoPoint for pointing.
- **What people say:** Practitioners say it gives usable x,y point coordinates and was a practical choice for the vision finder step in an Android-use agent. Reported pain points include a Colab loading error, a stuck Points dataset download, unclear steps for fine-tuning on custom pointing data, and weaker output when run locally than on the hosted demo.
- **Links:** [Hugging Face](https://huggingface.co/allenai/Molmo-7B-D-0924) · [Repo](https://github.com/allenai/molmo) · [Paper](https://arxiv.org/abs/2409.17146)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2-7B](https://huggingface.co/Qwen/Qwen2-7B); others here built on it: [GraspMolmo](../robotics-games-simulation/robot-grasp-detection-graspnet-contact-graspnet.md#graspmolmo)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44522441) · [2](https://news.ycombinator.com/item?id=46130230) · [3](https://github.com/allenai/molmo/issues/25) · [4](https://github.com/allenai/molmo/issues/24) · [5](https://github.com/allenai/molmo/issues/10)
- **Popularity:** 949 GitHub stars · 570 Hugging Face likes · 14,710 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41657706)

### Molmo3 (4B and 8B)

**neural-model** · by Allen Institute for AI (Ai2) · 4.9B and 8.7B params · needs about 20.9 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** Fully open vision-language model family from Ai2 focused on spatial and 3D understanding and grounding. One model covers 2D and 3D grounding, spatial reasoning and pointing, and keeps the image, video and multi-image abilities of the earlier Molmo2 line.
- **Good at:** Pointing and grounding to boxes and points, spatial questions and video or multi-image input, according to the maker's model card.
- **Weak at:** The 8B weights are about 17 GB in bf16, so that size needs a 24 GB GPU or a 32 GB unified-memory machine unless it is quantised. The maker ships a separate vLLM package for serving.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/allenai/Molmo3-8B) · [Paper](https://allenai.org/papers/molmo3) · [Home](https://allenai.org/blog/molmo3)

### MolmoPoint (8B image, GUI-8B, Vid-4B)

**neural-model** · by Allen Institute for AI (Ai2) · 8.7B (image), 4B (video) params · needs about 6 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2026-03 · active

- **What it does:** Molmo successor that points with dedicated grounding tokens instead of text coordinates; separate GUI and video variants. Built on Qwen3-8B.
- **Good at:** Precise pointing, GUI element clicks, point tracking in video.
- **Weak at:** 8B means quantised builds only on 8-12 GB cards; new, little third-party tooling yet.
- **What people say:** Reported problems include the 4B pretrained checkpoint describing video input as a photograph while the 8B checkpoint describes it correctly, a VideoPoint dataset with empty point columns, and a missing molmo2-yt-vis dataset and loader files that dataset cards reference but the repo lacks.
- **Links:** [Hugging Face](https://huggingface.co/allenai/MolmoPoint-8B) · [Repo](https://github.com/allenai/molmo2)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-8B](../general-purpose-local-llms/general-purpose-small-chat-and-reasoning-llms-1-14b.md#qwen3-8b)
- **Discussion:** [1](https://github.com/allenai/molmo2/issues/19) · [2](https://github.com/allenai/molmo2/issues/24) · [3](https://github.com/allenai/molmo2/issues/7) · [4](https://github.com/allenai/molmo2/issues/25)
- **Popularity:** 771 GitHub stars · 32 Hugging Face likes · 4,621 recent downloads · licence on record: apache-2.0

### Moondream (moondream2)

**neural-model** · by Moondream (m87-labs) · 1.9B params · needs about 2.5 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: Apache-2.0 · released 2024-03 · active

- **What it does:** Tiny vision-language model with built-in 'detect' and 'point' skills beside captioning and question answering.
- **Good at:** Small, fast, easy install; good enough pointing and detection for simple nouns.
- **Weak at:** Weaker on long relational phrases than 4B+ models.
- **What people say:** Users praise Moondream for pointing, counting, bounding boxes and visual grounded reasoning, and one calls it a beast. One user notes it is not as capable as frontier models but can handle this kind of grounding task. Another asks for multi-image support in Moondream2.
- **Links:** [Hugging Face](https://huggingface.co/vikhyatk/moondream2) · [Repo](https://github.com/m87-labs/moondream)
- **Family** (as declared on Hugging Face): superseded by [moondream/moondream3-preview](https://huggingface.co/moondream/moondream3-preview)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49988784) · [2](https://news.ycombinator.com/item?id=48594235) · [3](https://news.ycombinator.com/item?id=48715538) · [4](https://news.ycombinator.com/item?id=48458089) · [5](https://github.com/m87-labs/moondream/issues/56)
- **Popularity:** 10,181 GitHub stars · 1,442 Hugging Face likes · 2,261,981 recent downloads · licence on record: apache-2.0

### PaliGemma 2 (3B)

**neural-model** · by Google · 3B params · needs about 4 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Gemma terms (gated; accept licence on HF) · released 2024-12 · maintained

- **What it does:** Fine-tunable 3B VLM with 'detect X' and 'segment X' prompt tokens that output location tokens.
- **Good at:** Strong when fine-tuned on your own grounding data.
- **Weak at:** Gated weights, location-token output must be decoded, base checkpoints need fine-tuning.
- **What people say:** Users run PaliGemma 2 for fully local image description, including a Chrome tool for screen-reader users, and as the vision part of a hobby robot arm. One user notes that VLMs like it support open-vocabulary detection, and that fine-tuning keeps the detection ability intact.
- **Links:** [Hugging Face](https://huggingface.co/google/paligemma2-3b-pt-448) · [Paper](https://arxiv.org/abs/2412.03555)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47952901) · [2](https://news.ycombinator.com/item?id=42454048) · [3](https://news.ycombinator.com/item?id=40931881)
- **Popularity:** 60 Hugging Face likes · 5,927 recent downloads · licence on record: gemma

### Qwen3-VL (2B / 4B / 8B)

**neural-model** · by Alibaba Qwen · 2.1B / 4.4B / ~8B params · needs about 3 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 · released 2025-10 · active

- **What it does:** General small VLMs that return boxes or points for referring phrases in a JSON-like text format, plus 3D boxes.
- **Good at:** Relational and multi-object phrases, one model for grounding plus everything else, widely quantised (GGUF, MLX, AWQ).
- **Weak at:** Coordinates are in the model's own scaled space, so the parser and image-resize step must match; not specialised for dense scenes.
- **What people say:** Frigate's docs name Qwen3-VL (4B example) as a recommended local vision model; by far the most downloaded of the group.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct) · [Repo](https://github.com/QwenLM/Qwen3-VL) · [Paper](https://arxiv.org/abs/2505.09388)
- **Family** (as declared on Hugging Face): others here built on it: [LightNav-0](../robotics-games-simulation/robot-vision-language-action-policies.md#lightnav-0), [TimeLens2 (4B)](../vision/video-moment-retrieval-and-highlight-detection.md#timelens2-4b), [Ops-ColQwen3-4B](../retrieval-embeddings/visual-document-retrieval.md#ops-colqwen3-4b), [Tomoro ColQwen3 Embed 4B](../retrieval-embeddings/visual-document-retrieval.md#tomoro-colqwen3-embed-4b)
- **Discussion:** [1](https://docs.frigate.video/configuration/genai/genai_config)
- **Popularity:** 20,289 GitHub stars · 535 Hugging Face likes · 1,456,342 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49677132) · [2](https://news.ycombinator.com/item?id=49858568)

### Qwen3-VL-32B-Instruct (Q4_K_M)

**neural-model** · by Alibaba Qwen · 32B params · needs about 22 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 (check card) · released 2025-10 · active

- **What it does:** Outputs boxes and points from text prompts; 19.8 GB Q4_K_M.
- **Good at:** Referring expressions, multi-object grounding, pointing.
- **Weak at:** Coordinates must be rescaled to the image; heavy.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Qwen3-VL-32B-Instruct-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen/Qwen3-VL-32B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct)
- **Popularity:** 31 Hugging Face likes · 28,606 recent downloads · licence on record: apache-2.0

### Qwen3.6-27B (Q4_K_M)

**neural-model** · by Alibaba Qwen · 27B params · needs about 19 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: see model card · released 2026-04 · active

- **What it does:** Newer dense Qwen with the same box and point output style.
- **Good at:** Grounding without a separate detector.
- **Weak at:** Less documented for grounding than Qwen3-VL.
- **What people say:** Commenters report that Qwen3.6-27B slows on long contexts but speeds up on code when n-gram speculation is enabled. One says the successor Qwen3.8-27B is a large step up and good enough to be a daily driver, while another doubts that 3.6 can replace a hosted model for them.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Qwen3.6-27B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen3.6-27B (Q4_K_M)](../mid-size-single-job-llms/small-coding-agents.md#qwen36-27b-q4_k_m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50134730) · [2](https://news.ycombinator.com/item?id=49902883) · [3](https://news.ycombinator.com/item?id=49898703)
- **Popularity:** 973 Hugging Face likes · 299,980 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50337717) · [2](https://news.ycombinator.com/item?id=50066138)

### Rex-Omni

**neural-model** · by IDEA-Research · 4.1B (Qwen2.5-VL-3B based) params · needs about 4 GB of memory (estimate) · runs on nvidia, apple · licence: Other (IDEA research licence; check before commercial use) · released 2025-10 · active

- **What it does:** Frames detection, pointing, OCR boxes and keypoints as next-point prediction in a 3B-class VLM.
- **Good at:** Dense multi-object output (many boxes/points per prompt) from one model.
- **Weak at:** Non-standard licence; little third-party packaging.
- **What people say:** A GitHub report says fine-tuning it with SFT and GRPO on a small custom safety-scene dataset gave poor detection, with wrong classes and coordinates, false positives, misses and loose boxes.
- **Links:** [Hugging Face](https://huggingface.co/IDEA-Research/Rex-Omni) · [Repo](https://github.com/IDEA-Research/Rex-Omni) · [Paper](https://arxiv.org/abs/2510.12798)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen2.5-VL-3B](../vision/video-question-answering-small-video-llms.md#qwen25-vl-3b)
- **Discussion:** [1](https://github.com/IDEA-Research/Rex-Omni/issues/41)
- **Popularity:** 1,647 GitHub stars · 66 Hugging Face likes · 9,298 recent downloads · licence on record: other

### RexSeek

**neural-model** · by IDEA-Research · 3.9B params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Other (IDEA research licence) · released 2025-03 · maintained

- **What it does:** Referring model aimed at 'any person or object matching this description', returning multiple matches rather than just one box.
- **Good at:** Multi-instance referring, people descriptions.
- **Weak at:** Custom code, non-standard licence, few quantised builds.
- **What people say:** A GitHub question asks how to construct negative samples for HumanRef-style training to reduce hallucinated matches.
- **Links:** [Hugging Face](https://huggingface.co/IDEA-Research/RexSeek-3B) · [Repo](https://github.com/IDEA-Research/RexSeek) · [Paper](https://arxiv.org/abs/2503.08507)
- **Discussion:** [1](https://github.com/IDEA-Research/RexSeek/issues/10)
- **Popularity:** 190 GitHub stars · 10 Hugging Face likes · 89 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “RexSeek is a Multimodal Large Language Model (MLLM) designed to detect people or objects in images based on natural language descriptions.” [source](https://huggingface.co/IDEA-Research/RexSeek-3B)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Unlike traditional referring models that focus on single-instance detection, RexSeek excels at multi-instance referring tasks - identifying multiple people or objects that match a given description.” [source](https://huggingface.co/IDEA-Research/RexSeek-3B)

### Ferret

**neural-model** · by Apple · 7B / 13B params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Research / non-commercial (check repo; built on LLaMA-family weights) · released 2023-10 · stale

- **What it does:** Early referring-and-grounding multimodal model that accepts points, boxes and scribbles as input regions as well as outputting boxes.
- **Good at:** Region-in, region-out conversations.
- **Weak at:** Large, restrictive licensing, no longer competitive with small modern VLMs.
- **Research note (no link, unverified):** The GitHub tracker is the main public discussion.
- **Links:** [Repo](https://github.com/apple/ml-ferret)
- **Popularity:** 8,648 GitHub stars

### Kosmos-2

**neural-model** · by Microsoft · 1.7B params · needs about 3.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2023-06 · stale

- **What it does:** Early grounded multimodal model that writes captions with linked boxes for the noun phrases it mentions.
- **Good at:** Grounded captions and simple referring boxes with a small model.
- **Weak at:** Low resolution (224px) and surpassed by newer small VLMs.
- **Research note (no link, unverified):** Still downloaded millions of times as a baseline, mostly via transformers.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/kosmos-2-patch14-224) · [Repo](https://github.com/microsoft/unilm)
- **Popularity:** 22,254 GitHub stars · 183 Hugging Face likes · 7,863 recent downloads · licence on record: mit

### Shikra

**neural-model** · by SenseTime / HKU (community maintained) · 7B params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Non-commercial (LLaMA-based) · released 2023-06 · superseded

- **What it does:** One of the first MLLMs that writes box coordinates directly in its text output.
- **Good at:** Historical baseline for referring boxes.
- **Weak at:** Superseded; restrictive licence.
- **Research note (no link, unverified):** The GitHub tracker is the main public discussion.
- **Links:** [Repo](https://github.com/shikras/shikra)
- **Popularity:** 814 GitHub stars

## Where to watch

- huggingface.co/allenai
- huggingface.co/IDEA-Research
- github.com/QwenLM/Qwen3-VL
- huggingface.co/vikhyatk (moondream)
- r/computervision
- r/LocalLLaMA
