# Subtitle translation and matching

*Family: [Long-tail domains](README.md) · 22 entries · maturity: moving-fast · researched 2026-12-02*

Translates subtitle files with local MT or LLMs, and finds, verifies and retimes subtitles so they match the exact video.

**Uses:** Translate an English SRT into the family language for Jellyfin or Plex; Resync a subtitle that drifts against the audio; Turn image subtitles (PGS/VobSub) into text so they can be translated

## State of play

Translation has jumped in 2026: TranslateGemma (4B and 12B, Jan) and Tencent's Hy-MT3 family (1.8B, 7B, 30B-A3B, Nov) are small enough for a laptop and cover dozens to about a hundred languages, and community fine-tunes target subtitles directly. Classic MT (Argos, OPUS-MT, NLLB, MADLAD) remains a fast offline fallback. The weak link is plumbing: Lingarr and similar tools batch cues as JSON, and small LLMs still sometimes return broken JSON or lose context across lines. Matching uses audio-based aligners (ffsubsync, alass) and newer Whisper-based checkers, while image subtitles need OCR before they can be translated.

## What's still missing

No open model tuned for subtitle line length, reading speed and speaker context across cues; small LLMs are inconsistent at structured JSON batches; PGS OCR still depends on cloud VLMs or classic OCR.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Argos Translate / LibreTranslate](#argos-translate--libretranslate) | library | 1 GB | ≤16 GB | cpu | MIT (Argos), AGPL-3.0 (LibreTranslate) | active |
| [chatgpt-subtitle-translator](#chatgpt-subtitle-translator) | tool-app | ? | ? | cpu | MIT | maintained |
| [CTranslate2](#ctranslate2) | library | 0.3 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [ffsubsync](#ffsubsync) | classical-method | 0.5 GB | ≤16 GB | cpu | MIT | maintained |
| [Gemma 4 31B-it (Q4_K_M)](#gemma-4-31b-it-q4_k_m) | neural-model | 20 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Hy-MT3-1.8B](#hy-mt3-18b) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 | active |
| [Hy-MT3-7B](#hy-mt3-7b) | neural-model | 5.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Lingarr](#lingarr) | tool-app | 0.5 GB | ≤16 GB | cpu | AGPL-3.0 | active |
| [MADLAD-400 3B MT](#madlad-400-3b-mt) | neural-model | 4 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [NLLB-200 distilled 600M](#nllb-200-distilled-600m) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-NC-4.0 (non-commercial) | maintained |
| [ollama-subtitle-translator](#ollama-subtitle-translator) | tool-app | ? | ? | cpu, nvidia, apple | MIT | maintained |
| [OPUS-MT (Marian)](#opus-mt-marian) | neural-model | 0.3 GB | ≤16 GB | cpu, phone, browser | CC-BY-4.0 | maintained |
| [pgsrip](#pgsrip) | tool-app | 0.3 GB | ≤16 GB | cpu | MIT | active |
| [SeamlessM4T v2 large](#seamlessm4t-v2-large) | neural-model | 5 GB | ≤16 GB | nvidia, cpu | CC-BY-NC-4.0 (non-commercial) | maintained |
| [subliminal](#subliminal) | library | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [subtitles-ai-ocr](#subtitles-ai-ocr) | tool-app | ? | ? | cpu, nvidia | MIT | maintained |
| [TranslateGemma 27B-it (Q4_K_M)](#translategemma-27b-it-q4_k_m) | neural-model | 18 GB | 32 GB class | nvidia, apple, amd, cpu | Gemma terms | active |
| [TranslateGemma 4B / 12B](#translategemma-4b--12b) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, apple | Gemma terms (gated, accept on Hugging Face) | active |
| [alass](#alass) | classical-method | 0.2 GB | ≤16 GB | cpu | GPL-3.0 | stale |
| [Gemma 3 27B-it (Q4_K_M)](#gemma-3-27b-it-q4_k_m) | neural-model | 18 GB | 32 GB class | nvidia, apple, amd, cpu | Gemma terms | superseded |
| [Hy-MT2 / HY-MT1.5 (earlier Tencent MT)](#hy-mt2--hy-mt15-earlier-tencent-mt) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple, phone | see model cards (Hy-MT2 line is separately licensed) | superseded |
| [M2M100 418M](#m2m100-418m) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | MIT | superseded |

## Entries

### Argos Translate / LibreTranslate

**library** · by argosopentech / LibreTranslate · OPUS-style models params · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT (Argos), AGPL-3.0 (LibreTranslate) · released 2020 · active

- **What it does:** Offline translation library (Argos) and self-hosted translation API server (LibreTranslate) that Lingarr can call.
- **Good at:** Simple, fully offline, no GPU
- **Weak at:** Quality below modern LLM-based MT
- **What people say:** Users run LibreTranslate in Docker as a self-hosted translation API built on Argos Translate, and one wired it into GoldenDict for desktop lookups. A reported problem is a 404 when downloading polyglot models in the Docker image after switching to German as the source language.
- **Links:** [Repo](https://github.com/LibreTranslate/LibreTranslate) · [Home](https://github.com/argosopentech/argos-translate)
- **Discussion:** [1](https://news.ycombinator.com/item?id=27488259) · [2](https://news.ycombinator.com/item?id=35086690) · [3](https://github.com/LibreTranslate/LibreTranslate/issues/344) · [4](https://news.ycombinator.com/item?id=37851640)
- **Popularity:** 17,906 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://github.com/LibreTranslate/LibreTranslate/issues/55)

### chatgpt-subtitle-translator

**tool-app** · by Cerlancism · n/a (any OpenAI-compatible endpoint, including local) params · memory need unknown · runs on cpu · licence: MIT · released 2023-03 · maintained

- **What it does:** Token-efficient SRT translator that batches cues for any OpenAI-compatible chat endpoint, including llama.cpp or Ollama servers.
- **Good at:** Careful token use and context batching
- **Weak at:** Name implies OpenAI but it works with local servers too; no built-in model
- **Research note (no link, unverified):** About 390 stars.
- **Links:** [Repo](https://github.com/Cerlancism/chatgpt-subtitle-translator)
- **Popularity:** 391 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/Cerlancism/chatgpt-subtitle-translator/issues/16) · [2](https://github.com/Cerlancism/chatgpt-subtitle-translator/issues/15) · [3](https://github.com/Cerlancism/chatgpt-subtitle-translator/issues/21)

### CTranslate2

**library** · by OpenNMT · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2019-09 · active

- **What it does:** Fast int8/fp16 inference engine used under faster-whisper and for NLLB/OPUS-style translation models.
- **Good at:** CPU-friendly quantised Transformer inference
- **Weak at:** Conversion step needed for each model
- **What people say:** Practitioners use CTranslate2 as the speed engine under faster-whisper and whisper-ctranslate2. One notes it runs BART and Marian translation models efficiently even without a GPU, and a frequently requested addition is AMD GPU support.
- **Links:** [Repo](https://github.com/OpenNMT/CTranslate2)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43884238) · [2](https://news.ycombinator.com/item?id=43899809) · [3](https://github.com/OpenNMT/CTranslate2/issues/1072)
- **Popularity:** 4,776 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43150499) · [2](https://news.ycombinator.com/item?id=43899254)

### ffsubsync

**classical-method** · by smacke · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released 2019-02 · maintained

- **What it does:** Aligns subtitles to audio by voice-activity detection and an FFT search for offset and framerate, with no neural model.
- **Good at:** Fixes constant offsets and framerate mismatches in seconds
- **Weak at:** Fails on heavily edited cuts or silent video; known failures with FPS guessing and empty-sequence errors
- **What people say:** Issues show it stopping on multiple files after an FPS error and leaving some outputs still out of sync.
- **Links:** [Repo](https://github.com/smacke/ffsubsync)
- **Discussion:** [1](https://github.com/smacke/ffsubsync/issues/176) · [2](https://github.com/smacke/ffsubsync/issues/174)
- **Popularity:** 7,983 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50170640) · [2](https://news.ycombinator.com/item?id=44908737) · [3](https://github.com/smacke/ffsubsync/issues/46)

### Gemma 4 31B-it (Q4_K_M)

**neural-model** · by Google · 31B params · needs about 20 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2026-07 · active

- **What it does:** Dense multimodal instruction model; a general LLM used here as the capable local base for text tasks.
- **Good at:** Long context, multilingual text, image input, strong instruction following.
- **Weak at:** Needs 20+ GB with context; slower than MoE options.
- **What people say:** Commenters use Gemma 4 31B for chat and coding. One uses the QAT variant daily with opencode and reports much better speed after llama.cpp added MTP support. Other reports are less positive: one finds it slow on an M1 Max laptop, one suspects a chat-template problem, and one says it missed distant objects at lower image resolution, which raised the cost of a camera task.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/gemma-4-31B-it-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Gemma 4 31B-it (Q4_K_M)](../mid-size-single-job-llms/small-coding-agents.md#gemma-4-31b-it-q4_k_m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48560960) · [2](https://news.ycombinator.com/item?id=49100850) · [3](https://news.ycombinator.com/item?id=48727874) · [4](https://news.ycombinator.com/item?id=49527182)
- **Popularity:** 694 Hugging Face likes · 561,565 recent downloads · licence on record: apache-2.0

### Hy-MT3-1.8B

**neural-model** · by Tencent · 1.8B (Q4_K_M 1.35 GB) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** Translation-specialised model covering 102 languages, with prompt-controlled terminology, style and structure preservation, 8,192-token context and GGUF builds.
- **Good at:** Tiny and fast, handles delimiters and structured text, good fit for subtitle batches
- **Weak at:** Headline gains in the card are for the larger sizes; not subtitle-trained
- **What people say:** Fresh release; a GitHub issue in a subtitle tool already asks about context lines being translated by HY-MT.
- **Links:** [Hugging Face](https://huggingface.co/tencent/Hy-MT3-1.8B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Hy-MT3 (1.8B, 7B, 30B-A3B)](../documents-text/machine-translation.md#hy-mt3-18b-7b-30b-a3b)
- **Discussion:** [1](https://github.com/amngy/glossa/issues/95)
- **Popularity:** 59 Hugging Face likes · 59,542 recent downloads · licence on record: apache-2.0

### Hy-MT3-7B

**neural-model** · by Tencent · 7B params · needs about 5.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** Larger Hy-MT3 translation model with the same 102-language coverage; a 30B-A3B member also exists but is too large for 16 GB.
- **Good at:** Higher translation quality than the 1.8B for subtitle batches
- **Weak at:** Needs a 8 GB class GPU or patient CPU run
- **Research note (no link, unverified):** Over 69,000 downloads in its first weeks.
- **Links:** [Hugging Face](https://huggingface.co/tencent/Hy-MT3-7B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Hy-MT3 7B](../documents-text/image-text-translation-translate-text-inside-images-translategemma-hy-.md#hy-mt3-7b)
- **Popularity:** 45 Hugging Face likes · 81,603 recent downloads · licence on record: apache-2.0

### Lingarr

**tool-app** · by lingarr-translate · n/a (backends: Ollama, LibreTranslate, cloud) params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 · released 2023-12 · active

- **What it does:** Web app that translates subtitle files for a media library through local Ollama or OpenAI-compatible models, LibreTranslate, or paid APIs, with Bazarr context hooks and a REST API.
- **Good at:** Best-known self-hosted subtitle translator for the arr stack; multi-arch images
- **Weak at:** Small local models can break its JSON batching; default job timeout is too short for slow hardware
- **What people say:** A user found gemma4:e4b translated well but failed JSON about one request in a hundred and asked for retries; maintainers say smaller models are less reliable and to use bigger ones.
- **Links:** [Repo](https://github.com/lingarr-translate/lingarr)
- **Discussion:** [1](https://github.com/lingarr-translate/lingarr/issues/456) · [2](https://github.com/lingarr-translate/lingarr/issues/506)
- **Popularity:** 918 GitHub stars
- **Discussions that name it:** [1](https://github.com/lingarr-translate/lingarr/issues/14)

### MADLAD-400 3B MT

**neural-model** · by Google · 2.9B params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2023-11 · maintained

- **What it does:** T5-style translation model covering over 400 languages with a permissive licence.
- **Good at:** Very broad language coverage under Apache-2.0
- **Weak at:** Older; LLM-based MT now wins on fluency in major languages
- **What people say:** One commenter notes it is supported by llama.cpp in GGUF format, alongside NLLB-200 and M2M-100.
- **Links:** [Hugging Face](https://huggingface.co/google/madlad400-3b-mt)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44380230)
- **Popularity:** 234 Hugging Face likes · 260,271 recent downloads · licence on record: apache-2.0

### NLLB-200 distilled 600M

**neural-model** · by Meta · 0.6B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-NC-4.0 (non-commercial) · released 2022-07 · maintained

- **What it does:** Many-language translation (200 languages) in a small encoder-decoder, runnable through CTranslate2 on CPU.
- **Good at:** Rare language pairs on tiny hardware
- **Weak at:** Non-commercial licence; no context awareness across subtitle lines; newer LLM-based MT is usually smoother
- **What people say:** Users praise it for translating low-resource languages and for running translation locally without a cloud service. One Node.js user found it much slower than a cloud translator on long text.
- **Links:** [Hugging Face](https://huggingface.co/facebook/nllb-200-distilled-600M)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48903099) · [2](https://news.ycombinator.com/item?id=49286971) · [3](https://news.ycombinator.com/item?id=44384757)
- **Popularity:** 1,013 Hugging Face likes · 621,249 recent downloads · licence on record: cc-by-nc-4.0

### ollama-subtitle-translator

**tool-app** · by Jkaotlic · n/a (Gemma 4, Qwen 3.5, Hunyuan-MT, Llama 4 Scout via Ollama) params · memory need unknown · runs on cpu, nvidia, apple · licence: MIT · released 2026-01 · maintained

- **What it does:** Offline subtitle translator with a web UI and CLI that runs 2026 local LLMs through Ollama.
- **Good at:** Fully local with several model families
- **Weak at:** Very small project
- **Research note (no link, unverified):** Six stars.
- **Links:** [Repo](https://github.com/Jkaotlic/ollama-subtitle-translator)
- **Popularity:** 6 GitHub stars · licence on record: MIT

### OPUS-MT (Marian)

**neural-model** · by Helsinki-NLP · ~75M per language pair params · needs about 0.3 GB of memory (estimate) · runs on cpu, phone, browser · licence: CC-BY-4.0 · released 2022-03 · maintained

- **What it does:** Hundreds of tiny per-pair Marian translation models that run on CPU, the basis of Firefox-style offline translation and Argos packs.
- **Good at:** Fastest and smallest option; commercial-friendly licence
- **Weak at:** One model per language pair; context-free sentences
- **What people say:** One developer chose NLLB over these per-pair models for its good quality and single-model simplicity, avoiding per-language download logic. Another notes that a desktop GUI around Marian/Bergamot ships with only a few language pairs bundled.
- **Links:** [Hugging Face](https://huggingface.co/Helsinki-NLP/opus-mt-en-de)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40725589) · [2](https://news.ycombinator.com/item?id=31106812)
- **Popularity:** 47 Hugging Face likes · 311,283 recent downloads · licence on record: cc-by-4.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=25995828)

### pgsrip

**tool-app** · by ratoaq2 · Tesseract OCR params · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: MIT · released 2021-03 · active

- **What it does:** Rips PGS bitmap subtitles from media into text SRT using Tesseract.
- **Good at:** Light CPU-only conversion that fits an arr automation
- **Weak at:** Classic OCR errors on stylised fonts
- **What people say:** Users compare pgsrip unfavorably with SubtitleEdit plus Tesseract: it detects fewer lines, sometimes cuts off or corrupts bitmap images, and one reported zero-byte output from a 3D Blu-ray. A user also found Tesseract 5.2 in SubtitleEdit seemed more accurate with fewer errors. A contributor added an OpenAI-compatible LLM OCR path and found GLM-OCR results fairly satisfactory.
- **Links:** [Repo](https://github.com/ratoaq2/pgsrip)
- **Discussion:** [1](https://github.com/ratoaq2/pgsrip/issues/9) · [2](https://github.com/ratoaq2/pgsrip/issues/14) · [3](https://github.com/ratoaq2/pgsrip/issues/11) · [4](https://github.com/ratoaq2/pgsrip/issues/80) · [5](https://github.com/ratoaq2/pgsrip/pull/148)
- **Popularity:** 83 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Convert image-based Blu-ray subtitles (PGS) in .mkv, .mks, and .sup files to text .srt files, with OCR.” [source](https://github.com/ratoaq2/pgsrip)

### SeamlessM4T v2 large

**neural-model** · by Meta · 2.3B params · needs about 5 GB of memory (estimate) · runs on nvidia, cpu · licence: CC-BY-NC-4.0 (non-commercial) · released 2023-12 · maintained

- **What it does:** One model for speech-to-text, speech-to-speech and text translation across roughly 100 languages.
- **Good at:** Translating audio straight to subtitles in another language without a separate ASR step.
- **Weak at:** Non-commercial licence; heavier than NLLB; less used for plain text subtitle translation.
- **What people say:** A commenter calls it an open audio-to-audio model that is useful for translation, though not general-purpose.
- **Links:** [Hugging Face](https://huggingface.co/facebook/seamless-m4t-v2-large) · [Paper](https://arxiv.org/abs/2312.05187)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40752351)
- **Popularity:** 1,032 Hugging Face likes · 440,569 recent downloads · licence on record: cc-by-nc-4.0

### subliminal

**library** · by Diaoul · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2011-07 · active

- **What it does:** Python library and CLI that searches many subtitle providers and ranks matches by release name and file hash.
- **Good at:** Classic rule-based matching of a subtitle to the right video
- **Weak at:** Depends on third-party provider accounts and quality
- **What people say:** A contributor reworked the Legendas TV provider so that each release maps to one subtitle, at the cost of downloading archives to read their filenames.
- **Links:** [Repo](https://github.com/Diaoul/subliminal)
- **Discussion:** [1](https://github.com/Diaoul/subliminal/pull/513)
- **Popularity:** 2,681 GitHub stars · licence on record: MIT

### subtitles-ai-ocr

**tool-app** · by hekmon · any vision-language model on an OpenAI-compatible endpoint params · memory need unknown · runs on cpu, nvidia · licence: MIT · released 2026-07 · maintained

- **What it does:** Decodes Blu-ray PGS and DVD VobSub subtitles into SRT by sending each bitmap to a vision-language model; point it at a local server to stay offline.
- **Good at:** Higher-quality text than classic OCR on stylised subtitles
- **Weak at:** Default model is a cloud API; italic detection did not work with any model tried
- **Research note (no link, unverified):** Author recommends reviewing the output in Subtitle Edit.
- **Links:** [Repo](https://github.com/hekmon/subtitles-ai-ocr)
- **Popularity:** 12 GitHub stars · licence on record: MIT

### TranslateGemma 27B-it (Q4_K_M)

**neural-model** · by Google · 27B params · needs about 18 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Gemma terms · released 2026-01 · active

- **What it does:** Translation-tuned Gemma model covering many languages; 16.5 GB Q4_K_M file.
- **Good at:** Sentence-level translation across many language pairs, keeping line structure.
- **Weak at:** Needs context for dialogue tone; larger than the 4B/12B siblings.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/bullerwins/translategemma-27b-it-GGUF)
- **Family** (as declared on Hugging Face): quantized from [TranslateGemma 27B-it (Q4_K_M / Q5_K_M)](../documents-text/machine-translation.md#translategemma-27b-it-q4_k_m--q5_k_m)
- **Popularity:** 9 Hugging Face likes · 26,271 recent downloads · licence on record: gemma

### TranslateGemma 4B / 12B

**neural-model** · by Google · 4B / 12B (27B also exists) params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Gemma terms (gated, accept on Hugging Face) · released 2026-01 · active

- **What it does:** Gemma 3-based translation models for 55 languages that can also translate text read from images; needs a special chat template with source and target language codes.
- **Good at:** Strong small-model translation with many GGUF quants; the 12B runs on 8 GB cards at 4-bit
- **Weak at:** 2K-token context; misses nuance, sarcasm and figurative language; gated licence
- **Research note (no link, unverified):** A community fine-tune already targets subtitles (translategemma-12b-it-subtitles, English and Italian).
- **Links:** [Hugging Face](https://huggingface.co/google/translategemma-4b-it) · [Home](https://huggingface.co/mradermacher/translategemma-12b-it-subtitles-GGUF)
- **Popularity:** 932 Hugging Face likes · 10,293 recent downloads · licence on record: gemma

### alass

**classical-method** · by kaegi · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2017-02 · stale

- **What it does:** Language-agnostic subtitle sync that aligns one subtitle to a reference subtitle or the audio, handling splits (commercial breaks, cuts).
- **Good at:** Handles split points that break simple offset tools; used by Bazarr
- **Weak at:** Last pushed Dec 2023; Rust build
- **What people say:** Bazarr users ask for passing alass flags such as disable-fps-guessing.
- **Links:** [Repo](https://github.com/kaegi/alass)
- **Discussion:** [1](https://github.com/LavX/bazarr/issues/827)
- **Popularity:** 1,474 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50169712) · [2](https://news.ycombinator.com/item?id=45978355) · [3](https://github.com/kaegi/alass/issues/3) · [4](https://github.com/kaegi/alass/issues/5)

### Gemma 3 27B-it (Q4_K_M)

**neural-model** · by Google · 27B params · needs about 18 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Gemma terms · released 2025-03 · superseded

- **What it does:** General multilingual instruction model, often used for translation prompts.
- **Good at:** Multilingual rewriting and translation.
- **Weak at:** Not translation-specific; superseded by Gemma 4.
- **What people say:** One commenter, looking at hosted prices, argues that this model leads the cheapest end of the market on price against quality, a segment they see as overlooked.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/gemma-3-27b-it-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Gemma 3 27B (vision, instruction-tuned)](../mid-size-single-job-llms/mid-size-vision-language-models.md#gemma-3-27b-vision-instruction-tuned)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47618653)
- **Popularity:** 212 Hugging Face likes · 68,619 recent downloads · licence on record: gemma

### Hy-MT2 / HY-MT1.5 (earlier Tencent MT)

**neural-model** · by Tencent · 1.8B and 7B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: see model cards (Hy-MT2 line is separately licensed) · released 2025-12 · superseded

- **What it does:** Earlier generations of Tencent's translation models, covering 38 languages in Hy-MT2, now superseded by Hy-MT3.
- **Good at:** Widely downloaded GGUF builds (over a million downloads for Hy-MT2-7B)
- **Weak at:** Fewer languages and more omissions than Hy-MT3 according to Tencent
- **Research note (no link, unverified):** Tencent's own card says Hy-MT3 cuts mistranslations and omissions versus Hy-MT2.
- **Links:** [Hugging Face](https://huggingface.co/tencent/Hy-MT2-1.8B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Hy-MT2 (1.8B, 7B, 30B-A3B)](../documents-text/machine-translation.md#hy-mt2-18b-7b-30b-a3b)
- **Popularity:** 266 Hugging Face likes · 432,311 recent downloads · licence on record: apache-2.0

### M2M100 418M

**neural-model** · by Meta · 418M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2020-10 · superseded

- **What it does:** Many-to-many translation across 100 languages without pivoting through English.
- **Good at:** Light CPU-friendly multilingual translation under a permissive licence.
- **Weak at:** Older and weaker than NLLB, MADLAD or Hy-MT3 on quality; sentence-level so subtitle context is lost.
- **Research note (no link, unverified):** Still very widely downloaded (tens of millions), mostly as a default in pipelines; newer models preferred for quality.
- **Links:** [Hugging Face](https://huggingface.co/facebook/m2m100_418M) · [Paper](https://arxiv.org/abs/2010.11125)
- **Popularity:** 356 Hugging Face likes · 209,970 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “M2M100 is a multilingual encoder-decoder (seq-to-seq) model trained for Many-to-Many multilingual translation.” [source](https://huggingface.co/facebook/m2m100_418M)

## Where to watch

- huggingface.co/tencent and google translation models
- github.com/lingarr-translate/lingarr
- github.com/morpheus65535/bazarr
- r/selfhosted and r/DataHoarder (not searched)
