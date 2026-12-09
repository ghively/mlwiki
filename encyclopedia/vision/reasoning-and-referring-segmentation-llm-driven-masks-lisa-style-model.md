# Reasoning and referring segmentation (LLM-driven masks: LISA-style models)

*Family: [Vision](README.md) · 7 entries · maturity: moving-fast · researched 2026-12-02*

Turns a sentence, sometimes an implicit question like 'which item would you use to cut this', into a pixel mask by letting a language model decide which object is meant.

**Uses:** Robot manipulation targets from a verbal request; Editing 'the object that would keep me dry'; Semi-automatic annotation of hard-to-name objects; Video object masks from a text reference

## State of play

The LISA recipe (a multimodal LLM emits a special \[SEG\] token whose embedding drives a SAM decoder) spawned GLaMM, Sa2VA and many follow-ups. The 7B+ LISA/GLaMM generation is hard to run on small cards and tricky to train. The newer line replaces the learned bridge with reinforcement-trained reasoning: Seg-Zero and VisionReasoner have a Qwen2.5-VL-7B output a box and points, then hand them to SAM 2. Sa2VA is the most practical because it ships 1B/4B/8B sizes and handles video too. Most of this is research code with custom loaders, so the realistic local setup is a small VLM for grounding plus a promptable segmenter chained together.

## What's still missing

