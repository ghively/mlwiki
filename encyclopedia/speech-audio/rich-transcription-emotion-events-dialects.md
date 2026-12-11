# Rich transcription (emotion, events, dialects)

*Family: [Speech & audio](README.md) · 10 entries · maturity: early · researched 2026-12-02*

Goes beyond words to tag who is speaking, how they sound (emotion, arousal, sarcasm) and what else is in the audio (laughter, applause, music, coughs).

**Uses:** call-center sentiment; voice-agent perception; meeting speaker labels; accessibility captions with sound cues; research on prosody

## State of play

Open options are still scattered. SenseVoice-Small is the one small model that returns text, language, emotion and event tags together, though its event tags are coarse. emotion2vec and speechbrain or audEERING wav2vec2 classifiers handle emotion alone, mostly on acted-speech training sets that generalise poorly to real conversations. Pipecat's new Voice Reader (experimental) targets live agents by reporting tone, sarcasm, laughter and arousal for an LLM to weigh, and a classical openSMILE plus classifier pipeline is still the cheap baseline. For who-spoke-when, pyannote and NVIDIA's streaming Sortformer-based Nemotron diarization are the main open choices. Dialect handling mostly lives inside multilingual ASR such as Qwen3-ASR and Fun-ASR-Nano, not in separate models.

## What's still missing

