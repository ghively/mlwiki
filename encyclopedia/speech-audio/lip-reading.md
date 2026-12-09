# Lip reading

*Family: [Speech & audio](README.md) · 9 entries · maturity: research-only · researched 2026-12-02*

Recognises what someone says from video of their mouth alone (visual speech recognition), or combines it with audio to stay accurate in noise (audio-visual speech recognition).

**Uses:** Silent speech input and accessibility; Robust ASR in noisy or overlapped scenes; Research on visual speech; Speech enhancement guided by video

## State of play

The open reference is Auto-AVSR (Imperial College), which gives visual-only, audio-only and audio-visual recognisers trained on LRS3 and other datasets, followed by AV-HuBERT and its MuAViC multilingual variants (archived from Meta but ported to Hugging Face). Hobby projects build on them, such as Chaplin, which uses the Auto-AVSR visual model and a small local LLM to clean up the guesses. Newer work attaches visual features to Whisper (Whisper-Flamingo) or an LLM (Llama-AVSR). Visual-only accuracy is far worse than audio, models are trained on TED-style frontal video, and fine-tuning to a new language with tiny data often collapses to repeating one sentence, as an Auto-AVSR user found.

## What's still missing

No small, permissively licensed lip-reading model works on in-the-wild conversational video across many languages; the best open ones are trained on TED-style LRS3 and degrade quickly outside it.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Auto-AVSR](#auto-avsr) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [AVSRCocktail](#avsrcocktail) | neural-model | 3 GB | ≤16 GB | nvidia | not stated | maintained |
| [Chaplin](#chaplin) | tool-app | 4 GB | ≤16 GB | nvidia, apple, cpu | MIT | maintained |
| [Llama-AVSR](#llama-avsr) | neural-model | ? | ? | nvidia | no licence detected | maintained |
| [Whisper-Flamingo and mWhisper-Flamingo](#whisper-flamingo-and-mwhisper-flamingo) | neural-model | ? | ? | nvidia | not auto-detected; check repo | maintained |
| [AV-HuBERT and MuAViC ports](#av-hubert-and-muavic-ports) | neural-model | 3 GB | ≤16 GB | nvidia, cpu | repo licence not auto-detected; ports show no licence tag | stale |
| [Lip2Wav](#lip2wav) | neural-model | 2 GB | ≤16 GB | nvidia | MIT | stale |
| [LipNet (Keras)](#lipnet-keras) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | MIT | superseded |
| [Visual Speech Recognition for Multiple Languages](#visual-speech-recognition-for-multiple-languages) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | not auto-detected; check the repo's licence section | stale |

## Entries

### Auto-AVSR

**neural-model** · by Imperial College London (mpc001) · about 0.25B params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2023-06 · maintained

- **What it does:** Conformer-based visual, audio and audio-visual speech recognition with training recipes for LRS3; checkpoints and a demo are available, and ports to Hugging Face exist.
- **Good at:** The most complete open lip-reading codebase with a demo script and released models.
- **Weak at:** Hydra and omegaconf dependency breakage; hard to fine-tune on a new small dataset; trained on LRS3 so frontal talkers work best.
- **What people say:** Issues include hydra and omegaconf errors, trouble with self-built datasets, and a user who over-fit a Persian dataset and got the same sentence for every video.
- **Links:** [Hugging Face](https://huggingface.co/nguyenvulebinh/auto_avsr_visual_trlrwlrs2lrs3vox2avsp_base) · [Repo](https://github.com/mpc001/auto_avsr)
- **Discussion:** [1](https://github.com/mpc001/auto_avsr/issues/44) · [2](https://github.com/mpc001/auto_avsr/issues/33) · [3](https://github.com/mpc001/auto_avsr/issues/3)
- **Popularity:** 463 GitHub stars · 112 recent downloads · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50342575) · [2](https://news.ycombinator.com/item?id=50340505) · [3](https://github.com/mpc001/auto_avsr/issues/10) · [4](https://github.com/mpc001/auto_avsr/issues/6)

### AVSRCocktail

**neural-model** · by community (nguyenvulebinh) · 0.43B params · needs about 3 GB of memory (estimate) · runs on nvidia · licence: not stated · released 2025-07 · maintained

- **What it does:** Audio-visual speech recognition built to handle cocktail-party style overlapping speech, with Hugging Face weights.
- **Good at:** Targets overlap and noisy scenes where audio-only fails.
- **Weak at:** Tiny project (a couple dozen stars); no licence statement.
- **Research note (no link, unverified):** Very few downloads.
- **Links:** [Hugging Face](https://huggingface.co/nguyenvulebinh/AVSRCocktail) · [Repo](https://github.com/nguyenvulebinh/AVSRCocktail)
- **Popularity:** 24 GitHub stars · 2 Hugging Face likes · 126 recent downloads
- **How it works, from the project's page** (picked by a model, not rewritten): “A robust audio-visual speech recognition system designed for multi-speaker environments and noisy cocktail party scenarios.” [source](https://huggingface.co/nguyenvulebinh/AVSRCocktail)

### Chaplin

**tool-app** · by community (amanvirparhar) · Auto-AVSR visual model plus a 4B local LLM params · needs about 4 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT · released 2025-02 · maintained

- **What it does:** Silent-speech typing tool that reads your lips from a webcam and types the text at the cursor, using Auto-AVSR and a local Ollama model (qwen3:4b) to correct the raw output.
- **Good at:** Fully local and fun demo of visual speech input.
- **Weak at:** Hangs on some webcams and Android camera bridges; needs sudo on macOS; accuracy limited by the underlying VSR model.
- **What people say:** Users report the app hanging with a DroidCam or Insta360 webcam and no window; one traced it to the inference pipeline import.
- **Links:** [Repo](https://github.com/amanvirparhar/chaplin)
- **Discussion:** [1](https://github.com/amanvirparhar/chaplin/issues/1) · [2](https://github.com/amanvirparhar/chaplin/issues/3)
- **Popularity:** 783 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “A visual speech recognition (VSR) tool that reads your lips in real-time and types whatever you silently mouth.” [source](https://github.com/amanvirparhar/chaplin)

### Llama-AVSR

**neural-model** · by academic (Cappellazzo et al.) · LLM plus audio and video encoders (size depends on LLM chosen) params · memory need unknown · runs on nvidia · licence: no licence detected · released 2025-02 · maintained

- **What it does:** Connects audio and video encoders to a Llama-family LLM for AVSR with LoRA fine-tuning.
- **Good at:** Shows LLM decoders improve audio-visual recognition.
- **Weak at:** Research code, no licence, large models.
- **Research note (no link, unverified):** Small repo (about 70 stars).
- **Links:** [Repo](https://github.com/umbertocappellazzo/Llama-AVSR)
- **Popularity:** 68 GitHub stars
- **Discussions that name it:** [1](https://github.com/umbertocappellazzo/Llama-AVSR/issues/2) · [2](https://github.com/umbertocappellazzo/Llama-AVSR/issues/5)

### Whisper-Flamingo and mWhisper-Flamingo

**neural-model** · by Roudimit et al. (academic) · Whisper-sized plus AV-HuBERT video encoder params · memory need unknown · runs on nvidia · licence: not auto-detected; check repo · released 2024-05 · maintained

- **What it does:** Adds AV-HuBERT video features to Whisper so it uses lip movements to stay accurate in noise, for English and multiple languages.
- **Good at:** Keeps Whisper's multilingual strength while adding a visual stream.
- **Weak at:** Research code; large GPU needs for the bigger Whisper backbones.
- **Research note (no link, unverified):** Moderate star count (about 200).
- **Links:** [Repo](https://github.com/roudimit/whisper-flamingo)
- **Popularity:** 210 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “We propose Whisper-Flamingo which integrates visual features into the Whisper speech recognition and translation model with gated cross attention.” [source](https://github.com/roudimit/whisper-flamingo)
- **Discussions that name it:** [1](https://github.com/roudimit/whisper-flamingo/issues/16) · [2](https://github.com/roudimit/whisper-flamingo/issues/10) · [3](https://github.com/roudimit/whisper-flamingo/issues/15) · [4](https://github.com/roudimit/whisper-flamingo/issues/9)

### AV-HuBERT and MuAViC ports

**neural-model** · by Meta AI; Hugging Face ports by nguyenvulebinh · 0.48B params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: repo licence not auto-detected; ports show no licence tag · released 2021-12 · stale

- **What it does:** Self-supervised audio-visual speech model; the MuAViC checkpoints add multilingual AVSR in English, French, Russian, Arabic and others.
- **Good at:** Strong noise-robust audio-visual recognition when video is available.
- **Weak at:** Meta's repo is archived; fairseq-era dependencies; ports are community-made.
- **Research note (no link, unverified):** The Hub ports have a few thousand downloads; people use them for their Transformers-friendly loading.
- **Links:** [Hugging Face](https://huggingface.co/nguyenvulebinh/AV-HuBERT-MuAViC-en) · [Repo](https://github.com/facebookresearch/av_hubert)
- **Popularity:** 993 GitHub stars · 1 Hugging Face likes · 1,850 recent downloads
- **Discussions that name it:** [1](https://github.com/facebookresearch/av_hubert/issues/40) · [2](https://github.com/facebookresearch/av_hubert/issues/45) · [3](https://github.com/facebookresearch/av_hubert/issues/85) · [4](https://github.com/facebookresearch/av_hubert/issues/19) · [5](https://github.com/facebookresearch/av_hubert/issues/24)

### Lip2Wav

**neural-model** · by IIIT Hyderabad (Rudrabha) · small params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2020-04 · stale

- **What it does:** Adjacent task: synthesises speech audio directly from silent lip video for individual speakers.
- **Good at:** Speaker-specific lip-to-speech demos.
- **Weak at:** Per-speaker models; unconstrained speech is hard; stale since 2023.
- **Research note (no link, unverified):** Reference baseline cited by later lip-to-speech papers.
- **Links:** [Repo](https://github.com/Rudrabha/Lip2Wav)
- **Popularity:** 715 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/Rudrabha/Lip2Wav/issues/21) · [2](https://github.com/Rudrabha/Lip2Wav/issues/39) · [3](https://github.com/Rudrabha/Lip2Wav/issues/25) · [4](https://github.com/Rudrabha/Lip2Wav/issues/28) · [5](https://github.com/Rudrabha/Lip2Wav/issues/24)

### LipNet (Keras)

**neural-model** · by community reimplementation of the Oxford and DeepMind paper · small CNN-GRU params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2017-04 · superseded

- **What it does:** End-to-end sentence-level lip reading on the GRID corpus; the 2016 landmark model.
- **Good at:** Small and easy to read; good teaching example.
- **Weak at:** Constrained GRID vocabulary and speakers; not usable on real video.
- **Research note (no link, unverified):** Last pushed 2022; widely cloned in student projects.
- **Links:** [Repo](https://github.com/rizkiarm/LipNet)
- **Popularity:** 690 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/rizkiarm/LipNet/issues/7) · [2](https://github.com/rizkiarm/LipNet/issues/77) · [3](https://github.com/rizkiarm/LipNet/issues/86) · [4](https://github.com/rizkiarm/LipNet/issues/1)

### Visual Speech Recognition for Multiple Languages

**neural-model** · by Imperial College London (mpc001) · Conformer-based params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: not auto-detected; check the repo's licence section · released 2021-10 · stale

- **What it does:** Predecessor of Auto-AVSR with lip-reading models for several languages and datasets and a lip-landmark based pipeline.
- **Good at:** Multi-language VSR baselines.
- **Weak at:** Superseded by Auto-AVSR; last updated 2023.
- **Research note (no link, unverified):** Chaplin and other apps pull model files from this lineage.
- **Links:** [Repo](https://github.com/mpc001/Visual_Speech_Recognition_for_Multiple_Languages) · [Paper](https://arxiv.org/abs/2202.13084)
- **Popularity:** 492 GitHub stars
- **Discussions that name it:** [1](https://github.com/mpc001/Visual_Speech_Recognition_for_Multiple_Languages/issues/3) · [2](https://github.com/mpc001/Visual_Speech_Recognition_for_Multiple_Languages/issues/22) · [3](https://github.com/mpc001/Visual_Speech_Recognition_for_Multiple_Languages/issues/36) · [4](https://github.com/mpc001/Visual_Speech_Recognition_for_Multiple_Languages/issues/13) · [5](https://github.com/mpc001/Visual_Speech_Recognition_for_Multiple_Languages/issues/5)

## Where to watch

- mpc001 (Auto-AVSR)
- nguyenvulebinh on the Hub
- roudimit/whisper-flamingo
- the Interspeech and ICASSP AVSR papers
- r/MachineLearning
