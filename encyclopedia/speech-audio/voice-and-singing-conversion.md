# Voice and singing conversion

*Family: [Speech & audio](README.md) · 16 entries · maturity: moving-fast · researched 2026-12-02*

Changes who a voice sounds like (and for singing, keeps pitch and melody) while keeping the words and timing, either by training a voice model or zero-shot from a short reference clip.

**Uses:** live voice changing for streaming and games; covers and demos with a different singer; dubbing and anonymisation; accent or timbre transfer; creating TTS voice data

## State of play

Two families coexist. Trained-voice systems (RVC and its forks like Applio, so-vits-svc-fork, DDSP-SVC, and Japan's Beatrice 2) need minutes of clean data per voice and dominate hobbyist use. Zero-shot systems (Seed-VC, kNN-VC, FreeVC, OpenVoice tone-color converter, Chatterbox, Vevo2, SoulX-Singer SVC, MeanVC and MeanVC2) convert from a few seconds of reference with no training. The older repos are showing their age: the original so-vits-svc and Seed-VC are archived, RVC's main repo has had governance friction, and new streaming-first work comes from research labs (MeanVC). audio.cpp now ships RVC, Seed-VC, Vevo2, MeanVC2 and SoulX-Singer in one runtime. Realtime clients (VCClient) matter as much as models. Classical signal-processing methods (WORLD, PSOLA in Praat) still handle pure pitch and formant shifts. Misuse and consent are the hard problem; many repos add consent warnings.

## What's still missing

No open real-time zero-shot VC runs reliably on a CPU in under 100 ms yet; Beatrice is the closest but is per-voice and Japanese-focused. Consent and provenance tooling around VC is still weak.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Applio](#applio) | tool-app | 4 GB | ≤16 GB | nvidia, amd, apple, cpu | MIT | active |
| [Beatrice 2](#beatrice-2) | tool-app | 0.5 GB | ≤16 GB | cpu | VST repo MIT; trainer MIT; some Beatrice assets under a custom licence (see VCClient README) | active |
| [Chatterbox (voice conversion mode)](#chatterbox-voice-conversion-mode) | neural-model | 4 GB | ≤16 GB | nvidia, apple, cpu, browser | MIT | active |
| [DDSP-SVC](#ddsp-svc) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [kNN-VC](#knn-vc) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | see repo | maintained |
| [MeanVC and MeanVC2](#meanvc-and-meanvc2) | neural-model | 2 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 (MeanVC); check MeanVC2 repo | active |
| [RVC (Retrieval-based Voice Conversion WebUI)](#rvc-retrieval-based-voice-conversion-webui) | neural-model | 4 GB | ≤16 GB | nvidia, amd, apple, cpu | MIT | maintained |
| [so-vits-svc-fork](#so-vits-svc-fork) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | see repo (other) | maintained |
| [SoulX-Singer (singing voice conversion)](#soulx-singer-singing-voice-conversion) | neural-model | 8 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [VCClient (voice-changer)](#vcclient-voice-changer) | tool-app | 2 GB | ≤16 GB | nvidia, apple, cpu | mixed (see repo; Beatrice parts not MIT) | active |
| [Vevo and Vevo2](#vevo-and-vevo2) | neural-model | 4 GB | ≤16 GB | nvidia, apple | Amphion toolkit MIT; check each model card | active |
| [WORLD vocoder (pyworld) and Praat PSOLA](#world-vocoder-pyworld-and-praat-psola) | classical-method | 0.1 GB | ≤16 GB | cpu, mcu | WORLD modified BSD; Praat/Parselmouth GPL | maintained |
| [FreeVC](#freevc) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | MIT | stale |
| [OpenVoice v2 (tone color converter)](#openvoice-v2-tone-color-converter) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | MIT | stale |
| [Seed-VC](#seed-vc) | neural-model | 6 GB | ≤16 GB | nvidia, apple, cpu | GPL-3.0 | stale |
| [so-vits-svc (original SoftVC VITS)](#so-vits-svc-original-softvc-vits) | neural-model | 4 GB | ≤16 GB | nvidia | AGPL-3.0 | superseded |

## Entries

### Applio

**tool-app** · by community (IAHispano) · RVC-based params · needs about 4 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: MIT · released 2023-10 · active

- **What it does:** An actively maintained RVC-family app with a polished UI for training, inference, real-time conversion and a plugin system; one of the easiest ways to run RVC models today.
- **Good at:** Active development, ease of use, built-in training and realtime tabs.
- **Weak at:** Inherits RVC's one-model-per-voice limit.
- **What people say:** Guides name it as the actively maintained RVC-family project since the original repo slowed down.
- **Links:** [Hugging Face](https://huggingface.co/IAHispano/Applio) · [Repo](https://github.com/IAHispano/Applio)
- **Family** (as declared on Hugging Face): quantized from [lj1995/VoiceConversionWebUI](https://huggingface.co/lj1995/VoiceConversionWebUI)
- **Discussion:** [1](https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI/issues/2109)
- **Popularity:** 4,107 GitHub stars · 232 Hugging Face likes · 154 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “Applio is a powerful voice conversion tool focused on simplicity, quality, and performance.” [source](https://huggingface.co/IAHispano/Applio)
- **Discussions that name it:** [1](https://github.com/IAHispano/Applio/pull/95)

### Beatrice 2

**tool-app** · by Project Beatrice (Japan) · about 35 MB model params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: VST repo MIT; trainer MIT; some Beatrice assets under a custom licence (see VCClient README) · released 2024 · active

- **What it does:** A very light real-time voice changer distributed as a VST plug-in and in VCClient, running on a single CPU thread; the training code is open (beatrice-trainer, with a Colab) so you can make your own voice.
- **Good at:** Near-zero extra load for streaming and gaming, no GPU at inference time.
- **Weak at:** Training still needs an Nvidia GPU; Japanese-first documentation; model licence terms are custom.
- **What people say:** Japanese press describe it as CPU-only with no noticeable delay in testing; the VCClient README marks the original Beatrice JVS edition as not MIT-licensed.
- **Links:** [Hugging Face](https://huggingface.co/fierce-cats/beatrice-trainer) · [Repo](https://github.com/prj-beatrice/beatrice-vst) · [Home](https://prj-beatrice.com)
- **Discussion:** [1](https://forest.watch.impress.co.jp/docs/serial/yajiuma/1611613.html) · [2](https://github.com/w-okada/voice-changer)
- **Popularity:** 91 GitHub stars · 49 Hugging Face likes · licence on record: mit
- **Discussions that name it:** [1](https://github.com/prj-beatrice/beatrice-vst/pull/25) · [2](https://github.com/prj-beatrice/beatrice-vst/pull/8) · [3](https://github.com/prj-beatrice/beatrice-vst/pull/28) · [4](https://github.com/prj-beatrice/beatrice-vst/pull/39) · [5](https://github.com/prj-beatrice/beatrice-vst/pull/35)

### Chatterbox (voice conversion mode)

**neural-model** · by Resemble AI · 0.5B params · needs about 4 GB of memory (estimate) · runs on nvidia, apple, cpu, browser · licence: MIT · released 2025-04 · active

- **What it does:** An open TTS with zero-shot voice cloning that also exposes a voice conversion mode, with a multilingual and a turbo version, GGUF, ONNX and MLX builds, and Perth watermarking built in.
- **Good at:** Strong, easy zero-shot cloning and conversion with an MIT licence and many ports.
- **Weak at:** TTS first, VC second; latency and fine-tuning were the most requested topics.
- **What people say:** Top issues ask how to reduce latency, want fine-tuning code and new languages; the community has made many quantized and browser ports.
- **Links:** [Hugging Face](https://huggingface.co/ResembleAI/chatterbox) · [Repo](https://github.com/resemble-ai/chatterbox)
- **Discussion:** [1](https://github.com/resemble-ai/chatterbox/issues/193)
- **Popularity:** 28,410 GitHub stars · 1,935 Hugging Face likes · 3,217,004 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/resemble-ai/chatterbox/pull/406)

### DDSP-SVC

**neural-model** · by community (yxlllc) · small, per voice params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2023 · maintained

- **What it does:** Real-time singing voice conversion using differentiable digital signal processing (a harmonic-plus-noise synthesiser) with an optional diffusion enhancer; trains in a short time on small GPUs.
- **Good at:** Light training and inference, real-time on modest hardware, clear DSP structure.
- **Weak at:** Quality below diffusion or RVC-class systems on hard voices; NaN loss training issues.
- **What people say:** Issues are about training NaN loss, unknown model errors after updates and requests for better Chinese HuBERT.
- **Links:** [Repo](https://github.com/yxlllc/DDSP-SVC)
- **Discussion:** [1](https://github.com/yxlllc/DDSP-SVC/issues/69)
- **Popularity:** 2,731 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/yxlllc/DDSP-SVC/issues/86) · [2](https://github.com/yxlllc/DDSP-SVC/issues/4) · [3](https://github.com/yxlllc/DDSP-SVC/issues/33)

### kNN-VC

**neural-model** · by University research (bshall) · WavLM plus HiFi-GAN params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: see repo · released 2023 · maintained

- **What it does:** Any-to-any voice conversion with nothing but nearest neighbours: WavLM features of the source are replaced by their nearest matches from a few minutes of target speech, then vocoded.
- **Good at:** Very simple, no training for new speakers, needs only target audio.
- **Weak at:** Needs minutes (not seconds) of clean target speech; vocoder quality depends on training data; some downloads fail.
- **What people say:** Issues ask about training the vocoder on higher-quality data, loss problems in fine-tuning and a slow prematch step.
- **Links:** [Repo](https://github.com/bshall/knn-vc)
- **Discussion:** [1](https://github.com/bshall/knn-vc/issues/11)
- **Popularity:** 530 GitHub stars
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The improvement in quality diminishes beyond 5 minutes of reference speech.” [source](https://github.com/bshall/knn-vc)
- **Discussions that name it:** [1](https://github.com/bshall/knn-vc/issues/23) · [2](https://github.com/bshall/knn-vc/issues/18) · [3](https://github.com/bshall/knn-vc/issues/42)

### MeanVC and MeanVC2

**neural-model** · by ASLP lab (Northwestern Polytechnical University) · small params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 (MeanVC); check MeanVC2 repo · released 2025-11 · active

- **What it does:** Lightweight streaming zero-shot voice conversion with mean flows, converting in chunks with low latency; MeanVC2 targets robustness at 120 ms and 40 ms chunk settings. ONNX, GGUF F32/Q4 conversions exist.
- **Good at:** Streaming low-latency zero-shot VC on small hardware.
- **Weak at:** Research code; MeanVC raised a test-set overfitting question; chunk size choices are fiddly.
- **What people say:** Issues cover full-file inference, chunk size and an overfitting concern on a Chinese test set that was later marked invalid.
- **Links:** [Hugging Face](https://huggingface.co/ASLP-lab/MeanVC2) · [Repo](https://github.com/ASLP-lab/MeanVC)
- **Discussion:** [1](https://github.com/ASLP-lab/MeanVC/issues/9) · [2](https://github.com/ASLP-lab/MeanVC/issues/2)
- **Popularity:** 322 GitHub stars · 49 Hugging Face likes · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “MeanVC2 is a robust, low-latency streaming zero-shot voice conversion (VC) system built upon the diffusion-based conditional flow matching (CFM) framework.” “By introducing Future-Receptive Chunking (FRC) and a Universal Timbre Token Encoder (UTTE), MeanVC2 achieves high-fidelity voice conversion with an end-to-end pipeline latency of only 110 ms while maintaining superior speaker similarity and audio naturalness even with a 40 ms chunk size.” [source](https://huggingface.co/ASLP-lab/MeanVC2)
- **Discussions that name it:** [1](https://github.com/ASLP-lab/MeanVC/issues/7) · [2](https://github.com/ASLP-lab/MeanVC/issues/13)

### RVC (Retrieval-based Voice Conversion WebUI)

**neural-model** · by community (RVC-Project) · about 0.1B per voice params · needs about 4 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: MIT · released 2023-03 · maintained

- **What it does:** Trains a per-voice conversion model from about 10 minutes of audio using retrieval of HuBERT features, then converts speech or singing in near real time. The default for hobbyist voice cloning and covers.
- **Good at:** Fast training on ordinary GPUs, huge pre-made model library, many GUIs and forks.
- **Weak at:** One model per voice; Windows and Nvidia are best supported; AMD, Apple MPS and RTX 50-series support are long-running requests; messy governance.
- **What people say:** The repo's most active threads are AMD segfaults, Apple MPS and RTX 50 support. One maintainer essay says the original author refuses outside changes, which is why a fork carries newer code.
- **Links:** [Repo](https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI)
- **Discussion:** [1](https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI/issues/2109) · [2](https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI/issues/2574)
- **Popularity:** 39,438 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI/issues/272) · [2](https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI/issues/136)

### so-vits-svc-fork

**neural-model** · by community (voicepaw) · about 0.1B per voice params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: see repo (other) · released 2023 · maintained

- **What it does:** A maintained fork of SoftVC VITS singing voice conversion with real-time support, a GUI and CLI; trains per-singer models.
- **Good at:** Long-standing singing conversion with an active fork and real-time option.
- **Weak at:** Training regressions reported (robotic output, accent bleed), dependency install pain.
- **What people say:** The top issues report models trained on newer Python versions sounding robotic or taking an English accent, and Windows dependency errors.
- **Links:** [Repo](https://github.com/voicepaw/so-vits-svc-fork)
- **Discussion:** [1](https://github.com/voicepaw/so-vits-svc-fork/issues/438) · [2](https://github.com/voicepaw/so-vits-svc-fork/issues/270)
- **Popularity:** 9,318 GitHub stars
- **Discussions that name it:** [1](https://github.com/voicepaw/so-vits-svc-fork/issues/180) · [2](https://github.com/voicepaw/so-vits-svc-fork/issues/133) · [3](https://github.com/voicepaw/so-vits-svc-fork/issues/104)

### SoulX-Singer (singing voice conversion)

**neural-model** · by Soul AI Lab · mid-size params · needs about 8 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** A zero-shot singing system that does both singing voice synthesis and singing voice conversion from existing vocals plus a reference voice, in Mandarin, English and Cantonese; audio.cpp provides F16 and Q8 GGUF.
- **Good at:** Zero-shot singing conversion and synthesis with a permissive licence.
- **Weak at:** Likeness is disputed, slow on long clips, needs NeMo for English ASR in some paths.
- **What people say:** Users say it works like a pitch-following voice changer, but one tester wrote that even his parents could not recognise his own voice in the result, and another reported minutes of runtime for 8 seconds of audio.
- **Links:** [Hugging Face](https://huggingface.co/Soul-AILab/SoulX-Singer) · [Repo](https://github.com/Soul-AILab/SoulX-Singer)
- **Discussion:** [1](https://github.com/Soul-AILab/SoulX-Singer/issues/5) · [2](https://github.com/Soul-AILab/SoulX-Singer/issues/25)
- **Popularity:** 1,116 GitHub stars · 199 Hugging Face likes · 9,307 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “SoulX-Singer is a high-fidelity, zero-shot singing voice synthesis model that enables users to generate realistic singing voices for unseen singers.” [source](https://huggingface.co/Soul-AILab/SoulX-Singer)
- **When to use it, from the project's page** (picked by a model, not rewritten): “This project provides a singing voice synthesis model for vocal generation capable of zero-shot voice cloning, intended for academic research, educational purposes, and legitimate applications, such as personalized vocal synthesis and assistive technologies.” [source](https://huggingface.co/Soul-AILab/SoulX-Singer)
- **Discussions that name it:** [1](https://github.com/Soul-AILab/SoulX-Singer/issues/9) · [2](https://github.com/Soul-AILab/SoulX-Singer/issues/10)

### VCClient (voice-changer)

**tool-app** · by community (w-okada) · client for RVC, so-vits-svc, DDSP-SVC, Beatrice params · needs about 2 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: mixed (see repo; Beatrice parts not MIT) · released 2022 · active

- **What it does:** A real-time voice changer client with a server-client design that runs RVC, so-vits-svc, DDSP-SVC, MMVC and Beatrice models and can offload the model to another PC.
- **Good at:** The standard live-streaming front end: pick a model, choose audio devices, go.
- **Weak at:** Mac installs are a recurring pain point; v2 reports of poor audio.
- **What people say:** The largest issue threads are M1 Mac installs and a v2 report titled sounding terrible.
- **Links:** [Repo](https://github.com/w-okada/voice-changer)
- **Discussion:** [1](https://github.com/w-okada/voice-changer/issues/516) · [2](https://github.com/w-okada/voice-changer/issues/1259)
- **Popularity:** 21,513 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40451529) · [2](https://news.ycombinator.com/item?id=37838138) · [3](https://github.com/w-okada/voice-changer/issues/591) · [4](https://github.com/w-okada/voice-changer/issues/339)

### Vevo and Vevo2

**neural-model** · by Amphion (CUHK-Shenzhen) · about 1B params · needs about 4 GB of memory (estimate) · runs on nvidia, apple · licence: Amphion toolkit MIT; check each model card · released 2025 · active

- **What it does:** A controllable family for zero-shot speech and singing: timbre, style and prosody can be separated, so it does voice conversion, singing voice conversion, TTS and speech editing; audio.cpp's Vevo2 package is about 3.2 GB at Q8.
- **Good at:** Explicit control routes for timbre, style and prosody.
- **Weak at:** Route choice matters, and the zero-shot TTS path can leak the reference transcript into the output.
- **What people say:** The audio.cpp docs warn that the official Python TTS route can echo parts of the reference prompt and ask for matching transcripts.
- **Links:** [Repo](https://github.com/open-mmlab/Amphion)
- **Discussion:** [1](https://github.com/0xShug0/audio.cpp/issues/484)
- **Popularity:** 10,360 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “The system supports zero-shot text-to-speech, voice conversion, target speaker extraction, speech enhancement, and lip-to-speech.” [source](https://github.com/open-mmlab/Amphion)

### WORLD vocoder (pyworld) and Praat PSOLA

**classical-method** · by Morise; Boersma · needs about 0.1 GB of memory (estimate) · runs on cpu, mcu · licence: WORLD modified BSD; Praat/Parselmouth GPL · released 2016 · maintained

- **What it does:** Classic signal-processing analysis and resynthesis: WORLD splits speech into pitch, spectral envelope and aperiodicity so you can shift pitch and formants; Praat's PSOLA does pitch and duration changes.
- **Good at:** Deterministic, instant, no GPU and no training; good for pitch and formant shifting and as a feature front end for neural VC.
- **Weak at:** Robotic artefacts for large speaker changes; not a true speaker conversion.
- **Research note (no link, unverified):** Still used inside neural pipelines (as the F0 and spectral analysis step) and in teaching.
- **Links:** [Repo](https://github.com/mmorise/World) · [Home](https://github.com/JeremyCCHsu/Python-Wrapper-for-World-Vocoder)
- **Popularity:** 1,366 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/mmorise/World/issues/47) · [2](https://github.com/mmorise/World/issues/134) · [3](https://github.com/mmorise/World/issues/77)

### FreeVC

**neural-model** · by community (OlaWod) · about 0.1B params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2022 · stale

- **What it does:** Text-free one-shot voice conversion with a WavLM content extractor and information bottleneck, built on a VITS decoder.
- **Good at:** Small, one-shot, easy to embed.
- **Weak at:** Outclassed in similarity by diffusion and flow-based zero-shot models; unmaintained since early 2025.
- **Research note (no link, unverified):** Mostly used as a lightweight baseline and inside TTS toolkits such as Coqui.
- **Links:** [Repo](https://github.com/OlaWod/FreeVC)
- **Popularity:** 721 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “We disentangle content information by imposing an information bottleneck to WavLM features, and propose the spectrogram-resize based data augmentation to improve the purity of extracted content information.” [source](https://github.com/OlaWod/FreeVC)

### OpenVoice v2 (tone color converter)

**neural-model** · by MyShell and MIT · small params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2024-04 · stale

- **What it does:** A tone-color converter that makes the output of any base TTS or recording sound like a reference speaker; audio.cpp has a Tone Color VC port.
- **Good at:** Very light, MIT, fast, works across languages.
- **Weak at:** Similarity is weaker than newer zero-shot VC for many voices; repo quiet since 2025.
- **What people say:** Early users said output sounded nothing like them and bias toward a few voices; later issues report noise or silence and install failures; others dispute how open the data is.
- **Links:** [Repo](https://github.com/myshell-ai/OpenVoice)
- **Discussion:** [1](https://github.com/myshell-ai/OpenVoice/issues/43) · [2](https://github.com/myshell-ai/OpenVoice/issues/432)
- **Popularity:** 38,372 GitHub stars · licence on record: MIT

### Seed-VC

**neural-model** · by community (Plachtaa) · about 0.1B to 0.3B params · needs about 6 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: GPL-3.0 · released 2024-09 · stale

- **What it does:** Zero-shot voice conversion and singing voice conversion using a diffusion transformer and a 1 to 30 second reference clip, with a real-time mode of about 300 to 400 ms. The GitHub repo is now archived; audio.cpp provides a C++ port.
- **Good at:** No per-voice training, strong similarity from short references, streaming mode.
- **Weak at:** Audio quality slightly below RVC v2 on noise-style metrics per its own docs; repo archived; slow inference reports; GPL licence.
- **What people say:** Issues ask for larger Whisper encoders, report slow inference and say the first version beat the newer one for cross-gender zero-shot conversion.
- **Links:** [Hugging Face](https://huggingface.co/Plachta/Seed-VC) · [Repo](https://github.com/Plachtaa/seed-vc) · [Paper](https://arxiv.org/html/2411.09943v1)
- **Discussion:** [1](https://github.com/Plachtaa/seed-vc/issues/58) · [2](https://github.com/Plachtaa/seed-vc/issues/48)
- **Popularity:** 3,905 GitHub stars · 104 Hugging Face likes · licence on record: gpl-3.0

### so-vits-svc (original SoftVC VITS)

**neural-model** · by svc-develop-team · about 0.1B per voice params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: AGPL-3.0 · released 2023-03 · superseded

- **What it does:** The original viral singing voice conversion project; archived since late 2023 and carried on by forks.
- **Good at:** Historical importance and still used for legacy voice models.
- **Weak at:** Archived; superseded by forks, RVC and zero-shot systems.
- **What people say:** An HN post from 2023 introduced it; community energy moved to forks.
- **Links:** [Repo](https://github.com/svc-develop-team/so-vits-svc)
- **Discussion:** [1](https://news.ycombinator.com/item?id=35593854)
- **Popularity:** 28,014 GitHub stars · licence on record: AGPL-3.0

## Where to watch

- ASLP-lab (MeanVC)
- Amphion (Vevo)
- Soul-AILab (SoulX-Singer)
- audio.cpp (families tagged VC)
- IAHispano (Applio)
- w-okada voice-changer
- r/RVC and r/VoiceConversion communities (not read directly)
