# Audio super-resolution (bandwidth extension)

*Family: [Speech & audio](README.md) · 10 entries · maturity: moving-fast · researched 2026-12-02*

Reconstructs the missing high frequencies of low-sample-rate or lossy audio (for example 8-16 kHz speech or MP3 music) and outputs fuller 44.1 or 48 kHz sound.

**Uses:** Restoring old or telephone-quality recordings; Upscaling TTS or ASR dataset audio to 48 kHz; Repairing low-bitrate MP3 music; Improving muffled video-call recordings; Preparing training data for voice models

## State of play

The field has split into heavy diffusion models (AudioSR, a latent diffusion model that handles music, speech and effects but costs several GB and seconds per clip) and fast GAN or vocoder-based ones (AP-BWE for speech at fixed rate pairs, FlashSR one-step distillation, and in 2026 LavaSR, a 50 MB Vocos-based model that accepts any input rate from 8 to 48 kHz and runs well above real time on CPU). Resemble's FLowHigh uses single-step flow matching, and Apollo targets music damaged by lossy codecs. Speech-restoration suites (Resemble Enhance, VoiceFixer, ClearerVoice's MossFormer2-SR) bundle bandwidth extension with denoising. Because the extra detail is generated, results sound better without being more accurate, and results vary with the training data. Open problems: faithful vs plausible restoration, music at high rates, and honest evaluation outside the authors' own test sets.

## What's still missing

