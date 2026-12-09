# Target-speaker extraction and multi-speaker speech separation

*Family: [Speech & audio](README.md) · 11 entries · maturity: moving-fast · researched 2026-12-02*

Splits overlapping voices into separate tracks (separation), or pulls out one chosen person's voice using an enrollment clip, video or other cue (target-speaker extraction).

**Uses:** Cleaning overlapped speech before ASR or diarisation; Isolating one speaker from a recording using a voice sample; Meeting and call-centre audio; Isolating sounds by text prompt (SAM Audio)

## State of play

SpeechBrain's SepFormer and Alibaba's MossFormer2 (shipped in ClearerVoice-Studio) are the usable open separators, with Apple-silicon CoreML and MLX ports of MossFormer2 appearing; TIGER (2025) shrinks separation to under a million parameters. Target-speaker extraction is still mostly toolkits and recipes: WeSep (WeNet) supports speaker, spatial, visual and text cues but its README says official pretrained models and a CLI are still coming; ClearerVoice offers an audio-visual TSE model; SpeakerBeam and VoiceFilter implementations are older. Meta's SAM Audio (December 2025) separates sounds from text, visual or time-span prompts but is gated, and community reports describe large memory use. Open problems are one-speaker or absent-target cases (models output the mixture), noisy far-field audio and long recordings.

## What's still missing