No small open model reliably gives emotion, laughter, sarcasm and dialect labels on real conversational audio; emotion corpora are mostly acted; event tags are coarse; combined emotion plus ASR plus diarization in under 16 GB is stitched together by users.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [audEERING wav2vec2 emotion (dimensional)](#audeering-wav2vec2-emotion-dimensional) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia | non-commercial (CC BY-NC-SA per upstream; check card) | maintained |
| [Audio Spectrogram Transformer (AudioSet)](#audio-spectrogram-transformer-audioset) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia | BSD-3-Clause (check card) | maintained |
| [emotion2vec+ (seed / base / large)](#emotion2vec-seed--base--large) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | see model card (FunASR-style licence) | maintained |
| [Nemotron-3-Diarization (streaming Sortformer)](#nemotron-3-diarization-streaming-sortformer) | neural-model | 0.5 GB | ≤16 GB | nvidia, cpu, apple | OpenMDW-1.1 | active |
| [openSMILE](#opensmile) | classical-method | 50 MB | ≤16 GB | cpu, phone, mcu | source-available; free for research and personal use, commercial use needs a licence (check repo) | maintained |
| [Pipecat Tone Reader and Tagger](#pipecat-tone-reader-and-tagger) | neural-model | 0.1 GB | ≤16 GB | cpu | BSD-2-Clause | active |
| [Pipecat Voice Reader (rc6)](#pipecat-voice-reader-rc6) | neural-model | 0.2 GB | ≤16 GB | cpu | BSD-2-Clause | active |
| [pyannote speaker-diarization community-1](#pyannote-speaker-diarization-community-1) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | gated pipeline under the pyannote org (ungated community mirror exists; check card); toolkit MIT | active |
| [SenseVoice-Small (emotion and event tags)](#sensevoice-small-emotion-and-event-tags) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, mcu | FunASR model licence (other) | maintained |
| [speechbrain emotion-recognition-wav2vec2-IEMOCAP](#speechbrain-emotion-recognition-wav2vec2-iemocap) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |

## Entries

### audEERING wav2vec2 emotion (dimensional)

**neural-model** · by audEERING · about 165M params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia · licence: non-commercial (CC BY-NC-SA per upstream; check card) · released 2023 · maintained

- **What it does:** A wav2vec2 model that predicts arousal, dominance and valence as continuous values rather than fixed emotion labels.
- **Good at:** Research and prototyping of dimensional emotion; 190k downloads show wide reuse.
- **Weak at:** Non-commercial licence; trained on a limited corpus.
- **What people say:** Users report a shape error (1, 16000) versus (16000, 1) when running the model card code, which the author later fixed. Others report arousal, valence and dominance values clustered around 3.2 to 3.4 from the inference API, and ask how to run the model on a WAV file.
- **Links:** [Hugging Face](https://huggingface.co/audeering/wav2vec2-large-robust-12-ft-emotion-msp-dim)
- **Discussion:** [1](https://huggingface.co/audeering/wav2vec2-large-robust-12-ft-emotion-msp-dim/discussions/2) · [2](https://huggingface.co/audeering/wav2vec2-large-robust-12-ft-emotion-msp-dim/discussions/11) · [3](https://huggingface.co/audeering/wav2vec2-large-robust-12-ft-emotion-msp-dim/discussions/4) · [4](https://huggingface.co/audeering/wav2vec2-large-robust-12-ft-emotion-msp-dim/discussions/1)
- **Popularity:** 177 Hugging Face likes · 198,989 recent downloads · licence on record: cc-by-nc-sa-4.0

### Audio Spectrogram Transformer (AudioSet)

**neural-model** · by MIT · about 87M params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-3-Clause (check card) · released 2021 · maintained

- **What it does:** A vision-transformer-style classifier over spectrograms that tags 527 AudioSet sound classes (speech, laughter, music, sirens and more).
- **Good at:** General sound-event tagging; 1.6M downloads.
- **Weak at:** Clip-level labels, not exact timestamps; fixed 10-second windows.
- **Research note (no link, unverified):** Standard baseline in tutorials.
- **Links:** [Hugging Face](https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593)
- **Family** (as declared on Hugging Face): others here built on it: [AI-Music-Detection AST classifiers](../speech-audio/audio-deepfake-and-ai-music-detection.md#ai-music-detection-ast-classifiers), [Community fine-tunes of AST and wav2vec2 for heart sounds](../speech-audio/medical-audio-cough-heart-and-lung-sound-classification.md#community-fine-tunes-of-ast-and-wav2vec2-for-heart-sounds)
- **Popularity:** 384 Hugging Face likes · 1,576,518 recent downloads · licence on record: bsd-3-clause
- **When to use it, from the project's page** (picked by a model, not rewritten): “You can use the raw model for classifying audio into one of the AudioSet classes.” [source](https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593)

### emotion2vec+ (seed / base / large)

**neural-model** · by emotion2vec team (Alibaba and collaborators) · about 90M-300M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: see model card (FunASR-style licence) · released 2024-06 · maintained

- **What it does:** A self-supervised speech representation model and emotion classifier that labels utterances with categories such as angry, happy, neutral and sad.
- **Good at:** General-purpose emotion embeddings across languages; ONNX conversions exist.
- **Weak at:** Labels come from acted or scripted corpora and transfer unevenly to real calls.
- **What people say:** Used as the emotion backbone in many community demos; independent accuracy discussion is sparse.
- **Links:** [Hugging Face](https://huggingface.co/emotion2vec/emotion2vec_plus_large) · [Repo](https://github.com/ddlBoJack/emotion2vec)
- **Discussion:** [1](https://huggingface.co/emotion2vec/emotion2vec_plus_large/discussions/1)
- **Popularity:** 1,217 GitHub stars · 87 Hugging Face likes · 9,261 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://github.com/ddlBoJack/emotion2vec/issues/55) · [2](https://github.com/ddlBoJack/emotion2vec/issues/30)

### Nemotron-3-Diarization (streaming Sortformer)

**neural-model** · by NVIDIA · 99M params · needs about 0.5 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: OpenMDW-1.1 · released 2026-11 · active

- **What it does:** An end-to-end streaming speaker tagger that labels frames with who is speaking (overlap included), which can be combined with ASR for multi-speaker transcripts.
- **Good at:** Low-latency who-spoke-when with overlap in a 99M model; GGUF, ONNX and CoreML ports exist.
- **Weak at:** Limited number of simultaneous speakers per model; very new.
- **Research note (no link, unverified):** 440k downloads and many community ports in weeks suggest a hit.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/Nemotron-3-Diarization) · [Paper](https://arxiv.org/abs/2611.12246)
- **Popularity:** 815 Hugging Face likes · 218,851 recent downloads · licence on record: openmdw-1.1
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50170608)

### openSMILE

**classical-method** · by audEERING · needs about 50 MB of memory (estimate) · runs on cpu, phone, mcu · licence: source-available; free for research and personal use, commercial use needs a licence (check repo) · released 2010 · maintained

- **What it does:** Extracts hand-designed acoustic and prosodic features (eGeMAPS, ComParE) that are fed to simple classifiers such as SVMs for emotion, stress or paralinguistics.
- **Good at:** Tiny, explainable, CPU-only baseline that needs little training data.
- **Weak at:** Lower accuracy than self-supervised models; licence is not fully open.
- **Research note (no link, unverified):** Still the standard feature extractor in academic paralinguistics.
- **Links:** [Repo](https://github.com/audeering/opensmile)
- **Popularity:** 861 GitHub stars
- **Discussions that name it:** [1](https://github.com/audeering/opensmile/issues/43) · [2](https://github.com/audeering/opensmile/issues/35) · [3](https://github.com/audeering/opensmile/issues/5) · [4](https://github.com/audeering/opensmile/issues/36)

### Pipecat Tone Reader and Tagger

**neural-model** · by Pipecat (Daily) · 17M-32M encoders params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: BSD-2-Clause · released 2026 · active

- **What it does:** Two tiny text models: the reader infers emotion and sarcasm from the words of a user turn, and the tagger writes delivery and breath tags into an LLM reply for expressive TTS.
- **Good at:** Millisecond CPU emotion reading from transcripts; pairs with Voice Reader for audio-based tone.
- **Weak at:** English only; text-only so it misses voice cues.
- **Research note (no link, unverified):** Documented as part of Pipecat's Real-time Context Standard.
- **Links:** [Hugging Face](https://huggingface.co/pipecat-ai/tone-models)
- **Family** (as declared on Hugging Face): quantized from [jhu-clsp/ettin-encoder-17m](https://huggingface.co/jhu-clsp/ettin-encoder-17m)
- **Popularity:** 12 Hugging Face likes · licence on record: bsd-2-clause

### Pipecat Voice Reader (rc6)

**neural-model** · by Pipecat (Daily) · small Whisper-tiny-based model (tiny variant available) params · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: BSD-2-Clause · released 2026-10 · active

- **What it does:** Listens to the last 8 seconds of a user turn and returns tone (positive, neutral, sad, frustrated), sarcasm, laughter, arousal and speech rate for an LLM to read as context.
- **Good at:** Giving voice agents a cheap on-CPU sense of how the user sounds.
- **Weak at:** Labelled experimental; sarcasm rarely exceeds 0.5; readings are cues, not verdicts.
- **Research note (no link, unverified):** The card itself warns calibration may change between releases.
- **Links:** [Hugging Face](https://huggingface.co/pipecat-ai/voice-reader)
- **Family** (as declared on Hugging Face): quantized from [laion/whisper-tiny-base-emotion-voice-burst](https://huggingface.co/laion/whisper-tiny-base-emotion-voice-burst)
- **Popularity:** 30 Hugging Face likes · 4,424 recent downloads · licence on record: bsd-2-clause

### pyannote speaker-diarization community-1

**neural-model** · by pyannote · small (segmentation plus embedding pipeline) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: gated pipeline under the pyannote org (ungated community mirror exists; check card); toolkit MIT · released 2025-09 · active

- **What it does:** The most widely used open diarization pipeline: finds speech, splits speakers and assigns turns.
- **Good at:** Plug-and-play who-spoke-when; basis of WhisperX and many meeting tools.
- **Weak at:** Gated downloads need a Hugging Face token; one commenter built a CPU-only alternative that was about seven times faster.
- **What people say:** Used in live Zoom transcription pipelines together with Silero VAD and Qwen3-ASR; others build lighter VAD-based diarizers when speed matters.
- **Links:** [Hugging Face](https://huggingface.co/pyannote/speaker-diarization-community-1) · [Repo](https://github.com/pyannote/pyannote-audio)
- **Family** (as declared on Hugging Face): others here built on it: [FluidAudio (Swift / Core ML diarization)](../speech-audio/speaker-diarization-who-spoke-when.md#fluidaudio-swift--core-ml-diarization)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47233487) · [2](https://news.ycombinator.com/item?id=50366117)
- **Popularity:** 10,862 GitHub stars · 5,096 Hugging Face likes · 4,790,745 recent downloads · licence on record: cc-by-4.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50373463)

### SenseVoice-Small (emotion and event tags)

**neural-model** · by Alibaba Tongyi (FunAudioLLM) · 234M params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, mcu · licence: FunASR model licence (other) · released 2024-07 · maintained

- **What it does:** Outputs the transcript together with language ID, an emotion label and audio-event tags such as music, applause, laughter, crying, coughing and sneezing.
- **Good at:** One cheap pass for ASR plus sentiment and event markers on Chinese, Cantonese, English, Japanese and Korean.
- **Weak at:** At most one event per utterance and weaker event classification than dedicated audio-event models; the repo itself admits the gap.
- **What people say:** A Hugging Face discussion on emotion2vec calls it an all-in-one alternative that does ASR and emotion in one model.
- **Links:** [Hugging Face](https://huggingface.co/FunAudioLLM/SenseVoiceSmall) · [Repo](https://github.com/FunAudioLLM/SenseVoice)
- **Discussion:** [1](https://huggingface.co/emotion2vec/emotion2vec_plus_large/discussions/1)
- **Popularity:** 9,863 GitHub stars · 519 Hugging Face likes · 25,266 recent downloads · licence on record: other
- **When not to use it, from the project's page** (picked by a model, not rewritten): “However, due to limitations in training data and methodology, its event classification performance has some gaps compared to specialized AED models.” [source](https://huggingface.co/FunAudioLLM/SenseVoiceSmall)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41828467) · [2](https://news.ycombinator.com/item?id=41826943) · [3](https://github.com/QwenAudio/SenseVoice/pull/26)

### speechbrain emotion-recognition-wav2vec2-IEMOCAP

**neural-model** · by SpeechBrain · about 95M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2021 · stale

- **What it does:** A wav2vec2 classifier fine-tuned on the IEMOCAP acted-speech corpus for four emotions.
- **Good at:** A well-documented, permissively licensed starting point for emotion fine-tuning.
- **Weak at:** Four classes from acted data; generalises poorly to natural speech; older checkpoint.
- **Research note (no link, unverified):** Common in tutorials.
- **Links:** [Hugging Face](https://huggingface.co/speechbrain/emotion-recognition-wav2vec2-IEMOCAP) · [Repo](https://github.com/speechbrain/speechbrain)
- **Popularity:** 11,964 GitHub stars · 196 Hugging Face likes · 17,285 recent downloads · licence on record: apache-2.0

## Where to watch

- huggingface.co/pipecat-ai (voice-reader, tone-models)
- huggingface.co/emotion2vec and FunAudioLLM
- audeering/opensmile and speechbrain/speechbrain
- huggingface.co/nvidia diarization releases
- Interspeech and ICASSP paralinguistics challenges
