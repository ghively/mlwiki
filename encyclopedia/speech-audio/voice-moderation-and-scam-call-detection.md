# Voice moderation and scam-call detection

*Family: [Speech & audio](README.md) · 8 entries · maturity: early · researched 2026-12-02*

Flags toxic or abusive speech in live voice chat and spots scam-style calls, using audio classifiers, speech-to-text plus text classifiers, or simple behavioural rules.

**Uses:** Moderating in-game and social voice chat at scale; Warning a user mid-call about a likely scam; Screening for synthetic or cloned voices; Flagging a call when a banking app is opened during an unknown call

## State of play

The one serious open release is Roblox's voice-safety classifier, shipped three times: a WavLM-base fine-tune, a distilled eight-language version and a 30-language version, each scoring toxicity classes directly from 16 kHz audio. Scam-call detection is far thinner: phone vendors run it on closed on-device models, while the open side is mostly small community repos, text classifiers on call transcripts and a rule-based Android app. A practical open stack is speech-to-text, then a text toxicity or scam classifier, plus an anti-spoofing model for cloned voices; separate catalog entries cover speech recognition and audio deepfake detection. Open problems are thresholds tuned to one platform's policy, language coverage, false positives on banter, and a lack of real scam-call audio to train on.

## What's still missing

No open, real-audio scam-call classifier from a serious team. Phone-vendor scam detection is closed, so open options are community text classifiers, behavioural rule engines and the general-purpose pipeline of speech-to-text plus an LLM or text classifier. Roblox's classifiers are policy-specific, not general moderation models.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Detoxify (text toxicity on transcripts)](#detoxify-text-toxicity-on-transcripts) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [Roblox voice-safety-classifier v3](#roblox-voice-safety-classifier-v3) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [Saaya (on-device scam-call warning for Android)](#saaya-on-device-scam-call-warning-for-android) | tool-app | 0.1 GB | ≤16 GB | phone | No licence file listed | active |
| [AASIST (anti-spoofing)](#aasist-anti-spoofing) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [Caller-dialogue scam classifiers (BothBosu)](#caller-dialogue-scam-classifiers-bothbosu) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 (BERT variant) | stale |
| [Roblox voice-safety-classifier v1](#roblox-voice-safety-classifier-v1) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | CC-BY-SA-3.0 | superseded |
| [Roblox voice-safety-classifier v2](#roblox-voice-safety-classifier-v2) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | CC-BY-SA-3.0 | superseded |
| [SSL anti-spoofing (wav2vec 2.0 plus AASIST)](#ssl-anti-spoofing-wav2vec-20-plus-aasist) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | MIT | stale |

## Entries

### Detoxify (text toxicity on transcripts)

**neural-model** · by Unitary · about 110M to 280M depending on variant params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2020 · active

- **What it does:** Text classifiers trained on the Jigsaw toxic-comment challenges, used after speech-to-text to moderate voice chat or call transcripts.
- **Good at:** A standard, light second stage after any ASR model.
- **Weak at:** Loses tone and non-lexical cues, inherits ASR errors, and was trained on comment threads rather than speech.
- **What people say:** Users hit import errors when loading Detoxify models through torch.hub, which was addressed in a later change. Another change added the ability to load the model offline from a local path.
- **Links:** [Repo](https://github.com/unitaryai/detoxify)
- **Discussion:** [1](https://github.com/unitaryai/detoxify/pull/20) · [2](https://github.com/unitaryai/detoxify/pull/39)
- **Popularity:** 1,322 GitHub stars · licence on record: Apache-2.0

### Roblox voice-safety-classifier v3

**neural-model** · by Roblox · 320M params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2026-05 · active

- **What it does:** Transformer distilled from a larger teacher on about 300K hours of Roblox voice chat. It scores up to 30 seconds of 16 kHz audio against abuse heads (discrimination, harassment, sexual content, illegal and regulated content, dating and romantic, profanity, privacy and personal-information requests, disruptive audio) and reports language.
- **Good at:** Direct audio-in toxicity scoring across 30 languages without a transcription step; calibrated per language to a low false-positive operating point.
- **Weak at:** Calibrated to Roblox's voice chat and policy; recall is much lower in some languages than others and the labels reflect one platform's rules.
- **What people say:** Earlier-version discussions asked for the smaller distilled model, and the team's later releases answered that.
- **Links:** [Hugging Face](https://huggingface.co/Roblox/voice-safety-classifier-v3) · [Repo](https://github.com/Roblox/voice-safety-classifier)
- **Discussion:** [1](https://huggingface.co/Roblox/voice-safety-classifier/discussions/1)
- **Popularity:** 105 GitHub stars · 7 Hugging Face likes · 159 recent downloads · licence on record: apache-2.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The maximum supported audio duration is 30s.” [source](https://huggingface.co/Roblox/voice-safety-classifier-v3)

### Saaya (on-device scam-call warning for Android)

**tool-app** · by community (OrangeAKA) · n/a (rule engine, no ML model) params · needs about 0.1 GB of memory (estimate) · runs on phone · licence: No licence file listed · released 2026-04 · active

- **What it does:** Android service that, after you answer a call from an unknown number, watches whether you open a banking, UPI or remote-access app, then shows a warning overlay, speaks a Hindi warning and texts a guardian contact, all on the device.
- **Good at:** A privacy-friendly rule-based approach that targets the moment of money transfer rather than the audio.
- **Weak at:** Does not listen to the call, is tuned to Indian scam patterns, and is a one-person project.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/OrangeAKA/saaya)
- **Popularity:** 2 GitHub stars

### AASIST (anti-spoofing)

**neural-model** · by NAVER CLOVA · about 0.3M (AASIST-L about 0.1M) params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022 · stale

- **What it does:** Graph-attention network over raw audio that tells bona fide speech from spoofed or synthetic speech, the standard baseline for call screening against cloned voices.
- **Good at:** Very small and fast; easy to reproduce.
- **Weak at:** Trained on ASVspoof-style data, so new voice generators and phone codecs hurt it; no commits since 2023.
- **Research note (no link, unverified):** The Audio deepfake detection category covers this area in more depth.
- **Links:** [Repo](https://github.com/clovaai/aasist)
- **Popularity:** 318 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/clovaai/aasist/issues/7) · [2](https://github.com/clovaai/aasist/issues/11) · [3](https://github.com/clovaai/aasist/issues/5)

### Caller-dialogue scam classifiers (BothBosu)

**neural-model** · by community (BothBosu) · about 110M (BERT variant); smaller for LSTM, GRU and CNN variants params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 (BERT variant) · released 2024-05 · stale

- **What it does:** Several text classifiers (BERT, LSTM, GRU, CNN) that label a caller-dialogue transcript as scam or legitimate.
- **Good at:** A simple starting point for a transcript-based scam flag.
- **Weak at:** The cards report flawless results on their own split and are otherwise blank, which suggests small easy data; do not trust on real calls without testing.
- **Research note (no link, unverified):** Downloads are in single digits.
- **Links:** [Hugging Face](https://huggingface.co/BothBosu/bert-caller-dialogue-scam-classifier-v1.0)
- **Family** (as declared on Hugging Face): fine-tuned from [BERT (base uncased/cased, large, multilingual)](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#bert-base-uncasedcased-large-multilingual)
- **Popularity:** 6 recent downloads · licence on record: apache-2.0

### Roblox voice-safety-classifier v1

**neural-model** · by Roblox · 95M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-SA-3.0 · released 2024-06 · superseded

- **What it does:** WavLM base-plus fine-tuned on 2,374 hours of voice chat for six labels: profanity, dating and sexting, racist, bullying, other and no violation.
- **Good at:** The original open release with a published human-labelled evaluation set and an explanatory blog post.
- **Weak at:** English only, labels came from a synthetic pipeline, and it has been replaced twice.
- **What people say:** A reader of the blog post asked whether the distilled model would be published; that arrived with v2.
- **Links:** [Hugging Face](https://huggingface.co/Roblox/voice-safety-classifier)
- **Discussion:** [1](https://huggingface.co/Roblox/voice-safety-classifier/discussions/1)
- **Popularity:** 41 Hugging Face likes · 71 recent downloads · licence on record: cc-by-sa-3.0

### Roblox voice-safety-classifier v2

**neural-model** · by Roblox · 120M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-SA-3.0 · released 2025-04 · superseded

- **What it does:** WavLM-architecture model distilled from a larger teacher on over 100K hours of voice chat; supports English, Spanish, German, French, Portuguese, Italian, Korean and Japanese with six toxicity classes.
- **Good at:** Smaller than v3 and still multilingual for the major languages.
- **Weak at:** Superseded by v3, and the share-alike licence is stricter than v3's Apache-2.0.
- **Research note (no link, unverified):** Community ONNX conversions exist on the Hub for browser or CPU use.
- **Links:** [Hugging Face](https://huggingface.co/Roblox/voice-safety-classifier-v2)
- **Popularity:** 17 Hugging Face likes · 115 recent downloads · licence on record: cc-by-sa-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “We present a voice-safety classification model that can be used for voice-toxicity detection and classification.” [source](https://huggingface.co/Roblox/voice-safety-classifier-v2)

### SSL anti-spoofing (wav2vec 2.0 plus AASIST)

**neural-model** · by Hemlata Tak et al. · about 300M+ (XLS-R front end) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022 · stale

- **What it does:** Feeds wav2vec 2.0 XLS-R features into an AASIST back end with data augmentation to detect speech deepfakes.
- **Good at:** More robust to unseen attacks than raw-audio baselines in the authors' tests.
- **Weak at:** Much heavier than AASIST and dormant since 2023.
- **Links:** [Repo](https://github.com/TakHemlata/SSL_Anti-spoofing)
- **Popularity:** 187 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/TakHemlata/SSL_Anti-spoofing/issues/4) · [2](https://github.com/TakHemlata/SSL_Anti-spoofing/issues/2)

## Where to watch

- Roblox research blog and the Roblox/voice-safety-classifier repos
- ASVspoof and Interspeech source-tracing challenges
- r/LocalLLaMA and r/selfhosted for call-screening pipelines
- Hugging Face audio-classification and deepfake tags
