# Song generation (with vocals)

*Family: [Generation: video, music & sound](README.md) · 17 entries · maturity: moving-fast · researched 2026-12-02*

Turns lyrics plus a style description into a complete song with sung vocals and accompaniment, sometimes steered by a melody or score.

**Uses:** Demo songs and jingles; Personal or gift songs; Game and video soundtracks with vocals; Covers and remixes of a reference track; Idea sketching before a human recording

## State of play

Open song generators went from research toys to usable tools in about a year. ACE-Step 1.5 (MIT, runs in under 4 GB) is the default local choice, YuE2-3B and MiniMax-Music3 are the heavier quality-first options, and HeartMuLa is the permissively licensed 3B alternative. Most of the real runtime work now happens in C++/GGUF ports (acestep.cpp, audio.cpp) and ComfyUI nodes that make 8 to 16 GB cards viable. The recurring complaints are dropped or skipped lyric lines, vocals that still sound obviously synthetic, narrow genre range, and licence confusion: YuE2, MuLaCover, JAM and OpenBeats are non-commercial, MiniMax uses its own licence, and some MIT weights repos ship no licence file. Nobody has settled how to edit a finished song; ACE-Step cover/repaint and YuE2's editable score are the two serious attempts.

## What's still missing

No open model yet matches the best closed song tools on vocal realism and genre breadth; none lets you edit a finished song as flexibly as a DAW, and there is no strong open model under 2B parameters that sings well.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ACE-Step 1.5 (Turbo / SFT / Base + 5Hz LM)](#ace-step-15-turbo--sft--base--5hz-lm) | neural-model | 4 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT (HF tag and GitHub; the weights repo has no LICENSE file, which users have asked the authors to add) | active |
| [ACE-Step 1.5 XL (Turbo / SFT / Base)](#ace-step-15-xl-turbo--sft--base) | neural-model | 8 GB | ≤16 GB | nvidia, amd, apple | MIT (HF tag) | active |
| [acestep.cpp](#acestepcpp) | library | 6 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | active |
| [DiffRhythm (v1 / 1.2)](#diffrhythm-v1--12) | neural-model | ? | ? | nvidia | Apache-2.0 | maintained |
| [DiffRhythm 2](#diffrhythm-2) | neural-model | ? | ? | nvidia | Apache-2.0 | maintained |
| [HeartMuLa-oss-3B (with HeartCodec)](#heartmula-oss-3b-with-heartcodec) | neural-model | 8 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [MiniMax-Music3](#minimax-music3) | neural-model | 10 GB | ≤16 GB | nvidia, apple | MiniMax licence (not an SPDX licence; reported to require written permission for commercial use above $20M revenue, read the LICENSE file) | active |
| [MuLaCover](#mulacover) | neural-model | ? | ? | nvidia, apple | CC-BY-NC-4.0 (non-commercial) | active |
| [Remiqora](#remiqora) | tool-app | 8 GB | ≤16 GB | nvidia, apple, cpu | MIT | active |
| [Ruach Studio](#ruach-studio) | tool-app | 6 GB | ≤16 GB | nvidia, apple | AGPL-3.0 | active |
| [SongBloom](#songbloom) | neural-model | ? | ? | nvidia | Apache-2.0 on the community mirror; the original may differ | maintained |
| [SongGeneration v2 (LeVo, medium / large)](#songgeneration-v2-levo-medium--large) | neural-model | ? | ? | nvidia, apple | Not stated on the community mirrors (HF shows 'unknown'); check the official Tencent repo before use | maintained |
| [YuE2 community fine-tunes (OpenBeats-1, Ruach Studio merges, genre LoRAs)](#yue2-community-fine-tunes-openbeats-1-ruach-studio-merges-genre-loras) | neural-model | 4 GB | ≤16 GB | nvidia, apple, cpu | CC-BY-NC-4.0 (inherited from YuE2) | active |
| [YuE2-3B](#yue2-3b) | neural-model | 4 GB | ≤16 GB | nvidia, amd, apple, cpu | CC-BY-NC-4.0 (non-commercial) | active |
| [ACE-Step v1 (3.5B)](#ace-step-v1-35b) | neural-model | ? | ? | nvidia | Apache-2.0 | superseded |
| [JAM-0.5](#jam-05) | neural-model | 8 GB | ≤16 GB | nvidia | Non-commercial, academic and entertainment use only (Jamify licence) | stale |
| [YuE (v1, 7B)](#yue-v1-7b) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 per the GitHub repo; v1 code and licence are preserved on the YuE-v1 branch | superseded |

## Entries

### ACE-Step 1.5 (Turbo / SFT / Base + 5Hz LM)

**neural-model** · by ACE-Step team (ACE Studio) · 2B DiT + 0.6B/1.7B/4B planner LM params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT (HF tag and GitHub; the weights repo has no LICENSE file, which users have asked the authors to add) · released 2026-01 · active

- **What it does:** Hybrid model: a Qwen3-based language model plans the song (caption, lyrics, structure) and a diffusion transformer renders 48 kHz stereo. Also does cover, repaint and vocal-to-accompaniment, in 50+ languages, with LoRA training from a few songs.
- **Good at:** Speed and small memory (card claims under 4 GB VRAM and a full song in seconds on a consumer GPU); LoRA personalisation; editing tasks; the widest tooling (ComfyUI, GGUF, MLX, desktop apps).
- **Weak at:** Skips or slurs lyric lines and syllables, especially on long or syllable-heavy lyrics; the 4B planner in Simple mode can ignore the requested style; 'Enhance caption' is called unhelpful; first-named instrument tends to take over the lead.
- **What people say:** Users report dropped words and sections (the maintainers advise the Turbo/SFT model, an LM planner and tighter prompting) and one user found the musicality well below commercial tools. Others run it happily on 8 GB cards via the C++ port.
- **Links:** [Hugging Face](https://huggingface.co/ACE-Music/Ace-Step1.5) · [Repo](https://github.com/ACE-Step/ACE-Step-1.5) · [Paper](https://arxiv.org/abs/2602.00744)
- **Family** (as declared on Hugging Face): others here built on it: [acestep.cpp](../generation-video-music-sound/song-generation-with-vocals.md#acestepcpp), [audio.cpp GGUF packages](../ecosystems-hubs-catalogs/hugging-face-hub.md#audiocpp-gguf-packages)
- **Discussion:** [1](https://github.com/ACE-Music/ACE-Step-1.5/issues/391) · [2](https://github.com/ACE-Music/ACE-Step-1.5/issues/424) · [3](https://huggingface.co/ACE-Music/Ace-Step1.5/discussions/26) · [4](https://huggingface.co/ACE-Music/Ace-Step1.5/discussions/27) · [5](https://news.ycombinator.com/item?id=46948483)
- **Popularity:** 15,425 GitHub stars · 997 Hugging Face likes · 107,439 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47051106) · [2](https://news.ycombinator.com/item?id=50641138)

### ACE-Step 1.5 XL (Turbo / SFT / Base)

**neural-model** · by ACE-Step team (ACE Studio) · 4B DiT + same LM options params · needs about 8 GB of memory (estimate) · runs on nvidia, amd, apple · licence: MIT (HF tag) · released 2026-04 · active

- **What it does:** Larger 4B diffusion backbone for the same ACE-Step 1.5 pipeline, aimed at fuller, cleaner mixes; turbo, sft and base variants.
- **Good at:** Higher fidelity than the 2B model; still runs on 8 GB through the C++ port (one field report on an RX 6600).
- **Weak at:** Heavier to load alongside the 4B planner; one user asked why SFT plus the 4B LM would not fit together on a 24 GB card.
- **What people say:** A Radeon RX 6600 8 GB owner wrote up weeks of use with XL-Turbo through acestep.cpp on Vulkan, including that every melody needs a named lead instrument listed first.
- **Links:** [Hugging Face](https://huggingface.co/ACE-Music/acestep-v15-xl-turbo) · [Repo](https://github.com/ACE-Step/ACE-Step-1.5)
- **Discussion:** [1](https://huggingface.co/ACE-Music/Ace-Step1.5/discussions/31) · [2](https://github.com/ACE-Music/ACE-Step-1.5/issues/1041)
- **Popularity:** 15,425 GitHub stars · 238 Hugging Face likes · 11,434 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/ACE-Music/ACE-Step-1.5/pull/808) · [2](https://github.com/ACE-Music/ACE-Step-1.5/pull/693) · [3](https://github.com/ACE-Music/ACE-Step-1.5/pull/884) · [4](https://github.com/ACE-Music/ACE-Step-1.5/pull/1273)

### acestep.cpp

**library** · by ServeurpersoCom (community) · n/a (runs ACE-Step 1.5 in GGUF) params · needs about 6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2026-03 · active

- **What it does:** Portable C++17/GGML implementation of ACE-Step 1.5 with pre-quantised GGUF files and a built-in web UI server.
- **Good at:** No Python stack; CUDA, Metal, Vulkan and CPU; Q8_0 files shrink the planner and DiT; models swap on demand from the web UI.
- **Weak at:** The 4B planner has no Q4_K_M build because aggressive quantisation breaks audio-code generation, so the floor is Q5/Q6 for that part.
- **What people say:** The 8 GB AMD field report used this port; it is the usual route for people without a big NVIDIA card.
- **Links:** [Hugging Face](https://huggingface.co/Serveurperso/ACE-Step-1.5-GGUF) · [Repo](https://github.com/ServeurpersoCom/acestep.cpp)
- **Family** (as declared on Hugging Face): quantized from [ACE-Step 1.5 (Turbo / SFT / Base + 5Hz LM)](../generation-video-music-sound/song-generation-with-vocals.md#ace-step-15-turbo--sft--base--5hz-lm)
- **Discussion:** [1](https://huggingface.co/ACE-Music/Ace-Step1.5/discussions/31) · [2](https://news.ycombinator.com/item?id=47446742)
- **Popularity:** 469 GitHub stars · 113 Hugging Face likes · 1,608,835 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/ServeurpersoCom/acestep.cpp/issues/3) · [2](https://github.com/ServeurpersoCom/acestep.cpp/issues/33)

### DiffRhythm (v1 / 1.2)

**neural-model** · by ASLP-lab (Northwestern Polytechnical University) · about 1B-class (base checkpoint 2.2 GB) params · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2025-03 · maintained

- **What it does:** First open latent-diffusion model to write full-length songs with vocals; v1.2 refreshed the weights in 2025-09.
- **Good at:** Very fast full-length generation; permissive licence.
- **Weak at:** Superseded in ambition by DiffRhythm 2; no fine control over structure.
- **What people say:** Frequently mentioned as the fast Apache option; no fresh community reports found.
- **Links:** [Hugging Face](https://huggingface.co/ASLP-lab/DiffRhythm-base) · [Repo](https://github.com/ASLP-lab/DiffRhythm) · [Paper](https://arxiv.org/abs/2503.01183)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43255467)
- **Popularity:** 2,380 GitHub stars · 171 Hugging Face likes · 158 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/ASLP-lab/DiffRhythm/issues/40) · [2](https://github.com/ASLP-lab/DiffRhythm/issues/22) · [3](https://github.com/ASLP-lab/DiffRhythm/issues/53) · [4](https://github.com/ASLP-lab/DiffRhythm/issues/52)

### DiffRhythm 2

**neural-model** · by ASLP-lab (Northwestern Polytechnical University) · 1.1B params · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2025-10 · maintained

- **What it does:** Semi-autoregressive block flow-matching song generator with strong lyric alignment and long-form structure.
- **Good at:** Permissive licence; efficient full-length songs; ONNX conversion exists.
- **Weak at:** Instrumental mode, song extension and Gradio support are still listed as TODO.
- **What people say:** Not much hands-on feedback found; the Hacker News thread on v1 was mostly about AI displacing creatives.
- **Links:** [Hugging Face](https://huggingface.co/ASLP-lab/DiffRhythm2) · [Paper](https://arxiv.org/abs/2510.22950)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43255467)
- **Popularity:** 54 Hugging Face likes · 1,199 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “DiffRhythm 2 (Chinese: 谛韵, Dì Yùn) is the next-generation open-sourced music generation framework that advances the original DiffRhythm with a semi-autoregressive diffusion architecture.” [source](https://huggingface.co/ASLP-lab/DiffRhythm2)
- **When to use it, from the project's page** (picked by a model, not rewritten): “DiffRhythm 2 enables the creation of original music across diverse genres, supporting applications in artistic creation, education, and entertainment.” [source](https://huggingface.co/ASLP-lab/DiffRhythm2)

### HeartMuLa-oss-3B (with HeartCodec)

**neural-model** · by MuLa Labs · 3.9B (plus 1.7B HeartCodec) params · needs about 8 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** Music language model that writes full songs from lyrics and style tags; ships with its own codec and a lyric transcriber, plus an RL-tuned variant.
- **Good at:** Permissive licence; lyric intelligibility is the project's focus; a community NF4 build (about 4.9 GB) runs on a 16 GB GPU; GGUF and MLX ports exist.
- **Weak at:** Tags are often ignored and many genres collapse to a similar sound; slow on some setups; the first GitHub release was labelled CC-BY-NC, which caused an 'not open source' dispute that predates the Apache relicence.
- **What people say:** GitHub users said tags have little influence and funk or trance requests come out generic; one RTX 3090 owner reports roughly real-time generation at about 20 GB VRAM, while an RTX 5080 user saw hours, probably running on CPU.
- **Links:** [Hugging Face](https://huggingface.co/HeartMuLa/HeartMuLa-oss-3B) · [Repo](https://github.com/HeartMuLa/heartlib) · [Paper](https://arxiv.org/abs/2601.10547) · [Home](https://heartmula.github.io/)
- **Discussion:** [1](https://github.com/HeartMuLa/heartlib/issues/9) · [2](https://github.com/HeartMuLa/heartlib/issues/14) · [3](https://github.com/HeartMuLa/heartlib/issues/2) · [4](https://huggingface.co/HeartMuLa/HeartMuLa-oss-3B/discussions/3) · [5](https://huggingface.co/HeartMuLa/HeartMuLa-oss-3B/discussions/6)
- **Popularity:** 3,847 GitHub stars · 262 Hugging Face likes · 981 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “HeartMuLa-oss-3B is an open-source 3B-parameter music language model by MuLa Labs that generates full songs with vocals from lyrics and style tags.” [source](https://huggingface.co/HeartMuLa/HeartMuLa-oss-3B)
- **Discussions that name it:** [1](https://github.com/HeartMuLa/heartlib/issues/39) · [2](https://github.com/HeartMuLa/heartlib/issues/17) · [3](https://github.com/HeartMuLa/heartlib/issues/16)

### MiniMax-Music3

**neural-model** · by MiniMax · ~8B global LM + 0.6B local LM + flow-matching decoder params · needs about 10 GB of memory (estimate) · runs on nvidia, apple · licence: MiniMax licence (not an SPDX licence; reported to require written permission for commercial use above $20M revenue, read the LICENSE file) · released 2026-08 · active

- **What it does:** Open-weight song model producing up to five minutes of 32 kHz stereo audio from lyrics with section tags and a structured style caption.
- **Good at:** Long coherent songs with verse/chorus structure; the audio.cpp Q4 mix peaks near 9.8 GiB VRAM on an RTX 5090 for a 30 s clip, so it fits 16 GB.
- **Weak at:** Large download (about 57 GB of upstream weights); bf16 needs roughly 19 GB; only safetensors are published, no training code; component licences needed a clarification request.
- **What people say:** One early HF commenter said quality looks like Suno v3.5, 'pretty good for open source'; another replied Stable Audio 3 beats ACE on harder genres. Others asked for the training code, which is not published.
- **Links:** [Hugging Face](https://huggingface.co/MiniMaxAI/MiniMax-Music3) · [Home](https://minimax-ai.github.io/music3-demo/)
- **Discussion:** [1](https://huggingface.co/MiniMaxAI/MiniMax-Music3/discussions/4) · [2](https://huggingface.co/MiniMaxAI/MiniMax-Music3/discussions/26) · [3](https://huggingface.co/MiniMaxAI/MiniMax-Music3/discussions/27)
- **Popularity:** 1,542 Hugging Face likes · 5,386 recent downloads

### MuLaCover

**neural-model** · by MuLa Labs · 4.4B params · memory need unknown · runs on nvidia, apple · licence: CC-BY-NC-4.0 (non-commercial) · released 2026-09 · active

- **What it does:** Cover and remix generator: takes reference music plus lyrics and a structured style prompt, or melody/chord MIDI, and renders a new version.
- **Good at:** Cover and remix of an existing track; also generates from MIDI.
- **Weak at:** Non-commercial; large for its job; little independent testing yet.
- **Research note (no link, unverified):** Not much discussion found yet (about 900 downloads); audio.cpp lists a GGUF 16-bit/Q8 port.
- **Links:** [Hugging Face](https://huggingface.co/HeartMuLa/MuLaCover) · [Repo](https://github.com/HeartMuLa/MuLaCover)
- **Popularity:** 139 GitHub stars · 51 Hugging Face likes · 931 recent downloads · licence on record: cc-by-nc-4.0
- **Discussions that name it:** [1](https://github.com/HeartMuLa/MuLaCover/issues/1)

### Remiqora

**tool-app** · by community (inikolax) · needs about 8 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT · released 2026-11 · active

- **What it does:** Open local music studio for Windows, macOS and Linux that runs YuE2-3B on audio.cpp and ACE-Step 1.5 (swapping them on a single GPU), with Demucs stem split, a multitrack editor, effects rack and LoRA training.
- **Good at:** All-in-one front end so you do not touch the command line.
- **Weak at:** Young project; footprint depends on which engine is loaded.
- **What people say:** One install report says the Windows installer failed because it tried to fetch a Linux flash-attn wheel during the Stable Audio environment setup.
- **Links:** [Repo](https://github.com/inikolax/remiqora)
- **Discussion:** [1](https://github.com/inikolax/remiqora/issues/54)
- **Popularity:** 253 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/inikolax/remiqora/issues/39)

### Ruach Studio

**tool-app** · by community (igrbible) · needs about 6 GB of memory (estimate) · runs on nvidia, apple · licence: AGPL-3.0 · released 2026-10 · active

- **What it does:** Free local studio built around YuE2-3B, shipping its own fine-tuned YuE2 merges.
- **Good at:** Opinionated studio workflow around YuE2.
- **Weak at:** AGPL licence on the app, non-commercial licence on the underlying model.
- **What people say:** The authors post version updates and listening comparisons on the YuE2 model page; claims are self-reported.
- **Links:** [Repo](https://github.com/igrbible/Ruach_Studio)
- **Discussion:** [1](https://huggingface.co/m-a-p/YuE2-3B/discussions/36)
- **Popularity:** 108 GitHub stars · licence on record: AGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “A full studio around YuE2, the open song model: write the style and the lyrics, and the Studio composes, sings and renders the song on your own GPU.” [source](https://github.com/igrbible/Ruach_Studio)
- **Discussions that name it:** [1](https://github.com/igrbible/Ruach_Studio/issues/13) · [2](https://github.com/igrbible/Ruach_Studio/issues/9) · [3](https://github.com/igrbible/Ruach_Studio/issues/1) · [4](https://github.com/igrbible/Ruach_Studio/issues/15)

### SongBloom

**neural-model** · by Cypress Yang et al. (community research release) · about 2B (150 s checkpoint 7.8 GB fp32) params · memory need unknown · runs on nvidia · licence: Apache-2.0 on the community mirror; the original may differ · released 2025-06 · maintained

- **What it does:** Interleaved autoregressive sketching and diffusion refinement for coherent full-length songs up to 150 seconds, with a DPO-tuned checkpoint.
- **Good at:** Coherent long songs; DPO variant available.
- **Weak at:** Model card is mostly empty; the licence differs between mirrors.
- **Research note (no link, unverified):** Only a small amount of discussion found.
- **Links:** [Hugging Face](https://huggingface.co/rsxdalv/SongBloom) · [Paper](https://arxiv.org/abs/2506.07634)
- **Popularity:** 1 Hugging Face likes · 615 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “We propose SongBloom, a novel framework for full-length song generation that leverages an interleaved paradigm of autoregressive sketching and diffusion-based refinement.” “SongBloom employs an autoregressive diffusion model that combines the high fidelity of diffusion models with the scalability of language models.” [source](https://huggingface.co/rsxdalv/SongBloom)

### SongGeneration v2 (LeVo, medium / large)

**neural-model** · by Tencent AI Lab · about 5B (large) params · memory need unknown · runs on nvidia, apple · licence: Not stated on the community mirrors (HF shows 'unknown'); check the official Tencent repo before use · released 2026-02 · maintained

- **What it does:** Language-model-plus-diffusion song generator with separate vocal and accompaniment tracks, released in base, large and v2 medium/large sizes.
- **Good at:** Two-track vocals plus backing; Q6/Q8 GGUF and 4/8-bit MLX conversions exist.
- **Weak at:** Licence is unclear from the mirrors; the mirror model cards are empty, so setup depends on the official repo; the MLX route still needs the PyTorch decoder.
- **Research note (no link, unverified):** Little community discussion found; the ports come from individual contributors.
- **Links:** [Hugging Face](https://huggingface.co/lglg666/SongGeneration-v2-large)
- **Popularity:** 29 Hugging Face likes · 415 recent downloads · licence on record: unknown

### YuE2 community fine-tunes (OpenBeats-1, Ruach Studio merges, genre LoRAs)

**neural-model** · by community · 3.6B (merged LoRAs) params · needs about 4 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: CC-BY-NC-4.0 (inherited from YuE2) · released 2026-10 · active

- **What it does:** Fine-tune merges and style LoRAs of YuE2-3B, for example OpenBeats-1 (an acoustic-branch LoRA merge), Ruach Studio's RS-FW and RS-TW merges, and 1980s eurodisco, italo-disco and ska LoRAs.
- **Good at:** Cheap way to get a house sound or period genre.
- **Weak at:** Inherit the non-commercial licence and have no independent benchmarks; OpenBeats-1 itself says it is unbenchmarked.
- **What people say:** The Ruach Studio team posts GGUF merges and blind rings against Suno on the YuE2 repo; treat their quality claims as self-reported.
- **Links:** [Hugging Face](https://huggingface.co/OpenModel-Labs/OpenBeats-1)
- **Family** (as declared on Hugging Face): fine-tuned from [YuE2-3B](../generation-video-music-sound/song-generation-with-vocals.md#yue2-3b)
- **Discussion:** [1](https://huggingface.co/m-a-p/YuE2-3B/discussions/36)
- **Popularity:** 2 Hugging Face likes · 66 recent downloads · licence on record: cc-by-nc-4.0

### YuE2-3B

**neural-model** · by M-A-P (HKUST, NYU, Stanford, MBZUAI and others) · 3.6B params · needs about 4 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: CC-BY-NC-4.0 (non-commercial) · released 2026-09 · active

- **What it does:** Lyrics plus style to full song, with an optional symbolic planning step in ABC notation (melody and chords) that you can edit, then re-render the performance. Also melody-conditioned covers.
- **Good at:** Controllability through the editable score; covers in other genres with changed lyrics; strong in several languages (reviewers single out Portuguese, French, Tagalog, Bengali); Q4 GGUF is only about 2.7 GB.
- **Weak at:** Vocals are still audibly synthetic to many listeners; quality varies by language (Hindi and Urdu reported weaker); non-commercial licence; the yue2.cpp port clips peaks by default.
- **What people say:** Hacker News split between people who value the score-as-controlnet workflow and people who find the output soulless; one user said it finally lets them make proper covers in other genres with changed lyrics. A Hugging Face thread warns yue2.cpp hard-clips the loudest peaks unless you change a default.
- **Links:** [Hugging Face](https://huggingface.co/m-a-p/YuE2-3B) · [Repo](https://github.com/multimodal-art-projection/YuE) · [Paper](https://arxiv.org/abs/2609.33757) · [Home](https://map-yue2.github.io/)
- **Family** (as declared on Hugging Face): others here built on it: [YuE2 community fine-tunes (OpenBeats-1, Ruach Studio merges, genre LoRAs)](../generation-video-music-sound/song-generation-with-vocals.md#yue2-community-fine-tunes-openbeats-1-ruach-studio-merges-genre-loras), [YuE2-RS-FTW-4.6B](../generation-video-music-sound/instrumental-music-generation.md#yue2-rs-ftw-46b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49652028) · [2](https://huggingface.co/m-a-p/YuE2-3B/discussions/34) · [3](https://huggingface.co/m-a-p/YuE2-3B/discussions/36)
- **Popularity:** 13,858 GitHub stars · 1,214 Hugging Face likes · 18,981 recent downloads · licence on record: cc-by-nc-4.0

### ACE-Step v1 (3.5B)

**neural-model** · by ACE-Step team (ACE Studio) · 3.5B params · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2025-04 · superseded

- **What it does:** First ACE-Step release: diffusion transformer with a music autoencoder, text-to-music with lyrics.
- **Good at:** Still has Chinese-rap and other community LoRAs.
- **Weak at:** Superseded by 1.5, which is faster, smaller and MIT licensed.
- **Research note (no link, unverified):** 756 likes on the repo; most current discussion has moved to 1.5.
- **Links:** [Hugging Face](https://huggingface.co/ACE-Music/ACE-Step-v1-3.5B)
- **Popularity:** 756 Hugging Face likes · licence on record: apache-2.0

### JAM-0.5

**neural-model** · by declare-lab (SUTD) · 530M params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Non-commercial, academic and entertainment use only (Jamify licence) · released 2025-07 · stale

- **What it does:** Tiny rectified-flow song generator with word- and phoneme-level timing control, so you can place each sung word.
- **Good at:** Precise vocal timing; small model; 8 GB+ GPU recommended.
- **Weak at:** Licence restricts commercial use; older and less capable than the 2026 models.
- **Research note (no link, unverified):** No community threads found beyond the model page and demo.
- **Links:** [Hugging Face](https://huggingface.co/declare-lab/JAM-0.5) · [Repo](https://github.com/declare-lab/jamify) · [Paper](https://arxiv.org/abs/2507.20880)
- **Popularity:** 174 GitHub stars · 35 Hugging Face likes · 507 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “JAM is a rectified flow-based model for lyrics-to-song generation that addresses the lack of fine-grained word-level controllability in existing lyrics-to-song models.” “Unlike previous models, JAM provides word and phoneme-level timing control, allowing musicians to specify the exact placement of each vocal sound for improved rhythmic flexibility and expressive timing.” [source](https://huggingface.co/declare-lab/JAM-0.5)

### YuE (v1, 7B)

**neural-model** · by M-A-P · 7B-class stage-1 model plus a smaller stage-2 model params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 per the GitHub repo; v1 code and licence are preserved on the YuE-v1 branch · released 2025-03 · superseded

- **What it does:** The original open lyrics-to-song model that started this wave; replaced by YuE2-3B.
- **Good at:** Proved open full-song generation was possible; an exllamav2 port gets it down to about 8 GB at 4.25 bits.
- **Weak at:** Slow, heavy, and hard to install; repetition-penalty tuning could degrade the audio.
- **What people say:** Early issues are mostly 'took half the day to install' and requests for fp8/q4 builds; an exllamav2 fork reports 2x to 10x speedups and an 8 GB floor.
- **Links:** [Repo](https://github.com/multimodal-art-projection/YuE) · [Paper](https://arxiv.org/abs/2503.08638)
- **Discussion:** [1](https://github.com/multimodal-art-projection/YuE/issues/44) · [2](https://github.com/multimodal-art-projection/YuE/issues/8)
- **Popularity:** 13,858 GitHub stars · licence on record: Apache-2.0

## Where to watch

- huggingface.co/ACE-Music and ACE-Step GitHub releases
- m-a-p (YuE2) and the WildSongBench dataset
- HeartMuLa/heartlib issues
- audio.cpp releases (ports of new song models)
- acestep.cpp and HOT-Step CPP
- Hugging Face text-to-audio sorted by recent
- r/StableDiffusion and r/LocalLLaMA music threads (not reachable by this research run)
- ACE-Step Discord
