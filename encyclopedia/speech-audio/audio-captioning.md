# Audio captioning

*Family: [Speech & audio](README.md) · 11 entries · maturity: moving-fast · researched 2026-12-02*

Writes a short natural-language description of what is in an audio clip, such as sounds, scenes or music, rather than transcribing speech.

**Uses:** Making sound libraries searchable by text; Accessibility descriptions for video and audio; Creating text labels for training audio-generation models; Smart-home and monitoring summaries

## State of play

Classic audio captioning models (Whisper-based captioners, EnCLAP, CNN-RNN recipes) are small and trained on AudioCaps and Clotho, and they run on a laptop CPU. Newer systems lean on audio-language models: Samsung's SAMSONE (99M to 356M, with phone builds), LAION's Whisper-large-v3-turbo captioner (an intermediate checkpoint), NVIDIA's Audio Flamingo captioner and the larger Qwen and MiDashengLM models that are covered elsewhere. CLAP embeddings can also caption indirectly by retrieving the closest text. Licences vary a lot (non-commercial, 'other', or none stated). Captions stay short and generic and models often hallucinate details for non-speech sounds.

## What's still missing

No small, openly licensed model gives rich, accurate captions for arbitrary audio longer than 30 seconds; the best long-audio captioners use gated or custom licences or need more VRAM.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AudioCaption toolkit (wsntxxn effb2-trm and CNN14-RNN models)](#audiocaption-toolkit-wsntxxn-effb2-trm-and-cnn14-rnn-models) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | MIT (code); Apache-2.0 (model cards) | maintained |
| [ESPnet OpenBEATS-Large AudioCaptioner](#espnet-openbeats-large-audiocaptioner) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | CC-BY-4.0 | active |
| [LAION CLAP (retrieval-style captioning)](#laion-clap-retrieval-style-captioning) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | maintained |
| [LAION Whisper Large v3 Turbo Audio Captioner (BUD-E)](#laion-whisper-large-v3-turbo-audio-captioner-bud-e) | neural-model | 2 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 | active |
| [NVIDIA Audio Flamingo Next Captioner](#nvidia-audio-flamingo-next-captioner) | neural-model | 8 GB | ≤16 GB | nvidia | NVIDIA 'other' licence (read the card) | active |
| [SAMSONE (99M, 134M, 356M)](#samsone-99m-134m-356m) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, phone | no licence file published (repo); review before redistribution | active |
| [SLAM-AAC (SLAM-LLM)](#slam-aac-slam-llm) | neural-model | 8 GB | ≤16 GB | nvidia | MIT (framework) | maintained |
| [Whisper Audio Captioning (MU-NLPC tiny, small, large-v2)](#whisper-audio-captioning-mu-nlpc-tiny-small-large-v2) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-4.0 on the small card text; metadata on the tiny model lists CC-BY-NC-4.0, so check each model | maintained |
| [EnCLAP](#enclap) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | MIT | stale |
| [LP-MusicCaps](#lp-musiccaps) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | none stated | stale |
| [Pengi](#pengi) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | MIT | superseded |

## Entries

### AudioCaption toolkit (wsntxxn effb2-trm and CNN14-RNN models)

**neural-model** · by Xuenan Xu (wsntxxn) · tens of millions params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT (code); Apache-2.0 (model cards) · released 2020 · maintained

- **What it does:** Audio captioning recipe with pretrained EfficientNet-B2 plus Transformer and CNN14-RNN checkpoints published on the Hub, trained on AudioCaps.
- **Good at:** Compact and fast; permissive licences.
- **Weak at:** Lower caption richness than recent audio LLMs; modest documentation.
- **What people say:** Users report that the DCASE2021 config files are missing hyperparameters, and one reproduction of the code gave much worse results than the paper. Maintainers have also been asked to link the Hugging Face models to the paper page.
- **Links:** [Hugging Face](https://huggingface.co/wsntxxn/effb2-trm-audiocaps-captioning) · [Repo](https://github.com/wsntxxn/AudioCaption)
- **Discussion:** [1](https://github.com/wsntxxn/AudioCaption/issues/7) · [2](https://github.com/wsntxxn/AudioCaption/issues/1) · [3](https://github.com/wsntxxn/AudioCaption/issues/9)
- **Popularity:** 53 GitHub stars · 2 Hugging Face likes · 229 recent downloads · licence on record: apache-2.0

### ESPnet OpenBEATS-Large AudioCaptioner

**neural-model** · by ESPnet / CMU WAVLab · large (not stated) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: CC-BY-4.0 · released 2025 · active

- **What it does:** ESPnet captioner built on an OpenBEATS encoder, loadable through ESPnet's Speech2Text interface.
- **Good at:** Reproducible research recipe with a permissive licence.
- **Weak at:** Little documentation; needs ESPnet installed.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/espnet/OpenBEATS-Large-AudioCaptioner-AudioCaps)
- **Popularity:** 17 recent downloads · licence on record: cc-by-4.0

### LAION CLAP (retrieval-style captioning)

**neural-model** · by LAION · 30M to 340M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2023 · maintained

- **What it does:** Audio-text embeddings that can label or retrieve the closest matching text descriptions for a clip, a cheap substitute when generating free text is unnecessary.
- **Good at:** Tiny, fast, widely supported.
- **Weak at:** Retrieves from a fixed text list instead of writing new captions.
- **Research note (no link, unverified):** The most-downloaded audio-text model on the Hub, with over eight million monthly downloads for the original.
- **Links:** [Hugging Face](https://huggingface.co/laion/clap-htsat-fused)
- **Popularity:** 108 Hugging Face likes · 8,326,452 recent downloads · licence on record: apache-2.0

### LAION Whisper Large v3 Turbo Audio Captioner (BUD-E)

**neural-model** · by LAION · 809M params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 · released 2026 · active

- **What it does:** Whisper large-v3-turbo fine-tuned to write detailed captions of audio (speech, music and sounds), trained on grounded caption datasets.
- **Good at:** Longer, more detailed captions; openly licensed.
- **Weak at:** The card says it is an intermediate checkpoint that is not fully trained and expects imperfect outputs on environmental sounds.
- **Research note (no link, unverified):** The model card itself warns about imperfect outputs; few downloads so far.
- **Links:** [Hugging Face](https://huggingface.co/laion/whisper-large-v3-turbo-audio-captioner)
- **Family** (as declared on Hugging Face): fine-tuned from [Whisper large-v3-turbo (as dictation engine)](../how-people-use-them-app-level-categories/desktop-dictation-apps.md#whisper-large-v3-turbo-as-dictation-engine)
- **Popularity:** 3 Hugging Face likes · 137 recent downloads · licence on record: apache-2.0

### NVIDIA Audio Flamingo Next Captioner

**neural-model** · by NVIDIA · multi-billion audio-language model (size not retrieved) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: NVIDIA 'other' licence (read the card) · released 2026 · active

- **What it does:** Audio-language model tuned for long-form, timestamp-grounded captions of speech, sound and music.
- **Good at:** Long audio with timestamps.
- **Weak at:** Licence not standard; needs a GPU and likely 8-bit or 4-bit quantisation for 16 GB.
- **Research note (no link, unverified):** About 1,500 downloads at the time of checking.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/audio-flamingo-next-captioner-hf)
- **Popularity:** 20 Hugging Face likes · 1,526 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “Audio Flamingo Next (AF-Next) is the next-generation open audio-language model in the Audio Flamingo series, built for speech, environmental sound, and music understanding with audio inputs up to 30 minutes.” [source](https://huggingface.co/nvidia/audio-flamingo-next-captioner-hf)

### SAMSONE (99M, 134M, 356M)

**neural-model** · by Samsung Research · 99M / 134M / 356M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: no licence file published (repo); review before redistribution · released 2026-09 · active

- **What it does:** Small English audio-language models for captioning and question answering on clips up to 30 seconds, with ExecuTorch checkpoints and an Android app.
- **Good at:** Phone-sized captioner with training and export code.
- **Weak at:** English only, short clips, no explicit licence upstream.
- **What people say:** The audio.cpp port notes that upstream has not published a licence file.
- **Links:** [Repo](https://github.com/SamsungLabs/samsone)
- **Discussion:** [1](https://github.com/0xShug0/audio.cpp/issues/484)
- **Popularity:** 47 GitHub stars

### SLAM-AAC (SLAM-LLM)

**neural-model** · by X-LANCE, Shanghai Jiao Tong University · EAT encoder plus an LLM (large; check the recipe) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: MIT (framework) · released 2024-10 · maintained

- **What it does:** A recipe in the SLAM-LLM framework that couples an EAT audio encoder with an LLM for audio captioning; the framework also has recipes for music captioning and emotion captioning.
- **Good at:** Flexible research framework covering several caption tasks.
- **Weak at:** Needs a GPU for the LLM; requires its own training or checkpoint setup.
- **What people say:** Users report an EAT checkpoint mismatch error during AAC inference, and loss of NaN when the LLM is swapped for Qwen2-1.5B. Others could not tell where the model.pt checkpoint for ckpt_path comes from.
- **Links:** [Repo](https://github.com/X-LANCE/SLAM-LLM)
- **Discussion:** [1](https://github.com/X-LANCE/SLAM-LLM/issues/97) · [2](https://github.com/X-LANCE/SLAM-LLM/issues/125) · [3](https://github.com/X-LANCE/SLAM-LLM/issues/100)
- **Popularity:** 1,072 GitHub stars · licence on record: MIT

### Whisper Audio Captioning (MU-NLPC tiny, small, large-v2)

**neural-model** · by MU-NLPC (Brno / Masaryk NLP group) · 39M (tiny), 244M (small), 1.5B (large-v2) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-4.0 on the small card text; metadata on the tiny model lists CC-BY-NC-4.0, so check each model · released 2023 · maintained

- **What it does:** Whisper encoder-decoder fine-tuned to caption audio clips of up to 30 seconds, with a forced prefix choosing the caption style (for example Clotho or AudioCaps).
- **Good at:** Small and easy to run through Transformers with a known recipe; three sizes.
- **Weak at:** Captions are short; clip length limit of 30 seconds; licence labels are inconsistent.
- **What people say:** Users report that inference fails with transformers 4.40 and later because of changes to forced_decoder_ids, and that multi-GPU training with torchrun hangs. Others have asked when the checkpoint will be released.
- **Links:** [Hugging Face](https://huggingface.co/MU-NLPC/whisper-small-audio-captioning) · [Repo](https://github.com/prompteus/audio-captioning) · [Paper](https://arxiv.org/abs/2305.09690)
- **Discussion:** [1](https://github.com/prompteus/audio-captioning/issues/4) · [2](https://github.com/prompteus/audio-captioning/issues/5) · [3](https://github.com/prompteus/audio-captioning/issues/3)
- **Popularity:** 30 GitHub stars · 10 Hugging Face likes · 930 recent downloads · licence on record: cc-by-nc-4.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “As opposed to speech-to-text, captioning describes the content of audio clips, such as prominent sounds or environmental noises.” “This task has numerous practical applications, e.g., for providing access to audio information for people with hearing impairments or improving the searchability of audio content.” [source](https://huggingface.co/MU-NLPC/whisper-small-audio-captioning)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “While the original speech-to-text checkpoints by OpenAI were trained on multilingual data, our training contains only English captions, and therefore is not expected for the model to support other languages.” [source](https://huggingface.co/MU-NLPC/whisper-small-audio-captioning)

### EnCLAP

**neural-model** · by Jaeyeon Kim et al. · BART-based (size not stated in the README) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2024-01 · stale

- **What it does:** Combines EnCodec codes and CLAP embeddings with a pretrained BART language model for automated audio captioning (ICASSP 2024), with a demo Space.
- **Good at:** A clear recipe that mixes a codec and CLAP as inputs.
- **Weak at:** You must preprocess audio into CLAP embeddings and EnCodec codes before training; last push 2024-06.
- **Links:** [Repo](https://github.com/jaeyeonkim99/EnCLAP) · [Paper](https://arxiv.org/abs/2401.17690)
- **Popularity:** 96 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/jaeyeonkim99/EnCLAP/issues/3) · [2](https://github.com/jaeyeonkim99/EnCLAP/issues/1) · [3](https://github.com/jaeyeonkim99/EnCLAP/issues/7) · [4](https://github.com/jaeyeonkim99/EnCLAP/issues/8) · [5](https://github.com/jaeyeonkim99/EnCLAP/issues/2)

### LP-MusicCaps

**neural-model** · by Seungheon Doh et al. · transformer encoder-decoder params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: none stated · released 2023 · stale

- **What it does:** Music captioning model and pseudo-caption dataset built by prompting an LLM with music tags (ISMIR 2023).
- **Good at:** Musical descriptions rather than environmental sounds.
- **Weak at:** Archived repository with no stated licence.
- **Links:** [Repo](https://github.com/seungheondoh/lp-music-caps)
- **Popularity:** 346 GitHub stars
- **Discussions that name it:** [1](https://github.com/seungheondoh/lp-music-caps/issues/3) · [2](https://github.com/seungheondoh/lp-music-caps/issues/12) · [3](https://github.com/seungheondoh/lp-music-caps/issues/9) · [4](https://github.com/seungheondoh/lp-music-caps/issues/4)

### Pengi

**neural-model** · by Microsoft · CLAP encoder plus GPT-2 class decoder params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2023 · superseded

- **What it does:** Audio language model that treats audio tasks, including captioning, as text generation from an audio prefix.
- **Good at:** Historic reference for prefix-based audio-language models.
- **Weak at:** Repository is archived and has had no update since 2024-04.
- **Research note (no link, unverified):** Superseded by newer audio-language models.
- **Links:** [Repo](https://github.com/microsoft/Pengi)
- **Popularity:** 322 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Pengi is an Audio Language Model that leverages Transfer Learning by framing all audio tasks as text-generation tasks.” [source](https://github.com/microsoft/Pengi)
- **Discussions that name it:** [1](https://github.com/microsoft/Pengi/issues/9) · [2](https://github.com/microsoft/Pengi/issues/13)

## Where to watch

- DCASE challenge (audio captioning task)
- LAION BUD-E on Hugging Face
- SamsungLabs
- audio.cpp and ExecuTorch ports
- r/LocalLLaMA audio-language model threads