No open music-quality bandwidth extension that is both fast and trained on clearly licensed data; no independent benchmark that lets users compare LavaSR, AudioSR, FlashSR and AP-BWE on the same material.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AP-BWE](#ap-bwe) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [Apollo (music restoration for lossy audio)](#apollo-music-restoration-for-lossy-audio) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | CC-BY-SA-4.0 per the Hub card; the GitHub repo reports no standard licence | maintained |
| [AudioSR (versatile audio super resolution)](#audiosr-versatile-audio-super-resolution) | neural-model | 8 GB | ≤16 GB | nvidia, cpu, apple | MIT code; Apache-2.0 weights tag on the Hub | maintained |
| [ClearerVoice MossFormer2_SR_48K](#clearervoice-mossformer2_sr_48k) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [FlashSR](#flashsr) | neural-model | 4 GB | ≤16 GB | nvidia, cpu, apple | weights tagged Apache-2.0 on a community HF mirror; official inference repo has no licence file | maintained |
| [LavaSR (v2)](#lavasr-v2) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 | active |
| [Polyphase / sinc resampling (SoX, libsoxr, FFmpeg aresample)](#polyphase--sinc-resampling-sox-libsoxr-ffmpeg-aresample) | classical-method | 10 MB | ≤16 GB | cpu, phone | GPL-2.0-or-later (SoX); LGPL (libsoxr, FFmpeg) | maintained |
| [FLowHigh](#flowhigh) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | MIT | stale |
| [NU-Wave 2](#nu-wave-2) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | BSD-3-Clause | stale |
| [Resemble Enhance (enhancer stage)](#resemble-enhance-enhancer-stage) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | MIT | stale |

## Entries

### AP-BWE

**neural-model** · by Ye-Xin Lu et al. (USTC) · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024-01 · maintained

- **What it does:** Speech bandwidth extension GAN that predicts amplitude and phase spectra in parallel for 8, 12 or 16 kHz to 48 kHz.
- **Good at:** Fast and light, strong speech quality, simple recipe.
- **Weak at:** Speech only and fixed input-output rate pairs, one checkpoint per pair; last push April 2025.
- **What people say:** One user reports that 24 kHz to 48 kHz output is indistinguishable from the 24 kHz input, while 16 kHz to 48 kHz works as expected.
- **Links:** [Repo](https://github.com/yxlu-0102/AP-BWE) · [Paper](https://arxiv.org/abs/2401.06387)
- **Discussion:** [1](https://github.com/yxlu-0102/AP-BWE/issues/5)
- **Popularity:** 210 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “This paper proposes a generative adversarial network (GAN) based BWE model with parallel prediction of Amplitude and Phase spectra, named AP-BWE, which achieves both high-quality and efficient wideband speech waveform generation.” [source](https://github.com/yxlu-0102/AP-BWE)
- **Discussions that name it:** [1](https://github.com/yxlu-0102/AP-BWE/issues/1) · [2](https://github.com/yxlu-0102/AP-BWE/issues/16)

### Apollo (music restoration for lossy audio)

**neural-model** · by Tsinghua University / Tencent AI Lab · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: CC-BY-SA-4.0 per the Hub card; the GitHub repo reports no standard licence · released 2024-09 · maintained

- **What it does:** Band-split plus RoFormer sequence model that repairs artefacts from MP3 and other lossy codecs, especially at low bitrates, and can run in streaming mode.
- **Good at:** Cleaning up MP3-era music where AudioSR-type models are too generic.
- **Weak at:** Music only; licence ambiguity; repository has mostly research-style packaging.
- **What people say:** One user training a vocal-stem model on a single RTX 3090 says bfloat16 halved VRAM use, and asks how much longer single-GPU training takes than the paper's 8-GPU setup.
- **Links:** [Hugging Face](https://huggingface.co/JusperLee/Apollo) · [Repo](https://github.com/JusperLee/Apollo) · [Paper](https://arxiv.org/abs/2409.08514)
- **Discussion:** [1](https://github.com/JusperLee/Apollo/issues/6)
- **Popularity:** 442 GitHub stars · 43 Hugging Face likes · licence on record: cc-by-sa-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Apollo is a novel music restoration method designed to address distortions and artefacts caused by audio codecs, especially at low bitrates.” “Operating in the frequency domain, Apollo uses a frequency band-split module, band-sequence modeling, and frequency band reconstruction to restore the audio quality of MP3-compressed music.” “It divides the spectrogram into sub-bands, extracts gain-shape representations, and models both sub-band and temporal information for high-quality audio recovery.” [source](https://huggingface.co/JusperLee/Apollo)
- **Discussions that name it:** [1](https://github.com/JusperLee/Apollo/pull/44)

### AudioSR (versatile audio super resolution)

**neural-model** · by Haohe Liu (University of Surrey) et al. · latent diffusion, multi-GB checkpoint params · needs about 8 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: MIT code; Apache-2.0 weights tag on the Hub · released 2023-09 · maintained

- **What it does:** Latent-diffusion model that upsamples any audio (music, speech, effects) from 2-16 kHz to 48 kHz; separate 'basic' and 'speech' checkpoints.
- **Good at:** General audio including music, not just speech; very natural-sounding extension when it works.
- **Weak at:** Slow (diffusion with many steps), several GB of memory, can invent content; tested mostly at moderate lengths.
- **What people say:** A 2023 Show HN wrapping AudioSR and DeepFilterNet drew a commenter asking whether music enhancement existed for old band recordings; newer fast models such as LavaSR compare themselves directly against AudioSR on speed and size.
- **Links:** [Hugging Face](https://huggingface.co/haoheliu/audiosr_basic) · [Repo](https://github.com/haoheliu/versatile_audio_super_resolution)
- **Discussion:** [1](https://news.ycombinator.com/item?id=37944516)
- **Popularity:** 2,009 GitHub stars · 3 Hugging Face likes · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/haoheliu/versatile_audio_super_resolution/issues/17) · [2](https://github.com/haoheliu/versatile_audio_super_resolution/issues/61) · [3](https://github.com/haoheliu/versatile_audio_super_resolution/issues/52) · [4](https://github.com/haoheliu/versatile_audio_super_resolution/issues/70) · [5](https://github.com/haoheliu/versatile_audio_super_resolution/issues/60)

### ClearerVoice MossFormer2_SR_48K

**neural-model** · by Alibaba SpeechLab · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025 · maintained

- **What it does:** Speech super-resolution model inside ClearerVoice-Studio that outputs 48 kHz, with MLX conversions available.
- **Good at:** Fits in an existing toolkit alongside denoising and separation.
- **Weak at:** Limited public documentation; less used than AudioSR or LavaSR.
- **What people say:** Users of the ClearerVoice-Studio package say installs fail on Python 3.10 and newer, and that it seems to need Python 3.8. One Chinese-language report says the hosted demo gave much better results than the open-source code, and another asks whether the streaming mode is supported.
- **Links:** [Repo](https://github.com/modelscope/ClearerVoice-Studio)
- **Discussion:** [1](https://github.com/modelscope/ClearerVoice-Studio/issues/13) · [2](https://github.com/modelscope/ClearerVoice-Studio/issues/52) · [3](https://github.com/modelscope/ClearerVoice-Studio/issues/57) · [4](https://github.com/modelscope/ClearerVoice-Studio/issues/83)
- **Popularity:** 4,678 GitHub stars · licence on record: Apache-2.0

### FlashSR

**neural-model** · by FlashSR authors; community inference repos · distilled AudioSR-style diffusion params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: weights tagged Apache-2.0 on a community HF mirror; official inference repo has no licence file · released 2025-01 · maintained

- **What it does:** One-step diffusion distillation of AudioSR that upsamples 4-32 kHz audio to 48 kHz; the paper reports roughly 20x faster inference than AudioSR.
- **Good at:** Keeps AudioSR's versatility (music and speech) at much lower latency.
- **Weak at:** Licence status is unclear across repos; quality varies by source type; less documentation than the AudioSR original.
- **What people say:** One user asked the inference repository to add a license file so it could be listed in a resource collection, and thanked the authors for the work.
- **Links:** [Hugging Face](https://huggingface.co/YatharthS/FlashSR) · [Repo](https://github.com/jakeoneijk/FlashSR_Inference) · [Paper](https://arxiv.org/abs/2501.10807)
- **Discussion:** [1](https://github.com/jakeoneijk/FlashSR_Inference/issues/1)
- **Popularity:** 80 GitHub stars · 68 Hugging Face likes · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “FlashSR is a 2MB audio super-resolution model based on the HierSpeech++'s upsampler architecture.” “FlashSR is designed for high-speed frequency reconstruction.” [source](https://huggingface.co/YatharthS/FlashSR)

### LavaSR (v2)

**neural-model** · by YatharthS (community) · ~50 MB (Vocos-based) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** Bandwidth-extension model that takes any 8-48 kHz input and returns 48 kHz, paired with a small UL-UNAS denoiser; a lightweight Linkwitz-Riley style refiner merges the real low band with the generated highs.
- **Good at:** Extremely fast on both CPU and GPU, tiny download, permissive licence, simple Python API; good for batch restoring voice datasets.
- **Weak at:** Speech-focused (trained on VCTK) so music suffers; comparison tables on the card are the author's own and not peer reviewed.
- **What people say:** Users say the README commands did not work and they could not tell how to run it. One user ported it to ComfyUI, and another submitted an alternate ONNX build. Others say it is not real-time because the model is non-causal, and ask for training code.
- **Links:** [Hugging Face](https://huggingface.co/YatharthS/LavaSR) · [Repo](https://github.com/ysharma3501/LavaSR) · [Paper](https://arxiv.org/abs/2603.07285)
- **Discussion:** [1](https://github.com/ysharma3501/LavaSR/issues/11) · [2](https://github.com/ysharma3501/LavaSR/issues/9) · [3](https://github.com/ysharma3501/LavaSR/issues/8) · [4](https://github.com/ysharma3501/LavaSR/issues/18)
- **Popularity:** 634 GitHub stars · 93 Hugging Face likes · 1,573 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/ysharma3501/LavaSR/pull/19)

### Polyphase / sinc resampling (SoX, libsoxr, FFmpeg aresample)

**classical-method** · by SoX / libsoxr / FFmpeg · needs about 10 MB of memory (estimate) · runs on cpu, phone · licence: GPL-2.0-or-later (SoX); LGPL (libsoxr, FFmpeg) · released 2000s · maintained

- **What it does:** Conventional high-quality sample-rate conversion. It changes the sample rate faithfully but does not invent missing high frequencies.
- **Good at:** Lossless-faithful, instant, no GPU; the right choice when you only need a different sample rate.
- **Weak at:** Cannot restore bandwidth that was never recorded; neural methods are needed for that.
- **Research note (no link, unverified):** Used as the sanity baseline in super-resolution papers and workflows.

### FLowHigh

**neural-model** · by Resemble AI · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2025 · stale

- **What it does:** Audio super-resolution using single-step flow matching, accepting various input rates and producing 48 kHz audio.
- **Good at:** Flow-matching quality with a single step; open weights and code.
- **Weak at:** Repo idle since May 2025; small community.
- **Research note (no link, unverified):** Few practitioner mentions; Axera NPU and ONNX ports exist.
- **Links:** [Hugging Face](https://huggingface.co/ResembleAI/FlowHigh) · [Repo](https://github.com/resemble-ai/flowhigh)
- **Popularity:** 35 GitHub stars · 3 Hugging Face likes · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “FLowHigh_indep_adaptive_400k : This is the main model from our paper, an audio super-resolution model designed to reconstruct low-resolution audio into high-resolution audio at 48 kHz.” “FLowHigh_basic_400k : This model adopts conditional probability path based on basic flow-matching and is also an audio super-resolution model that reconstructs low-resolution audio into high-resolution audio at 48 kHz.” [source](https://github.com/resemble-ai/flowhigh)

### NU-Wave 2

**neural-model** · by MINDs Lab (maum-ai) · small params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: BSD-3-Clause · released 2022 · stale

- **What it does:** Diffusion neural upsampler for various input rates up to 48 kHz using bandwidth-conditioned layers.
- **Good at:** Small and clean research implementation.
- **Weak at:** Slower than GAN approaches; idle since 2023; surpassed by newer models.
- **Research note (no link, unverified):** Mainly cited as a baseline in newer super-resolution papers.
- **Links:** [Repo](https://github.com/maum-ai/nuwave2)
- **Popularity:** 316 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/maum-ai/nuwave2/issues/18) · [2](https://github.com/maum-ai/nuwave2/issues/6) · [3](https://github.com/maum-ai/nuwave2/issues/4)

### Resemble Enhance (enhancer stage)

**neural-model** · by Resemble AI · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023-12 · stale

- **What it does:** Generative enhancer that restores distortions and extends bandwidth to 44.1 kHz after a denoiser stage.
- **Good at:** One tool for noisy plus low-bandwidth speech.
- **Weak at:** Can change timbre or hallucinate; slow; repo idle since 2024.
- **What people say:** Seen as the go-to open option for rescuing speech before newer models arrived.
- **Links:** [Repo](https://github.com/resemble-ai/resemble-enhance)
- **Discussion:** [1](https://news.ycombinator.com/item?id=38641748)
- **Popularity:** 2,520 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/resemble-ai/resemble-enhance/issues/1) · [2](https://github.com/resemble-ai/resemble-enhance/issues/6)

## Where to watch

- haoheliu, ysharma3501, yxlu-0102 and resemble-ai repos
- arXiv cs.SD 'bandwidth extension' and 'audio super-resolution'
- Interspeech and ICASSP papers using Vocos-based BWE
- Hugging Face audio-to-audio pipeline tag
- AudioLBM / latent bridge model releases
