# Cover, remix and repaint of existing songs

*Family: [Generation: video, music & sound](README.md) · 10 entries · maturity: moving-fast · researched 2026-12-02*

Re-renders an existing song in a new style or voice, rewrites part of it in place (repaint), or builds a remix from a reference recording, melody or MIDI.

**Uses:** Cover a song in a different genre or with new lyrics; Repaint a section of a generated or existing track; Turn a vocal into a backing track, or extract and re-layer stems; AI voice covers via voice conversion over separated vocals

## State of play

ACE-Step 1.5 (January 2026, MIT) made local cover and repaint practical: all its DiT variants do cover and repaint, it runs on under 4 GB with the small model and offloading, and has Gradio, REST, a DAW plugin and LoRA training. YuE2 (September 2026) adds melody-and-chord score planning and a cover path that first transcribes the source to a score, then re-renders it; MuLaCover (HeartMuLa) conditions on reference audio or MIDI. Both are non-commercial on their weights. The older but still widely used route is a pipeline: separate stems with UVR or Demucs, convert the vocal with RVC or Seed-VC, and remix. Repaint and cover rebuild the audio rather than editing the original waveform, so fidelity to the source is the open problem.

## What's still missing

No open model that edits the original waveform in place; cover and repaint regenerate audio, and the strongest cover-capable models (YuE2, MuLaCover) are non-commercial. A permissively licensed audio-conditioned cover model is missing.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ACE-Step 1.5](#ace-step-15) | neural-model | 4 GB | ≤16 GB | nvidia, amd, apple, cpu | MIT | active |
| [ACE-Step 1.5 XL (4B DiT)](#ace-step-15-xl-4b-dit) | neural-model | 12 GB | ≤16 GB | nvidia, amd, apple | MIT | active |
| [MuLaCover](#mulacover) | neural-model | 10.5 GB | ≤16 GB | nvidia | weights CC-BY-NC-4.0 plus MODEL_LICENSE (commercial use needs written permission); code Apache-2.0 | active |
| [RVC (Retrieval-based Voice Conversion) and Applio](#rvc-retrieval-based-voice-conversion-and-applio) | tool-app | ? | ? | nvidia, amd, apple, cpu | MIT | active |
| [Seed-VC](#seed-vc) | neural-model | ? | ? | nvidia, apple | GPL-3.0 | active |
| [Ultimate Vocal Remover and Demucs](#ultimate-vocal-remover-and-demucs) | tool-app | ? | ? | nvidia, amd, apple, cpu | MIT | maintained |
| [YuE2-3B](#yue2-3b) | neural-model | 11 GB | ≤16 GB | nvidia | CC-BY-NC-4.0 weights with creator permission (companies need a licence); Apache-2.0 code | active |
| [ACE-Step v1 (3.5B)](#ace-step-v1-35b) | neural-model | 9.2 GB | ≤16 GB | nvidia, apple | Apache-2.0 | superseded |
| [MusicGen Melody](#musicgen-melody) | neural-model | 7.5 GB | ≤16 GB | nvidia, cpu | CC-BY-NC-4.0 | superseded |
| [YuE (v1, with exllamav2)](#yue-v1-with-exllamav2) | neural-model | 8 GB | ≤16 GB | nvidia | see the YuE-v1 branch of the repo | superseded |

## Entries

### ACE-Step 1.5

**neural-model** · by ACE Studio and StepFun · 2B DiT (turbo, sft, base) plus 0.6B/1.7B/4B language model params · needs about 4 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: MIT · released 2026-01 · active

- **What it does:** Open music foundation model with cover generation, repaint (selective regeneration), reference-audio guidance, stem extraction, vocal-to-accompaniment, and metadata control. Cover and repaint work on all DiT variants; extract, lego and complete only on the base model. Runs from a Gradio UI, REST API, CLI or a VST3 plugin; LoRA training from the UI.
- **Good at:** Fast local full-song generation (seconds on a good GPU), cover and repaint on consumer hardware, broad hardware support including Mac MLX and ROCm.
- **Weak at:** Quality claims are the authors' own; SFT variant can give harsh output at default guidance; many settings to tune.
- **What people say:** A top-commented issue asks why SFT gives aggressive music; a user answers lowering DiT guidance to about 2 fixes it, since the default 7 suits turbo. Users say each prompt needs different settings.
- **Links:** [Hugging Face](https://huggingface.co/ACE-Music/Ace-Step1.5) · [Repo](https://github.com/ACE-Music/ACE-Step-1.5) · [Paper](https://arxiv.org/abs/2602.00744) · [Home](https://ace-step.github.io/ace-step-v1.5.github.io)
- **Family** (as declared on Hugging Face): others here built on it: [acestep.cpp](../runtimes-tooling-serving/local-audio-model-runtimes-audio-cpp-gguf-bundles-acestep-cpp.md#acestepcpp), [audio.cpp GGUF packages](../ecosystems-hubs-catalogs/hugging-face-hub.md#audiocpp-gguf-packages)
- **Discussion:** [1](https://github.com/ACE-Music/ACE-Step-1.5/issues/1019)
- **Popularity:** 15,425 GitHub stars · 997 Hugging Face likes · 107,439 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50641138) · [2](https://news.ycombinator.com/item?id=47051106)

### ACE-Step 1.5 XL (4B DiT)

**neural-model** · by ACE Studio and StepFun · 4B DiT (xl-base, xl-sft, xl-turbo) params · needs about 12 GB of memory (estimate) · runs on nvidia, amd, apple · licence: MIT · released 2026-04 · active

- **What it does:** Larger DiT variants of ACE-Step 1.5 that share the same language models and features. The README asks for at least 12 GB with offload and quantization, or 20 GB without; Q4_K_M GGUF of the DiT is about 3 GB.
- **Good at:** Higher quality than the 2B DiT while still fitting 16 GB cards when quantized.
- **Weak at:** Needs much more memory than the base 1.5 line.
- **What people say:** Contributors to the ACE-Step 1.5 repo report running its language-model stage on older GPUs such as a Quadro P1000 and a 2060, and one fix addresses distorted output from non-Turbo Base and SFT inference when DCW is unset.
- **Links:** [Hugging Face](https://huggingface.co/ACE-Music/acestep-v15-xl-turbo) · [Repo](https://github.com/ACE-Music/ACE-Step-1.5)
- **Discussion:** [1](https://github.com/ACE-Music/ACE-Step-1.5/pull/808) · [2](https://github.com/ACE-Music/ACE-Step-1.5/pull/1273)
- **Popularity:** 15,425 GitHub stars · 238 Hugging Face likes · 11,434 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/ACE-Music/ACE-Step-1.5/pull/693) · [2](https://github.com/ACE-Music/ACE-Step-1.5/pull/884)

### MuLaCover

**neural-model** · by HeartMuLa · 4B params · needs about 10.5 GB of memory (estimate) · runs on nvidia · licence: weights CC-BY-NC-4.0 plus MODEL_LICENSE (commercial use needs written permission); code Apache-2.0 · released 2026-09 · active

- **What it does:** Cover and remix generation from reference audio or from melody and chord MIDI, with new lyrics and a style description. Reference audio is transcribed (melody, harmony, optional drums) rather than copied frame by frame.
- **Good at:** Changing genre, instrumentation, mood or lyrics while keeping the tune.
- **Weak at:** Linux with NVIDIA only; extra checkpoints (YourMT3, ChordNet) for audio input; memory needs not stated; outputs are non-commercial.
- **What people say:** Early feedback in the tracker asks for stronger MIDI and audio conditioning before it is production-ready; the authors say they will look at it.
- **Links:** [Hugging Face](https://huggingface.co/HeartMuLa/MuLaCover) · [Repo](https://github.com/HeartMuLa/MuLaCover) · [Paper](https://arxiv.org/abs/2610.26684) · [Home](https://heartmula.com)
- **Discussion:** [1](https://github.com/HeartMuLa/MuLaCover/issues/1)
- **Popularity:** 139 GitHub stars · 51 Hugging Face likes · 931 recent downloads · licence on record: cc-by-nc-4.0

### RVC (Retrieval-based Voice Conversion) and Applio

**tool-app** · by community (RVC-Project; IAHispano) · small per-voice models params · memory need unknown · runs on nvidia, amd, apple, cpu · licence: MIT · released 2023 · active

- **What it does:** Voice conversion that swaps the singer or speaker of a vocal track for a trained voice; the standard second stage in AI voice-cover pipelines after stem separation. Applio is an actively maintained RVC-based app.
- **Good at:** Convincing voice swaps on clean vocals, huge library of community voice models.
- **Weak at:** Needs clean separated vocals; artefacts on harmonies and breaths; voice cloning raises consent and legal issues.
- **Research note (no link, unverified):** The long-standing community method for covers; the main repo has tens of thousands of stars and Applio saw pushes in December 2026.
- **Links:** [Repo](https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI)
- **Popularity:** 39,438 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI/issues/2574) · [2](https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI/issues/272) · [3](https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI/issues/136) · [4](https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI/issues/2109) · [5](https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI/issues/529)

### Seed-VC

**neural-model** · by community (Plachta) · diffusion transformer voice converter params · memory need unknown · runs on nvidia, apple · licence: GPL-3.0 · released 2024-09 · active

- **What it does:** Zero-shot voice conversion, including singing, from a short reference clip with no per-voice training; an MLX port exists.
- **Good at:** Quick voice swaps with no training.
- **Weak at:** GPL licence limits reuse; quality below trained RVC voices in some cases.
- **Research note (no link, unverified):** Common recommendation as the no-training alternative to RVC.
- **Links:** [Hugging Face](https://huggingface.co/Plachta/Seed-VC)
- **Popularity:** 104 Hugging Face likes · licence on record: gpl-3.0

### Ultimate Vocal Remover and Demucs

**tool-app** · by community (Anjok07); Meta (Demucs) · memory need unknown · runs on nvidia, amd, apple, cpu · licence: MIT · released 2019 · maintained

- **What it does:** Source separation tools used to split a song into vocals and instrumental before a cover or remix. UVR bundles several separation models behind a GUI; Demucs is Meta's separation model (repo archived April 2024).
- **Good at:** Clean stems for cover pipelines and for repaint input.
- **Weak at:** Bleed and artefacts remain; Demucs itself is no longer updated.
- **Research note (no link, unverified):** UVR has tens of thousands of stars and a push in October 2026.
- **Links:** [Repo](https://github.com/Anjok07/ultimatevocalremovergui)
- **Popularity:** 27,492 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/Anjok07/ultimatevocalremovergui/issues/1752) · [2](https://github.com/Anjok07/ultimatevocalremovergui/issues/888) · [3](https://github.com/Anjok07/ultimatevocalremovergui/issues/19)

### YuE2-3B

**neural-model** · by Multimodal Art Projection (m-a-p) · about 4B (named 3B) params · needs about 11 GB of memory (estimate) · runs on nvidia · licence: CC-BY-NC-4.0 weights with creator permission (companies need a licence); Apache-2.0 code · released 2026-09 · active

- **What it does:** Lyrics plus style to a full song with editable melody-and-chord scores. For covers it transcribes a source recording to a score with SheetSage2, adds lyrics and renders in a new style. The card says 24 GB host RAM and a 24 GB BF16 GPU are required, but peak VRAM in its own tests was about 10-11 GiB; GGUF builds exist.
- **Good at:** Melody-faithful covers and agent-driven score edits; 48 kHz stereo output.
- **Weak at:** Editing generates a new recording, not a patch of the original; covers need external transcription and lyric tools; instrumental output needs listening checks for vocal leakage.
- **What people say:** Users want quantized FP8 or Q4 builds and a Windows portable install. A community exllamav2 port is reported to speed up both generation stages with lower VRAM, and one user says LoRA fine-tuning is blocked because no public script converts audio into the required .npy tokens.
- **Links:** [Hugging Face](https://huggingface.co/m-a-p/YuE2-3B) · [Repo](https://github.com/multimodal-art-projection/YuE) · [Paper](https://arxiv.org/abs/2609.33757) · [Home](https://map-yue2.github.io/)
- **Family** (as declared on Hugging Face): others here built on it: [YuE2 community fine-tunes (OpenBeats-1, Ruach Studio merges, genre LoRAs)](../generation-video-music-sound/song-generation-with-vocals.md#yue2-community-fine-tunes-openbeats-1-ruach-studio-merges-genre-loras), [YuE2-RS-FTW-4.6B](../generation-video-music-sound/instrumental-music-generation.md#yue2-rs-ftw-46b)
- **Discussion:** [1](https://github.com/multimodal-art-projection/YuE/issues/8) · [2](https://github.com/multimodal-art-projection/YuE/issues/19) · [3](https://github.com/multimodal-art-projection/YuE/issues/44) · [4](https://github.com/multimodal-art-projection/YuE/issues/141)
- **Popularity:** 13,858 GitHub stars · 1,214 Hugging Face likes · 18,981 recent downloads · licence on record: cc-by-nc-4.0
- **Discussions that name it:** [1](https://github.com/multimodal-art-projection/YuE/issues/41)

### ACE-Step v1 (3.5B)

**neural-model** · by ACE Studio and StepFun · 3.5B params · needs about 9.2 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2025-05 · superseded

- **What it does:** The first ACE-Step release; open text-to-music with editing features such as repainting and lyric editing. Superseded by 1.5.
- **Good at:** Established ComfyUI and LoRA ecosystem.
- **Weak at:** Superseded by 1.5; lower quality and fewer hardware paths.
- **Research note (no link, unverified):** Still downloaded via a ComfyUI repack but the community has moved to 1.5.
- **Links:** [Hugging Face](https://huggingface.co/Comfy-Org/ACE-Step) · [Repo](https://github.com/ACE-Music/ACE-Step)
- **Family** (as declared on Hugging Face): fine-tuned from [ACE-Step/ACE-Step-v1-3.5B](https://huggingface.co/ACE-Step/ACE-Step-v1-3.5B)
- **Popularity:** 5,147 GitHub stars · 90 Hugging Face likes · 124,820 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/ACE-Music/ACE-Step/issues/54) · [2](https://news.ycombinator.com/item?id=46952916) · [3](https://github.com/ACE-Music/ACE-Step/issues/33)

### MusicGen Melody

**neural-model** · by Meta AudioCraft · 1.5B params · needs about 7.5 GB of memory (estimate) · runs on nvidia, cpu · licence: CC-BY-NC-4.0 · released 2023-06 · superseded

- **What it does:** Text-to-music model that also takes a reference melody (from audio) and re-renders it in a prompted style, the earliest widely used open way to remix a tune.
- **Good at:** Small, easy to run, melody conditioning.
- **Weak at:** Short clips, no vocals or lyrics, much lower quality than 2026 models; non-commercial.
- **Research note (no link, unverified):** Still among the more downloaded melody-conditioned models but rarely recommended for new work.
- **Links:** [Hugging Face](https://huggingface.co/facebook/musicgen-melody)
- **Popularity:** 262 Hugging Face likes · 6,381 recent downloads · licence on record: cc-by-nc-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “MusicGen is a single stage auto-regressive Transformer model trained over a 32kHz EnCodec tokenizer with 4 codebooks sampled at 50 Hz.” “Model type: MusicGen consists of an EnCodec model for audio tokenization, an auto-regressive language model based on the transformer architecture for music modeling.” [source](https://huggingface.co/facebook/musicgen-melody)

### YuE (v1, with exllamav2)

**neural-model** · by Multimodal Art Projection (m-a-p) · stage-1 LLM plus stage-2 model params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: see the YuE-v1 branch of the repo · released 2025-03 · superseded

- **What it does:** First YuE release, lyrics-to-song with an in-context reference. A third-party exllamav2 port allows 4.25-bit quantization and song generation from about 8 GB of VRAM, with a 2x to 10x speedup.
- **Good at:** Proved open full-song generation could run locally.
- **Weak at:** Slow in the reference code; superseded by YuE2.
- **What people say:** Users asked for fp8 or q4 builds; one reported running it on a 6 GB RTX 3060 laptop with exl2 quantization and a quantized cache.
- **Links:** [Repo](https://github.com/sgsdxzy/YuE-exllamav2) · [Paper](https://arxiv.org/abs/2503.08638)
- **Discussion:** [1](https://github.com/multimodal-art-projection/YuE/issues/44) · [2](https://github.com/multimodal-art-projection/YuE/issues/8)
- **Popularity:** 139 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/sgsdxzy/YuE-exllamav2/issues/15) · [2](https://github.com/sgsdxzy/YuE-exllamav2/issues/10)

## Where to watch

- ACE-Music/ACE-Step-1.5 on GitHub and the Hugging Face ACE-Music org
- m-a-p YuE repo and awesome-YuE
- HeartMuLa org
- r/StableDiffusion, r/singularity and r/LocalLLaMA music threads; Applio and RVC communities
