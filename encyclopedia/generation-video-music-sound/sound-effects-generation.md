# Sound effects generation

*Family: [Generation: video, music & sound](README.md) · 12 entries · maturity: moving-fast · researched 2026-12-02*

Makes sound effects, ambiences and short non-musical audio from a text description such as 'door creak, wooden'.

**Uses:** Game and app sound design; Film, podcast and video post-production; Ambient beds and Foley layers; Rapid prototyping of audio ideas

## State of play

2026 brought several genuinely small open sound-effect models: TinyAudio (87M parameters, MIT, real time on four CPU cores), Stable Audio 3 Small-SFX (CPU and phone friendly), MOSS-SoundEffect v2 (1.3B diffusion transformer, Apache-2.0, 48 kHz, up to 30 s, bilingual) and Sony AI's Woosh (text and video to audio, non-commercial weights). Unified generators such as MiDashengLM-Gen and Dasheng-AudioGen can mix speech, music, effects and room tone in one prompt. The older field (AudioGen, AudioLDM 2, Tango 2, TangoFlux, EzAudio) is mostly non-commercial or research-licensed. Gaps people mention: effects conditioned on a reference sound plus text, true one-shot cleanliness without background bed, and licence clarity for commercial studios. For retro game blips and synthetic effects, classic procedural tools (jsfxr, SuperCollider) still beat models.

## What's still missing

