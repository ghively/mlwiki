# Live music jamming

*Family: [Generation: video, music & sound](README.md) · 11 entries · maturity: early · researched 2026-12-10*

Generates or transforms music continuously in real time, responding to your playing, MIDI, text or audio prompts while you perform.

**Uses:** Improvisation partner; Live performance and installations; Adaptive game soundtracks; Accessible music-making and therapy; Timbre transfer through a DAW or Max patch

## State of play

Magenta RealTime 2 (June 2026) is the first open model designed for streaming, frame-by-frame music on a laptop, steered by text, audio examples and MIDI. Its 230M small model already runs in real time on phones (an iPhone 15 Pro Max Core ML port and an Android OpenCL port on a Galaxy phone). DEMON turns ACE-Step 1.5 diffusion into a playable streaming engine, and RAVE, DDSP and Notochord remain the reference tools for timbre transfer and MIDI-performance models in artist workflows. The honest limits: official apps are Mac-first, buffered playback is not the same as low-latency control, and there is no open model that reliably listens to a live instrument and plays back a stylistically matched accompaniment. Rule-based tools such as Band-in-a-Box and iReal Pro are still what many jazz students actually use.

## What's still missing

No open model both listens to a live instrument and plays a stylistically matched, low-latency accompaniment; real-time control with sub-100 ms response exists only in research engines and on big GPUs.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Aria (aria-medium-gen)](#aria-aria-medium-gen) | neural-model | 2 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | maintained |
| [audio.cpp](#audiocpp) | library | ? | ? | cpu, nvidia, amd, apple, browser | Apache-2.0 for the code (each model keeps its own licence) | active |
| [Band-in-a-Box and iReal Pro (rule-based accompaniment)](#band-in-a-box-and-ireal-pro-rule-based-accompaniment) | tool-app | ? | ? | cpu, phone | Paid commercial local apps | active |
| [DEMON (Diffusion Engine for Musical Orchestrated Noise)](#demon-diffusion-engine-for-musical-orchestrated-noise) | library | 12 GB | ≤16 GB | nvidia | MIT | active |
| [Magenta RealTime 2 (Small 230M / Base 2.4B)](#magenta-realtime-2-small-230m--base-24b) | neural-model | 1 GB | ≤16 GB | apple, cpu, nvidia, amd, phone | Weights CC-BY-4.0, code Apache-2.0 (plus responsible-use terms) | active |
| [Magenta RealTime 3](#magenta-realtime-3) | neural-model | 11.8 GB | ≤16 GB |  | Code Apache-2.0, weights CC-BY-4.0, plus responsible-use terms | active |
| [Magenta.js (MusicRNN, ImprovRNN, Piano Genie, MusicVAE)](#magentajs-musicrnn-improvrnn-piano-genie-musicvae) | library | 0.1 GB | ≤16 GB | browser, cpu | Apache-2.0 | maintained |
| [Notochord](#notochord) | neural-model | ? | ? | cpu, nvidia, apple | MIT | maintained |
| [RAVE (Realtime Audio Variational autoEncoder) and RAVE VST](#rave-realtime-audio-variational-autoencoder-and-rave-vst) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, amd | CC-BY-NC-4.0 (non-commercial) | active |
| [DDSP (Differentiable Digital Signal Processing)](#ddsp-differentiable-digital-signal-processing) | library | 0.2 GB | ≤16 GB | cpu, nvidia, browser | Apache-2.0 | stale |
| [Magenta RealTime (v1)](#magenta-realtime-v1) | neural-model | 4 GB | ≤16 GB | nvidia, apple, cpu | Weights CC-BY-4.0, code Apache-2.0 | superseded |

## Entries

### Aria (aria-medium-gen)

**neural-model** · by EleutherAI · 0.66B params · needs about 2 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2025-06 · maintained

- **What it does:** Llama-3.2-style model trained on about 60k hours of transcribed solo-piano MIDI; the repo includes a real-time piano continuation demo.
- **Good at:** Realistic continuations of piano performances; Apache licence; embedding variant for search.
- **Weak at:** Best at continuing existing MIDI, not generating from scratch; memorises well-known pieces; mostly solo piano.
- **Research note (no link, unverified):** Introduced at ISMIR 2025; adopted by hobbyists as the open piano-continuation model.
- **Links:** [Hugging Face](https://huggingface.co/loubb/aria-medium-base) · [Repo](https://github.com/EleutherAI/aria) · [Paper](https://arxiv.org/abs/2506.23869)
- **Popularity:** 125 GitHub stars · 13 Hugging Face likes · 1,216 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Aria is a pretrained autoregressive generative model for symbolic music based on the LLaMA 3.2 (1B) architecture.” [source](https://huggingface.co/loubb/aria-medium-base)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Due to overrepresentation of performances of popular compositions (e.g., those from well-known classical composers such as Chopin) and difficulties in completely deduplicating the training data, some of these compositions have been compositionally memorized by the model.” [source](https://huggingface.co/loubb/aria-medium-base)

### audio.cpp

**library** · by ShugoAI (0xShug0) and contributors · n/a (runtime for 160 model families) params · memory need unknown · runs on cpu, nvidia, amd, apple, browser · licence: Apache-2.0 for the code (each model keeps its own licence) · released 2026-06 · active

- **What it does:** C++/GGML runtime with a CLI, server and web UI for TTS, ASR, separation, music generation and more, including streaming Magenta RealTime 2, ACE-Step, YuE2, HeartMuLa, MiniMax-Music3, Stable Audio 3 and Foundation-1.
- **Good at:** One native runtime instead of a Python environment per model; GGUF Q8/Q4 packages; CUDA, ROCm, Vulkan, Metal, WebGPU and SYCL.
- **Weak at:** Many music ports are labelled experimental; memory use for long generations is still being optimised.
- **What people say:** Fast-growing (about 4.5k stars); the author posted it on Hacker News and Reddit, and Unsloth Studio uses it for audio.
- **Links:** [Hugging Face](https://huggingface.co/audio-cpp/audio.cpp-gguf) · [Repo](https://github.com/0xShug0/audio.cpp)
- **Family** (as declared on Hugging Face): quantized from [ACE-Step 1.5 (Turbo / SFT / Base + 5Hz LM)](../generation-video-music-sound/song-generation-with-vocals.md#ace-step-15-turbo--sft--base--5hz-lm)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48860134)
- **Popularity:** 4,562 GitHub stars · 337 Hugging Face likes · 10,246,465 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49820311) · [2](https://news.ycombinator.com/item?id=48983487) · [3](https://github.com/0xShug0/audio.cpp/issues/471)

### Band-in-a-Box and iReal Pro (rule-based accompaniment)

**tool-app** · by PG Music / Technimo · memory need unknown · runs on cpu, phone · licence: Paid commercial local apps · released 1990s (Band-in-a-Box); 2008 (iReal Pro) · active

- **What it does:** Non-neural auto-accompaniment: you enter chords and the app plays a backing band from style templates and recorded loops.
- **Good at:** Instant, predictable backing for practising; huge style libraries.
- **Weak at:** Mechanical feel in many styles; not generative or responsive to what you play.
- **What people say:** Hacker News commenters compared Magenta RT 2 to them and said casual jazz students rely on iReal Pro while Band-in-a-Box styles feel stronger but its website looks dated.
- **Links:** [Home](https://www.bandinabox.com/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48407815)

### DEMON (Diffusion Engine for Musical Orchestrated Noise)

**library** · by Daydream · n/a (engine on ACE-Step 1.5) params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2026-06 · active

- **What it does:** Streaming runtime that keeps several diffusion generations in flight in a ring buffer so ACE-Step 1.5 can be steered live: prompts, LoRAs, denoise and guidance change while it plays, including transforming an incoming source.
- **Good at:** Makes a diffusion model feel playable; control changes land in tens to hundreds of milliseconds on a 5090; hosted demo available.
- **Weak at:** About a 12 GB working set and a TensorRT build for the quoted speeds; MiniMax-Music3 mode needs a 32 GB card.
- **What people say:** A team member introduced it as open source in the Ask HN thread about sound generation; independent reviews were not found.
- **Links:** [Hugging Face](https://huggingface.co/daydreamlive/DEMON) · [Repo](https://github.com/daydreamlive/DEMON) · [Paper](https://arxiv.org/abs/2605.28657) · [Home](https://music.daydream.live)
- **Family** (as declared on Hugging Face): adapter on [ACE-Step/Ace-Step1.5](https://huggingface.co/ACE-Step/Ace-Step1.5)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49972125)
- **Popularity:** 314 GitHub stars · 1 Hugging Face likes · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “DEMON is a real-time streaming diffusion engine for music generation and transformation on top of ACE-Step v1.5.” “DEMON is an engine/runtime layer that makes diffusion-based music generation interactive: source audio, prompts, LoRAs, denoise strength, guidance, per-frame curves, and other controls can be changed while generation is already running.” [source](https://huggingface.co/daydreamlive/DEMON)
- **Discussions that name it:** [1](https://github.com/daydreamlive/DEMON/issues/184) · [2](https://github.com/daydreamlive/DEMON/pull/17)

### Magenta RealTime 2 (Small 230M / Base 2.4B)

**neural-model** · by Google DeepMind (Magenta) · 230M small / 2.4B base params · needs about 1 GB of memory (estimate) · runs on apple, cpu, nvidia, amd, phone · licence: Weights CC-BY-4.0, code Apache-2.0 (plus responsible-use terms) · released 2026-05 · active

- **What it does:** Streaming music generator: a codec (SpectroStream), a text/audio style embedder (MusicCoCa) and a decoder LLM produce 48 kHz stereo audio frame by frame, steered by text prompts, audio examples and 128-pitch MIDI state, with about 20 s of context.
- **Good at:** Real-time continuous output; MIDI control; small model fits a phone; audio.cpp adds GGUF Q8 and streaming with CPU, CUDA and Vulkan; an iPhone port reaches about 1.03x real time and an Android OpenCL port about 1.28x.
- **Weak at:** Style prompts name a genre rather than describe a song; the phone ports are buffered and reset state every ~10 s; no vocals; control latency is seconds on phones.
- **What people say:** Hacker News compared it to an auto-accompanist like Band-in-a-Box, asked for tempo and key controls for guitar backing tracks, and noted the first-party app is Mac-only; developers ported the small model to iOS and Android and wrote honest limits (not live, not on older phones).
- **Links:** [Hugging Face](https://huggingface.co/google/magenta-realtime-2) · [Repo](https://github.com/magenta/magenta-realtime) · [Home](https://magenta.withgoogle.com/magenta-realtime-2)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48407815) · [2](https://news.ycombinator.com/item?id=48483562) · [3](https://huggingface.co/google/magenta-realtime-2/discussions/3) · [4](https://huggingface.co/mattmireles/magenta-realtime-2-iphone)
- **Popularity:** 1,889 GitHub stars · 264 Hugging Face likes · 24,580 recent downloads · licence on record: cc-by-4.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49374837) · [2](https://news.ycombinator.com/item?id=48449142) · [3](https://github.com/magenta/magenta-realtime/issues/12) · [4](https://github.com/magenta/magenta-realtime/issues/25) · [5](https://github.com/magenta/magenta-realtime/issues/39)

### Magenta RealTime 3

**neural-model** · by Google DeepMind (Magenta) · 2.3B streaming encoder-decoder LLM plus SpectroStream codec params · needs about 11.8 GB of memory (estimate) · licence: Code Apache-2.0, weights CC-BY-4.0, plus responsible-use terms · released 2026-12 · active

- **What it does:** Open-weights live music model that streams a synchronized audio accompaniment while it listens to a live audio input. It is the successor of Magenta RealTime 2 and is steered by live audio rather than mainly by style prompts.
- **Good at:** Low-latency accompaniment that responds to live audio input, which the model card presents as its main purpose.
- **Weak at:** Trained mostly on instrumental stock music, so vocals are not its focus. The model card does not name inference hardware, and its evaluation numbers were deferred to a later technical report.
- **What people say:** A comment in a thread about a community demo reports a 404 page for the demo link.
- **Links:** [Hugging Face](https://huggingface.co/google/magenta-realtime-3) · [Home](https://magenta.withgoogle.com/magenta-realtime-3)
- **Discussion:** [1](https://huggingface.co/google/magenta-realtime-3/discussions/1)

### Magenta.js (MusicRNN, ImprovRNN, Piano Genie, MusicVAE)

**library** · by Google Magenta · tiny (browser models) params · needs about 0.1 GB of memory (estimate) · runs on browser, cpu · licence: Apache-2.0 · released 2018 · maintained

- **What it does:** Browser TypeScript library running small Magenta models for melody and drum continuation, chord-conditioned improvisation and Piano Genie (8 buttons to a full piano).
- **Good at:** Runs in any browser with no install; good for interactive web instruments.
- **Weak at:** 2018-2019 era models sound simple; limited musicality.
- **What people say:** A developer built a web app on the Magenta.js VAE model. Repository pull requests add Piano Genie, a GANSynth demo, Coconet and DDSP features, and the GANSynth one notes a memory leak that had not yet been tracked down.
- **Links:** [Repo](https://github.com/magenta/magenta-js)
- **Discussion:** [1](https://news.ycombinator.com/item?id=31969476) · [2](https://github.com/magenta/magenta-js/pull/193) · [3](https://github.com/magenta/magenta-js/pull/270) · [4](https://github.com/magenta/magenta-js/pull/267)
- **Popularity:** 2,135 GitHub stars · licence on record: Apache-2.0

### Notochord

**neural-model** · by Intelligent Instruments Lab (Iceland) · small MIDI transformer params · memory need unknown · runs on cpu, nvidia, apple · licence: MIT · released 2023 · maintained

- **What it does:** Neural model of MIDI performances that predicts the next note, time, instrument and velocity, with interactive apps (for example 'homunculus') for jamming with a MIDI controller.
- **Good at:** Fine-grained per-note control and real-time MIDI interaction; installable with uv.
- **Weak at:** MIDI only (no audio); research-lab maintenance pace.
- **Research note (no link, unverified):** Mostly used in artistic research.
- **Links:** [Repo](https://github.com/Intelligent-Instruments-Lab/notochord)
- **Popularity:** 38 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Notochord is a neural network model for MIDI performances.” [source](https://github.com/Intelligent-Instruments-Lab/notochord)
- **Discussions that name it:** [1](https://github.com/Intelligent-Instruments-Lab/notochord/issues/3) · [2](https://github.com/Intelligent-Instruments-Lab/notochord/issues/7) · [3](https://github.com/Intelligent-Instruments-Lab/notochord/pull/2)

### RAVE (Realtime Audio Variational autoEncoder) and RAVE VST

**neural-model** · by IRCAM ACIDS team · tiny per-dataset models (a Raspberry Pi 4 configuration exists) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: CC-BY-NC-4.0 (non-commercial) · released 2021 · active

- **What it does:** Variational autoencoder you train on a few hours of sound, then run in real time through Max, Pure Data (nn~), a VST or Python for timbre transfer and neural synthesis.
- **Good at:** Real-time on CPU; widely used in performance and installations; v2.4 beta with a VST for Windows, Mac and Linux.
- **Weak at:** Non-commercial licence; each model needs its own training; forgetting streaming mode causes clicking in Max.
- **What people say:** The relevant reports are GitHub issues from users who train their own models, and they are mostly about friction. One user trained on about 14 hours of a composer's work and found the TensorBoard preview sounded promising but the model came out stuttery in Max's nn~ object. Others hit installation and training errors: version 2.3.1 failing on Ubuntu, "No data found" when launching training, and reshape or kernel-size errors when training the prior or decoding. One user was also confused about why a model showed 127 latent dimensions in nn_tilde.
- **Links:** [Repo](https://github.com/acids-ircam/RAVE) · [Paper](https://arxiv.org/abs/2111.05011) · [Home](https://acids-rave.readthedocs.io)
- **Discussion:** [1](https://github.com/acids-ircam/RAVE/issues/158) · [2](https://github.com/acids-ircam/RAVE/issues/273) · [3](https://github.com/acids-ircam/RAVE/issues/27) · [4](https://github.com/acids-ircam/RAVE/issues/45) · [5](https://github.com/acids-ircam/RAVE/issues/15) · [6](https://github.com/acids-ircam/RAVE/issues/181)
- **Popularity:** 1,842 GitHub stars

### DDSP (Differentiable Digital Signal Processing)

**library** · by Google Magenta · small (a few MB per instrument) params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: Apache-2.0 · released 2019 · stale

- **What it does:** Library of differentiable synthesisers and filters so small neural networks can drive harmonic synthesis for real-time instrument timbre transfer.
- **Good at:** Tiny models; interpretable controls; real-time capable.
- **Weak at:** TensorFlow-era project; last activity was not re-checked.
- **Research note (no link, unverified):** Cited as the origin of lightweight neural instruments.
- **Links:** [Repo](https://github.com/magenta/ddsp)
- **Popularity:** 3,408 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/magenta/ddsp/issues/127) · [2](https://github.com/magenta/ddsp/pull/181) · [3](https://news.ycombinator.com/item?id=45660804)

### Magenta RealTime (v1)

**neural-model** · by Google DeepMind (Magenta) · about 0.8B (base and large checkpoints) params · needs about 4 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Weights CC-BY-4.0, code Apache-2.0 · released 2025-06 · superseded

- **What it does:** First open-weights live music model, generating in two-second chunks steered by text or audio style; precursor to the Lyria RealTime API.
- **Good at:** Colab demo; opened the category.
- **Weak at:** Chunk-wise rather than frame-wise, so latency is higher; replaced by version 2.
- **What people say:** The 2025 Hacker News thread said it was fun to play with and asked for tempo and key controls for guitarists.
- **Links:** [Hugging Face](https://huggingface.co/google/magenta-realtime) · [Paper](https://arxiv.org/abs/2508.04651)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44331897)
- **Popularity:** 557 Hugging Face likes · 40 recent downloads · licence on record: cc-by-4.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Magenta RT supports the real-time generation and steering of instrumental music.” [source](https://huggingface.co/google/magenta-realtime)

## Where to watch

- google/magenta-realtime-2 and magenta GitHub org
- audio.cpp releases (streaming music ports)
- daydreamlive/DEMON
- acids-ircam RAVE and nn~
- Intelligent Instruments Lab
- Hugging Face discussions on Magenta RT 2 (phone ports)
- NIME and ISMIR proceedings
