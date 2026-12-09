# Phoneme recognition, pronunciation assessment and phonetic analysis

*Family: [Speech & audio](README.md) · 12 entries · maturity: moving-fast · researched 2026-12-02*

Recognises the actual sounds (phones) in speech, aligns them to text, and measures how a speaker's pronunciation differs from a target.

**Uses:** Language-learning pronunciation feedback; Phonetic fieldwork on under-documented languages; Forced alignment for subtitles, corpora and TTS training; Disfluency-aware verbatim transcripts for clinical or speech research

## State of play

Phone recognition has two open lines: wav2vec2-based multilingual CTC models (Meta's espeak-label models, still the most downloaded) and newer purpose-built ones such as ZIPA (Zipformer, with ONNX builds for browsers and phones) and POWSM (a Whisper-style phonetic model that also does G2P). Allosaurus remains the best-known universal phone recogniser, but is GPL and quiet. For alignment, Montreal Forced Aligner (Kaldi) is the research default, with neural Charsiu and CTC-segmentation as alternatives. Pronunciation scoring has few ready-to-use open models: Hub searches return only a couple of tiny repos, so most people build on phone recognisers or Kaldi-style GOP. Praat and its Python wrapper Parselmouth remain the standard acoustic analysis tools. CrisperWhisper is the open verbatim ASR that keeps fillers and gives tight word timestamps.

## What's still missing

No small, polished open model that scores learner pronunciation per phone out of the box; available pieces are research checkpoints and phone recognisers you combine yourself.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [CrisperWhisper 2.0 and v1](#crisperwhisper-20-and-v1) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | v1: CC-BY-NC-4.0 (non-commercial); 2.0: custom licence listed as other on the Hub | active |
| [ctc-segmentation](#ctc-segmentation) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [Montreal Forced Aligner (MFA)](#montreal-forced-aligner-mfa) | tool-app | 1 GB | ≤16 GB | cpu | MIT | active |
| [PanPhon](#panphon) | library | 10 MB | ≤16 GB | cpu | MIT | active |
| [POWSM](#powsm) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | CC-BY-4.0 | active |
| [Praat and Parselmouth](#praat-and-parselmouth) | tool-app | 0.1 GB | ≤16 GB | cpu | GPL (Praat); GPL-3.0 (Parselmouth) | active |
| [wav2vec2 phoneme recognisers (xlsr-53 and lv-60 espeak-cv-ft)](#wav2vec2-phoneme-recognisers-xlsr-53-and-lv-60-espeak-cv-ft) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [wav2vec2-xls-r-300m TIMIT phoneme and L2 phoneme recognisers](#wav2vec2-xls-r-300m-timit-phoneme-and-l2-phoneme-recognisers) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 (vitouphy); slplab card has no licence tag | maintained |
| [ZIPA](#zipa) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, browser, phone | MIT | active |
| [Allosaurus](#allosaurus) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | GPL-3.0 | stale |
| [Charsiu aligner](#charsiu-aligner) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [Goodness-of-Pronunciation scoring (Kaldi recipes)](#goodness-of-pronunciation-scoring-kaldi-recipes) | classical-method | 1 GB | ≤16 GB | cpu | Apache-2.0 (Kaldi) | stale |

## Entries

### CrisperWhisper 2.0 and v1

**neural-model** · by Nyra Health / nyralabs · 1.5B params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: v1: CC-BY-NC-4.0 (non-commercial); 2.0: custom licence listed as other on the Hub · released 2024-08 · active

- **What it does:** Whisper variant that transcribes verbatim (um, uh, repetitions) with tight word-level timestamps; v1 is superseded by CrisperWhisper 2.0, which the card says is more accurate and faster.
- **Good at:** Keeps fillers and disfluencies that normal Whisper drops, making it useful for clinical and speech-research transcripts.
- **Weak at:** Non-commercial or custom licence; 1.5B parameters; verbatim output is noisier for plain captions.
- **Research note (no link, unverified):** v1 has about 430k downloads and 2.0 about 27k.
- **Links:** [Hugging Face](https://huggingface.co/nyralabs/CrisperWhisper2.0_large)
- **Popularity:** 134 Hugging Face likes · 27,261 recent downloads · licence on record: other

### ctc-segmentation

**library** · by community (lumaku, ESPnet) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2020-08 · maintained

- **What it does:** Aligns text to long audio using the CTC output of any ASR model; the tool people use to add word timestamps to CTC models such as Omnilingual ASR.
- **Good at:** Works with any CTC model, including phone recognisers.
- **Weak at:** Quality depends on the underlying CTC model.
- **What people say:** In the Omnilingual ASR tracker a user posts a ctc-segmentation shim for word timestamps and calls it a proof of concept that only works for CTC models.
- **Links:** [Repo](https://github.com/lumaku/ctc-segmentation)
- **Discussion:** [1](https://github.com/facebookresearch/omnilingual-asr/issues/3)
- **Popularity:** 348 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “CTC segmentation can be used to find utterance alignments within large audio files.” [source](https://github.com/lumaku/ctc-segmentation)
- **When to use it, from the project's page** (picked by a model, not rewritten): “CTC segmentation can be used to find utterance alignments within large audio files.” [source](https://github.com/lumaku/ctc-segmentation)
- **Discussions that name it:** [1](https://github.com/lumaku/ctc-segmentation/issues/10) · [2](https://github.com/lumaku/ctc-segmentation/issues/37) · [3](https://github.com/lumaku/ctc-segmentation/issues/36)

### Montreal Forced Aligner (MFA)

**tool-app** · by Montreal Corpus Tools · n/a (Kaldi HMM-GMM models, many pretrained languages) params · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2015-10 · active

- **What it does:** Command-line forced aligner that produces word and phone TextGrids from audio plus transcripts, with pretrained acoustic models and dictionaries and G2P for unseen words.
- **Good at:** Gold-standard alignments for phonetics and TTS data prep; many languages; GPU not needed.
- **Weak at:** Install and database errors are common; recent versions broke some language packs.
- **What people say:** Open issues include missing database tables when using Japanese models (37 comments) and multiprocessing errors on aligning long files.
- **Links:** [Repo](https://github.com/MontrealCorpusTools/Montreal-Forced-Aligner)
- **Discussion:** [1](https://github.com/MontrealCorpusTools/Montreal-Forced-Aligner/issues/548) · [2](https://github.com/MontrealCorpusTools/Montreal-Forced-Aligner/issues/590)
- **Popularity:** 1,922 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Montreal Forced Aligner: trainable text-speech alignment using Kaldi.” [source](https://github.com/MontrealCorpusTools/Montreal-Forced-Aligner)
- **Discussions that name it:** [1](https://github.com/MontrealCorpusTools/Montreal-Forced-Aligner/issues/551) · [2](https://github.com/MontrealCorpusTools/Montreal-Forced-Aligner/issues/386)

### PanPhon

**library** · by community (David Mortensen) · n/a (feature tables) params · needs about 10 MB of memory (estimate) · runs on cpu · licence: MIT · released 2016-03 · active

- **What it does:** Articulatory feature vectors for IPA segments and feature-weighted edit distance, used to compare phones and score pronunciation differences.
- **Good at:** Gives a linguistically meaningful distance between phones; light dependency.
- **Weak at:** No audio processing; needs phone transcriptions from another tool.
- **Research note (no link, unverified):** Typical companion to Epitran and phone recognisers.
- **Links:** [Repo](https://github.com/dmort27/panphon)
- **Popularity:** 342 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “PanPhon is a database of segments in the International Phonetic Alphabet (IPA) and their equivalents in terms of (articulatory) phonological features, together with a Python library for working with it.” [source](https://github.com/dmort27/panphon)
- **When to use it, from the project's page** (picked by a model, not rewritten): “The most common use of PanPhon is computing the feature error rate (FER) between a list of hypotheses (for example, the output of a grapheme-to-phoneme or speech recognition system) and a list of references, both written in IPA.” [source](https://github.com/dmort27/panphon)
- **Discussions that name it:** [1](https://github.com/dmort27/panphon/issues/24) · [2](https://github.com/dmort27/panphon/pull/38) · [3](https://github.com/dmort27/panphon/issues/17) · [4](https://github.com/dmort27/panphon/issues/16)

### POWSM

**neural-model** · by CMU WAVLab / ESPnet · about 0.35B (estimated from a 1.4 GB checkpoint) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-4.0 · released 2025-10 · active

- **What it does:** Phonetic open Whisper-style model that does phone recognition, ASR, grapheme-to-phoneme and phoneme-to-grapheme in one model; a CTC variant is also released.
- **Good at:** One model for several phone-level tasks; open data (IPAPack++).
- **Weak at:** ESPnet toolkit install; new and lightly reviewed.
- **What people say:** One user calls POWSM the best of three recent phonetic recognition releases and asks how to help people put these models to use.
- **Links:** [Hugging Face](https://huggingface.co/espnet/powsm) · [Repo](https://github.com/espnet/espnet)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48976913)
- **Popularity:** 10,029 GitHub stars · 16 Hugging Face likes · 221 recent downloads · licence on record: cc-by-4.0

### Praat and Parselmouth

**tool-app** · by Paul Boersma and David Weenink; Parselmouth by Yannick Jadoul · n/a (signal processing) params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: GPL (Praat); GPL-3.0 (Parselmouth) · released 1990s (Praat); 2017 (Parselmouth) · active

- **What it does:** Praat is the standard desktop tool for pitch, formant, intensity and spectrogram analysis and annotation; Parselmouth exposes it as a Python library.
- **Good at:** Trusted, citable phonetic measurements; scriptable.
- **Weak at:** Dated interface; Python wrapper installs fail on Windows toolchains.
- **What people say:** Parselmouth's busiest issues are installation failures and Windows DLL load errors.
- **Links:** [Repo](https://github.com/YannickJadoul/Parselmouth) · [Home](https://github.com/praat/praat.github.io)
- **Discussion:** [1](https://github.com/YannickJadoul/Parselmouth/issues/10) · [2](https://github.com/YannickJadoul/Parselmouth/issues/18)
- **Popularity:** 1,301 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/YannickJadoul/Parselmouth/issues/72) · [2](https://github.com/YannickJadoul/Parselmouth/issues/68)

### wav2vec2 phoneme recognisers (xlsr-53 and lv-60 espeak-cv-ft)

**neural-model** · by Meta AI · 0.3B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2021-12 · maintained

- **What it does:** wav2vec2 models fine-tuned with CTC to output eSpeak-style phoneme sequences from audio in many languages without a language-specific lexicon.
- **Good at:** Zero-shot cross-lingual phone output with a tiny pip-and-Transformers setup; very widely used.
- **Weak at:** Outputs eSpeak symbols (needs mapping to IPA); error-prone on accents and noisy audio; not updated since 2022.
- **Research note (no link, unverified):** The two checkpoints have about 750k and 620k downloads respectively, making them the default phoneme-recognition backbone.
- **Links:** [Hugging Face](https://huggingface.co/facebook/wav2vec2-xlsr-53-espeak-cv-ft)
- **Popularity:** 54 Hugging Face likes · 755,073 recent downloads · licence on record: apache-2.0

### wav2vec2-xls-r-300m TIMIT phoneme and L2 phoneme recognisers

**neural-model** · by community (vitouphy, slplab) · 0.3B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 (vitouphy); slplab card has no licence tag · released 2022-05 · maintained

- **What it does:** Fine-tuned wav2vec2 phone recognisers: an English TIMIT model and a robust L2-English model aimed at non-native speakers.
- **Good at:** Drop-in building blocks for pronunciation error detection in learner English.
- **Weak at:** English-focused; TIMIT-style phone set; research-grade documentation.
- **Research note (no link, unverified):** About 11k downloads for the TIMIT model.
- **Links:** [Hugging Face](https://huggingface.co/vitouphy/wav2vec2-xls-r-300m-timit-phoneme)
- **Popularity:** 33 Hugging Face likes · 11,463 recent downloads · licence on record: apache-2.0

### ZIPA

**neural-model** · by Univ. of Michigan (Jian Zhu) · small and large Zipformer variants params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, browser, phone · licence: MIT · released 2025-02 · active

- **What it does:** Family of efficient multilingual phone recognition models (CTC and transducer) trained on IPAPack++, with FP32, FP16 and INT8 ONNX exports for browsers and phones.
- **Good at:** Small and fast with ready ONNX builds; ACL 2025 paper; community MLX and quantised ports on the Hub.
- **Weak at:** Young project; users ask for timestamps, text-to-phoneme tokenisation and in-browser usage.
- **What people say:** Issues request predicted timestamps, a way to tokenise text to the same phones, and ONNX in the browser (which the README now documents).
- **Links:** [Repo](https://github.com/lingjzhu/zipa) · [Paper](https://aclanthology.org/2025.acl-long.961/)
- **Discussion:** [1](https://github.com/lingjzhu/zipa/issues/7) · [2](https://github.com/lingjzhu/zipa/issues/5) · [3](https://github.com/lingjzhu/zipa/issues/8)
- **Popularity:** 92 GitHub stars · licence on record: MIT

### Allosaurus

**neural-model** · by community (Xinjian Li, CMU) · small (hundreds of MB) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: GPL-3.0 · released 2020-02 · stale

- **What it does:** Pretrained universal phone recogniser claiming coverage of over 2000 languages, with a language-inventory prior and fine-tuning support.
- **Good at:** Easy pip install; good for fieldwork and quick phone transcripts.
- **Weak at:** Phone durations are coarse (an issue reports a constant 0.045 s); GPL; last pushed 2024.
- **What people say:** Users have tried it for a French pronunciation helper and ask about recording best practice and fine-tuning; maintainers point to a separate interspeech21 model.
- **Links:** [Repo](https://github.com/xinjli/allosaurus)
- **Discussion:** [1](https://github.com/xinjli/allosaurus/issues/50) · [2](https://github.com/xinjli/allosaurus/issues/38)
- **Popularity:** 758 GitHub stars · licence on record: GPL-3.0

### Charsiu aligner

**neural-model** · by Univ. of Michigan · wav2vec2-base sized params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2021-08 · stale

- **What it does:** Neural phonetic aligner that aligns audio to known text or to predicted phones without building a language-specific HMM.
- **Good at:** No per-corpus training; outputs TextGrids.
- **Weak at:** Not updated since 2022; links to checkpoints have rotted; TextGrid output deviates from spec per an issue.
- **What people say:** Issues report a 404 on the model download link, requests for Chinese alignment, and a TextGrid format bug.
- **Links:** [Repo](https://github.com/lingjzhu/charsiu)
- **Discussion:** [1](https://github.com/lingjzhu/charsiu/issues/41) · [2](https://github.com/lingjzhu/charsiu/issues/37)
- **Popularity:** 358 GitHub stars · licence on record: MIT

### Goodness-of-Pronunciation scoring (Kaldi recipes)

**classical-method** · by community (Kaldi project) · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 (Kaldi) · released 2012 · stale

- **What it does:** Classic pronunciation scoring: compare forced-alignment likelihoods of the intended phone against alternatives to produce per-phone scores; recipes exist for the speechocean762 learner corpus.
- **Good at:** Interpretable phone-level scores without a large model.
- **Weak at:** Needs Kaldi expertise and a trained acoustic model; recipes are research-grade.
- **Research note (no link, unverified):** Hub search for pronunciation assessment found only a couple of tiny repos, so most learner-feedback projects reimplement GOP on top of a phone recogniser.
- **Links:** [Repo](https://github.com/kaldi-asr/kaldi)
- **Popularity:** 15,518 GitHub stars

## Where to watch

- espnet/powsm
- lingjzhu/zipa
- MontrealCorpusTools
- dmort27 (Epitran, PanPhon)
- r/linguistics and r/LanguageTechnology
