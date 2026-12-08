# Neural audio codecs and vocoders

*Family: [Generation: video, music & sound](README.md) · 20 entries · maturity: mature · researched 2026-12-02*

Compresses audio into a few tokens or a compact latent and turns it back into sound, or turns spectrograms into waveforms; the plumbing inside TTS, music and speech-LLM models.

**Uses:** Back-end of TTS and music generators; Low-bitrate voice and music compression; Audio tokens for speech language models; Latent spaces for diffusion audio models; Spectrogram-to-waveform conversion

## State of play

Vocoders are a solved commodity: BigVGAN v2, Vocos and HiFi-GAN are MIT-licensed, run on CPU and sit inside most TTS and music stacks. The action moved to codecs designed for language models: low-frame-rate, few-codebook tokenizers such as Mimi, SNAC, WavTokenizer, FocalCodec, NeuCodec, X-codec2 and the MOSS tokenizers, plus continuous 48 kHz autoencoders (KVAE-Audio, the Stable Audio autoencoder) that serve as latent spaces for diffusion. Music generators now ship their own codecs (HeartCodec, SpectroStream, the YuE2 VAE). People explain the appeal as getting audio into LLMs, with the caveat that audio tokens cost several times more than text. Licences matter: X-codec2 is non-commercial, Mimi is CC-BY-4.0, Stable Codec is under the Stability Community licence. Classical codecs (Opus, Codec2) remain the answer when you need bit-exact streaming, tiny CPUs or radio.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [BigVGAN v2](#bigvgan-v2) | neural-model | 1 GB | ≤16 GB | nvidia, cpu, apple | MIT | maintained |
| [Codec 2](#codec-2) | classical-method | 1 MB | ≤16 GB | cpu, mcu | LGPL-2.1 | active |
| [DAC (Descript Audio Codec)](#dac-descript-audio-codec) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [FocalCodec](#focalcodec) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [HeartCodec](#heartcodec) | neural-model | 6 GB | ≤16 GB | nvidia, apple | Apache-2.0 | active |
| [HiFi-GAN](#hifi-gan) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, phone | MIT | maintained |
| [KVAE-Audio](#kvae-audio) | neural-model | 1 GB | ≤16 GB | nvidia, cpu, apple | MIT | active |
| [Mimi](#mimi) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-4.0 | active |
| [MOSS-Audio-Tokenizer (Nano and full)](#moss-audio-tokenizer-nano-and-full) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [NeuCodec](#neucodec) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 | active |
| [Opus](#opus) | classical-method | 10 MB | ≤16 GB | cpu, phone, mcu, browser | BSD-3-Clause | active |
| [SNAC (Multi-Scale Neural Audio Codec)](#snac-multi-scale-neural-audio-codec) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [SpectroStream](#spectrostream) | neural-model | 0.5 GB | ≤16 GB | apple, cpu, nvidia, phone | CC-BY-4.0 weights (inside Magenta RealTime 2) | active |
| [Vocos](#vocos) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [WavTokenizer](#wavtokenizer) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [WORLD vocoder and PyWorld](#world-vocoder-and-pyworld) | classical-method | 10 MB | ≤16 GB | cpu | Modified BSD (WORLD); MIT (PyWorld) | maintained |
| [X-codec2](#x-codec2) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | CC-BY-NC-4.0 (non-commercial) | maintained |
| [EnCodec](#encodec) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, apple, browser | MIT (code and the 48 kHz card; check each checkpoint) | stale |
| [LPCNet and FARGAN](#lpcnet-and-fargan) | neural-model | 50 MB | ≤16 GB | cpu, phone, mcu | BSD-style (Mozilla and Xiph copyright notices) | stale |
| [Stable Codec (TAAE) speech 16k](#stable-codec-taae-speech-16k) | neural-model | 3 GB | ≤16 GB | nvidia | Stability AI Community Licence ('other') | stale |

## Entries

### BigVGAN v2

**neural-model** · by NVIDIA · about 0.1B params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: MIT · released 2024-07 · maintained

- **What it does:** Universal GAN vocoder with anti-aliased periodic activations, released at 22, 24 and 44 kHz with fused CUDA kernels; turns mel spectrograms into waveforms.
- **Good at:** Robust across speech, music and sound; very high download counts; fused CUDA kernel for speed.
- **Weak at:** Heavier than Vocos; the repo releases include training state so the downloads look large.
- **What people say:** The comments are mostly community pull requests on the repo rather than user reviews. Contributors who fine-tuned the models on their own datasets hit bugs around wav scaling, padding of short clips, and mismatched mel and waveform lengths. Others sent cleanups and fixes, such as input validation in save_audio, and noted that the fused CUDA kernel load test never actually imported the kernels.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/bigvgan_v2_44khz_128band_512x) · [Repo](https://github.com/NVIDIA/BigVGAN) · [Paper](https://arxiv.org/abs/2206.04658)
- **Discussion:** [1](https://github.com/NVIDIA/BigVGAN/pull/7) · [2](https://github.com/NVIDIA/BigVGAN/pull/29) · [3](https://github.com/NVIDIA/BigVGAN/pull/22) · [4](https://github.com/NVIDIA/BigVGAN/pull/4) · [5](https://github.com/NVIDIA/BigVGAN/pull/28)
- **Popularity:** 1,235 GitHub stars · 80 Hugging Face likes · 1,447,325 recent downloads · licence on record: mit

### Codec 2

**classical-method** · by David Rowe · needs about 1 MB of memory (estimate) · runs on cpu, mcu · licence: LGPL-2.1 · released 2010 · active

- **What it does:** Open source very-low-bitrate speech codec (700 to 3200 bps) written in C99, used by the FreeDV digital voice radio protocol and an STM32 build.
- **Good at:** Runs on microcontrollers; tiny; open and patent-free.
- **Weak at:** Speech only; robotic compared with neural codecs.
- **Research note (no link, unverified):** Core of amateur-radio digital voice.
- **Links:** [Repo](https://github.com/drowe67/codec2)
- **Popularity:** 473 GitHub stars · licence on record: LGPL-2.1

### DAC (Descript Audio Codec)

**neural-model** · by Descript · about 0.08B (44 kHz) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2023-06 · maintained

- **What it does:** High-fidelity RVQGAN codec that compresses 44.1 kHz audio to roughly 8 kbps and is reused as a decoder or tokenizer in many generators.
- **Good at:** Excellent reconstruction of music and speech; MLX versions exist.
- **Weak at:** Many codebooks make it awkward for language models; heavier than SNAC.
- **What people say:** Users on GitHub praise the release as great, clean work, and report that encoding and decoding work out of the box. Pain points are that training can hang, that chunked inference gives different discrete codes depending on chunk length (a problem for training models on the codes), and requests for discriminator checkpoints, comparisons with other open codecs like HiFi-Codec, and guidance on varying codebook counts.
- **Links:** [Hugging Face](https://huggingface.co/descript/descript-audio-codec) · [Repo](https://github.com/descriptinc/descript-audio-codec)
- **Discussion:** [1](https://github.com/descriptinc/descript-audio-codec/issues/3) · [2](https://github.com/descriptinc/descript-audio-codec/issues/26) · [3](https://github.com/descriptinc/descript-audio-codec/issues/39) · [4](https://github.com/descriptinc/descript-audio-codec/issues/18) · [5](https://github.com/descriptinc/descript-audio-codec/issues/9)
- **Popularity:** 1,898 GitHub stars · 21 Hugging Face likes · licence on record: mit
- **When to use it, from the project's page** (picked by a model, not rewritten): “The model is intended for compressing audio files containing speech, music and environmental sounds.” [source](https://huggingface.co/descript/descript-audio-codec)

### FocalCodec

**neural-model** · by Luca Della Libera (academic) · 142M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2025-02 · maintained

- **What it does:** Low-bitrate speech codec with 50, 25 and 12.5 Hz variants and causal streaming versions.
- **Good at:** Very low bitrate with decent quality; Apache licence; streaming variants.
- **Weak at:** Speech only; modest uptake.
- **Research note (no link, unverified):** Small download counts; used in speech-codec comparison papers.
- **Links:** [Hugging Face](https://huggingface.co/lucadellalib/focalcodec_50hz)
- **Family** (as declared on Hugging Face): fine-tuned from [microsoft/wavlm-large](https://huggingface.co/microsoft/wavlm-large)
- **Popularity:** 2 Hugging Face likes · 1,480 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “A low-bitrate single-codebook 16 / 24 kHz speech codec based on focal modulation.” [source](https://huggingface.co/lucadellalib/focalcodec_50hz)
- **When to use it, from the project's page** (picked by a model, not rewritten): “A low-bitrate single-codebook 16 / 24 kHz speech codec based on focal modulation.” [source](https://huggingface.co/lucadellalib/focalcodec_50hz)

### HeartCodec

**neural-model** · by MuLa Labs · 1.7B params · needs about 6 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** The audio codec shipped with HeartMuLa music models, with an encoder-only release for extracting tokens.
- **Good at:** Apache licence; matched to HeartMuLa.
- **Weak at:** Large for a codec; used almost only with HeartMuLa.
- **What people say:** The only relevant comment is from the HeartMuLa team itself, who describe HeartCodec as a new 12.5 Hz codec that achieves higher compression without losing musicality. No independent practitioner feedback on it appears in these comments.
- **Links:** [Hugging Face](https://huggingface.co/HeartMuLa/HeartCodec-oss-20260123)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46955725)
- **Popularity:** 14 Hugging Face likes · 4,571 recent downloads · licence on record: apache-2.0

### HiFi-GAN

**neural-model** · by Jungil Kong et al. · about 14M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: MIT · released 2020 · maintained

- **What it does:** The classic GAN vocoder family (V1, V2, V3) that made real-time neural vocoding practical; pretrained checkpoints ship in SpeechBrain, ESPnet, NeMo and SpeechT5.
- **Good at:** Lightweight; runs on CPU and phones; thousands of pretrained voices.
- **Weak at:** Older and less robust than BigVGAN or Vocos on unseen audio.
- **What people say:** Practitioners recommend HiFi-GAN as the default neural vocoder to pair with Tacotron 2-style synthesizers. One says it is faster and much higher quality than Griffin-Lim or WaveGlow, and it is still widely built into newer TTS stacks such as XTTS and an iSTFTNet/Snake variant. Some suggest BigVGAN as a better alternative, or MelGAN/MB-MelGAN for CPU-only boards. GitHub issues mostly show people struggling with practical details: mel settings that don't match other TTS systems and give distorted audio, adapting it to 16k data, fine-tuning from the pretrained checkpoints, and TorchScript export.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/speecht5_hifigan) · [Repo](https://github.com/jik876/hifi-gan) · [Paper](https://arxiv.org/abs/2010.05646)
- **Discussion:** [1](https://news.ycombinator.com/item?id=34215252) · [2](https://news.ycombinator.com/item?id=34002768) · [3](https://news.ycombinator.com/item?id=40438594) · [4](https://news.ycombinator.com/item?id=34215570) · [5](https://news.ycombinator.com/item?id=37969612) · [6](https://news.ycombinator.com/item?id=47311520)
- **Popularity:** 2,380 GitHub stars · 24 Hugging Face likes · 129,408 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/jik876/hifi-gan/issues/4) · [2](https://github.com/jik876/hifi-gan/issues/7) · [3](https://github.com/jik876/hifi-gan/issues/12) · [4](https://github.com/jik876/hifi-gan/issues/70) · [5](https://news.ycombinator.com/item?id=39828592)

### KVAE-Audio

**neural-model** · by Kandinsky Lab · 167M params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: MIT · released 2026-06 · active

- **What it does:** Continuous full-band 48 kHz audio autoencoder designed as a latent space for generative models; available in Hugging Face Diffusers as AutoencoderKLKVAEAudio.
- **Good at:** Improves generation under a fixed generator in the authors' tests; integrates with diffusers.
- **Weak at:** Continuous latents, not tokens, so not for language-model use.
- **Research note (no link, unverified):** Introduced with a Habr article and technical report; a few hundred monthly downloads.
- **Links:** [Hugging Face](https://huggingface.co/kandinskylab/KVAE-Audio)
- **Popularity:** 66 Hugging Face likes · 412 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “KVAE-Audio is a continuous, full-band (48 kHz) audio autoencoder.” “It compresses raw waveforms into compact continuous latents and reconstructs them with high fidelity across speech, music, and general sound.” [source](https://huggingface.co/kandinskylab/KVAE-Audio)

### Mimi

**neural-model** · by Kyutai · 96M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-4.0 · released 2024-09 · active

- **What it does:** Streaming neural codec at a 12.5 Hz frame rate and about 1.1 kbps that distils semantic information into its first codebook; the audio front end of the Moshi speech model.
- **Good at:** Streaming, semantically meaningful tokens, very low rate; ONNX version.
- **Weak at:** Speech-oriented; attribution licence.
- **What people say:** Kyutai's explainer on putting audio into LLMs drew a large Hacker News thread, where people noted audio tokens cost several times more than text and asked why speech is not tokenised end-to-end.
- **Links:** [Hugging Face](https://huggingface.co/kyutai/mimi) · [Repo](https://github.com/kyutai-labs/moshi) · [Paper](https://arxiv.org/pdf/2410.00037) · [Home](https://kyutai.org/next/codec-explainer)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45655161)
- **Popularity:** 11,637 GitHub stars · 349 Hugging Face likes · 151,718 recent downloads · licence on record: cc-by-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Mimi is a high-fidelity audio codec leveraging neural networks.” “It introduces a streaming encoder-decoder architecture with quantized latent space, trained in an end-to-end fashion.” [source](https://huggingface.co/kyutai/mimi)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Mimi can be used directly as an audio codec for real-time compression and decompression of speech signals.” [source](https://huggingface.co/kyutai/mimi)

### MOSS-Audio-Tokenizer (Nano and full)

**neural-model** · by OpenMOSS · 22M Nano; 1.77B full params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** Causal transformer audio tokenizer for 48 kHz stereo at 12.5 Hz with 16 residual codebooks, used by MOSS-TTS; a 22M Nano version is the lightweight option.
- **Good at:** Stereo 48 kHz at a very low frame rate; Apache licence; Nano is tiny (about 259k monthly downloads).
- **Weak at:** Full version is large; relatively new.
- **Research note (no link, unverified):** The Nano build is among the most downloaded new codecs of 2026.
- **Links:** [Hugging Face](https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano) · [Paper](https://arxiv.org/abs/2602.10934)
- **Popularity:** 31 Hugging Face likes · 283,282 recent downloads · licence on record: apache-2.0

### NeuCodec

**neural-model** · by Neuphonic · 0.63B (distilled and int8 ONNX decoder variants) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 · released 2025-06 · active

- **What it does:** Speech codec with a distilled version and an int8 ONNX decoder for CPU use.
- **Good at:** Apache licence; tiny decoder for on-device TTS; 59k monthly downloads.
- **Weak at:** Speech-only.
- **What people say:** The few relevant comments are about licensing and openness. One commenter notes the codec is released openly on Hugging Face, but others point out that it was trained on proprietary data and that the model card still calls it a "proprietary" codec, which they think should be corrected. It is also described as the codec behind a speech language model that sounds more realistic than the robotic Piper.
- **Links:** [Hugging Face](https://huggingface.co/neuphonic/neucodec)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45452015) · [2](https://news.ycombinator.com/item?id=45451266) · [3](https://news.ycombinator.com/item?id=45451109)
- **Popularity:** 222 Hugging Face likes · 59,404 recent downloads · licence on record: apache-2.0

### Opus

**classical-method** · by Xiph.Org / IETF · needs about 10 MB of memory (estimate) · runs on cpu, phone, mcu, browser · licence: BSD-3-Clause · released 2012 · active

- **What it does:** Standard low-latency lossy audio codec for voice and music from 6 to 510 kbps, used in WebRTC and many streaming systems; no neural model needed.
- **Good at:** Ubiquitous, tiny CPU cost, hardware and browser support.
- **Weak at:** At very low bitrates neural codecs can sound better.
- **Research note (no link, unverified):** The practical default whenever bit-exact streaming or a standard is needed.
- **Links:** [Repo](https://github.com/xiph/opus)
- **Popularity:** 3,402 GitHub stars
- **Discussions that name it:** [1](https://github.com/xiph/opus/issues/86) · [2](https://github.com/xiph/opus/pull/37) · [3](https://github.com/xiph/opus/pull/100) · [4](https://github.com/xiph/opus/pull/379) · [5](https://github.com/xiph/opus/issues/322)

### SNAC (Multi-Scale Neural Audio Codec)

**neural-model** · by Hubert Siuzdak · 19.8M (24 kHz speech), 54.5M (32 kHz music/SFX), 44 kHz params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2024-03 · maintained

- **What it does:** Hierarchical RVQ codec whose coarse tokens run at lower rates (12, 23 and 47 Hz), giving about 1 to 2.6 kbps; separate speech and music models.
- **Good at:** Very low bitrate; small enough for CPU; GGUF and ONNX ports.
- **Weak at:** Speech model is not for music; 24 kHz limit on the speech checkpoint.
- **What people say:** Users on GitHub praise the work and ask practical questions: whether LLM-generated SNAC tokens can be decoded into audio for synthesis, whether pretrained weights can run in streaming chunks, and for example reconstruction code. One person who replicated the training following DAC could not quite match the released results, especially on STFT loss, and asked for the training script. Another who built a similar coarse-to-fine structure reported low reconstruction quality from a 12.5 Hz first layer for TTS and moved to 25 Hz, thinking 12.5 Hz may be enough for music.
- **Links:** [Hugging Face](https://huggingface.co/hubertsiuzdak/snac_24khz) · [Repo](https://github.com/hubertsiuzdak/snac) · [Paper](https://arxiv.org/abs/2410.14411)
- **Discussion:** [1](https://github.com/hubertsiuzdak/snac/issues/24) · [2](https://github.com/hubertsiuzdak/snac/issues/5) · [3](https://github.com/hubertsiuzdak/snac/issues/31) · [4](https://github.com/hubertsiuzdak/snac/issues/20) · [5](https://github.com/hubertsiuzdak/snac/issues/1)
- **Popularity:** 781 GitHub stars · 65 Hugging Face likes · 574,165 recent downloads · licence on record: mit
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Currently, all models support only single audio channel (mono).” [source](https://huggingface.co/hubertsiuzdak/snac_24khz)
- **Discussions that name it:** [1](https://github.com/hubertsiuzdak/snac/pull/22)

### SpectroStream

**neural-model** · by Google DeepMind · decoder 0.2 GB in the Magenta RT 2 repo params · needs about 0.5 GB of memory (estimate) · runs on apple, cpu, nvidia, phone · licence: CC-BY-4.0 weights (inside Magenta RealTime 2) · released 2025-08 · active

- **What it does:** Residual-vector-quantised codec for stereo 48 kHz music at 25 Hz frame rate and 16 kbps; the audio tokenizer used by Magenta RealTime.
- **Good at:** Music-grade stereo codec that is streaming friendly.
- **Weak at:** Distributed only inside Magenta repositories.
- **Research note (no link, unverified):** Ported to phones as part of the Magenta RT 2 on-device work.
- **Links:** [Hugging Face](https://huggingface.co/google/magenta-realtime-2) · [Paper](https://arxiv.org/abs/2508.05207)
- **Popularity:** 264 Hugging Face likes · 24,580 recent downloads · licence on record: cc-by-4.0

### Vocos

**neural-model** · by Charactr / Gemelo AI · about 14M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2023-06 · maintained

- **What it does:** Fast neural vocoder that predicts Fourier spectral coefficients and uses an inverse FFT, so it generates audio in one pass; mel and EnCodec-token variants.
- **Good at:** Very fast on CPU; tiny; the default in several open TTS projects.
- **Weak at:** Mel versions are tied to 24 kHz or the trained mel settings; less robust than BigVGAN on odd audio.
- **What people say:** Practitioners praise Vocos's quality at very low bitrates, with several calling the 1.5 kbps EnCodec-token voice samples "amazing" and suggesting it as a comparison point against codecs like DAC, which one commenter says has better reconstruction from the same EnCodec tokens. It is also used as the final upsampling/enhancement stage in open TTS pipelines such as WhisperSpeech. GitHub issues show people trying to extend it, asking about ONNX export and training at other sample rates like 32k and 48k, and hitting mismatches when plugging it into Matcha-TTS (robotic, quiet output) and config errors when training.
- **Links:** [Hugging Face](https://huggingface.co/charactr/vocos-mel-24khz) · [Repo](https://github.com/gemelo-ai/vocos) · [Paper](https://arxiv.org/abs/2306.00814)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39982446) · [2](https://news.ycombinator.com/item?id=39978412) · [3](https://news.ycombinator.com/item?id=39548028) · [4](https://news.ycombinator.com/item?id=39547944) · [5](https://news.ycombinator.com/item?id=39038487) · [6](https://github.com/gemelo-ai/vocos/issues/38)
- **Popularity:** 1,168 GitHub stars · 45 Hugging Face likes · 3,318,389 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “Vocos is a fast neural vocoder designed to synthesize audio waveforms from acoustic features.” [source](https://huggingface.co/charactr/vocos-mel-24khz)

### WavTokenizer

**neural-model** · by Ji et al. (academic; ggml and Swiss AI ports) · 76M (large unified); small and medium variants params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024 · maintained

- **What it does:** Acoustic codec using a single codebook at 40 to 75 tokens per second, so an LLM needs only one token per frame; a ggml build exists for llama.cpp-style use.
- **Good at:** One codebook per frame; tiny; MIT licence.
- **Weak at:** Lower reconstruction fidelity than multi-codebook codecs.
- **Research note (no link, unverified):** Ports from ggml-org and Swiss AI keep it alive in llama.cpp-style TTS projects.
- **Links:** [Hugging Face](https://huggingface.co/swiss-ai/wavtokenizer-large-unify-40token)
- **Popularity:** 367 recent downloads · licence on record: mit

### WORLD vocoder and PyWorld

**classical-method** · by Masanori Morise; Jeremy Hsu (Python wrapper) · needs about 10 MB of memory (estimate) · runs on cpu · licence: Modified BSD (WORLD); MIT (PyWorld) · released 2016 · maintained

- **What it does:** Classical analysis and resynthesis system that splits speech or singing into pitch, spectral envelope and aperiodicity for editing or resynthesis with no neural network.
- **Good at:** Deterministic, fast, patent-free; still used for feature extraction in voice and singing pipelines.
- **Weak at:** Audible vocoder buzz compared with neural vocoders.
- **What people say:** Users report good audio quality from WORLD synthesis but slow speed on phones, and ask how to cut the FFT work in realtime synthesis. Others find that f0 extracted from different microphones varies widely.
- **Links:** [Repo](https://github.com/mmorise/World) · [Home](https://github.com/JeremyCCHsu/Python-Wrapper-for-World-Vocoder)
- **Discussion:** [1](https://github.com/mmorise/World/issues/134) · [2](https://github.com/mmorise/World/issues/77) · [3](https://github.com/mmorise/World/issues/47)
- **Popularity:** 1,366 GitHub stars · licence on record: MIT

### X-codec2

**neural-model** · by HKUST Audio · 0.82B params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: CC-BY-NC-4.0 (non-commercial) · released 2025-01 · maintained

- **What it does:** Single-codebook semantic-aware speech codec used to make speech tokens for LLM-based TTS (Llasa and variants).
- **Good at:** One token per frame; strong semantic content; many fine-tunes (anime voices).
- **Weak at:** Non-commercial; large for a codec.
- **What people say:** Practitioners describe X-codec2 as a simpler 16 kHz single-codebook codec that makes Llasa well suited to one-shot voice cloning, since reference audio isn't degraded as much during tokenization as with Orpheus's SNAC codec. One commenter pushes back that it is still a lossy neural codec (about 50 tokens/s) and asks what people use to upsample its output to 44.1 or 48 kHz.
- **Links:** [Hugging Face](https://huggingface.co/HKUSTAudio/xcodec2)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43865729) · [2](https://news.ycombinator.com/item?id=43866934)
- **Popularity:** 103 Hugging Face likes · 3,659 recent downloads · licence on record: cc-by-nc-4.0

### EnCodec

**neural-model** · by Meta · 19M to 23M params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: MIT (code and the 48 kHz card; check each checkpoint) · released 2022 · stale

- **What it does:** Streaming convolutional audio codec with residual vector quantisation at 1.5 to 24 kbps; supplies the audio tokens for MusicGen and AudioGen.
- **Good at:** Small and simple; widely integrated (Transformers, MLX, GGUF).
- **Weak at:** Quality at low bitrates is surpassed by DAC and newer codecs; last repository push was January 2024.
- **Research note (no link, unverified):** Still the tokenizer inside many older music and TTS models.
- **Links:** [Hugging Face](https://huggingface.co/facebook/encodec_24khz) · [Repo](https://github.com/facebookresearch/encodec)
- **Popularity:** 4,077 GitHub stars · 56 Hugging Face likes · 45,040 recent downloads · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “EnCodec is a high-fidelity audio codec leveraging neural networks.” “It introduces a streaming encoder-decoder architecture with quantized latent space, trained in an end-to-end fashion.” [source](https://huggingface.co/facebook/encodec_24khz)
- **When to use it, from the project's page** (picked by a model, not rewritten): “EnCodec can be used directly as an audio codec for real-time compression and decompression of audio signals.” [source](https://huggingface.co/facebook/encodec_24khz)

### LPCNet and FARGAN

**neural-model** · by Xiph.Org (Jean-Marc Valin) · very small (FARGAN about 0.6 GFLOPs) params · needs about 50 MB of memory (estimate) · runs on cpu, phone, mcu · licence: BSD-style (Mozilla and Xiph copyright notices) · released 2018 · stale

- **What it does:** Hybrid DSP-plus-small-network vocoders for low-bitrate speech; LPCNet's repository says it is no longer developed and recommends the more efficient FARGAN.
- **Good at:** Very low compute; designed to run on phones and edge devices.
- **Weak at:** Speech only; LPCNet itself is no longer maintained.
- **Research note (no link, unverified):** The authors point users to FARGAN, which is described as better quality at a fifth of the optimised LPCNet cost.
- **Links:** [Repo](https://github.com/xiph/LPCNet) · [Paper](https://arxiv.org/abs/2405.21069)
- **Popularity:** 1,225 GitHub stars · licence on record: BSD-3-Clause

### Stable Codec (TAAE) speech 16k

**neural-model** · by Stability AI · 0.95B params · needs about 3 GB of memory (estimate) · runs on nvidia · licence: Stability AI Community Licence ('other') · released 2025-01 · stale

- **What it does:** Transformer audio autoencoder producing very low-rate speech tokens at 16 kHz.
- **Good at:** Extreme compression for speech language models.
- **Weak at:** Large; Stability licence; little ecosystem.
- **Research note (no link, unverified):** Very low download numbers.
- **Links:** [Hugging Face](https://huggingface.co/stabilityai/stable-codec-speech-16k)
- **Popularity:** 24 Hugging Face likes · 462 recent downloads · licence on record: other

## Where to watch

- huggingface.co/nvidia and kyutai
- OpenMOSS-Team audio tokenizers
- kandinskylab (KVAE-Audio)
- audio.cpp codecs (miocodec and others)
- Hugging Face audio-to-audio and feature-extraction tags
- Interspeech and ICASSP codec papers