No small (<=2B) open reasoning-segmentation model with easy quantised deployment; most releases are research code with fragile loaders and 7B+ backbones.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [CLIPSeg](#clipseg) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [Grounded-SAM-2 (VLM + SAM 2 chain)](#grounded-sam-2-vlm--sam-2-chain) | library | 4 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [Sa2VA (1B / 4B / 8B)](#sa2va-1b--4b--8b) | neural-model | 3 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [Seg-Zero](#seg-zero) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 (code); model card says 'other' | maintained |
| [VisionReasoner](#visionreasoner) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [GLaMM](#glamm) | neural-model | 10 GB | ≤16 GB | nvidia | Apache-2.0 | stale |
| [LISA](#lisa) | neural-model | 9 GB | ≤16 GB | nvidia | Apache-2.0 (code); weights inherit LLaMA/LLaVA terms | stale |

## Entries

### CLIPSeg

**neural-model** · by University of Goettingen (CIDAS) · 151M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2021-12 · maintained

- **What it does:** Text- or image-prompted segmentation on top of CLIP; returns a low-resolution mask for a phrase.
- **Good at:** Small, CPU-friendly, in transformers; a cheap first pass for simple noun phrases.
- **Weak at:** Coarse masks, no reasoning, confused by relations.
- **What people say:** One user found CLIPSeg slower than YOLO but still fast, and much better for their objects without any training. Another said Stable Diffusion with ControlNet and CLIPSeg covers most of their Photoshop work.
- **Links:** [Hugging Face](https://huggingface.co/CIDAS/clipseg-rd64-refined) · [Paper](https://arxiv.org/abs/2112.10003)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48640535) · [2](https://news.ycombinator.com/item?id=35989947)
- **Popularity:** 141 Hugging Face likes · 310,390 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “This model is intended for zero-shot and one-shot image segmentation.” [source](https://huggingface.co/CIDAS/clipseg-rd64-refined)

### Grounded-SAM-2 (VLM + SAM 2 chain)

**library** · by IDEA-Research · n/a (chains models) params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-08 · maintained

- **What it does:** Glue that takes boxes from Grounding DINO or Florence-2 and passes them to SAM 2 to get masks and video tracks from a text prompt.
- **Good at:** The most common practical way to get referring masks locally.
- **Weak at:** Not a reasoning model: it resolves a noun phrase, not an implied question.
- **Research note (no link, unverified):** See the auto-labelling category; it is the de-facto baseline.
- **Links:** [Repo](https://github.com/IDEA-Research/Grounded-SAM-2)
- **Popularity:** 3,827 GitHub stars · licence on record: Apache-2.0

### Sa2VA (1B / 4B / 8B)

**neural-model** · by ByteDance · 1.2B / 3.9B / 8.3B params · needs about 3 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-01 · active

- **What it does:** Combines SAM 2 with an InternVL-type VLM so one model does image/video chat, referring segmentation and video mask tracking from text.
- **Good at:** Referring segmentation in images and video with a model small enough for a 12 GB card; three sizes.
- **Weak at:** Custom code (trust_remote_code), no easy GGUF route.
- **What people say:** One user reported a shape-mismatch RuntimeError and a floating point exception when running the demo script on their own image and video.
- **Links:** [Hugging Face](https://huggingface.co/ByteDance/Sa2VA-4B) · [Repo](https://github.com/bytedance/Sa2VA) · [Paper](https://arxiv.org/abs/2501.04001)
- **Discussion:** [1](https://github.com/bytedance/Sa2VA/issues/33)
- **Popularity:** 1,702 GitHub stars · 99 Hugging Face likes · 513 recent downloads · licence on record: apache-2.0

### Seg-Zero

**neural-model** · by dvlab / JIA-Lab · 7B (Qwen2.5-VL) + SAM 2 params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 (code); model card says 'other' · released 2025-03 · maintained

- **What it does:** Reinforcement-learned reasoning: the VLM thinks, outputs box and points, SAM 2 makes the mask; trained without reasoning-mask supervision.
- **Good at:** Reasoning chain before segmentation; transfers to unseen queries.
- **Weak at:** 7B plus SAM 2; no small variant.
- **What people say:** Users report install trouble because flash-attn fails to build against the torch version the project pins, and out-of-memory crashes during training of a Qwen2.5-VL-3B run. Others find inference and evaluation results that differ from the paper's reported results.
- **Links:** [Hugging Face](https://huggingface.co/Ricky06662/Seg-Zero-7B) · [Repo](https://github.com/JIA-Lab-research/Seg-Zero) · [Paper](https://arxiv.org/abs/2503.06520)
- **Discussion:** [1](https://github.com/JIA-Lab-research/Seg-Zero/issues/16) · [2](https://github.com/JIA-Lab-research/Seg-Zero/issues/107) · [3](https://github.com/JIA-Lab-research/Seg-Zero/issues/89) · [4](https://github.com/JIA-Lab-research/Seg-Zero/issues/83) · [5](https://github.com/JIA-Lab-research/Seg-Zero/issues/96)
- **Popularity:** 647 GitHub stars · 4 Hugging Face likes · 123 recent downloads · licence on record: other

### VisionReasoner

**neural-model** · by dvlab / JIA-Lab · 7B (Qwen2.5-VL) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-04 · maintained

- **What it does:** Seg-Zero follow-up: one RL-trained reasoning model for detection, segmentation and counting through a shared output format.
- **Good at:** Unifies grounding, segmentation and counting.
- **Weak at:** Same 7B footprint.
- **What people say:** Users report inference errors, ask whether the Qwen2.5-VL weights can be served with vLLM, and note that the thinking trace sometimes does not match the output coordinates. Others ask for the missing dataset-generation code and for detection results that match the Qwen2.5-VL report.
- **Links:** [Hugging Face](https://huggingface.co/Ricky06662/VisionReasoner-7B) · [Repo](https://github.com/JIA-Lab-research/VisionReasoner) · [Paper](https://arxiv.org/abs/2505.12081)
- **Discussion:** [1](https://github.com/JIA-Lab-research/VisionReasoner/issues/5) · [2](https://github.com/JIA-Lab-research/VisionReasoner/issues/14) · [3](https://github.com/JIA-Lab-research/VisionReasoner/issues/11) · [4](https://github.com/JIA-Lab-research/VisionReasoner/issues/21) · [5](https://github.com/JIA-Lab-research/VisionReasoner/issues/17)
- **Popularity:** 354 GitHub stars · 10 Hugging Face likes · 355 recent downloads · licence on record: apache-2.0

### GLaMM

**neural-model** · by MBZUAI · 7B params · needs about 10 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2023-11 · stale

- **What it does:** Grounding large multimodal model that generates captions with per-phrase masks and does referring segmentation.
- **Good at:** Pixel-grounded conversation and region captioning.
- **Weak at:** Large; older LLaVA-style stack; little maintenance.
- **Research note (no link, unverified):** The GitHub tracker is the main public discussion.
- **Links:** [Hugging Face](https://huggingface.co/MBZUAI/GLaMM-FullScope) · [Repo](https://github.com/mbzuai-oryx/groundingLMM) · [Paper](https://arxiv.org/abs/2311.03356)
- **Popularity:** 970 GitHub stars · 7 Hugging Face likes · 64 recent downloads · licence on record: apache-2.0

### LISA

**neural-model** · by dvlab / JIA-Lab (CUHK) · 7B / 13B + SAM ViT-H params · needs about 9 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 (code); weights inherit LLaMA/LLaVA terms · released 2023-08 · stale

- **What it does:** The original reasoning-segmentation model: an LLM generates a \[SEG\] token that conditions SAM's decoder to produce a mask from complex or implicit text.
- **Good at:** Reasoning-style queries that need world knowledge.
- **Weak at:** Heavy and old; reproducing training is a recurring pain; a single mask per query.
- **What people say:** Issue threads show people running fine-tuning on two 24 GB RTX 4090s but struggling to reproduce the reported training results.
- **Links:** [Hugging Face](https://huggingface.co/xinlai/LISA-7B-v1) · [Repo](https://github.com/JIA-Lab-research/LISA)
- **Discussion:** [1](https://github.com/JIA-Lab-research/LISA/issues/147) · [2](https://github.com/JIA-Lab-research/LISA/issues/188)
- **Popularity:** 2,695 GitHub stars · 8 Hugging Face likes · 783 recent downloads · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Finally, we present LISA: Large-language Instructed Segmentation Assistant, which inherits the language generation capabilities of the multi-modal Large Language Model (LLM) while also possessing the ability to produce segmentation masks.” [source](https://github.com/JIA-Lab-research/LISA)

## Where to watch

- github.com/JIA-Lab-research
- github.com/bytedance/Sa2VA
- huggingface.co/papers (referring segmentation)
- r/computervision
