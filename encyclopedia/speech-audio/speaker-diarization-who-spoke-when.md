# Speaker diarization (who spoke when)

*Family: [Speech & audio](README.md) · 15 entries · maturity: moving-fast · researched 2026-12-10*

Splits a recording into time segments and labels which speaker is talking in each, without knowing the speakers in advance.

**Uses:** Meeting and interview transcripts with speaker labels; Podcast and call-centre analysis; Live captions that show who is speaking; Preparing multi-speaker data for TTS or ASR training; Home or voice-agent turn tracking

## State of play

pyannote.audio remains the default open toolkit and its community-1 pipeline (4.0, CC-BY-4.0, gated behind a Hugging Face click-through) replaced 3.1 as the usual starting point. The big 2025-2026 shift is NVIDIA's Sortformer family and then Nemotron-3-Diarization (about 100M parameters, up to 8 speakers, streaming or offline, OpenMDW licence), which is small, fast and runs through C++ and GGUF/ONNX/Core ML builds. DiariZen (WavLM plus Conformer, pruned) is the strongest research-licensed option for many-speaker meetings but its weights are non-commercial. A wave of fast re-implementations (Senko, diarize, speakrs, pyannote-rs, FluidAudio) trades a little accuracy for large speedups, especially on CPU and Apple Silicon. Open problems: unknown speaker counts, heavy overlap, long recordings (memory), and models that cap at 4 or 8 speakers.

## What's still missing

