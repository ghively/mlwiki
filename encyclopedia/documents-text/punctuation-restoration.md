# Punctuation restoration

*Family: [Documents & text](README.md) · 10 entries · maturity: mature · researched 2026-12-02*

Adds missing punctuation (and often capitalisation) to unpunctuated text such as speech-recognition transcripts, subtitles and scraped chat.

**Uses:** Cleaning ASR and Whisper transcripts; Subtitles and meeting notes; Making raw captions readable; Preprocessing before translation or summarising; Restoring punctuation in OCR or chat text

## State of play

Almost every system is a token classifier that predicts, after each word, which mark follows (period, comma, question mark, colon, hyphen) and sometimes whether the next word is capitalised. The long-time standard is oliverguhr's fullstop model (deepmultilingualpunctuation, four European languages, trained on Europarl speeches). In late 2026 a wave of mmBERT-based multilingual models arrived: Horizon-Labs (88 languages, drop-in label-compatible, Apache-2.0) and kanameai punct-restore (11 languages including Japanese, Chinese and Korean, MIT). Alternatives include the punctuators package (47 languages, punctuation, true-casing and sentence segmentation in one ONNX model), NVIDIA's NeMo English BERT models, rpunct for English, and Silero's non-commercial text-enhancement model. Many ASR systems now emit punctuation natively, which removes the need for a separate step, but users still report Whisper losing punctuation in places. Open problems: question marks are the rarest mark and most often missed (the fullstop author confirms a period bias on German interviews), hyphens, colons, semicolons and quotes are unreliable, informal or disfluent speech is out of domain for news-trained models, and Thai, Lao, Khmer and Burmese are largely unsupported.

## What's still missing

