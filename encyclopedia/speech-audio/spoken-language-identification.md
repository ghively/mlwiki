# Spoken language identification

*Family: [Speech & audio](README.md) · 6 entries · maturity: mature · researched 2026-12-02*

Listens to a short audio clip and says which language is being spoken, so a pipeline can route it to the right ASR or TTS model.

**Uses:** Choosing the language before running an ASR model that needs a language tag; Routing call-centre or voicemail audio to per-language models; Auto-detecting the language in dictation apps; Filtering multilingual speech datasets

## State of play

The tiny, permissively licensed default is SpeechBrain's VoxLingua107 ECAPA classifier (107 languages, about 100 MB of weights), which has been re-exported to GGUF, MLX and ONNX by many hobbyists for use inside dictation apps. Whisper already contains a language detector, and most people simply use its built-in detection; the weakness reported in the faster-whisper tracker is that it only looks at the first 30 seconds, so code-switched or music-led audio gets mislabelled. Meta's MMS-LID covers up to 4017 languages but is a 1B-parameter model under a non-commercial licence. Text-only language detectors (fastText, Lingua) are a different tool and are sometimes confused with this category. There is no small, permissively licensed open model that identifies thousands of languages from audio.

## What's still missing

No small, permissively licensed audio LID covering more than about 100 languages; MMS-LID covers thousands but is 1B parameters and non-commercial. Code-switch (per-segment) detection is only a workaround on top of Whisper.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [MMS-LID (126 / 256 / 4017 languages)](#mms-lid-126--256--4017-languages) | neural-model | 4 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-NC-4.0 (non-commercial) | maintained |
| [SpeechBrain VoxLingua107 ECAPA-TDNN](#speechbrain-voxlingua107-ecapa-tdnn) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 | maintained |
| [Whisper built-in language detection](#whisper-built-in-language-detection) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser | MIT | active |
| [i-vector and phonotactic LID (Kaldi recipes)](#i-vector-and-phonotactic-lid-kaldi-recipes) | classical-method | 0.5 GB | ≤16 GB | cpu | Apache-2.0 (Kaldi) | stale |
| [SpeechBrain CommonLanguage ECAPA](#speechbrain-commonlanguage-ecapa) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | stale |
| [Whisper-medium FLEURS language-ID fine-tune](#whisper-medium-fleurs-language-id-fine-tune) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |

## Entries

### MMS-LID (126 / 256 / 4017 languages)

**neural-model** · by Meta AI · 1B params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-NC-4.0 (non-commercial) · released 2023-06 · maintained

- **What it does:** Wav2Vec2-based classifiers fine-tuned from the MMS 1B model to name the language among 126, 256 or 4017 classes.
- **Good at:** By far the widest language coverage of any open audio LID, including many low-resource languages.
- **Weak at:** Non-commercial licence; one billion parameters for a classification task; confusions between close languages grow with the class count.
- **Research note (no link, unverified):** Used mostly as a research and preprocessing tool.
- **Links:** [Hugging Face](https://huggingface.co/facebook/mms-lid-4017) · [Repo](https://github.com/facebookresearch/fairseq)
- **Popularity:** 32,207 GitHub stars · 19 Hugging Face likes · 38,046 recent downloads · licence on record: cc-by-nc-4.0

### SpeechBrain VoxLingua107 ECAPA-TDNN

**neural-model** · by SpeechBrain · about 20M (ECAPA-TDNN, estimate) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 · released 2022-03 · maintained

- **What it does:** Classifies a clip into one of 107 languages using an ECAPA-TDNN speaker-style embedding network trained on VoxLingua107 (YouTube-derived speech).
- **Good at:** Fast, tiny, runs on CPU, easy to embed; broad European, Asian and African language coverage for its size.
- **Weak at:** Short or noisy clips and closely related languages are harder; only 107 languages; trained on web video so domain shift to telephone audio is likely.
- **Research note (no link, unverified):** The Hub shows many third-party GGUF, MLX and ONNX re-exports of this model (the GGUF port has roughly 96k downloads), which suggests it is the go-to tiny LID for local dictation tools.
- **Links:** [Hugging Face](https://huggingface.co/speechbrain/lang-id-voxlingua107-ecapa) · [Repo](https://github.com/speechbrain/speechbrain) · [Home](https://cs.taltech.ee/staff/tanel.alumae/data/voxlingua107/)
- **Popularity:** 11,964 GitHub stars · 168 Hugging Face likes · 103,676 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “The model can classify a speech utterance according to the language spoken.” [source](https://huggingface.co/speechbrain/lang-id-voxlingua107-ecapa)

### Whisper built-in language detection

**neural-model** · by OpenAI (with faster-whisper and whisper.cpp ports) · 39M (tiny) to 1.5B params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser · licence: MIT · released 2022-09 · active

- **What it does:** The Whisper decoder predicts a language token from the first 30 seconds of audio; every Whisper runtime (original, faster-whisper, whisper.cpp) exposes it.
- **Good at:** No extra model to ship if you already run Whisper; about 100 languages; works in every runtime.
- **Weak at:** Only inspects the first 30 s, so music intros or code-switching cause wrong tags; people add clip selection, thresholds or a language bias to work around it.
- **What people say:** faster-whisper issues describe an English video detected as Hindi and maintainers explaining that language is predicted once from the first 30 seconds; a later change re-checks every 30 s in a multilingual mode, which one contributor called hacky but workable for code-switching.
- **Links:** [Repo](https://github.com/openai/whisper)
- **Discussion:** [1](https://github.com/SYSTRAN/faster-whisper/issues/918) · [2](https://github.com/SYSTRAN/faster-whisper/issues/265)
- **Popularity:** 114,048 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Whisper is a general-purpose speech recognition model.” [source](https://github.com/openai/whisper)
- **Discussions that name it:** [1](https://github.com/openai/whisper/pull/382)

### i-vector and phonotactic LID (Kaldi recipes)

**classical-method** · by community (Kaldi project) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 (Kaldi) · released 2015 · stale

- **What it does:** Pre-neural spoken LID: acoustic features plus GMM-UBM i-vectors or phone-recogniser output (PRLM) scored with simple classifiers; Kaldi ships recipes.
- **Good at:** Runs on a CPU with tiny models and no GPU; interpretable pipeline for research.
- **Weak at:** Clearly behind neural ECAPA and wav2vec2 models; recipes need Kaldi build skills.
- **Research note (no link, unverified):** Kept alive mostly for teaching and for embedded legacy systems.
- **Links:** [Repo](https://github.com/kaldi-asr/kaldi)
- **Popularity:** 15,518 GitHub stars

### SpeechBrain CommonLanguage ECAPA

**neural-model** · by SpeechBrain · about 20M (ECAPA-TDNN, estimate) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2022-03 · stale

- **What it does:** Older ECAPA language classifier trained on the CommonLanguage dataset (a few dozen languages).
- **Good at:** Light recipe-style baseline for read speech in the languages it covers.
- **Weak at:** Far fewer languages than the VoxLingua107 model; little recent use (under 1k downloads).
- **Research note (no link, unverified):** Superseded in practice by the VoxLingua107 model from the same group; very little discussion found.
- **Links:** [Hugging Face](https://huggingface.co/speechbrain/lang-id-commonlanguage_ecapa)
- **Popularity:** 41 Hugging Face likes · 955 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “This system is composed of an ECAPA model coupled with statistical pooling.” [source](https://huggingface.co/speechbrain/lang-id-commonlanguage_ecapa)

### Whisper-medium FLEURS language-ID fine-tune

**neural-model** · by community (sanchit-gandhi) · 0.3B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2023-02 · stale

- **What it does:** Whisper encoder fine-tuned as an audio classifier over FLEURS languages; a worked example of turning Whisper into a LID head.
- **Good at:** Shows how to re-purpose a Whisper encoder for classification with a few lines of Transformers code.
- **Weak at:** Tiny download count and no maintenance; superseded by dedicated ECAPA models for production.
- **Research note (no link, unverified):** Low usage (about 170 downloads); useful mainly as a tutorial artifact.
- **Links:** [Hugging Face](https://huggingface.co/sanchit-gandhi/whisper-medium-fleurs-lang-id)
- **Family** (as declared on Hugging Face): fine-tuned from [openai/whisper-medium](https://huggingface.co/openai/whisper-medium)
- **Popularity:** 17 Hugging Face likes · 170 recent downloads · licence on record: apache-2.0

## Where to watch

- speechbrain/speechbrain
- facebookresearch/fairseq (MMS)
- SYSTRAN/faster-whisper issues on language detection
- Hugging Face audio-classification tag
- r/LocalLLaMA and r/speechtech
