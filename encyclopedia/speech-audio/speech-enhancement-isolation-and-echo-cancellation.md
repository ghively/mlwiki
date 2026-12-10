# Speech enhancement, isolation and echo cancellation

*Family: [Speech & audio](README.md) · 21 entries · maturity: mature · researched 2026-12-10*

Cleans up speech audio by removing background noise, reverberation and speaker-playback echo, or by pulling one voice or sound out of a mixture.

**Uses:** Virtual microphone that suppresses keyboard and fan noise; Cleaning recordings before transcription; Echo cancellation for voice assistants and VoIP; Isolating a speaker or sound by text prompt; Pre-processing speech datasets

## State of play

Real-time denoising is a solved problem at tiny sizes: RNNoise (about 60K weights, classical-plus-GRU hybrid) is the packaged workhorse, DeepFilterNet gives better quality and ships a PipeWire/LADSPA plugin, and 2025-2026 models like GTCRN (48K parameters), DPDFNet (2-4M, 8/16/48 kHz) and LocalVQE (echo plus noise plus dereverb, from 49K to 5M parameters) push quality per CPU cycle further. Echo cancellation needs a far-end reference signal; the classical WebRTC AEC3 and SpeexDSP still ship in nearly every VoIP stack, while neural AEC (DeepVQE-style, DTLN-aec, LocalVQE) is the new option. Toolkits like ClearerVoice-Studio, SpeechBrain and sherpa-onnx bundle many models. Generative restoration (Resemble Enhance, VoiceFixer, SGMSE+) sounds richer but can hallucinate. The new arrival is prompt-driven isolation (Meta's SAM Audio) with a gated licence. Open problems: artefacts that confuse ASR, music and non-speech sounds, auditory-processing-disorder listeners, and honest cross-model comparisons.

## What's still missing

No open, permissively licensed full-band neural AEC with published quantized weights; honest independent benchmarks of real-time denoisers on ASR accuracy and listener comfort are still missing.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ClearerVoice-Studio (MossFormer2_SE_48K, FRCRN_SE_16K, MossFormerGAN)](#clearervoice-studio-mossformer2_se_48k-frcrn_se_16k-mossformergan) | library | 2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [DeepFilterNet (v2 / v3)](#deepfilternet-v2--v3) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, apple, phone, browser | MIT or Apache-2.0 (dual) | maintained |
| [DPDFNet](#dpdfnet) | neural-model | 0.1 GB | ≤16 GB | cpu, phone, npu, nvidia | Apache-2.0 | active |
| [Easy Effects, NoiseTorch and noise-suppression-for-voice (RNNoise wrappers)](#easy-effects-noisetorch-and-noise-suppression-for-voice-rnnoise-wrappers) | tool-app | 50 MB | ≤16 GB | cpu | GPL-3.0 (Easy Effects, noise-suppression-for-voice); NoiseTorch see repo | active |
| [GTCRN](#gtcrn) | neural-model | 10 MB | ≤16 GB | cpu, phone, mcu, npu | MIT | maintained |
| [Intel OpenVINO AI plugins for Audacity](#intel-openvino-ai-plugins-for-audacity) | tool-app | 2 GB | ≤16 GB | cpu, nvidia, npu | GPL-3.0 | active |
| [Inworld Voice Isolator](#inworld-voice-isolator) | neural-model | 0.6 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 | active |
| [Inworld Voice Isolator (v1 and realtime)](#inworld-voice-isolator-v1-and-realtime) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [LocalVQE](#localvqe) | neural-model | 50 MB | ≤16 GB | cpu, phone | Apache-2.0 | active |
| [MP-SENet](#mp-senet) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [noisereduce (spectral gating)](#noisereduce-spectral-gating) | classical-method | 50 MB | ≤16 GB | cpu | MIT | maintained |
| [RNNoise](#rnnoise) | neural-model | 10 MB | ≤16 GB | cpu, phone, browser, mcu | BSD-3-Clause | maintained |
| [SAM Audio (small / base / large)](#sam-audio-small--base--large) | neural-model | 3 GB | ≤16 GB | nvidia, cpu, apple | SAM licence (gated, manual approval) | active |
| [SGMSE+ (score-based diffusion enhancement)](#sgmse-score-based-diffusion-enhancement) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [Sidon (speech restoration)](#sidon-speech-restoration) | neural-model | ? | ? | nvidia, cpu | MIT code and Sidon v0.1 weights; DialogueSidon checkpoints CC-BY-NC-4.0 | active |
| [SpeechBrain SepFormer and MetricGAN+ enhancement/separation models](#speechbrain-sepformer-and-metricgan-enhancementseparation-models) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [SpeexDSP (preprocessor and echo canceller)](#speexdsp-preprocessor-and-echo-canceller) | classical-method | 10 MB | ≤16 GB | cpu, phone, mcu | BSD-style (see repo) | maintained |
| [WebRTC audio processing (AEC3, noise suppression, AGC)](#webrtc-audio-processing-aec3-noise-suppression-agc) | classical-method | 10 MB | ≤16 GB | cpu, phone, browser | BSD-3-Clause | maintained |
| [WeSep (target speaker extraction)](#wesep-target-speaker-extraction) | library | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [Demucs denoiser (facebookresearch/denoiser)](#demucs-denoiser-facebookresearchdenoiser) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | CC-BY-NC-4.0 (non-commercial) | stale |
| [Resemble Enhance](#resemble-enhance) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | MIT | stale |

## Entries

### ClearerVoice-Studio (MossFormer2_SE_48K, FRCRN_SE_16K, MossFormerGAN)

**library** · by Alibaba SpeechLab (ModelScope) · n/a (tens of millions per model) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-11 · maintained

- **What it does:** Unified inference toolkit with pretrained speech denoising, separation (MossFormer2), 48 kHz super-resolution and audio-visual target-speaker extraction.
- **Good at:** High quality at 48 kHz; one install for several tasks; models are permissively licensed.
- **Weak at:** Heavier than DeepFilterNet; last repo push August 2025; documentation is thin.
- **Research note (no link, unverified):** The project reports millions of ModelScope calls for its FRCRN denoiser; many Hub community ports (MLX, Core ML, ONNX) of MossFormer2-SE suggest steady use.
- **Links:** [Repo](https://github.com/modelscope/ClearerVoice-Studio)
- **Popularity:** 4,678 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/modelscope/ClearerVoice-Studio/issues/57) · [2](https://github.com/modelscope/ClearerVoice-Studio/issues/52) · [3](https://github.com/modelscope/ClearerVoice-Studio/issues/13)

### DeepFilterNet (v2 / v3)

**neural-model** · by Hendrik Schroeter (Rikorose) · ~2M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, browser · licence: MIT or Apache-2.0 (dual) · released 2021 · maintained

- **What it does:** Full-band (48 kHz) real-time speech enhancement using deep filtering in the frequency domain; ships a Rust runtime, a LADSPA plugin for PipeWire and many third-party Core ML, MLX and ONNX ports.
- **Good at:** Natural-sounding noise removal at real-time speed on a laptop CPU; easy PipeWire integration; widely ported.
- **Weak at:** Upstream development is slow; can sound over-processed on strong noise; speech only, not music.
- **What people say:** The 2023 HN launch drew 200+ points: commenters praised open-source catching up with proprietary denoisers but several said the demo sounded like classic spectral denoising with artefacts, and one asked that denoisers be tested with listeners who have auditory processing difficulty. Linux users commonly pair it with Easy Effects or a dedicated PipeWire plugin.
- **Links:** [Repo](https://github.com/Rikorose/DeepFilterNet)
- **Discussion:** [1](https://news.ycombinator.com/item?id=36221534) · [2](https://www.linuxlinks.com/deepfilternet-plus-noise-suppression-microphones-recordings/) · [3](https://github.com/Rikorose/DeepFilterNet/pull/433)
- **Popularity:** 5,158 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50072357) · [2](https://news.ycombinator.com/item?id=48888313) · [3](https://news.ycombinator.com/item?id=43462885)

### DPDFNet

**neural-model** · by Ceva IP · 2.3M-3.6M params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, npu, nvidia · licence: Apache-2.0 · released 2025-12 · active

- **What it does:** DeepFilterNet-derived streaming speech enhancer with 8, 16 and 48 kHz variants and ONNX/TFLite builds, plus a PyPI package and sherpa-onnx support.
- **Good at:** Clean permissive licence, tiny size, edge-device targeting, easy pip install; powers the HushMic PipeWire microphone filter.
- **Weak at:** Young; fewer independent listening reports; Ceva is an IP vendor so training details are limited.
- **What people say:** HushMic's own README ranks it above DeepFilterNet 3, GTCRN and RNNoise on its demo clips, but that is the author's own comparison.
- **Links:** [Repo](https://github.com/ceva-ip/DPDFNet) · [Paper](https://arxiv.org/abs/2512.16420)
- **Discussion:** [1](https://raw.githubusercontent.com/Fovty/HushMic/main/README.md) · [2](https://github.com/k2-fsa/sherpa-onnx/pull/3276)
- **Popularity:** 200 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/ceva-ip/DPDFNet/issues/6) · [2](https://github.com/ceva-ip/DPDFNet/issues/14) · [3](https://github.com/ceva-ip/DPDFNet/issues/12) · [4](https://github.com/ceva-ip/DPDFNet/issues/15) · [5](https://github.com/ceva-ip/DPDFNet/issues/13)

### Easy Effects, NoiseTorch and noise-suppression-for-voice (RNNoise wrappers)

**tool-app** · by community · wraps RNNoise or DeepFilterNet params · needs about 50 MB of memory (estimate) · runs on cpu · licence: GPL-3.0 (Easy Effects, noise-suppression-for-voice); NoiseTorch see repo · released 2019 · active

- **What it does:** Desktop plugins and virtual-microphone apps that put RNNoise or DeepFilterNet in front of any app on Linux (PipeWire/PulseAudio) and Windows (VST, OBS).
- **Good at:** Install-and-forget virtual mic with negligible CPU cost; works in Discord, Zoom and OBS.
- **Weak at:** Quality ceiling is the underlying model; Linux audio stack differences (PipeWire vs Pulse) cause setup friction; the original lawl/NoiseTorch repo is archived after a security incident and users moved to a maintained fork.
- **What people say:** GamingOnLinux covered NoiseTorch as another tool for removing background noise on Linux, and blog posts and forum threads show RNNoise-based virtual mics as the usual free alternative to Nvidia Broadcast.
- **Links:** [Repo](https://github.com/wwmm/easyeffects) · [Home](https://github.com/werman/noise-suppression-for-voice)
- **Discussion:** [1](https://www.gamingonlinux.com/2020/07/noisetorch-is-another-tool-to-remove-background-noise-while-recordingon-linux/) · [2](https://github.com/noisetorch/NoiseTorch)
- **Popularity:** 10,582 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/wwmm/easyeffects/issues/2920) · [2](https://github.com/wwmm/easyeffects/issues/1144)

### GTCRN

**neural-model** · by Xiaobin Rong (community) · 48K params · needs about 10 MB of memory (estimate) · runs on cpu, phone, mcu, npu · licence: MIT · released 2024 · maintained

- **What it does:** Grouped temporal convolutional recurrent network, an ultra-lightweight 16 kHz speech enhancer supported by sherpa-onnx and several NPU toolchains.
- **Good at:** Smallest neural denoiser with usable quality; real-time even on microcontroller-class hardware.
- **Weak at:** 16 kHz only; noticeably less clean than larger models on difficult noise.
- **What people say:** Users report that ONNX inference on a Cortex-A7 device takes about 20 ms per 16 ms frame, too slow for real time, and ask how to trim the model. Others ask for ONNX export tweaks that cut operators, how to port it to an MCU with an NPU (GRU is unsupported in TFLite but GRUCell works), and how to distill a smaller student model. One user saw NaN losses during training.
- **Links:** [Repo](https://github.com/Xiaobin-Rong/gtcrn)
- **Discussion:** [1](https://github.com/Xiaobin-Rong/gtcrn/issues/37) · [2](https://github.com/Xiaobin-Rong/gtcrn/issues/19) · [3](https://github.com/Xiaobin-Rong/gtcrn/issues/59) · [4](https://github.com/Xiaobin-Rong/gtcrn/issues/58) · [5](https://github.com/Xiaobin-Rong/gtcrn/issues/11)
- **Popularity:** 785 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Grouped Temporal Convolutional Recurrent Network (GTCRN) is a speech enhancement model requiring ultralow computational resources, featuring only 48.2 K parameters and 33.0 MMACs per second.” [source](https://github.com/Xiaobin-Rong/gtcrn)

### Intel OpenVINO AI plugins for Audacity

**tool-app** · by Intel · bundles noise suppression, Demucs separation, Whisper and others params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, npu · licence: GPL-3.0 · released 2023 · active

- **What it does:** Free Audacity effects that run AI models locally on Intel CPUs, GPUs and NPUs, including noise suppression and music separation.
- **Good at:** Brings local denoise and stem separation into a familiar editor without a command line.
- **Weak at:** Tuned for Intel hardware; plugin install is fiddly.
- **What people say:** A StemDeck HN commenter said they had been happy with Audacity's separation results via these plugins.
- **Links:** [Repo](https://github.com/intel/openvino-plugins-ai-audacity)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49486081)
- **Popularity:** 2,178 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42776580) · [2](https://github.com/intel/openvino-plugins-ai-audacity/issues/1) · [3](https://github.com/intel/openvino-plugins-ai-audacity/issues/8) · [4](https://github.com/intel/openvino-plugins-ai-audacity/issues/200) · [5](https://github.com/intel/openvino-plugins-ai-audacity/issues/236)

### Inworld Voice Isolator

**neural-model** · by Inworld AI · 64M and 58M params · needs about 0.6 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** Two 48 kHz voice isolation models with one architecture: an offline model for recordings and a causal realtime model with 20 ms of look-ahead for live audio. Each separates the voice from background noise.
- **Good at:** Cleaning recorded speech before publication and running on live calls or streams through the realtime variant, with CUDA, Apple Metal and CPU devices listed in the repository.
- **Weak at:** It is not a speaker selector and not a restoration model, according to the model card. Restoration is described as planned for a later version.
- **What people say:** One thread reports that v1 leaves much of the room echo behind on reverberant audio, and the maintainers say dereverberation will be handled by a separate restoration model. Users report very slow runs on Windows, which a maintainer traces to a CPU-only PyTorch install, and one user says reinstalling a CUDA build fixed it.
- **Links:** [Hugging Face](https://huggingface.co/inworld/voice-isolator)
- **Discussion:** [1](https://huggingface.co/inworld/voice-isolator/discussions/3) · [2](https://huggingface.co/inworld/voice-isolator/discussions/1)

### Inworld Voice Isolator (v1 and realtime)

**neural-model** · by Inworld AI · 64M offline model; 58M realtime model params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** Voice isolation model for 48 kHz speech recordings and live audio. The offline model works on whole recordings; the realtime model is causal with 20 ms of look-ahead for streams. Both separate the voice from background noise.
- **Good at:** Keeping the speaker's voice intact while removing noise, and giving a residual signal that can be used for vocal and music separation, according to the model card.
- **Weak at:** Built for speech. The card does not claim general sound separation.
- **What people say:** One thread reports that v1 leaves much of the room echo behind on reverberant audio, and the maintainers say dereverberation will be handled by a separate restoration model. Users report very slow runs on Windows, which a maintainer traces to a CPU-only PyTorch install, and one user says reinstalling a CUDA build fixed it.
- **Links:** [Hugging Face](https://huggingface.co/inworld/voice-isolator)
- **Discussion:** [1](https://huggingface.co/inworld/voice-isolator/discussions/3) · [2](https://huggingface.co/inworld/voice-isolator/discussions/1)

### LocalVQE

**neural-model** · by LocalAI team (LocalAI-org) · 2.7K-4.8M depending on variant; 49K compact line params · needs about 50 MB of memory (estimate) · runs on cpu, phone · licence: Apache-2.0 · released 2026-03 · active

- **What it does:** Causal streaming GGML models derived from DeepVQE that do acoustic echo cancellation, noise suppression and dereverberation at 16 kHz with 16 ms latency. There are echo-only builds that keep room and noise, and a Raspberry Pi-class 49K line.
- **Good at:** Joint echo plus noise plus reverb removal on commodity CPUs with no GPU; clear size ladder.
- **Weak at:** Needs a far-end reference (loopback) signal; only F32 and BF16 weights so far; card warns it must not be relied on for safety-critical audio.
- **What people say:** Show HN described it as a tiny roughly one-million-parameter model that cancels echo and noise; early reception was small but practitioners following LocalAI see it as the missing open AEC.
- **Links:** [Hugging Face](https://huggingface.co/LocalAI-io/LocalVQE) · [Repo](https://github.com/localai-org/LocalVQE) · [Paper](https://arxiv.org/abs/2306.03177)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47973955)
- **Popularity:** 261 GitHub stars · 72 Hugging Face likes · 12,625 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49929584) · [2](https://github.com/localai-org/LocalVQE/issues/4) · [3](https://github.com/localai-org/LocalVQE/issues/1)

### MP-SENet

**neural-model** · by yxlu-0102 (USTC/community) · n/a (small) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023 · maintained

- **What it does:** Parallel magnitude and phase spectrum denoiser for 16 kHz speech; a longer-context version also covers dereverberation and bandwidth extension.
- **Good at:** Clean denoising that keeps phase, trained on VoiceBank+DEMAND.
- **Weak at:** Trained on a small clean-speech set so real-world noise generalisation is limited; 16 kHz only; no streaming in the README.
- **What people say:** Users report out-of-memory errors on a 24 GB GPU when enhancing their own audio, and failing to reproduce the paper's VoiceBank-DEMAND results when training from scratch because training was unstable. Others ask about 48 kHz input, which the 16 kHz model rejects, and about how the bandwidth-extension variant should be set up.
- **Links:** [Repo](https://github.com/yxlu-0102/MP-SENet)
- **Discussion:** [1](https://github.com/yxlu-0102/MP-SENet/issues/13) · [2](https://github.com/yxlu-0102/MP-SENet/issues/15) · [3](https://github.com/yxlu-0102/MP-SENet/issues/20) · [4](https://github.com/yxlu-0102/MP-SENet/issues/40)
- **Popularity:** 513 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “In our paper, we proposed MP-SENet: a TF-domain monaural SE model with parallel magnitude and phase spectra denoising.” [source](https://github.com/yxlu-0102/MP-SENet)

### noisereduce (spectral gating)

**classical-method** · by Tim Sainburg · needs about 50 MB of memory (estimate) · runs on cpu · licence: MIT · released 2019 · maintained

- **What it does:** Pure-Python spectral-gating noise reduction (stationary and non-stationary) for speech, bioacoustics and general audio.
- **Good at:** No model or GPU, predictable, works on non-speech like animal calls; good first-pass.
- **Weak at:** Poor on non-stationary or speech-like noise; leaves musical-noise artefacts.
- **Research note (no link, unverified):** A standard pre-processing step in bioacoustics notebooks.
- **Links:** [Repo](https://github.com/timsainb/noisereduce)
- **Popularity:** 1,886 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Noisereduce is a noise reduction algorithm in python that reduces noise in time-domain signals like speech, bioacoustics, and physiological signals.” [source](https://github.com/timsainb/noisereduce)
- **Discussions that name it:** [1](https://github.com/timsainb/noisereduce/issues/57) · [2](https://github.com/timsainb/noisereduce/issues/114) · [3](https://github.com/timsainb/noisereduce/issues/109) · [4](https://github.com/timsainb/noisereduce/issues/30) · [5](https://github.com/timsainb/noisereduce/issues/93)

### RNNoise

**neural-model** · by Xiph / Jean-Marc Valin · ~0.06-0.1M (GRU hybrid) params · needs about 10 MB of memory (estimate) · runs on cpu, phone, browser, mcu · licence: BSD-3-Clause · released 2017 · maintained

- **What it does:** Small recurrent network that predicts per-band gains on top of classical pitch filtering, in plain C. Version 0.2 (2024) retrained on publicly available data. Wrapped by OBS, Easy Effects, NoiseTorch and many plugins.
- **Good at:** Negligible CPU use, runs anywhere, trivially embeddable; the safe default when voice quality matters more than maximum suppression.
- **Weak at:** Weaker than newer neural enhancers on non-stationary noise; speech only; 48 kHz mono.
- **What people say:** Commenters on the 2021 ALSA plugin thread called it fantastic and nearly free on CPU for gaming and Discord; others in 2017 found it more distracting than Speex suppression. A 2024 release thread flagged an arbitrary download step in the build.
- **Links:** [Repo](https://github.com/xiph/rnnoise) · [Home](https://obsproject.com/kb/noise-suppression-filter)
- **Discussion:** [1](https://news.ycombinator.com/item?id=25978111) · [2](https://news.ycombinator.com/item?id=15362982) · [3](https://github.com/xiph/rnnoise/issues/221) · [4](https://hobo.house/2024/03/01/easy-noise-suppression-with-rnnoise)
- **Popularity:** 5,989 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48003927) · [2](https://news.ycombinator.com/item?id=49727042) · [3](https://github.com/xiph/rnnoise/issues/162)

### SAM Audio (small / base / large)

**neural-model** · by Meta · small / base / large (bf16 GGUF 2.8 / 4.1 / 7.7 GB) params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: SAM licence (gated, manual approval) · released 2025-12 · active

- **What it does:** Prompt-driven audio separation: describe a sound in text, click a time span or use video to isolate that source from a mixture, with a judge model to rank outputs.
- **Good at:** Flexible 'isolate the dog bark / the guitar / the voice' editing without training a model per task.
- **Weak at:** Gated licence; original code needs lots of VRAM; HN commenters broke it on espresso machine and train sounds; community Lite builds exist.
- **What people say:** HN threads (about 170-220 points) praised the demos but noted failures on some prompts and the 30 GB-class VRAM need, which a Show HN 'AudioGhost' project cut to 4-6 GB. GGUF builds now exist.
- **Links:** [Hugging Face](https://huggingface.co/facebook/sam-audio-small) · [Paper](https://arxiv.org/abs/2512.18099) · [Home](https://ai.meta.com/blog/sam-audio/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46293932) · [2](https://news.ycombinator.com/item?id=46368333)
- **Popularity:** 194 Hugging Face likes · 4,526 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47500177) · [2](https://news.ycombinator.com/item?id=46363898)

### SGMSE+ (score-based diffusion enhancement)

**neural-model** · by University of Hamburg (sp-uhh) · ~65M params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2022 · maintained

- **What it does:** Diffusion-based speech enhancement and dereverberation with pretrained checkpoints and later fast variants.
- **Good at:** Strong generalisation across noise types and for dereverberation; research baseline.
- **Weak at:** Iterative sampling is slow; not suited to live use.
- **What people say:** Most reports are setup failures: a missing CUDA_HOME error, a missing C++ compiler on Windows, and a libstdc++ load error under WSL2. Users also report NaN losses when training with a changed FFT size and ask which directories the metrics script expects.
- **Links:** [Hugging Face](https://huggingface.co/sp-uhh/speech-enhancement-sgmse) · [Repo](https://github.com/sp-uhh/sgmse)
- **Discussion:** [1](https://github.com/sp-uhh/sgmse/issues/6) · [2](https://github.com/sp-uhh/sgmse/issues/5) · [3](https://github.com/sp-uhh/sgmse/issues/33) · [4](https://github.com/sp-uhh/sgmse/issues/30) · [5](https://github.com/sp-uhh/sgmse/issues/54)
- **Popularity:** 781 GitHub stars · 22 Hugging Face likes · 62 recent downloads · licence on record: mit

### Sidon (speech restoration)

**neural-model** · by Sarulab (Univ. of Tokyo) · memory need unknown · runs on nvidia, cpu · licence: MIT code and Sidon v0.1 weights; DialogueSidon checkpoints CC-BY-NC-4.0 · released 2025 · active

- **What it does:** Two-stage restoration (feature cleaner plus vocoder) built to clean noisy multilingual recordings for TTS datasets; DialogueSidon variants separate and restore two-speaker mono audio.
- **Good at:** Restoring badly recorded speech across languages; two-speaker separation.
- **Weak at:** Weights for the dialogue models are non-commercial; built for dataset cleaning rather than live use.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/sarulab-speech/Sidon)
- **Popularity:** 230 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Sidon consists of two stages: a w2v-BERT 2.0 feature predictor finetuned to cleanse representations from degraded speech, and a vocoder trained to synthesise restored waveforms from those features.” [source](https://github.com/sarulab-speech/Sidon)

### SpeechBrain SepFormer and MetricGAN+ enhancement/separation models

**neural-model** · by SpeechBrain · ~26M (SepFormer) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2022 · maintained

- **What it does:** Pretrained transformer-based separation and enhancement checkpoints (WHAM!, WHAMR!, DNS4 16 kHz, LibriMix) with a few-line API.
- **Good at:** Reliable academic baselines with permissive licence for noise removal and 2-3 speaker separation.
- **Weak at:** Heavier and slower than purpose-built real-time denoisers; checkpoints date from 2022-2023.
- **Research note (no link, unverified):** Used widely in research code; practitioners looking for live use prefer DeepFilterNet or RNNoise.
- **Links:** [Hugging Face](https://huggingface.co/speechbrain/sepformer-dns4-16k-enhancement) · [Repo](https://github.com/speechbrain/speechbrain)
- **Popularity:** 11,964 GitHub stars · 27 Hugging Face likes · 1,527 recent downloads · licence on record: apache-2.0

### SpeexDSP (preprocessor and echo canceller)

**classical-method** · by Xiph · needs about 10 MB of memory (estimate) · runs on cpu, phone, mcu · licence: BSD-style (see repo) · released 2003 · maintained

- **What it does:** Classic DSP library with a spectral-subtraction denoiser, adaptive echo canceller, jitter buffer and resampler.
- **Good at:** Tiny, portable to microcontrollers, deterministic; still used in embedded voice assistants.
- **Weak at:** Noise suppression sounds robotic compared with neural methods.
- **What people say:** In the 2017 RNNoise thread, some listeners preferred Speex's smoother suppression over RNNoise for intelligibility, showing the trade-off is not one-way.
- **Links:** [Repo](https://github.com/xiph/speexdsp)
- **Discussion:** [1](https://news.ycombinator.com/item?id=15362982)
- **Popularity:** 751 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49929584) · [2](https://news.ycombinator.com/item?id=49921746) · [3](https://github.com/xiph/speexdsp/pull/53) · [4](https://github.com/xiph/speexdsp/issues/13)

### WebRTC audio processing (AEC3, noise suppression, AGC)

**classical-method** · by Google WebRTC / freedesktop packaging · needs about 10 MB of memory (estimate) · runs on cpu, phone, browser · licence: BSD-3-Clause · released 2011 · maintained

- **What it does:** The classical echo canceller (AEC3), noise suppressor and gain control used in browsers and VoIP, packaged standalone as webrtc-audio-processing and used by PipeWire and PulseAudio echo-cancel modules.
- **Good at:** Battle-tested, real-time everywhere, no model files; the default AEC on Linux desktops.
- **Weak at:** Struggles with nonlinear echo and heavy noise; noise suppressor is modest compared with neural models.
- **Research note (no link, unverified):** Still the baseline neural AEC projects compare to, and the thing most Linux users actually run when they enable echo cancellation.
- **Links:** [Repo](https://gitlab.freedesktop.org/pulseaudio/webrtc-audio-processing)

### WeSep (target speaker extraction)

**library** · by WeNet community · varies by recipe params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024 · active

- **What it does:** Toolkit for extracting one target speaker from a mixture given an enrolment clip, reusing WeSpeaker embeddings.
- **Good at:** Cleaner than blind separation when you know whose voice you want; production-oriented recipes.
- **Weak at:** Needs enrolment audio; few ready-made checkpoints compared with denoisers.
- **Research note (no link, unverified):** Small but active; the main open toolkit named for target-speaker extraction.
- **Links:** [Repo](https://github.com/wenet-e2e/wesep)
- **Popularity:** 339 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/wenet-e2e/wesep/issues/6) · [2](https://github.com/wenet-e2e/wesep/issues/22) · [3](https://github.com/wenet-e2e/wesep/issues/18) · [4](https://github.com/wenet-e2e/wesep/issues/3) · [5](https://github.com/wenet-e2e/wesep/issues/35)

### Demucs denoiser (facebookresearch/denoiser)

**neural-model** · by Meta AI · ~18-64M (H=48 / H=64) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-NC-4.0 (non-commercial) · released 2020 · stale

- **What it does:** Causal waveform-domain speech denoiser based on the Demucs encoder-decoder; removes noise and some reverb and can run live.
- **Good at:** Real-time on a laptop CPU with the smaller H=48 model; handles stationary and non-stationary noise.
- **Weak at:** Repository archived Oct 2023; non-commercial licence; H=64 only just real time on 4 threads of an old i5.
- **Research note (no link, unverified):** The repo's own benchmarks show about real-time on a 2 GHz quad-core; superseded in practice by DeepFilterNet and GTCRN.
- **Links:** [Repo](https://github.com/facebookresearch/denoiser)
- **Popularity:** 1,893 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “The proposed model is based on an encoder-decoder architecture with skip-connections.” [source](https://github.com/facebookresearch/denoiser)

### Resemble Enhance

**neural-model** · by Resemble AI · n/a (denoiser plus enhancer) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023-12 · stale

- **What it does:** Two-stage generative speech restoration: a denoiser then an enhancer that restores distortion and extends bandwidth to 44.1 kHz.
- **Good at:** Rescues badly degraded voice recordings and old podcasts with a richer, restored sound.
- **Weak at:** Can hallucinate or alter timbre; heavy for real time; repo idle since December 2024.
- **What people say:** Launched on HN as an open source speech denoising and enhancement model; community GGUF and LiteRT conversions appeared in 2026.
- **Links:** [Hugging Face](https://huggingface.co/ResembleAI/resemble-enhance) · [Repo](https://github.com/resemble-ai/resemble-enhance)
- **Discussion:** [1](https://news.ycombinator.com/item?id=38641748)
- **Popularity:** 2,520 GitHub stars · 203 Hugging Face likes · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “Resemble Enhance is an AI-powered tool that aims to improve the overall quality of speech by performing denoising and enhancement.” “It consists of two modules: a denoiser, which separates speech from a noisy audio, and an enhancer, which further boosts the perceptual audio quality by restoring audio distortions and extending the audio bandwidth.” [source](https://huggingface.co/ResembleAI/resemble-enhance)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It consists of two modules: a denoiser, which separates speech from a noisy audio, and an enhancer, which further boosts the perceptual audio quality by restoring audio distortions and extending the audio bandwidth.” [source](https://huggingface.co/ResembleAI/resemble-enhance)

## Where to watch

- Rikorose/DeepFilterNet, ceva-ip/DPDFNet, Xiaobin-Rong/gtcrn
- LocalAI-org/LocalVQE
- Microsoft DNS Challenge and AEC Challenge repos
- modelscope/ClearerVoice-Studio
- k2-fsa/sherpa-onnx (adds new denoisers)
- Easy Effects and PipeWire release notes
- arXiv cs.SD 'speech enhancement'
