# Voice cloning and expressive speech

*Family: [Speech & audio](README.md) · 30 entries · maturity: moving-fast · researched 2026-12-10*

Generates speech in a chosen voice from a short reference clip or text description, often with controllable emotion and style.

**Uses:** narration in your own voice; game and podcast characters; dubbing and localisation; accessibility voice banking; expressive voice agents

## State of play

Zero-shot cloning from 3-10 seconds is now common in small open models: Chatterbox (MIT, with an audio watermark), Qwen3-TTS (Apache-2.0, with voice design and an official GGUF), VoxCPM2 (Apache-2.0, 48 kHz, 30 languages), OmniVoice (600+ languages), ZONOS3-Mini and Step-Audio-EditX. Voice design (describe the voice in text) is the new trend and avoids consent problems. The catch is licensing: many top-quality models are non-commercial (Fish Audio S2 Pro, Higgs, Breeze TTS 2, F5-TTS, XTTS-v2 whose maker shut down) and several add watermarks or prohibit cloning without consent. Typical complaints are monotone delivery, voice drifting mid-clip, anime-like timbre, weak Japanese, and heavy GPU or FlashAttention setup on Windows. Models above 16 GB (Fish Drama 3 at 35B, Voxtral TTS at about 4B with a 16 GB+ requirement) are left out.

## What's still missing