No pretrained target-speaker extraction model with a one-line install and clear licence; WeSep's official checkpoints are still pending and SAM Audio is gated.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Asteroid toolkit (Conv-TasNet, DPRNN and others)](#asteroid-toolkit-conv-tasnet-dprnn-and-others) | library | 1 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [AuxIVA and ILRMA blind source separation](#auxiva-and-ilrma-blind-source-separation) | classical-method | 0.1 GB | ≤16 GB | cpu | MIT (pyroomacoustics) | active |
| [AV-MossFormer2 target speaker extraction](#av-mossformer2-target-speaker-extraction) | neural-model | 2 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [ClearerVoice-Studio (toolkit)](#clearervoice-studio-toolkit) | library | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [MossFormer2 speech separation](#mossformer2-speech-separation) | neural-model | 2 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 (HF card for the 16 kHz model) and MIT (LibriMix card) | maintained |
| [SAM Audio (small, base, large)](#sam-audio-small-base-large) | neural-model | 12 GB | ≤16 GB | nvidia | Meta SAM licence (listed as other); gated, access approval required | active |
| [SepFormer (SpeechBrain)](#sepformer-speechbrain) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [TIGER](#tiger) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 on the Hub, MIT in the repo | active |
| [WeSep](#wesep) | library | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [TD-SpeakerBeam and SpeakerBeam](#td-speakerbeam-and-speakerbeam) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | CC-BY-4.0 on ESPnet-hosted checkpoints; BUT repo licence not detected | stale |
| [VoiceFilter (community implementations)](#voicefilter-community-implementations) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |

## Entries

### Asteroid toolkit (Conv-TasNet, DPRNN and others)

**library** · by Asteroid team · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2019-10 · maintained

- **What it does:** PyTorch toolkit with recipes and pretrained models for Conv-TasNet, DPRNN and other separation architectures.
- **Good at:** Clean research baselines; pushed to as recently as November 2026.
- **Weak at:** Models are older than MossFormer2 and TIGER.
- **Research note (no link, unverified):** About 2,600 stars; widely used for training new separators.
- **Links:** [Repo](https://github.com/asteroid-team/asteroid)
- **Popularity:** 2,605 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/asteroid-team/asteroid/pull/276) · [2](https://github.com/asteroid-team/asteroid/pull/224) · [3](https://github.com/asteroid-team/asteroid/pull/237)

### AuxIVA and ILRMA blind source separation

**classical-method** · by classical signal processing (pyroomacoustics implementations) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT (pyroomacoustics) · released 2010s · active

- **What it does:** Frequency-domain independent vector analysis and low-rank methods that separate sources from a microphone array without any training.
- **Good at:** No training or GPU; works with 2 or more mics.
- **Weak at:** Needs multiple microphones and fairly clean array geometry; permutation and scaling issues remain.
- **Research note (no link, unverified):** Used as the classical benchmark for neural separators.
- **Links:** [Repo](https://github.com/LCAV/pyroomacoustics)
- **Popularity:** 2,019 GitHub stars · licence on record: MIT

### AV-MossFormer2 target speaker extraction

**neural-model** · by Alibaba Tongyi Speech Lab · unknown params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-11 · maintained

- **What it does:** Audio-visual target speaker extraction that uses the speaker's lip video (via a ResNet18 lip encoder) to pull their voice out of a mixture.
- **Good at:** No enrollment audio needed; works when voices overlap if the face is visible.
- **Weak at:** Needs aligned video of the target; few users.
- **What people say:** The hosted demo is reported to work well, but one user finds the open-source code gives poor output. Install problems are common: one report says Python 3.10 and newer fails while 3.8 works, and a mimetypes entry in requirements.txt breaks pip install. Another user hit a Windows path error in the audio-visual extraction task.
- **Links:** [Hugging Face](https://huggingface.co/alibabasglab/AV_MossFormer2_TSE_16K) · [Repo](https://github.com/modelscope/ClearerVoice-Studio)
- **Discussion:** [1](https://github.com/modelscope/ClearerVoice-Studio/issues/57) · [2](https://github.com/modelscope/ClearerVoice-Studio/issues/52) · [3](https://github.com/modelscope/ClearerVoice-Studio/issues/13) · [4](https://github.com/modelscope/ClearerVoice-Studio/issues/12)
- **Popularity:** 4,678 GitHub stars · 4 Hugging Face likes · licence on record: apache-2.0

### ClearerVoice-Studio (toolkit)

**library** · by Alibaba / ModelScope · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2024-11 · maintained

- **What it does:** Open toolkit and pretrained models for speech enhancement, super-resolution, speech separation and audio-visual target speaker extraction.
- **Good at:** One install for the whole speech clean-up chain; several thousand stars.
- **Weak at:** Setup issues (older Python), users report hosted demo results better than local runs, no streaming denoiser asked about.
- **What people say:** Issues include a user whose open-source results were much worse than the hosted demo, a question about streaming noise reduction, and early complaints about Python 3.8.
- **Links:** [Repo](https://github.com/modelscope/ClearerVoice-Studio)
- **Discussion:** [1](https://github.com/modelscope/ClearerVoice-Studio/issues/57) · [2](https://github.com/modelscope/ClearerVoice-Studio/issues/83) · [3](https://github.com/modelscope/ClearerVoice-Studio/issues/13)
- **Popularity:** 4,678 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/modelscope/ClearerVoice-Studio/issues/52) · [2](https://github.com/modelscope/ClearerVoice-Studio/issues/41)

### MossFormer2 speech separation

**neural-model** · by Alibaba Tongyi Speech Lab (alibabasglab) · about 0.2B (estimate from a 0.67 GB checkpoint) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 (HF card for the 16 kHz model) and MIT (LibriMix card) · released 2024-03 · maintained

- **What it does:** Gated-convolution plus attention separation for 2- and 3-speaker mixtures, distributed through ClearerVoice-Studio; CoreML and MLX ports exist for enhancement and separation.
- **Good at:** Strong open separator with simple toolkit API; Apple ports for local use.
- **Weak at:** Fixed speaker counts; users ask about overlapped far-field meetings and streaming.
- **What people say:** A user asks whether to use separation or target-speaker extraction for highly overlapped meetings and a maintainer replies to use TSE if you have a reference clip and want speaker attribution, otherwise use separation.
- **Links:** [Hugging Face](https://huggingface.co/alibabasglab/MossFormer2_SS_16K) · [Repo](https://github.com/modelscope/ClearerVoice-Studio)
- **Discussion:** [1](https://github.com/modelscope/ClearerVoice-Studio/issues/41)
- **Popularity:** 4,678 GitHub stars · 15 Hugging Face likes · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/modelscope/ClearerVoice-Studio/issues/57) · [2](https://github.com/modelscope/ClearerVoice-Studio/issues/52) · [3](https://github.com/modelscope/ClearerVoice-Studio/issues/13) · [4](https://github.com/modelscope/ClearerVoice-Studio/issues/83)

### SAM Audio (small, base, large)

**neural-model** · by Meta AI · checkpoints of 5.1 GB (small), 7.7 GB (base) and 14.9 GB (large), plus a 2.2B perception encoder params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: Meta SAM licence (listed as other); gated, access approval required · released 2025-12 · active

- **What it does:** Isolates any sound from a mixture using a text prompt, a visual prompt or a time span; includes a judge model to rank outputs.
- **Good at:** Prompt-driven separation of non-speech and speech sounds; reranking improves quality.
- **Weak at:** Gated weights; memory use is unclear and large (the 12 GB figure here is an estimate for the small model, unconfirmed); not specialised for speaker separation.
- **What people say:** An issue about VRAM needs reports out-of-memory on a 96 GB card with an 8 minute file, others report approval stuck pending, config breakage and no MPS support, and someone asks how to adapt it to separate speakers.
- **Links:** [Hugging Face](https://huggingface.co/facebook/sam-audio-small) · [Repo](https://github.com/facebookresearch/sam-audio)
- **Discussion:** [1](https://github.com/facebookresearch/sam-audio/issues/24) · [2](https://github.com/facebookresearch/sam-audio/issues/12) · [3](https://github.com/facebookresearch/sam-audio/issues/5)
- **Popularity:** 3,774 GitHub stars · 194 Hugging Face likes · 4,526 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “SAM-Audio is a foundation model for isolating any sound in audio using text, visual, or temporal prompts.” [source](https://github.com/facebookresearch/sam-audio)
- **When to use it, from the project's page** (picked by a model, not rewritten): “SAM-Audio is a foundation model for isolating any sound in audio using text, visual, or temporal prompts.” “It can separate specific sounds from complex audio mixtures based on natural language descriptions, visual cues from video, or time spans.” [source](https://github.com/facebookresearch/sam-audio)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46368355) · [2](https://github.com/facebookresearch/sam-audio/issues/29) · [3](https://news.ycombinator.com/item?id=46365256)

### SepFormer (SpeechBrain)

**neural-model** · by SpeechBrain · about 26M (estimate) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2022-03 · maintained

- **What it does:** Transformer-based speech separation with ready checkpoints for 2- and 3-speaker mixtures (WSJ0-2mix, Libri2Mix, WHAM!, WHAMR!) at 8 and 16 kHz, plus enhancement variants.
- **Good at:** Easy Hub download, many variants for noise and reverb conditions, Apache-2.0.
- **Weak at:** Slow on long audio; trained on short read-speech mixtures so real meetings degrade it; fixed speaker count.
- **What people say:** One user points to the SepFormer WHAMR checkpoint as an option for three-speaker separation, alongside a two-speaker alternative.
- **Links:** [Hugging Face](https://huggingface.co/speechbrain/sepformer-wsj02mix) · [Repo](https://github.com/speechbrain/speechbrain)
- **Discussion:** [1](https://news.ycombinator.com/item?id=32366391)
- **Popularity:** 11,964 GitHub stars · 83 Hugging Face likes · 4,535 recent downloads · licence on record: apache-2.0

### TIGER

**neural-model** · by Tsinghua University (JusperLee) · 0.8M (small) and 0.1M (tiny) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 on the Hub, MIT in the repo · released 2025-01 · active

- **What it does:** Time-frequency interleaved separation network with about 0.8M parameters, plus tiny and small releases in October 2025.
- **Good at:** Orders of magnitude fewer parameters than typical separators, so it can run on weak hardware.
- **Weak at:** Trained on English mixtures; a user asks whether Chinese overlapped speech works and is told to fine-tune; ffmpeg errors reported.
- **What people say:** In an issue about Chinese speech the author recommends fine-tuning on Chinese data; another thread reports a runtime error creating an input filter.
- **Links:** [Hugging Face](https://huggingface.co/JusperLee/TIGER-speech-small) · [Repo](https://github.com/JusperLee/TIGER)
- **Family** (as declared on Hugging Face): fine-tuned from [JusperLee/TIGER-speech](https://huggingface.co/JusperLee/TIGER-speech)
- **Discussion:** [1](https://github.com/JusperLee/TIGER/issues/16) · [2](https://github.com/JusperLee/TIGER/issues/5)
- **Popularity:** 454 GitHub stars · 2 Hugging Face likes · 244 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “TIGER leverages prior knowledge to divide frequency bands and applies compression on frequency information.” “We employ a multi-scale selective attention (MSA) module to extract contextual features, while introducing a full-frequency-frame attention (F^3A) module to capture both temporal and frequency contextual information.” [source](https://huggingface.co/JusperLee/TIGER-speech-small)
- **Discussions that name it:** [1](https://github.com/JusperLee/TIGER/issues/12)

### WeSep

**library** · by WeNet community · n/a (toolkit) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2024-08 · active

- **What it does:** Research toolkit for target speaker extraction with recipes for speaker-, spatial-, visual- and text-cued extraction, including BSRNN-based models.
- **Good at:** Broad set of cues and reproducible training recipes.
- **Weak at:** The README says production deployment is not supported yet and official pretrained models and CLI inference are coming soon; one-speaker mixtures with an absent target just return the mixture.
- **What people say:** Users ask where the pretrained models are, report NaN losses, and ask what happens when the target is absent; the maintainer explains SI-SNR loss prevents a zero output.
- **Links:** [Repo](https://github.com/wenet-e2e/wesep)
- **Discussion:** [1](https://github.com/wenet-e2e/wesep/issues/22) · [2](https://github.com/wenet-e2e/wesep/issues/3) · [3](https://github.com/wenet-e2e/wesep/issues/18)
- **Popularity:** 339 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/wenet-e2e/wesep/issues/6) · [2](https://github.com/wenet-e2e/wesep/issues/35)

### TD-SpeakerBeam and SpeakerBeam

**neural-model** · by BUT Speech@FIT and ESPnet contributors · small params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-4.0 on ESPnet-hosted checkpoints; BUT repo licence not detected · released 2021 · stale

- **What it does:** Enrollment-based target speaker extraction in the time domain, with LibriMix and WSJ0-2mix checkpoints in ESPnet.
- **Good at:** Classic, documented reference for speaker-conditioned extraction.
- **Weak at:** Older, trained on clean simulated mixtures; very low download counts.
- **Research note (no link, unverified):** Appears in ESPnet recipes; the BUT repo has been quiet since 2021.
- **Links:** [Hugging Face](https://huggingface.co/espnet/Wangyou_Zhang_librimix_train_enh_tse_td_speakerbeam_raw) · [Repo](https://github.com/BUTSpeechFIT/speakerbeam)
- **Popularity:** 158 GitHub stars · 1 Hugging Face likes · 64 recent downloads · licence on record: cc-by-4.0
- **Discussions that name it:** [1](https://github.com/BUTSpeechFIT/speakerbeam/issues/2) · [2](https://github.com/BUTSpeechFIT/speakerbeam/issues/1) · [3](https://github.com/BUTSpeechFIT/speakerbeam/issues/3)

### VoiceFilter (community implementations)

**neural-model** · by Google method; reimplementation by nguyenvulebinh · small params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2022-11 · stale

- **What it does:** Open reimplementation of Google's VoiceFilter, which conditions on a speaker embedding to extract one voice.
- **Good at:** Simple speaker-embedding-conditioned baseline.
- **Weak at:** No official Google weights; small community repos.
- **Research note (no link, unverified):** Hundreds of downloads only.
- **Links:** [Hugging Face](https://huggingface.co/nguyenvulebinh/voice-filter)
- **Popularity:** 5 Hugging Face likes · 349 recent downloads · licence on record: apache-2.0

## Where to watch

- modelscope/ClearerVoice-Studio
- wenet-e2e/wesep
- facebookresearch/sam-audio
- speechbrain
- JusperLee on the Hub
- r/speechtech
