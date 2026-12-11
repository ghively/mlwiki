# Instrumental music generation

*Family: [Generation: video, music & sound](README.md) · 14 entries · maturity: moving-fast · researched 2026-12-02*

Makes music without vocals from a text description, optionally conditioned on chords, melody or a reference clip.

**Uses:** Background music for video, podcasts and games; Lo-fi and ambient beds; Idea sketching and stems for producers; Royalty-free-style loops for small creators

## State of play

Stable Audio 3 (May 2026) reset the small-model baseline: a 0.57B small music model that generates minutes of audio in seconds on CPU or a laptop, trained on licensed and Creative Commons data, with inpainting for extension. MusicGen from 2023 is still the most downloaded model but is non-commercial and sounds dated. ACE-Step 1.5 is widely used for instrumentals too, and Magenta RealTime 2 covers the streaming case. People praise Stable Audio 3's speed and licensing hygiene and criticise a 'general MIDI' timbre and limited frequency range. Genre range is the open problem: Stable Audio is described as best for electronica, ACE-Step as defaulting to ambient and pop.

## What's still missing

Genre range and mix quality still trail the closed tools; there are few permissively licensed instrumental models, and nothing reliably follows BPM and key instructions except the loop-focused Foundation-1.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ACE-Step 1.5 (used for instrumentals)](#ace-step-15-used-for-instrumentals) | neural-model | 4 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT (HF tag) | active |
| [AudioCraft](#audiocraft) | library | ? | ? | cpu, nvidia, apple | MIT code; CC-BY-NC-4.0 for the model weights | maintained |
| [Instrumenta-2](#instrumenta-2) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [Magenta RealTime 2 (as an instrumental generator)](#magenta-realtime-2-as-an-instrumental-generator) | neural-model | 1 GB | ≤16 GB | apple, cpu, nvidia, phone | Weights CC-BY-4.0, code Apache-2.0 | active |
| [Stable Audio 3 Medium](#stable-audio-3-medium) | neural-model | 6 GB | ≤16 GB | nvidia, apple | Stability AI Community Licence (gated) | active |
| [Stable Audio 3 Small-Music](#stable-audio-3-small-music) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, apple, amd, phone | Stability AI Community Licence (gated; free below $1M annual revenue, enterprise licence above) | active |
| [YuE (7B stage-1 plus 1B stage-2, bf16)](#yue-7b-stage-1-plus-1b-stage-2-bf16) | neural-model | 22 GB | 32 GB class | nvidia | Apache-2.0 (YuE-s1); YuE2 CC-BY-NC | maintained |
| [YuE2-RS-FTW-4.6B](#yue2-rs-ftw-46b) | neural-model | 5 GB | ≤16 GB |  | cc-by-nc-sa-4.0 | active |
| [AudioLDM 2 (music)](#audioldm-2-music) | neural-model | 6 GB | ≤16 GB | nvidia, cpu | CC-BY-NC-SA-4.0 (non-commercial) | superseded |
| [JASCO (chords, drums, melody conditioned)](#jasco-chords-drums-melody-conditioned) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | CC-BY-NC-4.0 (non-commercial) | stale |
| [MusicGen (small / medium / large / melody / stereo)](#musicgen-small--medium--large--melody--stereo) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, apple, browser | CC-BY-NC-4.0 weights; MIT code (non-commercial for the weights) | superseded |
| [MusicLDM / MAGNeT / QA-MDT (older research models)](#musicldm--magnet--qa-mdt-older-research-models) | neural-model | ? | ? | nvidia | Mostly CC-BY-NC or CC-BY-NC-SA | stale |
| [Mustango](#mustango) | neural-model | 14.9 GB | ≤16 GB | nvidia | Apache-2.0 (HF tag) | stale |
| [Stable Audio Open 1.0](#stable-audio-open-10) | neural-model | 5 GB | ≤16 GB | nvidia, apple, cpu | Stability AI Community Licence (HF tag 'other'; repo is gated, accept terms before download) | superseded |

## Entries

### ACE-Step 1.5 (used for instrumentals)

**neural-model** · by ACE-Step team (ACE Studio) · 2B DiT + optional LM params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT (HF tag) · released 2026-01 · active

- **What it does:** The same ACE-Step 1.5 stack run without lyrics for instrumentals, including loops, covers and repainting.
- **Good at:** Fast, tiny memory, large tooling and LoRA ecosystem.
- **Weak at:** A field report says every melody needs a named lead instrument listed first; critics say it defaults to ambient and pop on harder genres.
- **What people say:** The 8 GB AMD field report did blind tests against Stable Audio 3 and found the lead-instrument rule matters; a Hugging Face commenter said Stable Audio 3 handles dubstep better.
- **Links:** [Hugging Face](https://huggingface.co/ACE-Music/Ace-Step1.5) · [Repo](https://github.com/ACE-Step/ACE-Step-1.5)
- **Family** (as declared on Hugging Face): others here built on it: [acestep.cpp](../runtimes-tooling-serving/local-audio-model-runtimes-audio-cpp-gguf-bundles-acestep-cpp.md#acestepcpp), [audio.cpp GGUF packages](../ecosystems-hubs-catalogs/hugging-face-hub.md#audiocpp-gguf-packages)
- **Discussion:** [1](https://huggingface.co/ACE-Music/Ace-Step1.5/discussions/31) · [2](https://huggingface.co/MiniMaxAI/MiniMax-Music3/discussions/4)
- **Popularity:** 15,425 GitHub stars · 997 Hugging Face likes · 107,439 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47051106) · [2](https://news.ycombinator.com/item?id=50641138)

### AudioCraft

**library** · by Meta · memory need unknown · runs on cpu, nvidia, apple · licence: MIT code; CC-BY-NC-4.0 for the model weights · released 2023 · maintained

- **What it does:** PyTorch library with training and inference code for MusicGen, AudioGen, JASCO, MAGNeT and EnCodec.
- **Good at:** Reference code for a whole family of audio generators.
- **Weak at:** Python 3.9 / PyTorch 2.1 era; weights are non-commercial.
- **Research note (no link, unverified):** Referenced by almost every older music-generation tutorial.
- **Links:** [Repo](https://github.com/facebookresearch/audiocraft)
- **Popularity:** 23,992 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “AudioCraft is a PyTorch library for deep learning research on audio generation.” [source](https://github.com/facebookresearch/audiocraft)
- **Discussions that name it:** [1](https://github.com/facebookresearch/audiocraft/issues/246) · [2](https://github.com/facebookresearch/audiocraft/issues/105) · [3](https://github.com/facebookresearch/audiocraft/issues/36) · [4](https://news.ycombinator.com/item?id=37019054)

### Instrumenta-2

**neural-model** · by community (Maxilicious20) · 0.29B total (126M decoder) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** MusicGen-architecture model trained from scratch on instrumentals on a single RTX 4060 8 GB; 20 s mono at 32 kHz.
- **Good at:** Shows how small a from-scratch instrumental model can be; Apache licence.
- **Weak at:** 20 s limit; mono; tempo and key prompts only loosely followed.
- **Research note (no link, unverified):** Brand new (about 30 downloads).
- **Links:** [Hugging Face](https://huggingface.co/Maxilicious20/Instrumenta-2)
- **Popularity:** 34 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Built on the MusicGen architecture (MusicgenForConditionalGeneration) and trained from scratch (~126M decoder parameters; using frozen google-t5/t5-base text encoder and facebook/encodec_32khz audio tokenizer components).” “Architecture: Autoregressive 4-codebook Transformer decoder (~126M parameters) with T5-base cross-attention conditioning and a 32 kHz EnCodec audio tokenizer.” [source](https://huggingface.co/Maxilicious20/Instrumenta-2)

### Magenta RealTime 2 (as an instrumental generator)

**neural-model** · by Google DeepMind · 230M small / 2.4B base params · needs about 1 GB of memory (estimate) · runs on apple, cpu, nvidia, phone · licence: Weights CC-BY-4.0, code Apache-2.0 · released 2026-05 · active

- **What it does:** Streaming instrumental generator steered by text style, audio examples or MIDI; see the live music jamming category for detail.
- **Good at:** Endless continuous music; small version runs on phones.
- **Weak at:** Text names a style rather than a full song description; no vocals.
- **What people say:** See the live jamming category.
- **Links:** [Hugging Face](https://huggingface.co/google/magenta-realtime-2) · [Repo](https://github.com/magenta/magenta-realtime)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48407815)
- **Popularity:** 1,889 GitHub stars · 264 Hugging Face likes · 24,580 recent downloads · licence on record: cc-by-4.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49374837) · [2](https://news.ycombinator.com/item?id=48449142) · [3](https://github.com/magenta/magenta-realtime/issues/12) · [4](https://github.com/magenta/magenta-realtime/issues/25) · [5](https://github.com/magenta/magenta-realtime/issues/39)

### Stable Audio 3 Medium

**neural-model** · by Stability AI · 2.3B params · needs about 6 GB of memory (estimate) · runs on nvidia, apple · licence: Stability AI Community Licence (gated) · released 2026-05 · active

- **What it does:** Larger Stable Audio 3 model with better structure, melody and phrasing, up to about 6 minutes 20 seconds; GGUF and fp16 community builds exist.
- **Good at:** Longer tracks and more musical phrasing than Small.
- **Weak at:** About 10 GB of fp32 files; heavier than Small; same licence limits.
- **What people say:** Same Hacker News thread; ComfyUI and GGUF conversions are the most downloaded community versions.
- **Links:** [Hugging Face](https://huggingface.co/stabilityai/stable-audio-3-medium) · [Paper](https://arxiv.org/abs/2605.17991)
- **Family** (as declared on Hugging Face): fine-tuned from [stabilityai/stable-audio-3-medium-base](https://huggingface.co/stabilityai/stable-audio-3-medium-base)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48209105)
- **Popularity:** 713 Hugging Face likes · 144,742 recent downloads · licence on record: other

### Stable Audio 3 Small-Music

**neural-model** · by Stability AI · 0.57B (433M DiT + autoencoder) params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, apple, amd, phone · licence: Stability AI Community Licence (gated; free below $1M annual revenue, enterprise licence above) · released 2026-05 · active

- **What it does:** Latent diffusion model that writes up to about two minutes of stereo instrumental music from text, with variable-length output and inpainting to edit or extend.
- **Good at:** Very fast (a 3090 user reports under 2 s for 120 s of audio; a MacBook M4 takes a few seconds); runs on CPU; trained on licensed and Creative Commons data; LoRA docs published.
- **Weak at:** Sounds like general-MIDI to some; stronger on electronic styles than others; limited high-frequency range in the online samples; gated download.
- **What people say:** Hacker News reaction was 'insanely fast' but 'too much like general MIDI', and several people were glad about the licensed-data approach; one groovebox developer got it running within a day.
- **Links:** [Hugging Face](https://huggingface.co/stabilityai/stable-audio-3-small-music) · [Repo](https://github.com/Stability-AI/stable-audio-3) · [Paper](https://arxiv.org/abs/2605.17991) · [Home](https://stability.ai/news-updates/meet-stable-audio-3-the-model-family-built-for-artistic-experimentation-with-open-weight-models)
- **Family** (as declared on Hugging Face): fine-tuned from [stabilityai/stable-audio-3-small-music-base](https://huggingface.co/stabilityai/stable-audio-3-small-music-base)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48209105)
- **Popularity:** 912 GitHub stars · 278 Hugging Face likes · 29,221 recent downloads · licence on record: other

### YuE (7B stage-1 plus 1B stage-2, bf16)

**neural-model** · by HKUST / M-A-P · 7B+1B params · needs about 22 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 (YuE-s1); YuE2 CC-BY-NC · released 2025-01 · maintained

- **What it does:** Lyrics-to-song LM, around 16-24 GB at bf16; quantized ports run less.
- **Good at:** Full songs with vocals.
- **Weak at:** Slow; long sessions need 24 GB.
- **What people say:** Users ask why the output has low fidelity, and one asks whether the model would need retraining to improve it. Several ask for quantized builds, and community exl2 ports are linked. Users ask how to fine-tune the model, and one thread shares a tutorial for local installation.
- **Links:** [Hugging Face](https://huggingface.co/m-a-p/YuE-s1-7B-anneal-en-cot) · [Repo](https://github.com/multimodal-art-projection/YuE)
- **Discussion:** [1](https://huggingface.co/m-a-p/YuE-s1-7B-anneal-en-cot/discussions/8) · [2](https://huggingface.co/m-a-p/YuE-s1-7B-anneal-en-cot/discussions/7) · [3](https://huggingface.co/m-a-p/YuE-s1-7B-anneal-en-cot/discussions/6)
- **Popularity:** 13,858 GitHub stars · 464 Hugging Face likes · 2,589 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/multimodal-art-projection/YuE/issues/8) · [2](https://github.com/multimodal-art-projection/YuE/issues/19)

### YuE2-RS-FTW-4.6B

**neural-model** · by Ruach Studio (goldhub) · 4.64B params · needs about 5 GB of memory (estimate) · licence: cc-by-nc-sa-4.0 · released 2026-11-26 · active

- **What it does:** Generates full songs from style lines and lyrics in several languages, growing YuE2-3B by adding ten new layers to 28 original ones.
- **Good at:** Lyrics-to-song generation with sung vocals across many musical styles and languages, from a model that runs locally.
- **Weak at:** Non-commercial licence only; the card gives no independent evaluation, and its listening samples are the authors' own selections.
- **What people say:** Users ask whether the model handles rap and spoken-word narration, which one commenter says the original YuE2 does weakly. Others ask for a LoRA fine-tuning recipe, which the authors say is possible, and one thread says a ComfyUI loader for the BF16 checkpoint was added in a community node pack.
- **Links:** [Hugging Face](https://huggingface.co/goldhub/YuE2-RS-FTW-4.6B)
- **Family** (as declared on Hugging Face): fine-tuned from [YuE2-3B](../generation-video-music-sound/song-generation-with-vocals.md#yue2-3b)
- **Discussion:** [1](https://huggingface.co/goldhub/YuE2-RS-FTW-4.6B/discussions/1) · [2](https://huggingface.co/goldhub/YuE2-RS-FTW-4.6B/discussions/3) · [3](https://huggingface.co/goldhub/YuE2-RS-FTW-4.6B/discussions/2)
- **Popularity:** 17 Hugging Face likes · 4,878 recent downloads · licence on record: cc-by-nc-sa-4.0

### AudioLDM 2 (music)

**neural-model** · by CVSSP, University of Surrey · 0.35B base; large variants params · needs about 6 GB of memory (estimate) · runs on nvidia, cpu · licence: CC-BY-NC-SA-4.0 (non-commercial) · released 2023-08 · superseded

- **What it does:** Latent diffusion with a language-of-audio intermediate, with speech, sound and music checkpoints.
- **Good at:** Still in diffusers; handles a range of audio types.
- **Weak at:** Short clips, dated quality, share-alike non-commercial licence.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/cvssp/audioldm2-music)
- **Popularity:** 29 Hugging Face likes · 577 recent downloads · licence on record: cc-by-nc-sa-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “AudioLDM 2 is a latent text-to-audio diffusion model capable of generating realistic audio samples given any text input.” [source](https://huggingface.co/cvssp/audioldm2-music)

### JASCO (chords, drums, melody conditioned)

**neural-model** · by Meta · 400M and 1B params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: CC-BY-NC-4.0 (non-commercial) · released 2024-12 · stale

- **What it does:** Flow-matching music model that follows chord progressions, a drum track and optionally a melody while following a text prompt.
- **Good at:** Control by chords and drums, unusual for open models.
- **Weak at:** Non-commercial; low usage; AudioCraft-era tooling.
- **Research note (no link, unverified):** Almost no downloads.
- **Links:** [Hugging Face](https://huggingface.co/facebook/jasco-chords-drums-melody-400M)
- **Popularity:** 3 Hugging Face likes · licence on record: cc-by-nc-4.0

### MusicGen (small / medium / large / melody / stereo)

**neural-model** · by Meta (AudioCraft) · 0.3B to 3.3B (small is 0.59B in safetensors) params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: CC-BY-NC-4.0 weights; MIT code (non-commercial for the weights) · released 2023-06 · superseded

- **What it does:** Single-stage autoregressive transformer over EnCodec tokens that turns text (and optionally a melody) into 30 s of music.
- **Good at:** Easy to run everywhere (including in the browser via Transformers.js); thousands of fine-tunes and a huge tutorial base.
- **Weak at:** Dated sound ('played in a cardboard box'), generic beats, 30 s limit, non-commercial weights.
- **What people say:** The 2023 launch thread liked the text following but called the output safe and low-fidelity; it remains the most downloaded music model anyway.
- **Links:** [Hugging Face](https://huggingface.co/facebook/musicgen-small) · [Repo](https://github.com/facebookresearch/audiocraft)
- **Discussion:** [1](https://news.ycombinator.com/item?id=36271926)
- **Popularity:** 23,992 GitHub stars · 529 Hugging Face likes · 180,994 recent downloads · licence on record: cc-by-nc-4.0
- **Discussions that name it:** [1](https://github.com/facebookresearch/audiocraft/issues/36) · [2](https://github.com/facebookresearch/audiocraft/issues/246) · [3](https://github.com/facebookresearch/audiocraft/issues/105) · [4](https://github.com/facebookresearch/audiocraft/issues/212) · [5](https://github.com/facebookresearch/audiocraft/issues/13)

### MusicLDM / MAGNeT / QA-MDT (older research models)

**neural-model** · by various academic labs · varies params · memory need unknown · runs on nvidia · licence: Mostly CC-BY-NC or CC-BY-NC-SA · released 2023 to 2024 · stale

- **What it does:** A cluster of 2023 to 2024 research models: MusicLDM (beat-synchronous mixup), MAGNeT (masked non-autoregressive, 10 to 30 s) and QA-MDT (quality-aware masked diffusion).
- **Good at:** Useful as baselines or for studying other architectures.
- **Weak at:** None are competitive with 2026 releases; mostly non-commercial.
- **Research note (no link, unverified):** Low download counts.
- **Links:** [Hugging Face](https://huggingface.co/facebook/magnet-small-10secs)
- **Popularity:** 26 Hugging Face likes · 151 recent downloads · licence on record: cc-by-nc-4.0

### Mustango

**neural-model** · by declare-lab · unknown (about 12 GB of files) params · needs about 14.9 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 (HF tag) · released 2023-11 · stale

- **What it does:** Text-to-music with explicit control over chords, beats, key and tempo.
- **Good at:** Music-theory style prompting; permissive tag on the weights.
- **Weak at:** Old, heavy for the quality; little updated since 2023.
- **Research note (no link, unverified):** Modest downloads; most current discussion favours newer models.
- **Links:** [Hugging Face](https://huggingface.co/declare-lab/mustango)
- **Popularity:** 44 Hugging Face likes · 3,129 recent downloads · licence on record: apache-2.0

### Stable Audio Open 1.0

**neural-model** · by Stability AI · 1.2B params · needs about 5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Stability AI Community Licence (HF tag 'other'; repo is gated, accept terms before download) · released 2024-05 · superseded

- **What it does:** First open Stable Audio: text to stereo music and sounds up to about 47 seconds, trained only on Creative Commons audio.
- **Good at:** Fine-tunable; good for drums, textures and field recordings; widely used in ComfyUI and stable-audio-tools.
- **Weak at:** Weaker at full coherent music than 2026 models; superseded by Stable Audio 3.
- **What people say:** At launch Hacker News argued about whether the licence counts as open and about the Creative Commons training data.
- **Links:** [Hugging Face](https://huggingface.co/stabilityai/stable-audio-open-1.0) · [Repo](https://github.com/Stability-AI/stable-audio-tools)
- **Family** (as declared on Hugging Face): others here built on it: [Foundation-1 (original, 1.2 Samples, 1.2 Keybeds)](../generation-video-music-sound/loops-and-samples.md#foundation-1-original-12-samples-12-keybeds), [RC Infinite Pianos and Vocal Textures (Stable Audio Open fine-tunes)](../generation-video-music-sound/loops-and-samples.md#rc-infinite-pianos-and-vocal-textures-stable-audio-open-fine-tunes)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40587685)
- **Popularity:** 3,923 GitHub stars · 2,094 Hugging Face likes · 23,364 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40591131) · [2](https://news.ycombinator.com/item?id=40588022)

## Where to watch

- huggingface.co/stabilityai (Stable Audio 3 variants and LoRAs)
- Stability-AI/stable-audio-tools and stable-audio-3 GitHub
- google/magenta-realtime-2
- ACE-Step releases
- audio.cpp (stable_audio port)
- Hacker News Show HN music threads
- Hugging Face text-to-audio, recent sort
