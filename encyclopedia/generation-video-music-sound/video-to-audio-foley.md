# Video-to-audio (foley)

*Family: [Generation: video, music & sound](README.md) · 10 entries · maturity: moving-fast · researched 2026-12-02*

Watches a silent video clip and generates synchronised sound effects, ambience and sometimes speech or music to match it, usually with an optional text prompt.

**Uses:** Adding sound to AI-generated or silent video clips; Film and game Foley drafts; Social video sound design; Editing and refining sound by object or instruction

## State of play

MMAudio (Dec 2024) became the default open video-to-audio model because it is small, fast and easy to run in ComfyUI, but its checkpoints are non-commercial. Since then Tencent's HunyuanVideo-Foley (with an XL version and offload mode), ThinkSound and PrismAudio (chain-of-thought and RL), Xiaomi's ControlFoley (reference-audio control) and Sony's Woosh V2A models arrived. ThinkSound now has a C++/GGUF runtime and MLX ports of HunyuanVideo-Foley run in about 9 GB on a Mac. Most share the Synchformer encoder for timing and are tuned for roughly 8-second clips. Open problems: long videos, clean speech, commercial licences (only ThinkSound's Apache code and PrismAudio's MIT licence are clear) and VRAM for the best models.

## What's still missing

Almost every capable open V2A model is non-commercial or under a custom licence, none handles long videos natively, and the LTX-2.3 Foley LoRA is tied to a 22B base model that does not fit in 16 GB.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AudioX / AudioX-Turbo](#audiox--audiox-turbo) | neural-model | ? | ? | nvidia | CC-BY-NC-4.0 (non-commercial) | active |
| [ControlFoley](#controlfoley) | neural-model | 19.9 GB | 32 GB class | nvidia | CC-BY-NC-4.0 (non-commercial) | active |
| [Foley-Omni](#foley-omni) | neural-model | ? | ? | nvidia | MIT | active |
| [HunyuanVideo-Foley (XL and XXL)](#hunyuanvideo-foley-xl-and-xxl) | neural-model | 8 GB | ≤16 GB | nvidia, apple | Tencent Hunyuan community licence ('other' on HF) | active |
| [HunyuanVideo-Foley XXL](#hunyuanvideo-foley-xxl) | neural-model | 24 GB | 32 GB class | nvidia, apple | Tencent Hunyuan community licence | active |
| [MMAudio (small / medium / large)](#mmaudio-small--medium--large) | neural-model | 3 GB | ≤16 GB | nvidia, apple, cpu | Checkpoints CC-BY-NC-4.0 (non-commercial); code MIT | maintained |
| [PrismAudio](#prismaudio) | neural-model | 7.4 GB | ≤16 GB | nvidia | MIT | active |
| [ThinkSound (and thinksound.cpp)](#thinksound-and-thinksoundcpp) | neural-model | 8 GB | ≤16 GB | nvidia, amd, apple | Apache-2.0 (the bundled VAE comes from Stable Audio Open under the Stability Community licence) | active |
| [Woosh-VFlow and Woosh-DVFlow](#woosh-vflow-and-woosh-dvflow) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | Weights CC-BY-NC-4.0 on the mirrors read; code Apache-2.0 | active |
| [FoleyCrafter](#foleycrafter) | neural-model | 6 GB | ≤16 GB | nvidia | Apache-2.0 | stale |

## Entries

### AudioX / AudioX-Turbo

**neural-model** · by HKUST Audio · multi-billion (10.6 GB fp32 checkpoint) params · memory need unknown · runs on nvidia · licence: CC-BY-NC-4.0 (non-commercial) · released 2026-06 · active

- **What it does:** Anything-to-audio multimodal diffusion transformer taking text, video or audio; the Turbo student needs only 4 sampling steps and no classifier-free guidance.
- **Good at:** One model for text-to-audio, text-to-music and video-to-audio.
- **Weak at:** Large; non-commercial.
- **Research note (no link, unverified):** 138 likes on the base model.
- **Links:** [Hugging Face](https://huggingface.co/HKUSTAudio/AudioX-Turbo) · [Paper](https://arxiv.org/abs/2606.12555)
- **Popularity:** 38 Hugging Face likes · licence on record: cc-by-nc-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “AudioX-Turbo is a unified and efficient framework for anything-to-audio generation that integrates varied multimodal conditions (i.e., text, video, and audio signals).” [source](https://huggingface.co/HKUSTAudio/AudioX-Turbo)

### ControlFoley

**neural-model** · by Xiaomi MiLM Plus · about 2.8B (11 GB fp32 checkpoint) params · needs about 19.9 GB of memory (estimate) · runs on nvidia · licence: CC-BY-NC-4.0 (non-commercial) · released 2026-04 · active

- **What it does:** Unified controllable V2A model that accepts text, a reference audio clip and video, and handles conflicts between those signals; accepted at ACM MM 2026.
- **Good at:** Reference-audio control for matching a specific sound; audio.cpp port with F32/Q8.
- **Weak at:** Non-commercial; large checkpoint.
- **Research note (no link, unverified):** Only about 200 downloads.
- **Links:** [Hugging Face](https://huggingface.co/YJX-Xiaomi/ControlFoley) · [Paper](https://arxiv.org/abs/2604.15086) · [Home](https://yjx-research.github.io/ControlFoley_web_page/)
- **Popularity:** 20 Hugging Face likes · 209 recent downloads · licence on record: cc-by-nc-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “ControlFoley is a unified and controllable multimodal video-to-audio (V2A) generation framework that enables precise control over generated audio using video, text, and reference audio.” “Combines CLIP and CAV-MAE-ST representations to capture both vision-language and audio-visual correlations, improving robustness under modality conflict.” “Extracts global timbre representations while suppressing temporal cues, enabling precise acoustic style control without affecting synchronization.” [source](https://huggingface.co/YJX-Xiaomi/ControlFoley)

### Foley-Omni

**neural-model** · by NJU Speech (Nanjing University) · 5.5B params · memory need unknown · runs on nvidia · licence: MIT · released 2026-05 · active

- **What it does:** Video-to-soundtrack: jointly generates synchronised speech, sound effects and music from video and optional text.
- **Good at:** Covers speech and music as well as effects.
- **Weak at:** Borderline for 16 GB (the umT5-XXL text encoder alone is about 11 GB in bf16, so it needs offload); brand new.
- **Research note (no link, unverified):** About 40 downloads.
- **Links:** [Hugging Face](https://huggingface.co/CocoBro/Foley-Omni) · [Repo](https://github.com/NJU-Speech/Foley-Omni) · [Paper](https://arxiv.org/abs/2606.03672)
- **Popularity:** 29 GitHub stars · 3 Hugging Face likes · 41 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “The release focuses on Video-to-Soundtrack (V2ST) generation, where the model jointly generates synchronized speech, sound effects, and music from a video and optional text prompt.” [source](https://huggingface.co/CocoBro/Foley-Omni)
- **When to use it, from the project's page** (picked by a model, not rewritten): “The release focuses on Video-to-Soundtrack (V2ST) generation, where the model jointly generates synchronized speech, sound effects, and music from a video and optional text prompt.” [source](https://huggingface.co/CocoBro/Foley-Omni)

### HunyuanVideo-Foley (XL and XXL)

**neural-model** · by Tencent Hunyuan · XXL about 5B (10.3 GB checkpoint); XL smaller (5.9 GB checkpoint) params · needs about 8 GB of memory (estimate) · runs on nvidia, apple · licence: Tencent Hunyuan community licence ('other' on HF) · released 2025-08 · active

- **What it does:** Multimodal diffusion transformer with representation alignment that generates 48 kHz Foley synchronised to video, balancing the visual and text prompts.
- **Good at:** High-fidelity layered sound; XL with offload needs about 8 GB; MLX 8-bit build peaks near 8.6 GB and makes an 8-second clip in about 60 s on an M3 Max; ComfyUI nodes with FP8 and CPU offload.
- **Weak at:** XXL needs about 20 GB (12 GB with offload); downloads several extra encoders at first run; custom licence.
- **What people say:** One early GitHub user complained that 'everything below a 4090 is out' at close to 20 GB; the authors answered with an XL model and offload mode that fit in under 8 GB.
- **Links:** [Hugging Face](https://huggingface.co/tencent/HunyuanVideo-Foley) · [Repo](https://github.com/Tencent-Hunyuan/HunyuanVideo-Foley) · [Home](https://huggingface.co/mlx-community/HunyuanVideo-Foley-XXL-mlx-8bit)
- **Discussion:** [1](https://github.com/Tencent-Hunyuan/HunyuanVideo-Foley/issues/6)
- **Popularity:** 1,110 GitHub stars · 182 Hugging Face likes · 1,342 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://github.com/Tencent-Hunyuan/HunyuanVideo-Foley/issues/9) · [2](https://github.com/Tencent-Hunyuan/HunyuanVideo-Foley/issues/5) · [3](https://github.com/Tencent-Hunyuan/HunyuanVideo-Foley/issues/22) · [4](https://github.com/Tencent-Hunyuan/HunyuanVideo-Foley/issues/20)

### HunyuanVideo-Foley XXL

**neural-model** · by Tencent · XXL (~10B) params · needs about 24 GB of memory (estimate) · runs on nvidia, apple · licence: Tencent Hunyuan community licence · released 2025-09 · active

- **What it does:** Text-video-to-audio foley; MLX 8-bit port exists.
- **Good at:** Synced sound effects for video.
- **Weak at:** Heavy encoders; footprint estimated.
- **What people say:** Users asked for ComfyUI support, and a community custom node was released. Several threads report background music in the output even when prompts say no music, and maintainers say a negative prompt such as background music reduces it. Users ask for a safetensors release and a fine-tuning script, and the replies say only inference is currently available.
- **Links:** [Hugging Face](https://huggingface.co/tencent/HunyuanVideo-Foley)
- **Discussion:** [1](https://huggingface.co/tencent/HunyuanVideo-Foley/discussions/1) · [2](https://huggingface.co/tencent/HunyuanVideo-Foley/discussions/5) · [3](https://huggingface.co/tencent/HunyuanVideo-Foley/discussions/3) · [4](https://huggingface.co/tencent/HunyuanVideo-Foley/discussions/2)
- **Popularity:** 182 Hugging Face likes · 1,342 recent downloads · licence on record: other

### MMAudio (small / medium / large)

**neural-model** · by Hkchengrex (University of Illinois / Sony AI) · about 0.16B to 1B params · needs about 3 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Checkpoints CC-BY-NC-4.0 (non-commercial); code MIT · released 2024-12 · maintained

- **What it does:** Joint-training multimodal transformer that generates audio from video and text together, with Synchformer for timing; also usable as text-to-audio.
- **Good at:** Small and quick (the large 44 kHz model needs about 6 GB in 16-bit); well integrated in ComfyUI and Gradio; good sync on typical clips.
- **Weak at:** Non-commercial weights; best on 8-second clips; the training data's own licences are not guaranteed commercial-safe.
- **What people say:** Hugely popular as the default; community fine-tunes including NSFW variants have appeared. A Hacker News user pointed out a commercial product that was built on Wan plus MMAudio, raising licence questions.
- **Links:** [Hugging Face](https://huggingface.co/hkchengrex/MMAudio) · [Repo](https://github.com/hkchengrex/MMAudio) · [Paper](https://arxiv.org/abs/2412.15322)
- **Discussion:** [1](https://github.com/hkchengrex/MMAudio/issues/42) · [2](https://news.ycombinator.com/item?id=45681558) · [3](https://huggingface.co/phazei/NSFW_MMaudio)
- **Popularity:** 2,355 GitHub stars · 133 Hugging Face likes · licence on record: cc-by-nc-4.0
- **Discussions that name it:** [1](https://github.com/hkchengrex/MMAudio/issues/23) · [2](https://github.com/hkchengrex/MMAudio/issues/94) · [3](https://github.com/hkchengrex/MMAudio/issues/98)

### PrismAudio

**neural-model** · by Alibaba Tongyi / FunAudioLLM · about 1.3B (2.7 GB checkpoint) params · needs about 7.4 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2026-03 · active

- **What it does:** Successor to ThinkSound that splits reasoning into semantic, temporal, aesthetic and spatial chains-of-thought and trains each with reinforcement-learning rewards.
- **Good at:** MIT licence; smaller checkpoint than ThinkSound; RL-tuned for several quality aspects.
- **Weak at:** Research code lives on a ThinkSound branch with a conda build script.
- **Research note (no link, unverified):** 84 likes on the repo.
- **Links:** [Hugging Face](https://huggingface.co/FunAudioLLM/PrismAudio) · [Repo](https://github.com/FunAudioLLM/ThinkSound)
- **Family** (as declared on Hugging Face): fine-tuned from [google/t5gemma-l-l-ul2-it](https://huggingface.co/google/t5gemma-l-l-ul2-it)
- **Popularity:** 1,386 GitHub stars · 84 Hugging Face likes · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “PrismAudio is the first framework to integrate reinforcement learning into video-to-audio (V2A) generation, equipped with a dedicated Chain-of-Thought (CoT) planning mechanism.” “Building on the pioneering CoT-based V2A framework of ThinkSound, PrismAudio further decomposes single-step reasoning into four specialized CoT modules — semantic, temporal, aesthetic, and spatial — each with targeted reward functions, enabling multi-dimensional RL optimization that simultaneously improves reasoning across all perceptual dimensions.” [source](https://huggingface.co/FunAudioLLM/PrismAudio)
- **Discussions that name it:** [1](https://github.com/QwenAudio/ThinkSound/issues/13) · [2](https://github.com/QwenAudio/ThinkSound/issues/54) · [3](https://github.com/QwenAudio/ThinkSound/issues/11) · [4](https://github.com/QwenAudio/ThinkSound/issues/32)

### ThinkSound (and thinksound.cpp)

**neural-model** · by Alibaba Tongyi / FunAudioLLM · full checkpoint 21 GB fp32; a light checkpoint 5.7 GB params · needs about 8 GB of memory (estimate) · runs on nvidia, amd, apple · licence: Apache-2.0 (the bundled VAE comes from Stable Audio Open under the Stability Community licence) · released 2025-07 · active

- **What it does:** Chain-of-thought V2A: a multimodal LLM reasons about visual dynamics and timing, then the model generates Foley, supports object-level refinement and instruction-based audio editing.
- **Good at:** Interactive step-by-step generation and editing; a C++/GGML port (Q8 and bf16, CUDA and Vulkan, usable through Lemonade) fits about 7 GB.
- **Weak at:** Complex three-stage pipeline; full model is heavy; the VAE licence needs checking for commercial use.
- **What people say:** Practitioners mostly report setup trouble: install and demo errors (missing pandas, a failed demo.npz load, a 401 when fetching a gated Hugging Face text encoder). One user found local results far worse than the Hugging Face demo for the same video, while another reproduced it in ComfyUI and shared extracted model weights. Early on, people also asked for code and dataset release for follow-up research.
- **Links:** [Hugging Face](https://huggingface.co/FunAudioLLM/ThinkSound) · [Repo](https://github.com/FunAudioLLM/ThinkSound) · [Paper](https://arxiv.org/abs/2506.21448) · [Home](https://huggingface.co/ilintar/thinksound-gguf)
- **Discussion:** [1](https://github.com/QwenAudio/ThinkSound/issues/13) · [2](https://github.com/QwenAudio/ThinkSound/issues/15) · [3](https://github.com/QwenAudio/ThinkSound/issues/54) · [4](https://github.com/QwenAudio/ThinkSound/issues/11) · [5](https://github.com/QwenAudio/ThinkSound/issues/32) · [6](https://github.com/QwenAudio/ThinkSound/issues/1)
- **Popularity:** 1,386 GitHub stars · 57 Hugging Face likes · 2,208 recent downloads · licence on record: apache-2.0

### Woosh-VFlow and Woosh-DVFlow

**neural-model** · by Sony AI · about 1.7 GB per model plus encoders params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: Weights CC-BY-NC-4.0 on the mirrors read; code Apache-2.0 · released 2026-04 · active

- **What it does:** Video-to-audio variants of Sony's sound-effects model: a 50-step base and a 4-step distilled version for 8-second clips with optional text prompts.
- **Good at:** Small footprint; distilled version is very quick.
- **Weak at:** Non-commercial weights; 8-second clips.
- **Research note (no link, unverified):** Released with ComfyUI support.
- **Links:** [Hugging Face](https://huggingface.co/drbaph/Woosh) · [Repo](https://github.com/SonyResearch/Woosh) · [Paper](https://arxiv.org/abs/2604.01929)
- **Popularity:** 422 GitHub stars · 40 Hugging Face likes · licence on record: cc-by-nc-4.0

### FoleyCrafter

**neural-model** · by Zhang et al. (academic) · adapters on a pretrained text-to-audio diffusion model params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-06 · stale

- **What it does:** Text-to-audio pipeline extended with a temporal adapter and timestamp detector to sync Foley to video.
- **Good at:** Apache licence; early reference for V2A.
- **Weak at:** Surpassed by MMAudio and later models.
- **Research note (no link, unverified):** Rarely mentioned now.
- **Links:** [Hugging Face](https://huggingface.co/ymzhang319/FoleyCrafter)
- **Popularity:** 18 Hugging Face likes · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43249143) · [2](https://news.ycombinator.com/item?id=43202609)

## Where to watch

- hkchengrex/MMAudio
- Tencent-Hunyuan/HunyuanVideo-Foley and mlx-audio v2a
- FunAudioLLM (ThinkSound, PrismAudio)
- SonyResearch/Woosh
- audio.cpp (controlfoley and other ports)
- pwilkin/thinksound.cpp
- ComfyUI audio nodes
- Hugging Face text-to-audio recent
