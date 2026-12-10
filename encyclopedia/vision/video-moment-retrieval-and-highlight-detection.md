# Video moment retrieval and highlight detection

*Family: [Vision](README.md) · 7 entries · maturity: moving-fast · researched 2026-12-02*

Finds the start and end time of the part of a video that matches a text query, and scores which moments are highlights.

**Uses:** Jumping to a described moment in long footage; Auto-generating highlight reels; Clipping meeting or lecture videos; Temporal grounding for video Q&A; Audio moment retrieval from a sentence

## State of play

Two lines coexist. The older line is small DETR-style models (Moment-DETR, QD-DETR, UniVTG, CG-DETR, UVCOM) that work on pre-extracted CLIP and SlowFast features and fit in a few GB, now collected in LINE's Lighthouse library. The newer line fine-tunes small video LLMs for temporal grounding: TimeLens (7B and 8B, Dec 2025) and TimeLens2 (4B and larger, July 2026) build on Qwen VL models, and Qwen3-VL itself advertises timestamp-grounded event localisation. DETR-style repos mostly pin Python 3.7 to 3.9 and old PyTorch, and some data links have expired. Open problems are noisy benchmarks, long videos beyond a few minutes, and getting these models into easy local apps.

## What's still missing

No easy desktop app for text-query moment search over long local video; DETR-style repos are stuck on old Python and expired feature links.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Lighthouse](#lighthouse) | library | 4 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [Qwen3-VL (4B Instruct) timestamp grounding](#qwen3-vl-4b-instruct-timestamp-grounding) | neural-model | 5 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [TimeLens (7B and 8B)](#timelens-7b-and-8b) | neural-model | 6 GB | ≤16 GB | nvidia, apple, cpu | BSD-3-Clause (listed as 'other' with licence link) | active |
| [TimeLens2 (4B)](#timelens2-4b) | neural-model | 5 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [Moment-DETR / QVHighlights](#moment-detr--qvhighlights) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | MIT code; QVHighlights annotations CC BY-NC-SA 4.0 | stale |
| [QD-DETR](#qd-detr) | neural-model | 4 GB | ≤16 GB | nvidia | MIT | superseded |
| [UniVTG](#univtg) | neural-model | 4 GB | ≤16 GB | nvidia | MIT | stale |

## Entries

### Lighthouse

**library** · by LINE Corporation · n/a (wraps Moment-DETR, QD-DETR, EaTR, CG-DETR, UVCOM, TR-DETR, TaskWeave, R2-Tuning) params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2024 · active

- **What it does:** Python library and Gradio demo that bundles several moment-retrieval and highlight-detection models and also supports audio moment retrieval; inference on videos up to 150 seconds.
- **Good at:** Trying many MR/HD models behind one API with pretrained weights and downloaded features; CPU inference with CLIP features.
- **Weak at:** Tested on Python 3.9 and CUDA 11.8; CLIP+SlowFast features are very slow without a GPU.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/line/lighthouse)
- **Popularity:** 275 GitHub stars · licence on record: Apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Furthermore, Lighthouse supports audio moment retrieval, a task to identify relevant moments from an audio input based on a given text query.” [source](https://github.com/line/lighthouse)

### Qwen3-VL (4B Instruct) timestamp grounding

**neural-model** · by Alibaba Qwen · 4B params · needs about 5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2025-10 · active

- **What it does:** General vision-language model with text-timestamp alignment for second-level event localisation in long video; GGUF and FP8 builds are published.
- **Good at:** Zero-shot moment finding plus describing the video in the same model.
- **Weak at:** Less specialised than TimeLens fine-tunes; long video needs frame and context budgeting.
- **What people say:** Users ask whether the 4B model can run on CPU after 4-bit quantization and whether smaller models will be released. One thread reports a 'header too large' safetensors error when loading the official example, and a reply attributes it to a non-model file being read. Community GGUF conversions have drawn complaints about duplicate copies.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct)
- **Family** (as declared on Hugging Face): others here built on it: [LightNav-0](../robotics-games-simulation/robot-vision-language-action-policies.md#lightnav-0), [TimeLens2 (4B)](../vision/video-moment-retrieval-and-highlight-detection.md#timelens2-4b), [Ops-ColQwen3-4B](../retrieval-embeddings/visual-document-retrieval.md#ops-colqwen3-4b), [Tomoro ColQwen3 Embed 4B](../retrieval-embeddings/visual-document-retrieval.md#tomoro-colqwen3-embed-4b)
- **Discussion:** [1](https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct/discussions/6) · [2](https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct/discussions/8) · [3](https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct/discussions/7)
- **Popularity:** 535 Hugging Face likes · 1,456,342 recent downloads · licence on record: apache-2.0

### TimeLens (7B and 8B)

**neural-model** · by Tencent ARC · 7B (Qwen2.5-VL base) and 8B (Qwen3-VL base) params · needs about 6 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: BSD-3-Clause (listed as 'other' with licence link) · released 2025-12 · active

- **What it does:** Video LLM fine-tuned with reinforcement learning on cleaned data to output time spans for a text query; GGUF quantisations exist (Q4_K_S about 4.9 GB plus a 0.9 GB mmproj).
- **Good at:** Natural-language temporal grounding in one prompt, runnable through llama.cpp-style tooling.
- **Weak at:** Several GB of weights and frame budget; slower than DETR-style models.
- **What people say:** A GitHub issue asks the authors why directly applying RL to Qwen3-VL fails to improve results, questioning the paper's observation.
- **Links:** [Hugging Face](https://huggingface.co/TencentARC/TimeLens-8B) · [Repo](https://github.com/TencentARC/TimeLens) · [Paper](https://arxiv.org/abs/2512.14698)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-VL 2B / 4B / 8B](../vision/small-vision-language-models-image-chat.md#qwen3-vl-2b--4b--8b)
- **Discussion:** [1](https://github.com/TencentARC/TimeLens/issues/1)
- **Popularity:** 189 GitHub stars · 21 Hugging Face likes · 512 recent downloads · licence on record: other

### TimeLens2 (4B)

**neural-model** · by MCG-NJU (Nanjing University) · 4B (also 8B, 9B, 27B, 35B-A3B variants) params · needs about 5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-07 · active

- **What it does:** Qwen3-VL-4B fine-tuned to return all matching time spans for a query, treating evidence as sets of intervals; GGUF quants exist for several sizes.
- **Good at:** Small enough for a laptop GPU and permissively licensed; handles queries with multiple matching segments.
- **Weak at:** Needs flash-attention in the reference code; brand new so little field feedback.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/MCG-NJU/TimeLens2-4B) · [Paper](https://arxiv.org/abs/2607.17423)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-VL 4B Instruct](../how-people-use-them-app-level-categories/nvr-camera-ai-descriptions.md#qwen3-vl-4b-instruct)
- **Popularity:** 15 Hugging Face likes · 610 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “TimeLens2-4B is a video multimodal large language model for temporal grounding.” [source](https://huggingface.co/MCG-NJU/TimeLens2-4B)

### Moment-DETR / QVHighlights

**neural-model** · by Jie Lei et al. (UNC) · small DETR-style model (count not stated) params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT code; QVHighlights annotations CC BY-NC-SA 4.0 · released 2021 · stale

- **What it does:** First end-to-end transformer that predicts moment spans and saliency from a text query; also publishes the QVHighlights dataset.
- **Good at:** Light model that is the reference baseline for the field.
- **Weak at:** Pinned to Python 3.7 and PyTorch 1.9; features are about 8 GB and tied to the HERO extractor.
- **Research note (no link, unverified):** It lists 44 open issues.
- **Links:** [Repo](https://github.com/jayleicn/moment_detr)
- **Popularity:** 359 GitHub stars · licence on record: MIT

### QD-DETR

**neural-model** · by WonJun Moon et al. · small (count not stated) params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2023 · superseded

- **What it does:** Makes the video representation depend on the text query to improve moment retrieval and highlight detection; superseded by CG-DETR from the same group.
- **Good at:** Stronger query-video matching than Moment-DETR with a small footprint.
- **Weak at:** Python 3.7 required; QVHighlights feature link expired and the README points to CG-DETR.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/wjun0830/QD-DETR)
- **Popularity:** 254 GitHub stars

### UniVTG

**neural-model** · by Show Lab (NUS) · CLIP-B/16 encoders plus small head; runs in under 4 GB params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2023-07 · stale

- **What it does:** One pretrained model for moment retrieval, highlight curves and video summarisation, using unified temporal labels and CLIP pseudo-labelling.
- **Good at:** Multi-task temporal grounding on a single small GPU; Gradio demo provided.
- **Weak at:** Slurm-oriented training scripts; checkpoints on Google Drive; last news October 2023.
- **Research note (no link, unverified):** 21 open issues.
- **Links:** [Repo](https://github.com/showlab/UniVTG)
- **Popularity:** 382 GitHub stars · licence on record: MIT

## Where to watch

- github.com/line/lighthouse
- github.com/TencentARC/TimeLens
- huggingface.co/MCG-NJU
- arXiv cs.CV on video temporal grounding
