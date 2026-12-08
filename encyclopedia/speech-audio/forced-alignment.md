# Forced alignment

*Family: [Speech & audio](README.md) · 12 entries · maturity: mature · researched 2026-12-02*

Takes audio plus its known transcript and returns the exact start and end time of each word or phoneme.

**Uses:** Karaoke-style and word-highlighted subtitles; Audiobook and ebook synchronisation; Cutting filler words and pauses from podcasts; Phonetics research and TTS dataset preparation; Lip-sync and animation timing

## State of play

The Montreal Forced Aligner (Kaldi GMM-HMM based, MIT, v3.4.5 in November 2026, with a June 2026 paper on its state) is still the research and phonetics standard and, in an independent 2026 comparison against human word boundaries, was the most precise aligner tested. For speed and language coverage, CTC aligners built on wav2vec2 or Meta MMS (torchaudio forced_align, ctc-forced-aligner, WhisperX's alignment step, NeMo Forced Aligner) are the everyday tools, though they tend to start words late because most frames inside a word go to the blank token. New in 2026 is Qwen3-ForcedAligner-0.6B (Apache-2.0), an LLM-style aligner for 11 languages and up to five minutes of audio that reports higher timestamp accuracy than CTC and NAR baselines, though the evidence is self-reported. Whisper-derived timestamps (whisper-timestamped, stable-ts, whisper.cpp) work without a transcript but are less precise. Classical dynamic-time-warping tools (aeneas, Gentle) are still used for text-audio sync. Open problems: singing and music, noisy spontaneous speech, low-resource languages and phoneme-level accuracy.

## What's still missing

No open aligner that is permissively licensed, covers most languages, gives phone-level boundaries and is accurate on singing or noisy spontaneous speech; most multilingual CTC aligners carry non-commercial weights.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [aeneas](#aeneas) | classical-method | 0.2 GB | ≤16 GB | cpu | AGPL-3.0 | maintained |
| [ctc-forced-aligner and torchaudio forced_align (MMS aligner)](#ctc-forced-aligner-and-torchaudio-forced_align-mms-aligner) | library | 1.5 GB | ≤16 GB | cpu, nvidia, apple | BSD-2-Clause (code); aligner weights CC-BY-NC-4.0 (non-commercial) | active |
| [CTC-Segmentation (ESPnet / NeMo / SpeechBrain)](#ctc-segmentation-espnet--nemo--speechbrain) | library | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [fast-forced-aligner (CUDA kernels)](#fast-forced-aligner-cuda-kernels) | library | 2 GB | ≤16 GB | nvidia | see repo | active |
| [Gentle](#gentle) | classical-method | 1 GB | ≤16 GB | cpu | MIT | maintained |
| [Montreal Forced Aligner (MFA 3.x)](#montreal-forced-aligner-mfa-3x) | classical-method | 1 GB | ≤16 GB | cpu | MIT | active |
| [NVIDIA NeMo Forced Aligner (NFA)](#nvidia-nemo-forced-aligner-nfa) | library | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 (tool); model licences vary | maintained |
| [Qwen3-ForcedAligner-0.6B](#qwen3-forcedaligner-06b) | neural-model | 2 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 | active |
| [Rhubarb Lip Sync](#rhubarb-lip-sync) | tool-app | 0.5 GB | ≤16 GB | cpu | see repo LICENSE (not confirmed) | maintained |
| [whisper-timestamped and stable-ts (Whisper-based word times)](#whisper-timestamped-and-stable-ts-whisper-based-word-times) | library | 3 GB | ≤16 GB | cpu, nvidia, apple | AGPL-3.0 (whisper-timestamped); MIT (stable-ts, archived) | maintained |
| [WhisperX alignment (wav2vec2 CTC)](#whisperx-alignment-wav2vec2-ctc) | library | 2 GB | ≤16 GB | cpu, nvidia | BSD-2-Clause | active |
| [Charsiu](#charsiu) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | MIT | stale |

## Entries

### aeneas

**classical-method** · by Alberto Pettarin (ReadBeyond) · n/a (DTW over synthesised audio) params · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 · released 2015 · maintained

- **What it does:** Synchronises audio and text using dynamic time warping against a synthesised reading of the text, popular for audiobook and ebook sync maps.
- **Good at:** No acoustic model training; works for many languages through eSpeak voices; light CPU use.
- **Weak at:** Boundary precision is coarser than neural or Kaldi aligners; AGPL licence.
- **Research note (no link, unverified):** Long-running tool for text-audio sync of audiobooks; the repo had a push in November 2026.
- **Links:** [Repo](https://github.com/readbeyond/aeneas)
- **Popularity:** 2,881 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://github.com/readbeyond/aeneas/issues/20) · [2](https://github.com/readbeyond/aeneas/pull/90) · [3](https://github.com/readbeyond/aeneas/pull/245)

### ctc-forced-aligner and torchaudio forced_align (MMS aligner)

**library** · by MahmoudAshraf97; Meta (MMS) · MMS-300M aligner, ~0.3B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: BSD-2-Clause (code); aligner weights CC-BY-NC-4.0 (non-commercial) · released 2024-05 · active

- **What it does:** Multilingual CTC forced alignment using Meta's MMS-300M model covering about 1,100 languages, through the ctc-forced-aligner package or torchaudio's forced_align.
- **Good at:** Broadest language coverage of any open aligner; very popular (over two million downloads of the Hub aligner).
- **Weak at:** Weights are non-commercial; CTC boundary bias; character-level not phone-level.
- **What people say:** An HN commenter said facebook/mms-1b-all works 'extremely well' for multilingual alignment but is slow on CPU; another noted torchaudio.functional.forced_align gives accurate frames with simple heuristics.
- **Links:** [Hugging Face](https://huggingface.co/MahmoudAshraf/mms-300m-1130-forced-aligner) · [Repo](https://github.com/MahmoudAshraf97/ctc-forced-aligner)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50532515)
- **Popularity:** 582 GitHub stars · 107 Hugging Face likes · 2,436,973 recent downloads · licence on record: cc-by-nc-4.0
- **Discussions that name it:** [1](https://github.com/MahmoudAshraf97/ctc-forced-aligner/issues/89) · [2](https://github.com/MahmoudAshraf97/ctc-forced-aligner/pull/55) · [3](https://github.com/MahmoudAshraf97/ctc-forced-aligner/issues/97)

### CTC-Segmentation (ESPnet / NeMo / SpeechBrain)

**library** · by Lumaku (Ludwig Kürzinger) · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2020 · maintained

- **What it does:** Python package that finds utterance timestamps in long audio from the CTC output of a neural ASR model; wrapped by ESPnet asr_align.
- **Good at:** Aligning long recordings and mining corpora from audio-book style data.
- **Weak at:** Needs a CTC model for the language; not word-precise like MFA.
- **Research note (no link, unverified):** Integrated into three major toolkits, which is why it appears under other names.
- **Links:** [Repo](https://github.com/lumaku/ctc-segmentation)
- **Popularity:** 348 GitHub stars · licence on record: Apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “CTC segmentation can be used to find utterance alignments within large audio files.” [source](https://github.com/lumaku/ctc-segmentation)
- **Discussions that name it:** [1](https://github.com/lumaku/ctc-segmentation/issues/10) · [2](https://github.com/lumaku/ctc-segmentation/issues/37) · [3](https://github.com/lumaku/ctc-segmentation/issues/36)

### fast-forced-aligner (CUDA kernels)

**library** · by brthor (community) · n/a (kernel replacement for CTC alignment) params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: see repo · released 2026-10 · active

- **What it does:** Optimised CUDA kernels for the Viterbi step of CTC forced alignment, claimed to be much faster than the standard implementation.
- **Good at:** Batch alignment of large datasets on GPU.
- **Weak at:** NVIDIA only; correctness is described as measured agreement rather than guaranteed equivalence.
- **What people say:** The Show HN thread drew a comment that data on correctness was thin and the claim wishy-washy.
- **Links:** [Repo](https://github.com/brthor/fast-forced-aligner)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50310134)
- **Popularity:** 5 GitHub stars · licence on record: MIT

### Gentle

**classical-method** · by Robert Ochshorn (community) · Kaldi English acoustic model params · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2015 · maintained

- **What it does:** Kaldi-based English forced aligner with a simple web and API front end, tolerant of transcripts that do not exactly match the audio.
- **Good at:** Simple to run via Docker; robust to transcript errors; English.
- **Weak at:** English only; accuracy and tooling behind MFA 3.
- **Research note (no link, unverified):** Still pushed in 2026 (July); used in subtitle and lip-sync tool chains.
- **Links:** [Repo](https://github.com/strob/gentle)
- **Popularity:** 1,711 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/strob/gentle/issues/187) · [2](https://github.com/strob/gentle/issues/141) · [3](https://github.com/strob/gentle/issues/186)

### Montreal Forced Aligner (MFA 3.x)

**classical-method** · by Montreal Corpus Tools (McAuliffe, Sonderegger et al.) · Kaldi GMM-HMM / DNN acoustic models, tens of MB params · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2016 · active

- **What it does:** Kaldi-based aligner that produces word and phone boundaries as TextGrids, with pretrained acoustic models and dictionaries for dozens of languages, model adaptation, G2P for unseen words and training of your own models.
- **Good at:** Most precise word and phone boundaries in independent comparisons; phone-level output; CPU-only; many languages and dialects.
- **Weak at:** Needs a pronunciation dictionary or G2P and clean-ish transcripts; install and database errors are common on Windows and for Japanese models; slower than GPU CTC aligners.
- **What people say:** Its issue tracker is full of install and multiprocessing errors, misalignment around silences, and Kaldi (_kalpy) DLL problems; users still choose it because the phone-level output is better. A 2026 independent comparison found it the most precise of nine aligner setups and noted CTC aligners start words late.
- **Links:** [Repo](https://github.com/MontrealCorpusTools/Montreal-Forced-Aligner) · [Paper](https://arxiv.org/abs/2606.18466)
- **Discussion:** [1](https://github.com/MontrealCorpusTools/Montreal-Forced-Aligner/issues/386) · [2](https://github.com/MontrealCorpusTools/Montreal-Forced-Aligner/issues/731) · [3](https://arxiv.org/pdf/2610.17782)
- **Popularity:** 1,922 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/MontrealCorpusTools/Montreal-Forced-Aligner/issues/548) · [2](https://github.com/MontrealCorpusTools/Montreal-Forced-Aligner/issues/590)

### NVIDIA NeMo Forced Aligner (NFA)

**library** · by NVIDIA · uses a NeMo CTC ASR model (0.1B-1B) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 (tool); model licences vary · released 2023 · maintained

- **What it does:** Script in NeMo that aligns audio and text with CTC-based NeMo models and outputs token, word and segment timestamps in CTM and ASS (subtitle) formats.
- **Good at:** Handles long audio; subtitle-ready outputs; works with Parakeet and Canary-CTC checkpoints.
- **Weak at:** Needs the heavy NeMo install; best on languages with NeMo models.
- **Research note (no link, unverified):** A GGUF port of the Canary-CTC aligner appeared on the Hub in 2026, showing demand to run it without NeMo.
- **Links:** [Hugging Face](https://huggingface.co/cstr/canary-ctc-aligner-GGUF) · [Repo](https://github.com/NVIDIA-NeMo/Speech)
- **Family** (as declared on Hugging Face): quantized from [Canary family (canary-1b-v2, canary-qwen-2.5b, canary-1b-flash, canary-180m-flash)](../ecosystems-hubs-catalogs/nvidia-ngc-riva-tao.md#canary-family-canary-1b-v2-canary-qwen-25b-canary-1b-flash-canary-180m-flash)
- **Popularity:** 18,809 GitHub stars · 4 Hugging Face likes · 4,800 recent downloads · licence on record: cc-by-4.0

### Qwen3-ForcedAligner-0.6B

**neural-model** · by Alibaba Qwen · 0.92B params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** Non-autoregressive speech-LLM aligner that predicts timestamps for words, sentences or paragraphs in 11 languages for up to five minutes of audio, released with the Qwen3-ASR family. 4-bit MLX and GGUF builds are available.
- **Good at:** Multilingual, handles arbitrary units, simple API through the Qwen3-ASR toolkit; permissive licence.
- **Weak at:** Language list limited to 11; 5 minute cap per call; accuracy claims against MFA and CTC are self-reported on MFA-derived references; larger than CTC aligners.
- **What people say:** Hundreds of thousands of downloads in under a year with Transformers, MLX, GGUF and OpenVINO ports. The authors report beating MFA, NFA and wav2vec2 aligners, but independent work in 2026 still ranked MFA as the most precise on human labels and did not test Qwen.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B) · [Repo](https://github.com/QwenLM/Qwen3-ASR) · [Paper](https://arxiv.org/abs/2601.21337)
- **Discussion:** [1](https://arxiv.org/pdf/2610.17782)
- **Popularity:** 3,971 GitHub stars · 174 Hugging Face likes · 403,603 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/QwenLM/Qwen3-ASR/issues/55)

### Rhubarb Lip Sync

**tool-app** · by Daniel Wolf (community) · n/a (PocketSphinx) params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: see repo LICENSE (not confirmed) · released 2016 · maintained

- **What it does:** Command-line tool that aligns phonemes in a voice recording to mouth shapes, outputting TSV, XML or JSON for animation software.
- **Good at:** Cartoon and game lip-sync from English speech.
- **Weak at:** English-centred by default; other languages use a phonetic recogniser with lower quality.
- **Research note (no link, unverified):** Popular with indie animators; integrates with Spine, Moho, After Effects.
- **Links:** [Repo](https://github.com/DanielSWolf/rhubarb-lip-sync)
- **Popularity:** 2,836 GitHub stars
- **Discussions that name it:** [1](https://github.com/DanielSWolf/rhubarb-lip-sync/issues/5) · [2](https://github.com/DanielSWolf/rhubarb-lip-sync/issues/25) · [3](https://github.com/DanielSWolf/rhubarb-lip-sync/pull/175) · [4](https://news.ycombinator.com/item?id=14546368)

### whisper-timestamped and stable-ts (Whisper-based word times)

**library** · by LINAGORA (whisper-timestamped); jianfch (stable-ts) · Whisper models params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: AGPL-3.0 (whisper-timestamped); MIT (stable-ts, archived) · released 2022 · maintained

- **What it does:** Derive word timestamps from Whisper's cross-attention weights with dynamic time warping, and in stable-ts align a given transcript to audio.
- **Good at:** No extra alignment model; works with any Whisper size.
- **Weak at:** Less precise than CTC or Kaldi aligners; stable-ts was archived in May 2026; AGPL for whisper-timestamped.
- **Research note (no link, unverified):** Used in subtitle tooling; note that stable-ts is now archived while whisper-timestamped is still pushed.
- **Links:** [Repo](https://github.com/linto-ai/whisper-timestamped) · [Home](https://github.com/jianfch/stable-ts)
- **Popularity:** 2,861 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://github.com/linto-ai/whisper-timestamped/issues/64) · [2](https://github.com/linto-ai/whisper-timestamped/issues/74) · [3](https://github.com/linto-ai/whisper-timestamped/issues/108) · [4](https://github.com/linto-ai/whisper-timestamped/issues/12) · [5](https://github.com/linto-ai/whisper-timestamped/issues/4)

### WhisperX alignment (wav2vec2 CTC)

**library** · by Max Bain (community) · wav2vec2-base/large per language (95M-315M) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-2-Clause · released 2022-12 · active

- **What it does:** Runs a language-specific wav2vec2 phoneme-or-character CTC model over Whisper's transcript to produce word-level timestamps, then optionally adds speaker labels.
- **Good at:** Quick word timestamps for subtitles with minimal setup; GPU speed.
- **Weak at:** Only some languages have alignment models; CTC starts words late; breaks when upstream torch changes.
- **What people say:** A HN builder said WhisperX 'works the most reliable' for speaker-tagged transcripts; an HN commenter on word timestamps suggested wav2vec2 plus torchaudio.forced_align with nudging heuristics gets accurate results.
- **Links:** [Repo](https://github.com/m-bain/whisperX)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44643903) · [2](https://news.ycombinator.com/item?id=50532515)
- **Popularity:** 26,435 GitHub stars · licence on record: BSD-2-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47442476) · [2](https://news.ycombinator.com/item?id=48178641) · [3](https://news.ycombinator.com/item?id=47590881)

### Charsiu

**neural-model** · by Jian Zhu (University of Michigan) et al. · wav2vec2-base size params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022 · stale

- **What it does:** Neural phonetic aligner that can run with or without a transcript, with English and Mandarin checkpoints and G2P models.
- **Good at:** Transcript-free phone alignment option; MIT licence.
- **Weak at:** Repo idle since September 2022; few languages.
- **Research note (no link, unverified):** The English w2v2 FC checkpoint still gets about 90,000 Hub downloads, so people keep using it.
- **Links:** [Hugging Face](https://huggingface.co/charsiu/en_w2v2_fc_10ms) · [Repo](https://github.com/lingjzhu/charsiu)
- **Popularity:** 358 GitHub stars · 5 Hugging Face likes · 93,780 recent downloads · licence on record: MIT

## Where to watch

- MontrealCorpusTools releases and MFA model repository
- QwenLM/Qwen3-ASR
- NVIDIA NeMo tools/nemo_forced_aligner
- MahmoudAshraf97/ctc-forced-aligner
- arXiv cs.CL / eess.AS 'forced alignment' (2026 benchmark papers)
- HN 'word timestamps' threads
