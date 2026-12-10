# Dictation transcript clean-up and rewrite models

*Family: [How people use them (app-level categories)](README.md) · 14 entries · maturity: moving-fast · researched 2026-12-02*

Takes the raw text from a speech recogniser and removes fillers, resolves spoken self-corrections, adds punctuation and capitalisation, converts spoken numbers, and optionally restyles for the destination app.

**Uses:** Push-to-talk dictation into email, chat and code editors; Cleaning meeting or voice-note transcripts; Spoken list and punctuation commands; Replacing paid cleanup in tools like Wispr Flow and Superwhisper

## State of play

In the last few months a cluster of 0.6B to 4B fine-tunes has appeared whose only job is to clean dictation: Superwhisper's S1-mini, Herald's 1.7B, Umless-Lite, Glimpse C1, and several one-person Qwen3 and Qwen3.5 LoRAs. Most are trained on synthetic or templated data, are English only and are not benchmarked independently, and their cards warn they can drop negations, change numbers or answer a dictated question instead of cleaning it. Apps therefore wrap them in guards: Umless checks the output for invented names or numbers and falls back to rules, and Whispering skips cleanup for very short text or when the answer looks wrong. Older non-LLM pieces still do the punctuation, casing and spoken-number conversion work cheaply: encoder punctuation models and NVIDIA's finite-state inverse text normalisation. Users on Hacker News keep asking for filler removal and mid-sentence correction and report that a transformation step sometimes answers the dictation instead of rewriting it.

## What's still missing