No open punctuation model is trained on conversational, disfluent speech across many languages; most cover only five marks, question-mark recall is weak, and there is no common real-ASR benchmark. Weights for newer LLM-based punctuators like Cadence (Indian languages) were not confirmed as released.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [fullstop-punctuation-multilang-large (deepmultilingualpunctuation)](#fullstop-punctuation-multilang-large-deepmultilingualpunctuation) | neural-model | 1.2 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [Horizon-Labs punctuation-restoration (small, base) and multilingual-punctuation-truecase](#horizon-labs-punctuation-restoration-small-base-and-multilingual-punctuation-truecase) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, browser | Apache-2.0 | active |
| [Language-specific punctuation and capitalisation models](#language-specific-punctuation-and-capitalisation-models) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia | mostly MIT or Apache-2.0; check each card | maintained |
| [NeMo punctuation_en_bert and punctuation_en_distilbert](#nemo-punctuation_en_bert-and-punctuation_en_distilbert) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | NVIDIA NGC terms (check the catalogue entry) | maintained |
| [punct-restore (mmBERT, 11 languages)](#punct-restore-mmbert-11-languages) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [punctuators (pcs_47lang and English or Romance variants)](#punctuators-pcs_47lang-and-english-or-romance-variants) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [Silero text enhancement (silero_te)](#silero-text-enhancement-silero_te) | neural-model | ? | ? | cpu | CC-BY-NC-4.0 (non-commercial; the repo licence file was not retrieved, verify) | maintained |
| [Whisper-class ASR with built-in punctuation](#whisper-class-asr-with-built-in-punctuation) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple, phone | MIT (Whisper); CC-BY-4.0 (Canary on its card) | active |
| [xlm-roberta_punctuation_fullstop_truecase (pcs_47lang ONNX)](#xlm-roberta_punctuation_fullstop_truecase-pcs_47lang-onnx) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [rpunct (bert-restore-punctuation)](#rpunct-bert-restore-punctuation) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia | MIT | stale |

## Entries

### fullstop-punctuation-multilang-large (deepmultilingualpunctuation)

**neural-model** · by Oliver Guhr · 0.56B (XLM-RoBERTa-large); base variants 277M params · needs about 1.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2022-03 · maintained

- **What it does:** A token classifier that restores period, comma, question mark, hyphen and colon in English, Italian, French and German, trained on Europarl political speeches; used through the deepmultilingualpunctuation package. ONNX, safetensors and CrispASR GGUF builds were contributed by users.
- **Good at:** Long-standing default with a clear licence and a simple pip package.
- **Weak at:** Hyphens and colons are weak; question-mark recall suffers (period bias in German interviews); political-speech training domain; the package needs transformers 4.x because v5 removed an argument it uses; author says he does not plan to upgrade.
- **What people say:** One Hub user compares it with felflare's rpunct for fixing Whisper transcripts and feels rpunct is slightly better; another reports it uses periods instead of question marks in German interviews, and the author explains question marks are the rarest label in the training data. Someone contributed a GGUF so it can serve as a drop-in --punc-model in CrispASR.
- **Links:** [Hugging Face](https://huggingface.co/oliverguhr/fullstop-punctuation-multilang-large) · [Repo](https://github.com/oliverguhr/deepmultilingualpunctuation)
- **Discussion:** [1](https://huggingface.co/oliverguhr/fullstop-punctuation-multilang-large/discussions/7) · [2](https://huggingface.co/oliverguhr/fullstop-punctuation-multilang-large/discussions/11) · [3](https://huggingface.co/oliverguhr/fullstop-punctuation-multilang-large/discussions/14)
- **Popularity:** 172 GitHub stars · 182 Hugging Face likes · 670,429 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/oliverguhr/deepmultilingualpunctuation/issues/3) · [2](https://github.com/oliverguhr/deepmultilingualpunctuation/issues/19) · [3](https://github.com/oliverguhr/deepmultilingualpunctuation/issues/18) · [4](https://github.com/oliverguhr/deepmultilingualpunctuation/issues/5) · [5](https://github.com/oliverguhr/deepmultilingualpunctuation/issues/13)

### Horizon-Labs punctuation-restoration (small, base) and multilingual-punctuation-truecase

**neural-model** · by Horizon-Labs · 141M (small) / 307M (base), mmBERT params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** mmBERT token classifiers predicting . , ? : - after each word across 88 languages, label-compatible as a drop-in for deepmultilingualpunctuation; sister truecase models also restore capitalisation. ONNX int8 and Transformers.js supported.
- **Good at:** Widest language coverage among open punctuation models, small CPU-friendly sizes, long text via overlapping chunks.
- **Weak at:** Only five marks (no exclamation marks, semicolons, quotes, brackets); colon and hyphen less reliable; accuracy drops on lowercased text and disfluent speech; Thai, Lao, Khmer, Burmese and Tibetan unsupported; benchmarks self-reported.
- **What people say:** No third-party threads yet; the card positions it as the answer to the transformers-5 incompatibility of the older package.
- **Links:** [Hugging Face](https://huggingface.co/Horizon-Labs/punctuation-restoration-base)
- **Family** (as declared on Hugging Face): quantized from [mmBERT (small, base)](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#mmbert-small-base)
- **Discussion:** [1](https://huggingface.co/Horizon-Labs/multilingual-punctuation-truecase-base)
- **Popularity:** 4 Hugging Face likes · 1,735 recent downloads · licence on record: apache-2.0

### Language-specific punctuation and capitalisation models

**neural-model** · by community (UMUTeam, VOCALINLP, p208p2002, raynardj, ParsBERT, rubert and others) · 64M-178M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia · licence: mostly MIT or Apache-2.0; check each card · released 2022-2026 · maintained

- **What it does:** Single-language BERT/T5 fine-tunes: Chinese wiki punctuation, Classical Chinese (guwen-biaodian), Persian, Russian, Bangla, Turkish, Portuguese, Spanish, Catalan and Galician capitalisation-plus-punctuation, Nepali mT5 and Finnish T5 casing.
- **Good at:** Language-specific accuracy where multilingual models are weak, including languages without spaces or with unique marks.
- **Weak at:** Uneven documentation and maintenance; each is one language and one domain.
- **Research note (no link, unverified):** No threads found; usage is visible through modest downloads.
- **Links:** [Hugging Face](https://huggingface.co/p208p2002/zh-wiki-punctuation-restore)
- **Popularity:** 12 Hugging Face likes · 40,009 recent downloads

### NeMo punctuation_en_bert and punctuation_en_distilbert

**neural-model** · by NVIDIA · BERT-base (checkpoint 387 MB) and DistilBERT params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: NVIDIA NGC terms (check the catalogue entry) · released unknown · maintained

- **What it does:** English models with two token-classification heads, one for punctuation (comma, period, question mark) and one for capitalisation, loaded with the NeMo toolkit.
- **Good at:** Integrates with NeMo ASR pipelines; capitalisation included.
- **Weak at:** Only three marks; needs the NeMo framework; English only; catalogue entry last modified in 2023.
- **Research note (no link, unverified):** Referenced in NeMo docs and tutorials; I found no recent community comparisons.
- **Links:** [Home](https://catalog.ngc.nvidia.com/orgs/nvidia/teams/nemo/models/punctuation_en_distilbert)

### punct-restore (mmBERT, 11 languages)

**neural-model** · by kanameai · 308M (base) / 141M (small) params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2026-11 · active

- **What it does:** Restores commas, periods, question and exclamation marks, colons and capitalisation of word starts for Japanese, Chinese, Korean, English, German, French, Spanish, Italian, Portuguese, Dutch and Russian; the small model is about 0.5 GB for CPU or low-memory use.
- **Good at:** CJK coverage plus capitalisation in one MIT-licensed model; aimed at Whisper and other ASR cleanup.
- **Weak at:** No quotes, brackets, ellipses or Spanish inverted marks; exclamation and colon weak; acronyms get only the first letter capitalised ('Nasa'); not yet measured on real ASR output; trained on literary and Tatoeba text.
- **Research note (no link, unverified):** A brand-new repo with no community feedback yet; the README warns against use for legal or medical transcripts without human review.
- **Links:** [Repo](https://github.com/kanameai/punct-restore)
- **Popularity:** licence on record: MIT
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Do not use for legal or medical transcripts without human review.” [source](https://github.com/kanameai/punct-restore)

### punctuators (pcs_47lang and English or Romance variants)

**neural-model** · by 1-800-BAD-CODE · XLM-RoBERTa-based ONNX (size not stated on card) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2023-05 · maintained

- **What it does:** One ONNX model per language group that does punctuation, true-casing and sentence-boundary detection together for 47 languages, run through the punctuators PyPI package or directly with onnxruntime and SentencePiece; there is also a standalone sentence-boundary model.
- **Good at:** Three tasks at once; ONNX makes CPU deployment simple; many languages.
- **Weak at:** News-trained and the card says it may not do well on conversational text and is unlikely to be production quality; over-predicts Spanish inverted question marks and commas; long inputs must be chunked; some outputs are partial sentences.
- **What people say:** A Hub thread reports partial sentences in the output list; kanameai's README benchmarks against it, which shows it is still the multilingual reference.
- **Links:** [Hugging Face](https://huggingface.co/1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase) · [Repo](https://github.com/1-800-BAD-CODE/punctuators)
- **Discussion:** [1](https://huggingface.co/1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase/discussions/1) · [2](https://github.com/kanameai/punct-restore)
- **Popularity:** 33 GitHub stars · 71 Hugging Face likes · 269,565 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/1-800-BAD-CODE/punctuators/issues/1) · [2](https://github.com/1-800-BAD-CODE/punctuators/issues/2)

### Silero text enhancement (silero_te)

**neural-model** · by Silero · not stated params · memory need unknown · runs on cpu · licence: CC-BY-NC-4.0 (non-commercial; the repo licence file was not retrieved, verify) · released unknown · maintained

- **What it does:** Restores capital letters and basic punctuation for Russian, English, German and Spanish, loaded through torch hub or the silero pip package.
- **Good at:** Convenient torch-hub use alongside Silero's ASR and TTS.
- **Weak at:** Four languages; non-commercial licence; limited documentation.
- **Research note (no link, unverified):** I found no threads discussing its quality.
- **Links:** [Repo](https://github.com/snakers4/silero-models) · [Home](https://pypi.org/project/silero/0.5.1/)
- **Popularity:** 6,241 GitHub stars

### Whisper-class ASR with built-in punctuation

**neural-model** · by OpenAI (Whisper); NVIDIA (Canary, Parakeet) · 39M to 1B+ depending on model params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: MIT (Whisper); CC-BY-4.0 (Canary on its card) · released 2022 · active

- **What it does:** Speech models whose transcripts already contain punctuation and capitalisation, which avoids a separate restoration step; GGUF and CrispASR builds make them easy to run locally.
- **Good at:** One model, one pass; punctuation conditioned on audio prosody.
- **Weak at:** Punctuation can degrade or vanish mid-transcript; not usable for text that is already transcribed.
- **What people say:** A Hub user fixing his own Whisper transcripts reports that Whisper starts losing the ability to punctuate in some cases, which is why he runs a separate punctuator.
- **Links:** [Hugging Face](https://huggingface.co/handy-computer/canary-1b-v2-gguf)
- **Family** (as declared on Hugging Face): quantized from [Canary family (canary-1b-v2, canary-qwen-2.5b, canary-1b-flash, canary-180m-flash)](../ecosystems-hubs-catalogs/nvidia-ngc-riva-tao.md#canary-family-canary-1b-v2-canary-qwen-25b-canary-1b-flash-canary-180m-flash)
- **Discussion:** [1](https://huggingface.co/oliverguhr/fullstop-punctuation-multilang-large/discussions/7)
- **Popularity:** 3 Hugging Face likes · 671,603 recent downloads · licence on record: cc-by-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Canary-1b-v2 is an encoder-decoder architecture featuring a FastConformer Encoder \ and a Transformer Decoder \.” [source](https://huggingface.co/handy-computer/canary-1b-v2-gguf)

### xlm-roberta_punctuation_fullstop_truecase (pcs_47lang ONNX)

**neural-model** · by 1-800-BAD-CODE · XLM-RoBERTa-base class params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2023-05 · maintained

- **What it does:** A single ONNX model for 47 languages that restores punctuation, true-casing and sentence boundaries together; the weights behind the punctuators package's multilingual model.
- **Good at:** One model for punctuation, capitalisation and sentence boundaries; very high usage.
- **Weak at:** Trained on written text, not disfluent speech; ONNX/NeMo packaging is fiddlier than Transformers.
- **Links:** [Hugging Face](https://huggingface.co/1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase)
- **Popularity:** 71 Hugging Face likes · 269,565 recent downloads · licence on record: apache-2.0

### rpunct (bert-restore-punctuation)

**neural-model** · by felflare · BERT-base (about 110M) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2021 · stale

- **What it does:** English punctuation and truecasing from a bert-base-uncased fine-tune on Yelp reviews, restoring ! ? . , - : ; ' and upper-casing words; works on arbitrarily long text.
- **Good at:** English in one pass, including capitalisation; popular for tidying Whisper transcripts.
- **Weak at:** Trained on product reviews; hyphen and semicolon are essentially not learned and exclamation marks are weak; no maintenance.
- **What people say:** A Hub user fixing Whisper transcripts for their YouTube channel prefers it slightly over the fullstop model; ten Spaces use it.
- **Links:** [Hugging Face](https://huggingface.co/felflare/bert-restore-punctuation)
- **Discussion:** [1](https://huggingface.co/oliverguhr/fullstop-punctuation-multilang-large/discussions/7)
- **Popularity:** 69 Hugging Face likes · 2,253 recent downloads · licence on record: mit
- **When to use it, from the project's page** (picked by a model, not rewritten): “This model is intended for direct use as a punctuation restoration model for the general English language.” [source](https://huggingface.co/felflare/bert-restore-punctuation)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=32994972)

## Where to watch

- Horizon-Labs, kanameai and 1-800-BAD-CODE on the Hub
- oliverguhr/deepmultilingualpunctuation issues (transformers 5 compatibility)
- NeMo punctuation-and-capitalisation docs
- ASR transcript post-processing papers (e.g. Cadence on Indian languages)