No open model takes both a text description and a reference sound well, and none is guaranteed clean one-shot output (no background bed); small models with an unambiguous commercial licence beyond MIT/Apache TinyAudio and MOSS are rare.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Dasheng-AudioGen](#dasheng-audiogen) | neural-model | 3 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [EzAudio](#ezaudio) | neural-model | 4 GB | ≤16 GB | nvidia | MIT | maintained |
| [jsfxr / sfxr](#jsfxr--sfxr) | classical-method | 0.1 GB | ≤16 GB | browser, cpu | Unlicense (public domain, per the UNLICENSE file) | maintained |
| [MiDashengLM-Gen](#midashenglm-gen) | neural-model | 6 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [MOSS-SoundEffect v2.0](#moss-soundeffect-v20) | neural-model | 7 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 (a user has asked the authors to confirm it covers the Qwen3 encoder and DAC VAE for commercial use) | active |
| [Stable Audio 3 Small-SFX](#stable-audio-3-small-sfx) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, apple, amd, phone | Stability AI Community Licence (gated; enterprise licence above $1M revenue) | active |
| [SuperCollider](#supercollider) | classical-method | 0.2 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [TangoFlux](#tangoflux) | neural-model | 4 GB | ≤16 GB | nvidia | No licence tag on the HF card (verified); treat as non-commercial research until the authors state otherwise | maintained |
| [TinyAudio and TinyAudio-MF](#tinyaudio-and-tinyaudio-mf) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, phone | MIT | active |
| [Woosh (Woosh-Flow, Woosh-DFlow)](#woosh-woosh-flow-woosh-dflow) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | Weights CC-BY-NC-4.0 on the mirrors read; code Apache-2.0 on GitHub | active |
| [AudioGen (medium)](#audiogen-medium) | neural-model | 4 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-NC-4.0 weights, MIT code | superseded |
| [Tango 2 and AudioLDM 2](#tango-2-and-audioldm-2) | neural-model | 6 GB | ≤16 GB | nvidia, cpu | CC-BY-NC-SA-4.0 (non-commercial) | superseded |

## Entries

### Dasheng-AudioGen

**neural-model** · by Xiaomi (xiaomi-research / mispeech) · 2.2B params · needs about 3 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** Unified text-to-audio model that jointly produces intelligible speech, music, sound effects and ambience; a Q4 GGUF diffusion part is only about 1.3 GB.
- **Good at:** Mixed scenes in one pass; multilingual variant; GGUF Q4/Q8.
- **Weak at:** Needs structured tags; not compatible with transformers 5.x at release.
- **Research note (no link, unverified):** Only about 1,400 downloads on the GGUF; no threads found.
- **Links:** [Hugging Face](https://huggingface.co/mispeech/Dasheng-AudioGen) · [Repo](https://github.com/xiaomi-research/dasheng-audiogen) · [Paper](https://arxiv.org/abs/2605.27838)
- **Popularity:** 55 GitHub stars · 18 Hugging Face likes · 349 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Dasheng-AudioGen is a unified audio generation model that can jointly synthesize intelligible speech, music, sound effects, and environmental acoustics from text descriptions.” “Dasheng-AudioGen uses structured tags to describe different audio aspects.” [source](https://huggingface.co/mispeech/Dasheng-AudioGen)

### EzAudio

**neural-model** · by OpenSound (academic) · large and XL DiT (checkpoints 2.4 to 3.5 GB) params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2024-10 · maintained

- **What it does:** Efficient diffusion-transformer text-to-audio model with CFG rescaling and an energy ControlNet for sound effects.
- **Good at:** MIT licence; ControlNet for envelope control; efficient.
- **Weak at:** Less active than 2026 models.
- **What people say:** The only usable feedback is from someone trying the Hugging Face demo, who found that asking it to produce speech (e.g. a person saying "hello") yields what sounds like a hallucinated, made-up language rather than real words. Other comments are off-topic or about unrelated products.
- **Links:** [Hugging Face](https://huggingface.co/OpenSound/EzAudio) · [Paper](https://arxiv.org/abs/2409.10819) · [Home](https://haidog-yaqub.github.io/EzAudio-Page/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41640490)
- **Popularity:** 9 Hugging Face likes · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “Designed for real-world audio applications, EzAudio brings together high-quality audio synthesis with lower computational demands.” [source](https://huggingface.co/OpenSound/EzAudio)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Designed for real-world audio applications, EzAudio brings together high-quality audio synthesis with lower computational demands.” [source](https://huggingface.co/OpenSound/EzAudio)

### jsfxr / sfxr

**classical-method** · by Chris McCormick (port of Dr Petter's sfxr) · needs about 0.1 GB of memory (estimate) · runs on browser, cpu · licence: Unlicense (public domain, per the UNLICENSE file) · released 2007 (sfxr); jsfxr later · maintained

- **What it does:** Parameter-based procedural generator for retro game blips, explosions, power-ups and hits that runs entirely in the browser or as a JS library.
- **Good at:** Instant, tiny, deterministic and free for any use; ideal for 8-bit style effects.
- **Weak at:** Only produces retro synthetic sounds, not realistic effects.
- **What people say:** A Hacker News thread on a sibling (Jfxr) traces sfxr's clones, and people ask how to make bell sounds, where FM synthesis is suggested instead.
- **Links:** [Repo](https://github.com/chr15m/jsfxr) · [Home](https://sfxr.me)
- **Discussion:** [1](https://news.ycombinator.com/item?id=8128291)
- **Popularity:** 486 GitHub stars · licence on record: Unlicense
- **How it works, from the project's page** (picked by a model, not rewritten): “Generate a sound effect using a preset algorithm and play it using webaudio API.” [source](https://github.com/chr15m/jsfxr)
- **Discussions that name it:** [1](https://github.com/chr15m/jsfxr/issues/1) · [2](https://news.ycombinator.com/item?id=44765061)

### MiDashengLM-Gen

**neural-model** · by Xiaomi (xiaomi-research / mispeech) · 2.9B params · needs about 6 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-08 · active

- **What it does:** LLM-driven autoregressive flow-matching model that generates a mixed audio scene (speech, music, sound effects and environment) from tagged text; 16 kHz output.
- **Good at:** One prompt for a whole scene; audio.cpp port with Q8.
- **Weak at:** 16 kHz output; tagged-prompt format is fiddly.
- **Research note (no link, unverified):** Early; no community threads found.
- **Links:** [Hugging Face](https://huggingface.co/mispeech/midashenglm-gen) · [Repo](https://github.com/xiaomi-research/midashenglm-gen) · [Paper](https://arxiv.org/abs/2608.11804)
- **Popularity:** 103 GitHub stars · 48 Hugging Face likes · 475 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “MiDashengLM-Gen is an end-to-end framework that uses a pre-trained Large Language Model and audio tokenizer as the backbone, combined with per-token conditional flow matching for autoregressive, variable-length mixed-audio scene generation.” “It generates coherent 16 kHz audio scenes that simultaneously blend speech, music, sound effects, and environmental acoustics from structured text descriptions.” [source](https://huggingface.co/mispeech/midashenglm-gen)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It generates coherent 16 kHz audio scenes that simultaneously blend speech, music, sound effects, and environmental acoustics from structured text descriptions.” [source](https://huggingface.co/mispeech/midashenglm-gen)

### MOSS-SoundEffect v2.0

**neural-model** · by OpenMOSS / MOSS AI · 1.3B DiT (+ Qwen3 text encoder, DAC VAE) params · needs about 7 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 (a user has asked the authors to confirm it covers the Qwen3 encoder and DAC VAE for commercial use) · released 2026-05 · active

- **What it does:** Flow-matching diffusion transformer that makes environmental, urban, creature and human-action sounds and short musical or percussive clips, up to 30 s at 48 kHz, from English or Chinese prompts.
- **Good at:** Broad coverage; bilingual prompts; Apache licence; BF16 GGUF (about 7 GB) and MLX 4/8-bit builds exist.
- **Weak at:** Heavier than TinyAudio; v1 was an 8B autoregressive model and is superseded.
- **What people say:** The GGUF build is the most downloaded variant (about 94k downloads); companies are asking for licence clarification before adopting.
- **Links:** [Hugging Face](https://huggingface.co/OpenMOSS-Team/MOSS-SoundEffect-v2.0) · [Repo](https://github.com/OpenMOSS/MOSS-TTS)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-1.7B](../tiny-tinyml-on-device/tiny-language-models-100-600m.md#qwen3-17b)
- **Discussion:** [1](https://huggingface.co/OpenMOSS-Team/MOSS-SoundEffect-v2.0/discussions/2) · [2](https://news.ycombinator.com/item?id=49972125)
- **Popularity:** 4,397 GitHub stars · 164 Hugging Face likes · 9,592 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “MOSS-SoundEffect-v2.0 is an open-source text-to-audio model released by MOSS AI and OpenMOSS, with a Diffusion Transformer (DiT) backbone trained with the Flow Matching objective, paired with a DAC VAE and a Qwen3 text encoder.” “Within the MOSS-TTS Family, MOSS-SoundEffect is the dedicated text-to-sound model — the family member that turns natural-language captions into non-speech audio (ambience, urban scenes, creatures, human actions, short music-like clips). v2.0 supersedes the v1 discrete-token autoregressive backbone (MossTTSDelay) with a continuous-latent Diffusion Transformer + Flow Matching design.” [source](https://huggingface.co/OpenMOSS-Team/MOSS-SoundEffect-v2.0)

### Stable Audio 3 Small-SFX

**neural-model** · by Stability AI · 0.57B params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, apple, amd, phone · licence: Stability AI Community Licence (gated; enterprise licence above $1M revenue) · released 2026-05 · active

- **What it does:** Variable-length text-to-sound-effect model designed for on-device use, trained on licensed and Creative Commons audio, with inpainting for editing.
- **Good at:** Very fast; runs on laptops and phones; ONNX and MLX int8 community builds already published.
- **Weak at:** Gated download; a Hacker News commenter called one of Stability's own example scenes 'remarkably nonsensical'; no reference-audio conditioning.
- **What people say:** Reaction thread called it insanely fast and welcomed the licensing care; an Ask HN a few months later still found no open model for text plus a reference sound.
- **Links:** [Hugging Face](https://huggingface.co/stabilityai/stable-audio-3-small-sfx) · [Paper](https://arxiv.org/abs/2605.17991)
- **Family** (as declared on Hugging Face): fine-tuned from [stabilityai/stable-audio-3-small-sfx-base](https://huggingface.co/stabilityai/stable-audio-3-small-sfx-base)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48209105) · [2](https://news.ycombinator.com/item?id=49972125)
- **Popularity:** 511 Hugging Face likes · 83,303 recent downloads · licence on record: other

### SuperCollider

**classical-method** · by SuperCollider community · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 1996 · active

- **What it does:** Programming language and audio server for real-time synthesis; the standard way to build procedural sound design and generative effects without a trained model.
- **Good at:** Full control and low CPU use; physical-modelling and FM sounds.
- **Weak at:** Steep learning curve; no text-prompt interface.
- **What people say:** Forum answers to 'how do I make a bell sound' in generator threads point to FM/phase modulation rather than machine learning.
- **Links:** [Repo](https://github.com/supercollider/supercollider) · [Home](https://supercollider.github.io/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=8128291)
- **Popularity:** 6,873 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “SuperCollider is a platform for audio synthesis and algorithmic composition, used by musicians, artists, and researchers working with sound.” [source](https://github.com/supercollider/supercollider)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=992729) · [2](https://news.ycombinator.com/item?id=992668)

### TangoFlux

**neural-model** · by declare-lab (SUTD) · about 0.5B params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: No licence tag on the HF card (verified); treat as non-commercial research until the authors state otherwise · released 2024-12 · maintained

- **What it does:** Rectified-flow text-to-audio model aligned with CLAP-ranked preference optimisation, up to 30 s at 44.1 kHz.
- **Good at:** Fast; follows prompts faithfully for its size.
- **Weak at:** Unclear licence; stuck on 2024 training data.
- **Research note (no link, unverified):** No recent threads found.
- **Links:** [Hugging Face](https://huggingface.co/declare-lab/TangoFlux)
- **Popularity:** 116 Hugging Face likes · 2,233 recent downloads
- **How it works, from the project's page** (picked by a model, not rewritten): “TangoFlux consists of FluxTransformer blocks which are Diffusion Transformer (DiT) and Multimodal Diffusion Transformer (MMDiT), conditioned on textual prompt and duration embedding to generate audio at 44.1kHz up to 30 seconds.” “TangoFlux learns a rectified flow trajectory from audio latent representation encoded by a variational autoencoder (VAE).” [source](https://huggingface.co/declare-lab/TangoFlux)

### TinyAudio and TinyAudio-MF

**neural-model** · by TinyAudio authors (junxiliu) · 87M (text encoder, generator and decoder together) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: MIT · released 2026-10 · active

- **What it does:** Complete text-to-audio system at 44.1 kHz with a flow-matching generator (25 steps) and a one-step MeanFlow variant (TinyAudio-MF) that runs in real time on a four-core CPU; an ONNX CPU path avoids PyTorch.
- **Good at:** Tiny and fast; 0.48 GB peak GPU memory; MIT licence; ONNX export.
- **Weak at:** Very new with few users; quality ceiling below the larger models.
- **Research note (no link, unverified):** Very early (a couple of hundred downloads); no discussion threads found yet.
- **Links:** [Hugging Face](https://huggingface.co/junxiliu/TinyAudio) · [Repo](https://github.com/junxi25liu/TinyAudio) · [Paper](https://arxiv.org/abs/2609.31525) · [Home](https://tinyaudio-project.github.io/)
- **Popularity:** 21 GitHub stars · 2 Hugging Face likes · 119 recent downloads · licence on record: mit

### Woosh (Woosh-Flow, Woosh-DFlow)

**neural-model** · by Sony AI · flow models of about 1.4 GB each plus CLAP and autoencoder params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: Weights CC-BY-NC-4.0 on the mirrors read; code Apache-2.0 on GitHub · released 2026-04 · active

- **What it does:** Sound-effects foundation model: a base text-to-audio flow model (50 steps) and a distilled 4-step version, plus video-to-audio variants (see that category).
- **Good at:** High-fidelity effects with a very fast distilled model; ComfyUI node; Gradio demos and an API server in the repo.
- **Weak at:** Non-commercial weights; trained only on public datasets.
- **Research note (no link, unverified):** Mirrored widely within days; no hands-on forum reviews found.
- **Links:** [Hugging Face](https://huggingface.co/drbaph/Woosh) · [Repo](https://github.com/SonyResearch/Woosh) · [Paper](https://arxiv.org/abs/2604.01929)
- **Popularity:** 422 GitHub stars · 40 Hugging Face likes · licence on record: cc-by-nc-4.0

### AudioGen (medium)

**neural-model** · by Meta (AudioCraft) · 1.5B params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-NC-4.0 weights, MIT code · released 2023-07 · superseded

- **What it does:** Autoregressive text-to-sound-effect model over EnCodec tokens from the MusicGen team.
- **Good at:** Easy to run through AudioCraft.
- **Weak at:** Dated; non-commercial.
- **Research note (no link, unverified):** About 48k monthly downloads but mostly legacy pipelines.
- **Links:** [Hugging Face](https://huggingface.co/facebook/audiogen-medium) · [Repo](https://github.com/facebookresearch/audiocraft)
- **Popularity:** 23,992 GitHub stars · 148 Hugging Face likes · 48,167 recent downloads · licence on record: cc-by-nc-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “AudioGen is an autoregressive transformer LM that synthesizes general audio conditioned on text (Text-to-Audio).” [source](https://huggingface.co/facebook/audiogen-medium)

### Tango 2 and AudioLDM 2

**neural-model** · by declare-lab; CVSSP (Surrey) · 0.35B to about 1B params · needs about 6 GB of memory (estimate) · runs on nvidia, cpu · licence: CC-BY-NC-SA-4.0 (non-commercial) · released 2023-08 · superseded

- **What it does:** Latent diffusion text-to-audio models; Tango 2 added direct preference optimisation on top of AudioLDM-style components.
- **Good at:** Still in diffusers and many tutorials.
- **Weak at:** Short clips, non-commercial share-alike licence, 2023-24 quality.
- **Research note (no link, unverified):** Superseded; people now compare newer flow-matching models.
- **Links:** [Hugging Face](https://huggingface.co/declare-lab/tango2)
- **Popularity:** 23 Hugging Face likes · 78 recent downloads · licence on record: cc-by-nc-sa-4.0

## Where to watch

- huggingface.co/OpenMOSS-Team
- huggingface.co/stabilityai
- SonyResearch/Woosh
- junxi25liu/TinyAudio
- mispeech (Xiaomi MiLM Plus)
- audio.cpp (moss_soundeffect, stable_audio ports)
- Ask HN threads on sound generation