No independent, real-speech evaluation of any cleanup model; all cards use synthetic or templated data and admit dropped negations or invented numbers. English dominates; non-English cleanup is thin. No shared prompt format or evaluation set across apps. This overlaps the existing Desktop dictation apps and Punctuation restoration categories, so these entries focus on the LLM cleanup stage.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [dictation-cleanup-qwen3.5-4b](#dictation-cleanup-qwen35-4b) | neural-model | 3.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [fullstop-punctuation-multilang-large](#fullstop-punctuation-multilang-large) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [Glimpse C1 2B](#glimpse-c1-2b) | neural-model | 4.5 GB | ≤16 GB | apple, nvidia, amd | Custom Glimpse C1 licence (free in the Glimpse app and for personal use; redistribution, hosting and training on outputs need written permission); base is Apache-2.0 | active |
| [Handy (with optional LLM post-processing)](#handy-with-optional-llm-post-processing) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT (name and logo not open) | active |
| [herald-cleanup-1.7B](#herald-cleanup-17b) | neural-model | 2.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [NeMo text processing (inverse text normalization)](#nemo-text-processing-inverse-text-normalization) | classical-method | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [punctuators (punctuation_fullstop_truecase)](#punctuators-punctuation_fullstop_truecase) | neural-model | 1 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [qwen3-0.6b-dictation-polish](#qwen3-06b-dictation-polish) | neural-model | 1 GB | ≤16 GB | cpu, phone, apple, nvidia | Apache-2.0 | active |
| [S1-mini](#s1-mini) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 plus a clause that it must keep the name S1-mini by Superwhisper | active |
| [Sumi](#sumi) | tool-app | ? | ? | apple, nvidia, cpu | GPL-3.0 | active |
| [Umless-Lite-0.8B (and Umless app)](#umless-lite-08b-and-umless-app) | neural-model | 1 GB | ≤16 GB | cpu, apple, nvidia | Apache-2.0 (bundled Parakeet CC-BY-4.0, Whisper MIT, Qwen Apache-2.0) | active |
| [utter-dictation-cleanup (Qwen3-1.7B)](#utter-dictation-cleanup-qwen3-17b) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Whispering (Epicenter)](#whispering-epicenter) | tool-app | ? | ? | cpu, apple, nvidia, browser | AGPL-3.0 (parent repository epicenter) | active |
| [transcription-cleanup-llama3.2-1b](#transcription-cleanup-llama32-1b) | neural-model | 1 GB | ≤16 GB | apple | unknown (not shown on the card) | stale |

## Entries

### dictation-cleanup-qwen3.5-4b

**neural-model** · by community (hasanchadaram) · 4B params · needs about 3.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** Qwen3.5-4B LoRA that edits dictated text: strips fillers, applies self-corrections and spoken punctuation, and formats lists and email bodies while keeping names, numbers and negation.
- **Good at:** Q4_K_M file about 2.6 GiB; the card is unusually frank about its limits.
- **Weak at:** Trained on about 2,500 synthetic English examples from 98 templates; no formal benchmark; may invent words, change numbers, lose negation or answer a question instead of cleaning it.
- **Research note (no link, unverified):** The author recommends keeping the original transcript and reviewing edits.
- **Links:** [Hugging Face](https://huggingface.co/hasanchadaram/dictation-cleanup-qwen3.5-4b-gguf)
- **Family** (as declared on Hugging Face): fine-tuned from [unsloth/Qwen3.5-4B](https://huggingface.co/unsloth/Qwen3.5-4B)
- **Popularity:** 448 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “This model works on text produced by a speech-to-text system, not on audio.” [source](https://huggingface.co/hasanchadaram/dictation-cleanup-qwen3.5-4b-gguf)

### fullstop-punctuation-multilang-large

**neural-model** · by oliverguhr · 0.6B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022 · maintained

- **What it does:** Token-classification model that restores punctuation in transcribed speech for English, German, French and Italian via the deepmultilingualpunctuation package.
- **Good at:** Most downloaded punctuation restorer; works on any length text.
- **Weak at:** Trained on parliamentary speech so other domains vary; colons and hyphens are unreliable; no casing or filler removal.
- **What people say:** Users ask whether only sentence-ending full stops can be restored, since the model predicts all punctuation marks. One thread compares it with felflare/bert-restore-punctuation and says the other model worked better on Whisper transcripts. A German-language report says the model over-predicts periods in interview transcripts. One thread asks about hosted inference, which is answered.
- **Links:** [Hugging Face](https://huggingface.co/oliverguhr/fullstop-punctuation-multilang-large)
- **Discussion:** [1](https://huggingface.co/oliverguhr/fullstop-punctuation-multilang-large/discussions/3) · [2](https://huggingface.co/oliverguhr/fullstop-punctuation-multilang-large/discussions/7) · [3](https://huggingface.co/oliverguhr/fullstop-punctuation-multilang-large/discussions/11) · [4](https://huggingface.co/oliverguhr/fullstop-punctuation-multilang-large/discussions/4)
- **Popularity:** 182 Hugging Face likes · 670,429 recent downloads · licence on record: mit

### Glimpse C1 2B

**neural-model** · by Glimpse · 2B (LoRA on a ternary 2-bit Bonsai base) params · needs about 4.5 GB of memory (estimate) · runs on apple, nvidia, amd · licence: Custom Glimpse C1 licence (free in the Glimpse app and for personal use; redistribution, hosting and training on outputs need written permission); base is Apache-2.0 · released 2026-10 · active

- **What it does:** Cleanup adapter that removes false starts, resolves corrections, adds punctuation, handles spoken commands such as bullet lists and follows writing modes from formal email to chat.
- **Good at:** Very compact ternary base; runs in the Glimpse app on Mac (Metal) and Windows (Vulkan).
- **Weak at:** Can miss a correction in long tangled dictation; follows modes in about four of five held-out cases per the card; works best only with Glimpse's own prompt; restrictive licence.
- **Research note (no link, unverified):** Essentially an app-bundled model.
- **Links:** [Hugging Face](https://huggingface.co/Glimpse-Dictation/Glimpse-C1-2B)
- **Family** (as declared on Hugging Face): adapter on [prism-ml/Ternary-Bonsai-2-2B-mlx-2bit](https://huggingface.co/prism-ml/Ternary-Bonsai-2-2B-mlx-2bit)
- **Popularity:** 1 Hugging Face likes · 923 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “It turns raw dictation into clean text, entirely on your computer.” [source](https://huggingface.co/Glimpse-Dictation/Glimpse-C1-2B)

### Handy (with optional LLM post-processing)

**tool-app** · by CJ Pais (community) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT (name and logo not open) · released 2025-06 · active

- **What it does:** Free offline push-to-talk dictation app (Whisper, Parakeet, Silero VAD) for Windows, macOS and Linux with a custom-words list and an alpha LLM post-processing step before pasting.
- **Good at:** Fast, minimal and forkable; Parakeet V3 is widely praised as more accurate than macOS dictation; MIT licence.
- **Weak at:** Cleanup is hidden in a debug menu as alpha; Wayland and Windows-administrator paste limits; Bluetooth headset latency on macOS.
- **What people say:** HN commenters call it fast and streamlined, compare it favourably to paid Superwhisper, Wispr Flow and VoiceInk, and say OpenWhispr is more flexible with bring-your-own-key LLM cleanup. Users want coding-aware output such as turning spoken commands into shell syntax.
- **Links:** [Repo](https://github.com/cjpais/Handy) · [Home](https://handy.computer/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46628397)
- **Popularity:** 41,234 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/cjpais/Handy/issues/502) · [2](https://github.com/cjpais/Handy/issues/261) · [3](https://github.com/cjpais/Handy/issues/96)

### herald-cleanup-1.7B

**neural-model** · by herald-dictation (community) · 1.7B params · needs about 2.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** Qwen3-1.7B LoRA fine-tune for the Herald offline dictation app; fixes punctuation, capitalisation, fillers and spoken corrections and returns only the cleaned text.
- **Good at:** About 1.8 GB Q8 file, aimed at 8 to 16 GB computers; trained on public speech transcripts plus synthetic dictations, with no personal data.
- **Weak at:** English only; run with thinking disabled; single quant published.
- **Research note (no link, unverified):** Very few downloads so far.
- **Links:** [Hugging Face](https://huggingface.co/herald-dictation/herald-cleanup-1.7B-GGUF)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-1.7B](../tiny-tinyml-on-device/tiny-language-models-100-600m.md#qwen3-17b)
- **Popularity:** 371 recent downloads · licence on record: apache-2.0

### NeMo text processing (inverse text normalization)

**classical-method** · by NVIDIA · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released unknown · maintained

- **What it does:** Weighted finite-state grammars (built on Pynini) that turn spoken forms like numbers and dates into written forms for ASR output, and the reverse for TTS.
- **Good at:** Deterministic, no hallucination, near-zero cost; the rule-based counterpart to LLM cleanup.
- **Weak at:** Rule coverage is per language; does not remove fillers or resolve corrections.
- **What people say:** Contributors keep adding language grammars to the NeMo text-processing repo, such as a Northern Sami normalisation pull request.
- **Links:** [Repo](https://github.com/NVIDIA/NeMo-text-processing)
- **Discussion:** [1](https://github.com/NVIDIA/NeMo-text-processing/pull/480)
- **Popularity:** 520 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/NVIDIA/NeMo-text-processing/pull/112) · [2](https://github.com/NVIDIA/NeMo-text-processing/pull/449) · [3](https://github.com/NVIDIA/NeMo-text-processing/pull/222)

### punctuators (punctuation_fullstop_truecase)

**neural-model** · by community (1-800-BAD-CODE) · small (6-layer transformer, ONNX) params · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2023 · maintained

- **What it does:** Restores punctuation, true-case and sentence boundaries in one pass and runs from an ONNX file via the punctuators package; multilingual variants exist.
- **Good at:** Light CPU-only step that can sit between an ASR engine and an LLM.
- **Weak at:** Trained on news text so conversational input can go wrong; acronym handling is unpredictable.
- **What people say:** Threads report that splitting long input into parts for distributed inference roughly doubled runtime, that several sentences sometimes come back as one element, and that already cased or punctuated input gives odd output. One user asks about NVIDIA Riva, and the author replies that the model will not load in mainline NeMo.
- **Links:** [Hugging Face](https://huggingface.co/1-800-BAD-CODE/punctuation_fullstop_truecase_english)
- **Discussion:** [1](https://huggingface.co/1-800-BAD-CODE/punctuation_fullstop_truecase_english/discussions/6) · [2](https://huggingface.co/1-800-BAD-CODE/punctuation_fullstop_truecase_english/discussions/5) · [3](https://huggingface.co/1-800-BAD-CODE/punctuation_fullstop_truecase_english/discussions/4) · [4](https://huggingface.co/1-800-BAD-CODE/punctuation_fullstop_truecase_english/discussions/9)
- **Popularity:** 18 Hugging Face likes · 8,972 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “This model accepts as input lower-cased, unpunctuated English text and performs in one pass punctuation restoration, true-casing (capitalization), and sentence boundary detection (segmentation).” [source](https://huggingface.co/1-800-BAD-CODE/punctuation_fullstop_truecase_english)

### qwen3-0.6b-dictation-polish

**neural-model** · by community (liangyue36) · 0.6B params · needs about 1 GB of memory (estimate) · runs on cpu, phone, apple, nvidia · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** Tiny Qwen3-0.6B text normaliser for Chinese and English dictation output, shipped as GGUF.
- **Good at:** Smallest of the Qwen-based cleanup models; Chinese plus English.
- **Weak at:** Only Hub tags were read; no evaluation published.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/liangyue36/qwen3-0.6b-dictation-polish-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen3 0.6B and 1.7B](../how-people-use-them-app-level-categories/background-task-models-for-chat-apps.md#qwen3-06b-and-17b)
- **Popularity:** 665 recent downloads · licence on record: apache-2.0

### S1-mini

**neural-model** · by Superwhisper · 0.6B params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 plus a clause that it must keep the name S1-mini by Superwhisper · released 2026 · active

- **What it does:** Qwen3-0.6B fine-tune that cleans raw ASR output: removes fillers, resolves self-corrections, adds punctuation and casing and writes numbers, dates, currency and emails in written form.
- **Good at:** Very small (462 MiB quantized); runs in llama.cpp, Ollama, LM Studio, vLLM; controllable styling and structure via a control line.
- **Weak at:** Not a chat model; English only; needs the exact prompt format and thinking disabled or it outputs blanks or garbage; about 1,000 tokens per pass; the card reports it still makes errors.
- **What people say:** The evidence here is thin: one commenter hasn't run it but says it looks promising for transcript clean-up, and the Superwhisper team describes S1 Mini as a fast post-processing model that turns a raw transcript into the text you want to write. No hands-on praise or complaints from users appear in these comments.
- **Links:** [Hugging Face](https://huggingface.co/superwhisper/s1-mini)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3 0.6B and 1.7B](../how-people-use-them-app-level-categories/background-task-models-for-chat-apps.md#qwen3-06b-and-17b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49471673) · [2](https://news.ycombinator.com/item?id=49375266)
- **Popularity:** 390 Hugging Face likes · 2,091 recent downloads · licence on record: other

### Sumi

**tool-app** · by community (alan890104) · n/a (Whisper or Qwen3-ASR plus Qwen3-8B / Qwen2.5-7B / Llama 3 Taiwan 8B) params · memory need unknown · runs on apple, nvidia, cpu · licence: GPL-3.0 · released 2026-03 · active

- **What it does:** Hotkey dictation app that polishes text with a local 7B or 8B model that adapts the wording to the active app.
- **Good at:** Fully local option with larger polishing models; macOS plus Windows builds.
- **Weak at:** Small project (about 30 stars); 7B to 8B cleanup models are heavier than the dedicated small fine-tunes; unsigned macOS build.
- **Research note (no link, unverified):** Appeared as a quiet Show HN.
- **Links:** [Repo](https://github.com/alan890104/sumi)
- **Popularity:** 30 GitHub stars

### Umless-Lite-0.8B (and Umless app)

**neural-model** · by community (jatinbishla) · 0.8B (Qwen3.5-0.8B LoRA) params · needs about 1 GB of memory (estimate) · runs on cpu, apple, nvidia · licence: Apache-2.0 (bundled Parakeet CC-BY-4.0, Whisper MIT, Qwen Apache-2.0) · released 2026-11 · active

- **What it does:** Rust dictation tool that runs Parakeet or Whisper, rule-based filler and number cleanup, then a small cleanup LLM, with a guard that reverts to rules-only text if the LLM invents names or numbers.
- **Good at:** Fully on-device; tiers from 0.8B to 4B; per-app style on macOS; open training pipeline.
- **Weak at:** Lite tier is English only; accuracy on real speech is lower than on its synthetic tests; Hinglish poor; Windows and Linux less tested and builds not code-signed.
- **Research note (no link, unverified):** The README itself concedes the real-speech gap.
- **Links:** [Hugging Face](https://huggingface.co/jatinbishla/Umless-Lite-0.8B-r3-GGUF) · [Repo](https://github.com/jatinbishla/Umless)
- **Family** (as declared on Hugging Face): adapter on [Same-family small draft models (Qwen3-0.6B for Qwen3, Qwen3.5-0.8B for Qwen3.5, Llama-3.2-1B for Llama-3.1-8B)](../agents-safety/speculative-decoding-drafters.md#same-family-small-draft-models-qwen3-06b-for-qwen3-qwen35-08b-for-qwen35-llama-32-1b-for-llama-31-8b)
- **Popularity:** 70 GitHub stars · 2 Hugging Face likes · 220 recent downloads · licence on record: apache-2.0

### utter-dictation-cleanup (Qwen3-1.7B)

**neural-model** · by community (hpal007) · 1.7B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** Qwen3-1.7B fine-tune for speech-to-text cleanup in English and Hindi, shipped as GGUF; also available as an MLX 6-bit build.
- **Good at:** Includes Hindi; small enough for a laptop.
- **Weak at:** Little documentation was read beyond the Hub tags; no published evaluation.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/hpal007/utter-dictation-cleanup-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen3-1.7B](../tiny-tinyml-on-device/tiny-language-models-100-600m.md#qwen3-17b)
- **Popularity:** 296 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “They remove fillers and false starts, fix grammar and the casing of names, write numbers properly, turn spoken lists into lists, and keep Hindi in the script it was spoken in, Devanagari or Latin.” [source](https://huggingface.co/hpal007/utter-dictation-cleanup-GGUF)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “They are not general chat models: they do no rewriting on request, no translation and no summaries.” [source](https://huggingface.co/hpal007/utter-dictation-cleanup-GGUF)

### Whispering (Epicenter)

**tool-app** · by Epicenter · memory need unknown · runs on cpu, apple, nvidia, browser · licence: AGPL-3.0 (parent repository epicenter) · released 2025-08 · active

- **What it does:** Tauri dictation app with Parakeet as default local model and an optional chat-model cleanup pass driven by an editable cleanup.md prompt that fixes text without reshaping it.
- **Good at:** Keeps recordings and transcripts as files; cleanup is skipped for under four words, after timeouts or when the answer looks wrong.
- **Weak at:** Earlier chained transformations were removed; browser tab needs a transcription server; Windows antivirus false positives were reported at launch.
- **What people say:** HN users wanted filler removal and mid-sentence corrections and suggested piping through an LLM; one says the transformation step sometimes answers the dictated text instead of rewriting it. Many prefer Parakeet over Whisper.
- **Links:** [Repo](https://github.com/epicenter-so/epicenter/tree/main/apps/whispering)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44942731)
- **Popularity:** 4,853 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://github.com/EpicenterHQ/epicenter/issues/674) · [2](https://github.com/EpicenterHQ/epicenter/issues/573)

### transcription-cleanup-llama3.2-1b

**neural-model** · by getonit (community) · 1B (MLX 4-bit, about 695 MB) params · needs about 1 GB of memory (estimate) · runs on apple · licence: unknown (not shown on the card) · released 2026-01 · stale

- **What it does:** A 1B Llama-architecture MLX model that, by its name, cleans transcripts; it has the highest download count of the cleanup models on the Hub.
- **Good at:** Runs in MLX LM and LM Studio on Apple silicon.
- **Weak at:** The model card is empty, so base model, licence, training data and limits are undocumented.
- **Research note (no link, unverified):** Downloads are high but nothing is documented.
- **Links:** [Hugging Face](https://huggingface.co/getonit/transcription-cleanup-llama3.2-1b)
- **Popularity:** 3,649 recent downloads

## Where to watch

- Hugging Face tag: dictation and transcript-cleanup
- Superwhisper, Glimpse and Herald release notes
- Handy and OpenWhispr GitHub repos
- r/LocalLLaMA dictation threads