No permissively licensed model delivers top-tier cloning, emotion and multilingual prosody under about 2 GB; consent and watermark expectations differ per model; legal terms are inconsistent between card, code and roundups.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Audio8-TTS Realistic Air](#audio8-tts-realistic-air) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [Breeze TTS 2](#breeze-tts-2) | neural-model | 8 GB | ≤16 GB | nvidia | non-commercial (research; extended to self-hosted outputs) | active |
| [Chatterbox (0.5B) and Chatterbox Turbo (350M)](#chatterbox-05b-and-chatterbox-turbo-350m) | neural-model | 3 GB | ≤16 GB | nvidia, apple, cpu | MIT | maintained |
| [F5-TTS](#f5-tts) | neural-model | 2 GB | ≤16 GB | nvidia, apple | MIT code; CC-BY-NC weights (non-commercial) | maintained |
| [Fish Audio S2 Pro](#fish-audio-s2-pro) | neural-model | 10 GB | ≤16 GB | nvidia | Fish Audio Research License (non-commercial) | active |
| [Fun-CosyVoice3 0.5B](#fun-cosyvoice3-05b) | neural-model | 2 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [Gepard 1.0](#gepard-10) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [GLM-TTS](#glm-tts) | neural-model | 10.7 GB | ≤16 GB | nvidia | MIT | active |
| [GPT-SoVITS](#gpt-sovits) | neural-model | 3 GB | ≤16 GB | nvidia, cpu, apple | MIT | active |
| [Higgs Audio V3 TTS](#higgs-audio-v3-tts) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 code; weights non-commercial with a creator grant | active |
| [IndexTTS-2](#indextts-2) | neural-model | 6 GB | ≤16 GB | nvidia | custom Bilibili model licence (the HF card sets none; read the repo before commercial use) | active |
| [Kitten TTS 2 (1.7B, cloning)](#kitten-tts-2-17b-cloning) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | Stellon Labs Community License (revenue and funding ceiling) | active |
| [Llasa-8B (bf16)](#llasa-8b-bf16) | neural-model | 18 GB | 32 GB class | nvidia | CC-BY-NC-4.0 | maintained |
| [Maya1](#maya1) | neural-model | 7 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [Ming-3.0-tts-0.5B](#ming-30-tts-05b) | neural-model | 3.6 GB | ≤16 GB | nvidia | MIT | active |
| [MOSS-TTS family](#moss-tts-family) | neural-model | 20.4 GB | 32 GB class | nvidia, cpu | Apache-2.0 | active |
| [NeuTTS (Air / Nano)](#neutts-air--nano) | neural-model | 0.8 GB | ≤16 GB | cpu, phone, apple | other (gated, check card) | active |
| [OmniVoice](#omnivoice) | neural-model | 2 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 code; weights licence unclear (one roundup says non-commercial; the card lists none) | active |
| [OuteTTS 1.0 1B](#outetts-10-1b) | neural-model | 3 GB | ≤16 GB | nvidia, cpu, apple | CC-BY-NC-SA-4.0 (non-commercial) | maintained |
| [Qwen3-TTS (0.6B and 1.7B)](#qwen3-tts-06b-and-17b) | neural-model | 2 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | maintained |
| [Reverb-TTS](#reverb-tts) | neural-model | 1.5 GB | ≤16 GB | phone, apple, cpu | CC-BY-NC-4.0 (non-commercial) | active |
| [Sesame CSM-1B](#sesame-csm-1b) | neural-model | 4 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 (gated: accept terms) | maintained |
| [Spark-TTS 0.5B](#spark-tts-05b) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | CC-BY-NC-SA-4.0 (non-commercial) | maintained |
| [TADA-1B](#tada-1b) | neural-model | 2.6 GB | ≤16 GB | nvidia | Llama 3.2 Community License | active |
| [VoxCPM2](#voxcpm2) | neural-model | 8 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [ZONOS3-Mini](#zonos3-mini) | neural-model | 1.5 GB | ≤16 GB | nvidia, apple, cpu, browser | Apache-2.0 | active |
| [Step-Audio-EditX](#step-audio-editx) | neural-model | 12 GB | ≤16 GB | nvidia | Apache-2.0 | stale |
| [VibeVoice 1.5B](#vibevoice-15b) | neural-model | 7 GB | ≤16 GB | nvidia | MIT on paper, but the card limits use to research | stale |
| [XTTS-v2](#xtts-v2) | neural-model | 3 GB | ≤16 GB | nvidia, cpu | Coqui Public Model License (non-commercial); code MPL-2.0 | stale |
| [Zonos v0.1](#zonos-v01) | neural-model | 6 GB | ≤16 GB | nvidia | Apache-2.0 | superseded |

## Entries

### Audio8-TTS Realistic Air

**neural-model** · by Edge0 · 0.6B params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** A zero-shot cloning multilingual TTS covering 23 languages with GGUF and llama.cpp support.
- **Good at:** Small multilingual cloner.
- **Weak at:** Custom code; very new.
- **Research note (no link, unverified):** 425 likes within weeks.
- **Links:** [Hugging Face](https://huggingface.co/Edge0/Audio8-TTS-Realistic-Air) · [Paper](https://arxiv.org/abs/2610.14776)
- **Family** (as declared on Hugging Face): quantized from [Edge0/Audio8-TTS-Preview-0.6b](https://huggingface.co/Edge0/Audio8-TTS-Preview-0.6b)
- **Popularity:** 425 Hugging Face likes · 26,933 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Audio8 TTS uses a DualAR architecture inspired by Fish Audio S2 Pro.” [source](https://huggingface.co/Edge0/Audio8-TTS-Realistic-Air)

### Breeze TTS 2

**neural-model** · by BreezeBlue · about 3.5B params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: non-commercial (research; extended to self-hosted outputs) · released 2026-09 · active

- **What it does:** A cloning and voice-design TTS with voice direction prompts; about 7.7 GiB on the eager path.
- **Good at:** Built-in voices and design from text.
- **Weak at:** Non-commercial; 12 GB GPU recommended; cloning only average per one roundup.
- **What people say:** Topped a provider-voice board in a roundup but its lead came from built-in voices.
- **Links:** [Hugging Face](https://huggingface.co/BreezeBlue/Breeze-TTS-2)
- **Discussion:** [1](https://pinggy.io/blog/best_open_source_self_hosted_text_to_speech_models/)
- **Popularity:** 1,002 Hugging Face likes · 19,462 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “Breeze TTS 2 is an open-weight text-to-speech model built for real-time interaction.” [source](https://huggingface.co/BreezeBlue/Breeze-TTS-2)

### Chatterbox (0.5B) and Chatterbox Turbo (350M)

**neural-model** · by Resemble AI · 0.35B-0.5B params · needs about 3 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT · released 2025-05 · maintained

- **What it does:** Zero-shot cloning TTS with emotion-exaggeration control and a faster Turbo variant; every output carries an inaudible watermark; a 110M Nano exists.
- **Good at:** Permissively licensed English cloning; widely ported (MLX 4-bit, Farsi fine-tune).
- **Weak at:** Watermark in all outputs; the Multilingual V3 was retired in August 2026 and left as a read-only archive.
- **What people say:** Named the best choice for commercial cloning in several guides and called really good (Turbo) in the Pocket TTS thread; noted that cloning was already possible with Chatterbox long before Qwen3-TTS.
- **Links:** [Hugging Face](https://huggingface.co/ResembleAI/chatterbox) · [Repo](https://github.com/resemble-ai/chatterbox)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46628329) · [2](https://news.ycombinator.com/item?id=46719229) · [3](https://vdf.ai/blog/best-local-tts-models/)
- **Popularity:** 28,410 GitHub stars · 1,935 Hugging Face likes · 3,217,004 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46751679) · [2](https://github.com/resemble-ai/chatterbox/issues/193)

### F5-TTS

**neural-model** · by SWivid / SJTU · about 335M params · needs about 2 GB of memory (estimate) · runs on nvidia, apple · licence: MIT code; CC-BY-NC weights (non-commercial) · released 2024-10 · maintained

- **What it does:** A flow-matching zero-shot cloning TTS with many community fine-tunes (Russian, Vietnamese, Indic).
- **Good at:** Clean cloning from short references and a rich fine-tune ecosystem.
- **Weak at:** Weights non-commercial.
- **What people say:** Labelled legacy and non-commercial in a November 2026 roundup but still has a million downloads.
- **Links:** [Hugging Face](https://huggingface.co/SWivid/F5-TTS) · [Repo](https://github.com/SWivid/F5-TTS)
- **Discussion:** [1](https://vdf.ai/blog/best-local-tts-models/)
- **Popularity:** 15,712 GitHub stars · 1,232 Hugging Face likes · 1,030,619 recent downloads · licence on record: cc-by-nc-4.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50069868) · [2](https://github.com/SWivid/F5-TTS/issues/356) · [3](https://github.com/SWivid/F5-TTS/issues/87)

### Fish Audio S2 Pro

**neural-model** · by Fish Audio · about 4.4B params · needs about 10 GB of memory (estimate) · runs on nvidia · licence: Fish Audio Research License (non-commercial) · released 2026-03 · active

- **What it does:** A cloning TTS for 80+ languages with inline free-form emotion and style tags.
- **Good at:** Expressive control and strong cloning.
- **Weak at:** Non-commercial; needs a large GPU.
- **What people say:** Ranked near the top of blind tests in a roundup but restricted to non-commercial use.
- **Links:** [Hugging Face](https://huggingface.co/fishaudio/s2-pro) · [Repo](https://github.com/fishaudio/fish-speech)
- **Discussion:** [1](https://pinggy.io/blog/best_open_source_self_hosted_text_to_speech_models/)
- **Popularity:** 33,966 GitHub stars · 1,537 Hugging Face likes · 33,444 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49820311) · [2](https://news.ycombinator.com/item?id=49392664) · [3](https://news.ycombinator.com/item?id=48771377) · [4](https://github.com/fishaudio/fish-speech/issues/531)

### Fun-CosyVoice3 0.5B

**neural-model** · by Alibaba Tongyi · 0.5B params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-12 · maintained

- **What it does:** A multilingual streaming TTS with zero-shot cloning from the CosyVoice line.
- **Good at:** Chinese and multilingual cloning with low latency.
- **Weak at:** Heavy install; GPU needed.
- **What people say:** Users report that zero-shot cloning with the 0.5B model sometimes repeats sentences and feels less stable than CosyVoice2-0.5B. Others report pops or clicks in streamed output, ask for vLLM acceleration of the LLM part, and have proposed CUDA graph and ONNX/TensorRT speedups.
- **Links:** [Hugging Face](https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512) · [Repo](https://github.com/QwenAudio/CosyVoice)
- **Discussion:** [1](https://github.com/QwenAudio/CosyVoice/issues/1703) · [2](https://github.com/QwenAudio/CosyVoice/issues/341) · [3](https://github.com/QwenAudio/CosyVoice/issues/873) · [4](https://github.com/QwenAudio/CosyVoice/pull/305) · [5](https://github.com/QwenAudio/CosyVoice/issues/1892)
- **Popularity:** 24,607 GitHub stars · 696 Hugging Face likes · 135,742 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Pronunciation Inpainting: Supports pronunciation inpainting of Chinese Pinyin and English CMU phonemes, providing more controllability and thus suitable for production use.” [source](https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512)

### Gepard 1.0

**neural-model** · by nineninesix · 0.56B params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2026-09 · active

- **What it does:** An autoregressive Qwen3.5-based TTS with cloning for English, Spanish, Portuguese and Dutch, trained on the Emolia dataset.
- **Good at:** Small Apache-2.0 cloner with vLLM support.
- **Weak at:** Four languages; early.
- **Research note (no link, unverified):** Nearly 300k downloads.
- **Links:** [Hugging Face](https://huggingface.co/nineninesix/gepard-1.0) · [Paper](https://arxiv.org/abs/2609.04222)
- **Family** (as declared on Hugging Face): fine-tuned from [nineninesix/qwen3_5-full-attn-only-14](https://huggingface.co/nineninesix/qwen3_5-full-attn-only-14)
- **Popularity:** 134 Hugging Face likes · 195,641 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Gepard is a text-to-speech model built for real-time conversation.” [source](https://huggingface.co/nineninesix/gepard-1.0)

### GLM-TTS

**neural-model** · by Zhipu AI (zai-org) · needs about 10.7 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2025-12 · active

- **What it does:** A zero-shot text-to-speech system with a two-stage design: a Llama-style language model produces speech tokens and a flow-matching model turns them into a waveform. It supports voice cloning from a few seconds of prompt audio, streaming inference and phoneme-level control.
- **Good at:** Emotion and prosody control through reinforcement-learning alignment, hybrid phoneme and text input for pronunciation, and bilingual Chinese and English text.
- **Weak at:** The model card focuses on Chinese and English mixed text, so other languages are not described.
- **What people say:** Users ask whether GLM-TTS runs on Windows, and one reply points to a community install script through Pinokio. One thread reports that a file was flagged as suspicious by a scanner, and the reply calls it a false positive.
- **Links:** [Hugging Face](https://huggingface.co/zai-org/GLM-TTS) · [Paper](https://arxiv.org/abs/2512.14291)
- **Discussion:** [1](https://huggingface.co/zai-org/GLM-TTS/discussions/6) · [2](https://huggingface.co/zai-org/GLM-TTS/discussions/8)

### GPT-SoVITS

**neural-model** · by RVC-Boss · ~0.3B params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: MIT · released 2024-01 · active

- **What it does:** A few-shot voice-cloning TTS that fine-tunes on a minute or so of audio, supporting Chinese, English, Japanese, Korean and Cantonese.
- **Good at:** Strong quality from tiny datasets; large community of voice packs and a web UI.
- **Weak at:** Fine-tuning workflow is fiddly; pronunciation errors on long text.
- **Research note (no link, unverified):** One of the most used cloning tools in hobbyist and gaming-voice communities.
- **Links:** [Hugging Face](https://huggingface.co/lj1995/GPT-SoVITS)
- **Popularity:** 445 Hugging Face likes · licence on record: mit

### Higgs Audio V3 TTS

**neural-model** · by Boson AI · 4B params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 code; weights non-commercial with a creator grant · released 2026-09 · active

- **What it does:** A 4B cloning TTS tagged for 100+ languages with emotion and style tags, served via SGLang-Omni.
- **Good at:** Broad language coverage and expressive control.
- **Weak at:** Non-commercial weights; no VRAM figure published.
- **What people say:** Roundups flag non-commercial licensing; cloning requires consent.
- **Links:** [Hugging Face](https://huggingface.co/bosonai/higgs-tts-3-4b) · [Repo](https://github.com/boson-ai/higgs-audio)
- **Discussion:** [1](https://pinggy.io/blog/best_open_source_self_hosted_text_to_speech_models/) · [2](https://vdf.ai/blog/best-local-tts-models/)
- **Popularity:** 8,395 GitHub stars · 876 Hugging Face likes · 55,164 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “Audio is encoded by the Higgs Tokenizer into 8 codebooks at 25 fps, staggered via a delay pattern, then mapped to backbone hidden states through a multi-codebook fused embedding.” [source](https://huggingface.co/bosonai/higgs-tts-3-4b)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Prohibited: voice cloning without consent, impersonation, fraud, election deception, biometric surveillance, or any unlawful use.” [source](https://huggingface.co/bosonai/higgs-tts-3-4b)
- **Discussions that name it:** [1](https://github.com/boson-ai/higgs-audio/issues/94) · [2](https://github.com/boson-ai/higgs-audio/issues/30) · [3](https://github.com/boson-ai/higgs-audio/issues/37) · [4](https://github.com/boson-ai/higgs-audio/issues/8)

### IndexTTS-2

**neural-model** · by Bilibili (IndexTeam) · ~1B params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: custom Bilibili model licence (the HF card sets none; read the repo before commercial use) · released 2025-06 · active

- **What it does:** A zero-shot TTS that separates speaker identity from emotion and lets you set the exact duration of generated speech, aimed at dubbing.
- **Good at:** Precise duration control and emotion transfer from a separate reference clip.
- **Weak at:** Needs a recent NVIDIA GPU; licence terms are not a standard SPDX id.
- **Research note (no link, unverified):** Frequently cited in Chinese dubbing and video workflows; over 20k recent downloads.
- **Links:** [Hugging Face](https://huggingface.co/IndexTeam/IndexTTS-2)
- **Popularity:** 788 Hugging Face likes · 22,785 recent downloads

### Kitten TTS 2 (1.7B, cloning)

**neural-model** · by KittenML / Stellon Labs · 1.7B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Stellon Labs Community License (revenue and funding ceiling) · released 2026-11 · active

- **What it does:** The cloning member of the Kitten family: 5-30 second reference audio, 16 languages, 954 MB packed and runnable on CPU through a llama.cpp fork.
- **Good at:** CPU cloning under a size-limited community licence.
- **Weak at:** Custom licence; released a day before the roundup that covered it, so untested.
- **What people say:** Untested by the roundup author.
- **Links:** [Repo](https://github.com/KittenML/KittenTTS)
- **Discussion:** [1](https://vdf.ai/blog/best-local-tts-models/)
- **Popularity:** 17,159 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46741072) · [2](https://github.com/KittenML/KittenTTS/issues/40) · [3](https://github.com/KittenML/KittenTTS/issues/17)

### Llasa-8B (bf16)

**neural-model** · by HKUST Audio · 8.6B params · needs about 18 GB of memory (estimate) · runs on nvidia · licence: CC-BY-NC-4.0 · released 2025-01 · maintained

- **What it does:** Llama-based TTS using the X-codec2 speech codec, with zero-shot voice cloning and scaling-oriented training.
- **Good at:** Expressive TTS and cloning from short reference audio.
- **Weak at:** Non-commercial licence; needs codec model alongside.
- **What people say:** One thread asks what the CC 4.0 licence allows for a derivative of Llama, in particular whether quantised builds may be published.
- **Links:** [Hugging Face](https://huggingface.co/HKUST-Audio/Llasa-8B)
- **Family** (as declared on Hugging Face): fine-tuned from [Llama 3.1 8B Instruct](../general-purpose-local-llms/general-purpose-small-chat-and-reasoning-llms-1-14b.md#llama-31-8b-instruct)
- **Discussion:** [1](https://huggingface.co/HKUST-Audio/Llasa-8B/discussions/2)
- **Popularity:** 97 Hugging Face likes · 594 recent downloads · licence on record: cc-by-nc-4.0

### Maya1

**neural-model** · by Maya Research · 3B params · needs about 7 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-10 · maintained

- **What it does:** A 3B text-to-speech model that creates voices from natural-language descriptions and supports inline emotion tags.
- **Good at:** Voice design by prompt; many emotion tags.
- **Weak at:** English-first; needs a mid-range GPU; no cloning from audio.
- **Research note (no link, unverified):** Well received for voice design at launch.
- **Links:** [Hugging Face](https://huggingface.co/maya-research/maya1)
- **Popularity:** 943 Hugging Face likes · 7,568 recent downloads · licence on record: apache-2.0

### Ming-3.0-tts-0.5B

**neural-model** · by inclusionAI (Ant Group) · 0.5B params · needs about 3.6 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2026-09 · active

- **What it does:** A dense 0.5B multilingual speech synthesis model built on a Qwen2.5-0.5B backbone. It supports zero-shot voice cloning from a short reference clip and voice design from a text description of the speaker.
- **Good at:** Small size with voice cloning and voice design in one checkpoint, and dialect coverage for Sichuanese and Cantonese.
- **Weak at:** The Hugging Face repository does not include a standalone inference setup. The model card says inference needs a separate code repository.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/inclusionAI/Ming-3.0-tts-0.5B) · [Home](https://nomorecoding.github.io/Ming-3.0-tts/)

### MOSS-TTS family

**neural-model** · by OpenMOSS Team with MOSS AI · 8.5B params · needs about 20.4 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** An open speech and sound generation family covering long-form speech, multi-speaker dialogue, voice and character design, and environmental sound effects. The 8.5B checkpoint in this entry is stored as four safetensors shards.
- **Good at:** Long-form narration and multi-speaker dialogue, with a model card that lists a broad set of languages.
- **Weak at:** It is the largest entry in this group at about 17 GB of bf16 weights, so it needs a GPU-class machine to run comfortably.
- **What people say:** One thread reports that Persian output is weaker than commercial TTS services, and suggests the language needs more training data.
- **Links:** [Hugging Face](https://huggingface.co/OpenMOSS-Team/MOSS-TTS) · [Paper](https://arxiv.org/abs/2603.18090) · [Home](https://www.moss-ai.com/models/moss-tts)
- **Discussion:** [1](https://huggingface.co/OpenMOSS-Team/MOSS-TTS/discussions/3)

### NeuTTS (Air / Nano)

**neural-model** · by Neuphonic · 229M (Nano) params · needs about 0.8 GB of memory (estimate) · runs on cpu, phone, apple · licence: other (gated, check card) · released 2025 · active

- **What it does:** An on-device LLM-based TTS with instant voice cloning from a few seconds of reference, with multilingual Nano variants.
- **Good at:** Cloning on a phone or laptop CPU.
- **Weak at:** Gated and custom licence terms.
- **What people say:** Users ask for the training code and report poor results with Chinese text. One user could not get it to run on a 16 GB laptop or on a remote Debian server, reporting out-of-memory crashes after hours of debugging.
- **Links:** [Hugging Face](https://huggingface.co/neuphonic/neutts-nano) · [Repo](https://github.com/neuphonic/neutts)
- **Discussion:** [1](https://github.com/neuphonic/neutts/issues/7) · [2](https://github.com/neuphonic/neutts/issues/8) · [3](https://github.com/neuphonic/neutts/issues/16)
- **Popularity:** 6,348 GitHub stars · 84 Hugging Face likes · 958 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45554796) · [2](https://news.ycombinator.com/item?id=45542836)

### OmniVoice

**neural-model** · by k2-fsa · 0.6B (613M) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 code; weights licence unclear (one roundup says non-commercial; the card lists none) · released 2026-04 · active

- **What it does:** A zero-shot cloning and voice-design TTS built on Qwen3-0.6B that covers over 600 languages.
- **Good at:** By far the widest language coverage in a sub-1B TTS; GGUF and WebGPU ports.
- **Weak at:** Licence ambiguity for weights; the card forbids unauthorised cloning.
- **What people say:** Guides call it more realistic than Chatterbox in many workflows, with the licence being the catch; downloads reach 16 million.
- **Links:** [Hugging Face](https://huggingface.co/k2-fsa/OmniVoice) · [Repo](https://github.com/k2-fsa/OmniVoice) · [Paper](https://arxiv.org/abs/2604.00688)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3 0.6B and 1.7B](../how-people-use-them-app-level-categories/background-task-models-for-chat-apps.md#qwen3-06b-and-17b); others here built on it: [Reverb-TTS](../speech-audio/voice-cloning-and-expressive-speech.md#reverb-tts)
- **Discussion:** [1](https://pinggy.io/blog/best_open_source_self_hosted_text_to_speech_models/) · [2](https://vdf.ai/blog/best-local-tts-models/)
- **Popularity:** 17,684 GitHub stars · 1,766 Hugging Face likes · 4,336,317 recent downloads · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “OmniVoice is a massively multilingual zero-shot text-to-speech (TTS) model supporting over 600 languages.” [source](https://huggingface.co/k2-fsa/OmniVoice)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50172551) · [2](https://news.ycombinator.com/item?id=47748995) · [3](https://github.com/k2-fsa/OmniVoice/issues/139) · [4](https://github.com/k2-fsa/OmniVoice/issues/44) · [5](https://github.com/k2-fsa/OmniVoice/issues/116) · [6](https://github.com/k2-fsa/OmniVoice/issues/258)

### OuteTTS 1.0 1B

**neural-model** · by OuteAI · 1.25B params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: CC-BY-NC-SA-4.0 (non-commercial) · released 2025-04 · maintained

- **What it does:** A Llama-based text-to-speech model that cloned voices through a speaker profile, runnable via llama.cpp GGUF.
- **Good at:** Llama.cpp ecosystem; multilingual.
- **Weak at:** Non-commercial; superseded by newer small models.
- **Research note (no link, unverified):** Mostly cited for its llama.cpp compatibility.
- **Links:** [Hugging Face](https://huggingface.co/OuteAI/Llama-OuteTTS-1.0-1B)
- **Popularity:** 249 Hugging Face likes · 3,157 recent downloads · licence on record: cc-by-nc-sa-4.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “One-Shot Voice Cloning: To achieve one-shot cloning, the model typically requires only around 10 seconds of reference audio to produce an accurate voice representation.” [source](https://huggingface.co/OuteAI/Llama-OuteTTS-1.0-1B)

### Qwen3-TTS (0.6B and 1.7B)

**neural-model** · by Alibaba Qwen · 0.6B-1.7B (915M-2.3B with codec) params · needs about 2 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-01 · maintained

- **What it does:** Base (cloning from about 3 seconds), CustomVoice and VoiceDesign variants for 10 languages, with an official GGUF build (1.7B Q4_K_M about 1 GB).
- **Good at:** Cloning, voice design and CPU-friendly GGUF running; the 1.7B copes better with noisy reference audio than the 0.6B.
- **Weak at:** Monotone delivery for some voices; anime-like English timbre; weak Japanese; CPU-only runs were very slow before GGUF; FlashAttention setup is painful on Windows and Mac.
- **What people say:** The 744-point HN thread said it sounded exactly like the user's own voice but flat in delivery, mixed Mandarin into Japanese, and was 0.3x real-time on an RTX 5090 without FlashAttention; a later comparison saw a voice switch half way through a 33-second clip.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice) · [Repo](https://github.com/QwenLM/Qwen3-TTS) · [Paper](https://arxiv.org/abs/2601.15621) · [Home](https://qwen.ai/blog?id=qwen3tts-0115)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46719229) · [2](https://news.ycombinator.com/item?id=47441546) · [3](https://news.ycombinator.com/item?id=49699267)
- **Popularity:** 14,841 GitHub stars · 2,274 Hugging Face likes · 921,164 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “It can output the first audio packet immediately after a single character is input, with end-to-end synthesis latency as low as 97ms, meeting the rigorous demands of real-time interactive scenarios.” [source](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50177267) · [2](https://news.ycombinator.com/item?id=50069881) · [3](https://github.com/QwenLM/Qwen3-TTS/issues/89) · [4](https://github.com/QwenLM/Qwen3-TTS/issues/27) · [5](https://github.com/QwenLM/Qwen3-TTS/issues/179) · [6](https://github.com/QwenLM/Qwen3-TTS/issues/39)

### Reverb-TTS

**neural-model** · by Software Mansion · OmniVoice fine-tune params · needs about 1.5 GB of memory (estimate) · runs on phone, apple, cpu · licence: CC-BY-NC-4.0 (non-commercial) · released 2026-11 · active

- **What it does:** An ExecuTorch-packaged OmniVoice fine-tune for on-device zero-shot cloning on phones in seven European languages.
- **Good at:** Mobile on-device cloning through ExecuTorch.
- **Weak at:** Non-commercial.
- **Research note (no link, unverified):** 129 likes.
- **Links:** [Hugging Face](https://huggingface.co/software-mansion/Reverb-TTS)
- **Family** (as declared on Hugging Face): fine-tuned from [OmniVoice](../long-tail-domains/ebook-to-audiobook.md#omnivoice)
- **Popularity:** 130 Hugging Face likes · 14,547 recent downloads · licence on record: cc-by-nc-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Reverb is a text-to-speech model designed for high-quality voice-cloning.” [source](https://huggingface.co/software-mansion/Reverb-TTS)

### Sesame CSM-1B

**neural-model** · by Sesame · 1.55B params · needs about 4 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 (gated: accept terms) · released 2025-03 · maintained

- **What it does:** A conversational speech model that generates natural speech with context from earlier turns and optional reference voices, using the Mimi codec.
- **Good at:** Natural conversational rhythm and fillers; can use dialogue history.
- **Weak at:** English-centric; inconsistent voice without a reference; public release lacks the demo features.
- **Research note (no link, unverified):** Popular enough to reach 2,500 likes, though users report the open model is less impressive than the original demo.
- **Links:** [Hugging Face](https://huggingface.co/sesame/csm-1b)
- **Popularity:** 2,518 Hugging Face likes · 5,210 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43758257) · [2](https://news.ycombinator.com/item?id=43754670)

### Spark-TTS 0.5B

**neural-model** · by SparkAudio · 0.5B params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: CC-BY-NC-SA-4.0 (non-commercial) · released 2025-02 · maintained

- **What it does:** A Qwen2.5-based single-stream TTS for Chinese and English with zero-shot cloning and controllable pitch, speed and gender.
- **Good at:** Small, controllable, good cross-lingual cloning.
- **Weak at:** Non-commercial licence; only two languages.
- **Research note (no link, unverified):** Appears often in 2025 round-ups as a good 0.5B cloning model.
- **Links:** [Hugging Face](https://huggingface.co/SparkAudio/Spark-TTS-0.5B)
- **Popularity:** 751 Hugging Face likes · 3,169 recent downloads · licence on record: cc-by-nc-sa-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Spark-TTS is an advanced text-to-speech system that uses the power of large language models (LLM) for highly accurate and natural-sounding voice synthesis.” [source](https://huggingface.co/SparkAudio/Spark-TTS-0.5B)
- **When to use it, from the project's page** (picked by a model, not rewritten): “High-Quality Voice Cloning: Supports zero-shot voice cloning, which means it can replicate a speaker's voice even without specific training data for that voice.” “Bilingual Support: Supports both Chinese and English, and is capable of zero-shot voice cloning for cross-lingual and code-switching scenarios, enabling the model to synthesize speech in multiple languages with high naturalness and accuracy.” [source](https://huggingface.co/SparkAudio/Spark-TTS-0.5B)

### TADA-1B

**neural-model** · by Hume AI · 1B (built on Llama 3.2 1B) params · needs about 2.6 GB of memory (estimate) · runs on nvidia · licence: Llama 3.2 Community License · released 2026-01 · active

- **What it does:** Speech-language model that aligns text tokens one to one with acoustic tokens in a single stream, used here for text-to-speech generation. The Hub collection also holds a codec and a multilingual 3B variant.
- **Good at:** Keeping text and speech synchronised in one stream, according to the maker's paper summary.
- **Weak at:** Carries Llama usage terms rather than a plain open-source licence. No quantized build was checked.
- **What people say:** One thread raises a licensing question, because the TADA models derive from Llama 3.2 and the README may not state that the Llama 3.2 Community License applies alongside MIT. The thread asks for clearer licence wording in the README.
- **Links:** [Hugging Face](https://huggingface.co/HumeAI/tada-1b) · [Paper](https://arxiv.org/abs/2602.23068)
- **Discussion:** [1](https://huggingface.co/HumeAI/tada-1b/discussions/3)

### VoxCPM2

**neural-model** · by OpenBMB · 2B (2.29B) params · needs about 8 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2026 · active

- **What it does:** A tokenizer-free diffusion TTS with cloning, voice design and 48 kHz output for 30 languages and nine Chinese dialects, with LoRA fine-tuning.
- **Good at:** Quality under a permissive licence; runs without PyTorch through llama.cpp-style GGUF.
- **Weak at:** About 8 GB of VRAM; heavier than Pocket or Kokoro.
- **What people say:** Called the quality pick under a permissive licence in two 2026 roundups and has about 1.3k likes and 43k GitHub stars.
- **Links:** [Hugging Face](https://huggingface.co/openbmb/VoxCPM2) · [Repo](https://github.com/OpenBMB/VoxCPM) · [Paper](https://arxiv.org/abs/2509.24650)
- **Discussion:** [1](https://vdf.ai/blog/best-local-tts-models/) · [2](https://pinggy.io/blog/best_open_source_self_hosted_text_to_speech_models/)
- **Popularity:** 43,521 GitHub stars · 1,339 Hugging Face likes · 1,078,220 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “VoxCPM2 is a tokenizer-free, diffusion autoregressive Text-to-Speech model — 2B parameters, 30 languages, 48kHz audio output, trained on over 2 million hours of multilingual speech data.” [source](https://huggingface.co/openbmb/VoxCPM2)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49623246) · [2](https://github.com/OpenBMB/VoxCPM/issues/213) · [3](https://github.com/OpenBMB/VoxCPM/issues/123) · [4](https://github.com/OpenBMB/VoxCPM/issues/256) · [5](https://github.com/OpenBMB/VoxCPM/issues/125) · [6](https://github.com/OpenBMB/VoxCPM/issues/15)

### ZONOS3-Mini

**neural-model** · by Zyphra · about 0.8B (about 100M active) params · needs about 1.5 GB of memory (estimate) · runs on nvidia, apple, cpu, browser · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** A 43-language cloning TTS (clip up to 60 seconds, no transcript needed) with 44.1 kHz output and 27 built-in voices; a 663 MB GGUF backbone runs on CPU and in the browser.
- **Good at:** Permissive, tiny active-parameter count, multilingual cloning.
- **Weak at:** Only weeks old; independent testing is thin.
- **What people say:** Hub downloads passed 275k and WebGPU and WASM Spaces appeared immediately, but there are no field reports yet.
- **Links:** [Hugging Face](https://huggingface.co/Zyphra/ZONOS3-Mini) · [Paper](https://arxiv.org/abs/2611.16525)
- **Discussion:** [1](https://vdf.ai/blog/best-local-tts-models/)
- **Popularity:** 477 Hugging Face likes · 286,488 recent downloads · licence on record: apache-2.0

### Step-Audio-EditX

**neural-model** · by StepFun · 3B params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-11 · stale

- **What it does:** Zero-shot cloning plus audio editing: change emotion, style or speaking attributes of existing speech by editing in token space.
- **Good at:** Highest-ranked open model you can ship commercially in one roundup; Mandarin, English, Sichuanese, Cantonese, Japanese and Korean.
- **Weak at:** Needs 12 GB or more; clips over 30 seconds degrade; upstream quiet since April 2026.
- **What people say:** Mentioned in a pinggy roundup as the best commercially usable high-quality open model.
- **Links:** [Repo](https://github.com/stepfun-ai/Step-Audio-EditX)
- **Discussion:** [1](https://pinggy.io/blog/best_open_source_self_hosted_text_to_speech_models/)
- **Popularity:** 1,008 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “We are open-sourcing Step-Audio-EditX, a powerful 3B-parameter LLM-based Reinforcement Learning audio model specialized in expressive and iterative audio editing.” [source](https://github.com/stepfun-ai/Step-Audio-EditX)

### VibeVoice 1.5B

**neural-model** · by Microsoft · about 2.7B params · needs about 7 GB of memory (estimate) · runs on nvidia · licence: MIT on paper, but the card limits use to research · released 2025-08 · stale

- **What it does:** A long-form multi-speaker TTS (up to four speakers, English and Chinese) that adds an audible disclaimer and watermark.
- **Good at:** Hour-scale multi-speaker podcasts.
- **Weak at:** Microsoft withdrew the larger model and TTS code; licence and intended use conflict.
- **What people say:** A roundup says mirrors still exist but advises avoiding the withdrawn builds.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/VibeVoice-1.5B) · [Repo](https://github.com/microsoft/VibeVoice)
- **Discussion:** [1](https://pinggy.io/blog/best_open_source_self_hosted_text_to_speech_models/)
- **Popularity:** 57,677 GitHub stars · 2,511 Hugging Face likes · 138,093 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “VibeVoice is a novel framework designed for generating expressive, long-form, multi-speaker conversational audio, such as podcasts, from text.” “VibeVoice employs a next-token diffusion framework, leveraging a Large Language Model (LLM) to understand textual context and dialogue flow, and a diffusion head to generate high-fidelity acoustic details.” [source](https://huggingface.co/microsoft/VibeVoice-1.5B)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Unsupported language – the model is trained only on English and Chinese data; outputs in other languages are unsupported and may be unintelligible or offensive.” “Generation of background ambience, Foley, or music – VibeVoice is speech‑only and will not produce coherent non‑speech audio.” [source](https://huggingface.co/microsoft/VibeVoice-1.5B)

### XTTS-v2

**neural-model** · by Coqui (now Idiap fork) · about 470M params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: Coqui Public Model License (non-commercial); code MPL-2.0 · released 2023-11 · stale

- **What it does:** A 17-language cloning TTS from a 3-second reference.
- **Good at:** Natural prosody that people still prefer over Piper or Kokoro for conversational lines; maintained code in the Idiap fork.
- **Weak at:** Company shut down in 2024; no commercial licence; model not updated.
- **What people say:** Still recommended on HN as more natural than Piper and Kokoro for conversational replies, and still draws over 4 million monthly downloads.
- **Links:** [Hugging Face](https://huggingface.co/coqui/XTTS-v2) · [Repo](https://github.com/idiap/coqui-ai-TTS)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47398534) · [2](https://pinggy.io/blog/best_open_source_self_hosted_text_to_speech_models/)
- **Popularity:** 2,358 GitHub stars · 3,901 Hugging Face likes · 4,470,275 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “ⓍTTS is a Voice generation model that lets you clone voices into different languages by using just a quick 6-second audio clip.” [source](https://huggingface.co/coqui/XTTS-v2)

### Zonos v0.1

**neural-model** · by Zyphra · 1.6B params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-02 · superseded

- **What it does:** A transformer or Mamba2-hybrid cloning TTS for five languages that clones from a 10-30 second sample at 44 kHz.
- **Good at:** Low-VRAM cloning (6 GB) with emotion and speaking-rate control.
- **Weak at:** Labeled beta; other languages unreliable; superseded by ZONOS3.
- **What people say:** Roundups credit it as a low-VRAM cloner with no published benchmarks.
- **Links:** [Repo](https://github.com/Zyphra/Zonos)
- **Discussion:** [1](https://pinggy.io/blog/best_open_source_self_hosted_text_to_speech_models/)
- **Popularity:** 7,254 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Our model enables highly natural speech generation from text prompts when given a speaker embedding or audio prefix, and can accurately perform speech cloning when given a reference clip spanning just a few seconds.” “Zonos follows a straightforward architecture: text normalization and phonemization via eSpeak, followed by DAC token prediction through a transformer or hybrid backbone.” [source](https://github.com/Zyphra/Zonos)

## Where to watch

- huggingface.co/spaces/HumeAI/voice-replication-leaderboard
- TTS-Spaces-Arena and open_tts_leaderboard
- huggingface.co/Qwen, /openbmb, /k2-fsa, /Zyphra, /ResembleAI
- Hacker News TTS threads
- github.com/jamiepine/voicebox (Qwen3-TTS cloning app)