No open model combines a commercial-friendly licence, more than eight speakers, streaming operation and strong overlap handling; non-commercial DiariZen weights remain the accuracy leader for many-speaker meetings.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [diarize (FoxNoseTech)](#diarize-foxnosetech) | library | 1 GB | ≤16 GB | cpu, apple | Apache-2.0 | active |
| [DiariZen](#diarizen) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple | MIT code; weights CC-BY-NC-4.0 (non-commercial); diarizen-meeting-base is MIT | active |
| [diart (online diarization)](#diart-online-diarization) | library | 1.5 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [FluidAudio (Swift / Core ML diarization)](#fluidaudio-swift--core-ml-diarization) | library | 0.5 GB | ≤16 GB | apple, phone | Apache-2.0 (models MIT or Apache-2.0 per card) | active |
| [MOSS-Transcribe-Diarize](#moss-transcribe-diarize) | neural-model | 1.1 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [Nemotron-3-Diarization](#nemotron-3-diarization) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, phone | OpenMDW-1.1 (commercial use allowed) | active |
| [NVIDIA NeMo clustering / MSDD diarizer (with TitaNet)](#nvidia-nemo-clustering--msdd-diarizer-with-titanet) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 toolkit; model cards mostly CC-BY-4.0 | maintained |
| [pyannote.audio (speaker-diarization-3.1 and community-1)](#pyannoteaudio-speaker-diarization-31-and-community-1) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, apple, amd | MIT (3.1); CC-BY-4.0 (community-1); both gated behind accepting conditions on Hugging Face | active |
| [Senko](#senko) | library | 1 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [sherpa-onnx speaker diarization](#sherpa-onnx-speaker-diarization) | library | 0.5 GB | ≤16 GB | cpu, phone, browser, npu | Apache-2.0 | active |
| [SpeakerKit (Argmax OSS)](#speakerkit-argmax-oss) | library | 2 GB | ≤16 GB | apple | MIT (third-party notices apply) | active |
| [speakrs and pyannote-rs (Rust ports)](#speakrs-and-pyannote-rs-rust-ports) | library | 1 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 (speakrs); MIT (pyannote-rs) | active |
| [Spectral clustering and VBx over x-vectors (classical)](#spectral-clustering-and-vbx-over-x-vectors-classical) | classical-method | 0.5 GB | ≤16 GB | cpu | Apache-2.0 (SpectralCluster); no licence file (VBx) | maintained |
| [Rev Reverb diarization (v1 / v2)](#rev-reverb-diarization-v1--v2) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | Rev custom licence (tagged other; research and personal use, not general commercial) | stale |
| [Streaming Sortformer (diar_streaming_sortformer_4spk v2 / v2.1) and Sortformer v1](#streaming-sortformer-diar_streaming_sortformer_4spk-v2--v21-and-sortformer-v1) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple | v2: CC-BY-4.0; v2.1: NVIDIA custom ('other'); v1: CC-BY-NC-4.0 (non-commercial) | superseded |

## Entries

### diarize (FoxNoseTech)

**library** · by FoxNoseTech (community) · Silero VAD plus WeSpeaker ResNet34 plus GMM-BIC clustering params · needs about 1 GB of memory (estimate) · runs on cpu, apple · licence: Apache-2.0 · released 2026-03 · active

- **What it does:** CPU-only Python package: one function returns speaker segments, with automatic speaker counting by GMM and BIC and no HF token or account.
- **Good at:** Easy pip install, permissive licence, runs without a GPU, fast on laptops.
- **Weak at:** Exact speaker-count estimation is the weak spot by the author's own account; meeting-domain validation was still in progress at launch.
- **What people say:** The author said speaker count estimation, not embeddings, was the hardest part; commenters added it to their local-first meeting recorders.
- **Links:** [Repo](https://github.com/FoxNoseTech/diarize)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47233487)
- **Popularity:** 127 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Speaker diarization for Python — answers "who spoke when?" in any audio file.” [source](https://github.com/FoxNoseTech/diarize)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Temporal smoothing reduces short label jumps, but diarize can still show speaker fragmentation / label switching: one real speaker may be split across multiple SPEAKER_XX labels, especially on noisy real-world audio.” [source](https://github.com/FoxNoseTech/diarize)

### DiariZen

**neural-model** · by BUT Speech@FIT (Brno) · ~63M WavLM-Large pruned plus Conformer; base variant smaller params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT code; weights CC-BY-NC-4.0 (non-commercial); diarizen-meeting-base is MIT · released 2025-03 · active

- **What it does:** Hybrid system: a WavLM-plus-Conformer end-to-end segmenter (up to four overlapping speakers, 80 percent structured pruning) followed by VBx-style clustering with PLDA.
- **Good at:** Best open results reported for meetings with many speakers and overlap; designed for far-field multi-party audio.
- **Weak at:** Non-commercial weights; heavier than pyannote; long recordings can use a lot of RAM (one user saw about 18 GB on a 90 minute file on a Mac).
- **What people say:** Held up as the accuracy pick in the 'Benchmarking Diarization Models' paper, while GitHub users report installation conflicts and memory trouble on long audio and macOS.
- **Links:** [Hugging Face](https://huggingface.co/BUT-FIT/diarizen-wavlm-large-s80-md-v2) · [Repo](https://github.com/BUTSpeechFIT/DiariZen) · [Paper](https://arxiv.org/abs/2409.09408)
- **Discussion:** [1](https://github.com/BUTSpeechFIT/DiariZen/issues/19) · [2](https://arxiv.org/abs/2509.26177)
- **Popularity:** 580 GitHub stars · 29 Hugging Face likes · 2,054 recent downloads · licence on record: cc-by-nc-4.0
- **Discussions that name it:** [1](https://github.com/BUTSpeechFIT/DiariZen/issues/1) · [2](https://github.com/BUTSpeechFIT/DiariZen/issues/18) · [3](https://github.com/BUTSpeechFIT/DiariZen/issues/21) · [4](https://github.com/BUTSpeechFIT/DiariZen/issues/5)

### diart (online diarization)

**library** · by Juan Manuel Coria (community) · uses pyannote models params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2021 · maintained

- **What it does:** Python library that makes pyannote-style diarization work incrementally on live audio streams, with rolling buffers and incremental speaker clustering.
- **Good at:** Gives real-time diarization on top of pyannote models without writing buffering code; websocket server included.
- **Weak at:** Latency and accuracy trail purpose-built streaming models such as Streaming Sortformer; still depends on gated pyannote weights.
- **Research note (no link, unverified):** A common answer when people ask for live diarization with pyannote; newer end-to-end streaming models are now the alternative.
- **Links:** [Repo](https://github.com/juanmc2005/diart)
- **Popularity:** 2,047 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Diart is a python framework to build AI-powered real-time audio applications.” [source](https://github.com/juanmc2005/diart)
- **Discussions that name it:** [1](https://github.com/juanmc2005/diart/issues/68) · [2](https://github.com/juanmc2005/diart/pull/263) · [3](https://github.com/juanmc2005/diart/pull/188)

### FluidAudio (Swift / Core ML diarization)

**library** · by FluidInference · pyannote and Sortformer/Nemotron models converted to Core ML params · needs about 0.5 GB of memory (estimate) · runs on apple, phone · licence: Apache-2.0 (models MIT or Apache-2.0 per card) · released 2025-07 · active

- **What it does:** Swift SDK that runs online and offline speaker diarization, VAD and ASR on the Apple Neural Engine, with converted Core ML models.
- **Good at:** Best way to ship diarization inside a Mac or iPhone app with low power use.
- **Weak at:** Apple-only; conversions lag upstream model releases by weeks.
- **What people say:** Launched on HN as 'Swift speaker diarization on Core ML' and is now the engine behind several local Mac meeting apps.
- **Links:** [Hugging Face](https://huggingface.co/FluidInference/speaker-diarization-coreml) · [Repo](https://github.com/FluidInference/FluidAudio)
- **Family** (as declared on Hugging Face): quantized from [pyannote speaker-diarization-community-1 and 3.1](../how-people-use-them-app-level-categories/meeting-transcription-and-notes-apps-diarization-plus-asr-plus-summary.md#pyannote-speaker-diarization-community-1-and-31)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44546863)
- **Popularity:** 3,352 GitHub stars · 44 Hugging Face likes · 46,578 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48948979) · [2](https://news.ycombinator.com/item?id=49100991) · [3](https://news.ycombinator.com/item?id=50015975)

### MOSS-Transcribe-Diarize

**neural-model** · by OpenMOSS Team (MOSI.AI) · 0.9B params · needs about 1.1 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2026-05 · active

- **What it does:** End-to-end model that transcribes long multi-speaker recordings in a single pass. It adds speaker labels, timestamps and acoustic event tags, accepts recordings up to 90 minutes long and supports custom hotword prompts.
- **Good at:** Long-form transcripts with speaker turns in one pass, across more than 50 languages according to the model card.
- **Weak at:** Speaker labels are anonymous (S01 style), so the model does not name speakers. The card documents CUDA-based serving.
- **What people say:** One commenter reports it outperformed the other models they tried, especially on noisy audio. Another runs a community MLX port, since the lab released none.
- **Links:** [Hugging Face](https://huggingface.co/OpenMOSS-Team/MOSS-Transcribe-Diarize) · [Paper](https://arxiv.org/abs/2601.01554)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48895704) · [2](https://news.ycombinator.com/item?id=48898359)
- **Popularity:** 539 Hugging Face likes · 118,571 recent downloads · licence on record: apache-2.0

### Nemotron-3-Diarization

**neural-model** · by NVIDIA · 99M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: OpenMDW-1.1 (commercial use allowed) · released 2026-09 · active

- **What it does:** Sortformer-style end-to-end diarizer that supports up to eight speakers, streaming from about 0.32 s buffers or offline with 30 s buffers, with arrival-order speaker caching. Official 8-bit GGUF is about 110 MB and NeMo-Speech.cpp gives a native CLI.
- **Good at:** Small, fast, streaming-capable and commercially usable; very good fit for local meeting tools; many community ports (GGUF, ONNX, Core ML, LiteRT, MLX).
- **Weak at:** Caps at eight speakers; a vendor test found it can invent extra speakers on single-speaker recordings and lose to pyannote community-1 on meetings with nine or more voices.
- **What people say:** Quickly became the most downloaded new diarizer (hundreds of thousands of downloads in two months). Vendor and community comparisons say it is faster and lighter than pyannote community-1 but have mixed accuracy findings on speaker-count extremes.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/Nemotron-3-Diarization) · [Repo](https://github.com/NVIDIA/NeMo-Speech.cpp) · [Paper](https://arxiv.org/abs/2611.12246)
- **Discussion:** [1](https://whispernotes.app/blog/nemotron-3-vs-pyannote-speaker-diarization) · [2](https://prismix.dev/news/eb9da93763d9)
- **Popularity:** 287 GitHub stars · 815 Hugging Face likes · 218,851 recent downloads · licence on record: openmdw-1.1
- **How it works, from the project's page** (picked by a model, not rewritten): “Nemotron 3 Diarization is an open-weight speaker diarization model designed to determine "who spoke when" in real-world audio.” [source](https://huggingface.co/nvidia/Nemotron-3-Diarization)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50170608)

### NVIDIA NeMo clustering / MSDD diarizer (with TitaNet)

**neural-model** · by NVIDIA · TitaNet 6-25M plus small MSDD head params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 toolkit; model cards mostly CC-BY-4.0 · released 2022 · maintained

- **What it does:** Modular diarizer: VAD, TitaNet embeddings, multi-scale clustering, optionally a neural MSDD refinement for overlap. Pretrained telephonic (8 kHz) and meeting (16 kHz) variants.
- **Good at:** Configurable, well documented, trainable; the telephone-audio variant is useful for call recordings.
- **Weak at:** Heavy NeMo install; superseded in NVIDIA's own docs by Sortformer and Nemotron-3-Diarization.
- **What people say:** An Ask HN reply recommended NeMo's telephonic and mic MSDD models over pyannote 3.1 for cross-talk, though the same thread mostly pushed hosted APIs.
- **Links:** [Repo](https://github.com/NVIDIA-NeMo/Speech)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44643903)
- **Popularity:** 18,809 GitHub stars · licence on record: Apache-2.0

### pyannote.audio (speaker-diarization-3.1 and community-1)

**neural-model** · by pyannote (Herve Bredin, pyannoteAI) · ~8M total (segmentation plus WeSpeaker embedder) params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: MIT (3.1); CC-BY-4.0 (community-1); both gated behind accepting conditions on Hugging Face · released 2023-11 (3.1); 2025 (community-1 with pyannote.audio 4.0) · active

- **What it does:** Pipeline of a powerset segmentation model, a speaker embedder and clustering. community-1 adds an 'exclusive' diarization output that assigns overlapping speech to one speaker, which makes word-level transcript merging easier.
- **Good at:** Robust default across languages and domains; automatic speaker counting; huge ecosystem (WhisperX, noScribe, whisper-diarization all call it).
- **Weak at:** Slower than newer neural diarizers on CPU; gated download needs an HF token; v3.1 was reported markedly slower than 3.0 on CPU; a paid pyannoteAI tier is more accurate than the open one.
- **What people say:** Most Show HN diarization projects start by calling pyannote and then try to beat its speed. GitHub issues repeatedly mention CPU slowness and licence-gate friction. In a clinical-audio comparison posted to LocalLLaMA, the paid pyannote tier did best and open community-1 was behind Nemotron 3, but the author called the set small.
- **Links:** [Hugging Face](https://huggingface.co/pyannote/speaker-diarization-community-1) · [Repo](https://github.com/pyannote/pyannote-audio) · [Home](https://pyannote.ai/blog/community-1)
- **Family** (as declared on Hugging Face): others here built on it: [FluidAudio (Swift / Core ML diarization)](../speech-audio/speaker-diarization-who-spoke-when.md#fluidaudio-swift--core-ml-diarization)
- **Discussion:** [1](https://github.com/pyannote/pyannote-audio/issues/1621) · [2](https://news.ycombinator.com/item?id=44643903) · [3](https://prismix.dev/news/eb9da93763d9)
- **Popularity:** 10,862 GitHub stars · 5,096 Hugging Face likes · 4,790,745 recent downloads · licence on record: cc-by-4.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44895469) · [2](https://news.ycombinator.com/item?id=39900241)

### Senko

**library** · by narcotic-sh (community) · CAM++ embedder plus pyannote segmentation or Silero VAD params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2025 · active

- **What it does:** Heavily optimised four-stage pipeline derived from 3D-Speaker (VAD, Fbank, CAM++ embeddings, spectral or UMAP+HDBSCAN clustering) that processes an hour of audio in seconds on a recent GPU or Apple Silicon.
- **Good at:** Extreme speed on both NVIDIA and Mac; permissive licence and no gated downloads; simple Python API.
- **Weak at:** Single-author project; accuracy is good but not the best on meeting data; 16 kHz mono input only.
- **Research note (no link, unverified):** Used in local media players and meeting recorders as a faster, ungated alternative to pyannote.
- **Links:** [Repo](https://github.com/narcotic-sh/senko)
- **Popularity:** 315 GitHub stars · licence on record: MIT
- **When to use it, from the project's page** (picked by a model, not rewritten): “Senko powers the Zanshin media player.” [source](https://github.com/narcotic-sh/senko)
- **Discussions that name it:** [1](https://github.com/narcotic-sh/senko/issues/6) · [2](https://github.com/narcotic-sh/senko/issues/4)

### sherpa-onnx speaker diarization

**library** · by k2-fsa · pyannote segmentation 3.0 plus 3D-Speaker/WeSpeaker/NeMo embedders (ONNX) params · needs about 0.5 GB of memory (estimate) · runs on cpu, phone, browser, npu · licence: Apache-2.0 · released 2024 · active

- **What it does:** Offline diarization in plain ONNX Runtime: pyannote-style segmentation, a speaker embedder and clustering, with bindings for a dozen languages and a WASM build.
- **Good at:** No Python needed; runs on phones, SBCs and in the browser; ungated models.
- **Weak at:** Offline only; you wire up model files yourself; fewer tuning knobs than pyannote.
- **Research note (no link, unverified):** Popular for embedded deployments; community WASM and NPU builds keep appearing on the Hub.
- **Links:** [Repo](https://github.com/k2-fsa/sherpa-onnx)
- **Popularity:** 16,401 GitHub stars · licence on record: Apache-2.0

### SpeakerKit (Argmax OSS)

**library** · by Argmax · n/a (pyannote v4 community-1 on Core ML) params · needs about 2 GB of memory (estimate) · runs on apple · licence: MIT (third-party notices apply) · released 2025 · active

- **What it does:** Swift diarization kit that runs pyannote community-1 through Core ML on Apple silicon, with speaker count and clustering threshold controls.
- **Good at:** Native on-device diarization for macOS 13+ and iOS 16+.
- **Weak at:** Apple only; memory not documented.
- **Research note (no link, unverified):** Ships inside the WhisperKit repo.
- **Links:** [Repo](https://github.com/argmaxinc/WhisperKit)
- **Popularity:** 6,480 GitHub stars · licence on record: MIT

### speakrs and pyannote-rs (Rust ports)

**library** · by community (avencera; RustedBytes) · pyannote-family models in ONNX / native GPU kernels params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 (speakrs); MIT (pyannote-rs) · released 2026-01 · active

- **What it does:** Native Rust implementations of the pyannote pipeline that avoid Python and PyTorch and, in speakrs' case, use custom GPU kernels for large speedups.
- **Good at:** Single static binary deployment; far higher throughput than the reference Python implementation.
- **Weak at:** Small, young projects; feature set and model coverage lag pyannote.audio.
- **What people say:** Posted on HN as 'native PyAnnote in Rust' and 'how I made speakrs 60x faster'; interest is mostly from people embedding diarization in apps.
- **Links:** [Repo](https://github.com/avencera/speakrs)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46645628) · [2](https://news.ycombinator.com/item?id=50278252)
- **Popularity:** 194 GitHub stars · licence on record: Apache-2.0

### Spectral clustering and VBx over x-vectors (classical)

**classical-method** · by Google (SpectralCluster); BUT (VBx) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 (SpectralCluster); no licence file (VBx) · released 2018 · maintained

- **What it does:** Non-neural back ends that cluster embedding windows: constrained spectral clustering (Google's diarization system) and a variational-Bayes HMM over x-vectors (VBx). Many modern pipelines still use them for the final clustering step.
- **Good at:** Transparent, tunable and fast; strong when paired with a good embedder; the standard way to count speakers.
- **Weak at:** Do not handle overlap on their own; need a separate VAD and embedder; the supervised UIS-RNN alternative is archived.
- **Research note (no link, unverified):** Keep reappearing inside newer systems (DiariZen uses VBx-style clustering) because they are hard to beat for the clustering step.
- **Links:** [Repo](https://github.com/wq2012/SpectralCluster)
- **Popularity:** 557 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/wq2012/SpectralCluster/issues/39) · [2](https://github.com/wq2012/SpectralCluster/issues/6) · [3](https://github.com/wq2012/SpectralCluster/issues/4) · [4](https://github.com/wq2012/SpectralCluster/issues/42)

### Rev Reverb diarization (v1 / v2)

**neural-model** · by Rev · pyannote 3.0 fine-tune (small) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Rev custom licence (tagged other; research and personal use, not general commercial) · released 2024-08 · stale

- **What it does:** Pyannote-3.0-based diarization fine-tuned on a large human-labelled set from Rev, released alongside Reverb ASR; ONNX conversions exist for sherpa-onnx.
- **Good at:** Fine-tuned for conversational and business audio; easy to swap into pyannote pipelines.
- **Weak at:** Restrictive licence; little development since 2025; now outpaced by community-1 and Nemotron.
- **Research note (no link, unverified):** Mostly encountered through sherpa-onnx and community ONNX mirrors.
- **Links:** [Hugging Face](https://huggingface.co/Revai/reverb-diarization-v2) · [Repo](https://github.com/revdotcom/reverb)
- **Popularity:** 443 GitHub stars · 51 Hugging Face likes · 195 recent downloads · licence on record: other

### Streaming Sortformer (diar_streaming_sortformer_4spk v2 / v2.1) and Sortformer v1

**neural-model** · by NVIDIA · 117M-123M params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: v2: CC-BY-4.0; v2.1: NVIDIA custom ('other'); v1: CC-BY-NC-4.0 (non-commercial) · released 2024-12 (v1); 2025-06 (v2); 2025-10 (v2.1) · superseded

- **What it does:** End-to-end transformer diarizer with permutation resolved by speaker arrival order; the streaming versions add an arrival-order speaker cache and FIFO buffer for low-latency live labelling of up to four speakers.
- **Good at:** Low latency for four-speaker conversations; good fit for voice agents; GGUF, Core ML and MLX ports exist.
- **Weak at:** Hard four-speaker cap; quality drops as speaker count rises; NVIDIA now points to Nemotron-3-Diarization as the successor; v1 is non-commercial.
- **What people say:** A 2025 benchmarking paper and a vendor guide describe Sortformer as fast and good for few speakers but weaker than DiariZen with many speakers; one guide recommends 16 GB or more of VRAM for long files with the NeMo toolkit.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/diar_streaming_sortformer_4spk-v2.1) · [Paper](https://arxiv.org/abs/2507.18446) · [Home](https://developer.nvidia.com/blog/identify-speakers-in-meetings-calls-and-voice-apps-in-real-time-with-nvidia-streaming-sortformer)
- **Discussion:** [1](https://vast.ai/article/whisper-pyannote-sortformer-diarization-vast) · [2](https://arxiv.org/abs/2509.26177)
- **Popularity:** 121 Hugging Face likes · 20,006 recent downloads · licence on record: other

## Where to watch

- NVIDIA NeMo Speech repo and Nemotron collection
- pyannote and pyannoteAI blog
- BUTSpeechFIT/DiariZen
- FluidInference and k2-fsa on the Hub
- arXiv cs.SD search 'diarization'
- DIHARD / CHiME / NOTSOFAR challenge results
