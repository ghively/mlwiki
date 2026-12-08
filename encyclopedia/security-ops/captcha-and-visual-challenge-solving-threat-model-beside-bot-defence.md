# CAPTCHA and visual-challenge solving (threat model beside bot defence)

*Family: [Security & ops](README.md) · 13 entries · maturity: moving-fast · researched 2026-12-02*

Models and tools that read, click or drag their way through text, image-grid, slider and audio challenges, studied here as the threat that bot defences must plan for.

**Uses:** Red-teaming your own sign-up or login CAPTCHA to see how weak it is; Testing accessibility fallbacks and audio challenges; Choosing between image CAPTCHAs and proof-of-work or behavioural defences; Legitimate automation of your own legacy forms

## State of play

Classic text CAPTCHAs are solved by small OCR models: fine-tuned TrOCR checkpoints, CRNNs and the popular ddddocr library run on CPU through ONNX. Image-grid and click challenges are now handled by open vision-language models; the CaptchaKraken family fine-tunes small Qwen3.5 models (0.8B to 9B) that run locally through llama.cpp. A 2024 paper reported that YOLO-style models could pass Google's reCAPTCHAv2 image challenges and that the system leans heavily on cookies and browser history. Defenders have moved toward proof-of-work and behavioural checks (Cap, ALTCHA, Anubis), and away from pure image puzzles. This is a dual-use area: I list only openly published tools and describe what they are, without setup recipes.

## What's still missing

There is no open, independent measure of how well current defences hold up against local VLM solvers; claims come from the tool authors. Not covered: commercial solving services (cloud), which are out of scope. I did not find Reddit or Hacker News threads in this pass because web search was unavailable; community voice is from issue trackers.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ALTCHA](#altcha) | library | 0.1 GB | ≤16 GB | cpu, browser | MIT | active |
| [anuashok/ocr-captcha-v3 (TrOCR fine-tune)](#anuashokocr-captcha-v3-trocr-fine-tune) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [Anubis](#anubis) | tool-app | 0.2 GB | ≤16 GB | cpu | MIT | active |
| [Buster](#buster) | tool-app | ? | ? | browser | GPL-3.0 | active |
| [Cap](#cap) | library | 0.1 GB | ≤16 GB | cpu, browser | Apache-2.0 | active |
| [CaptchaKraken v1.2](#captchakraken-v12) | neural-model | 7 GB | ≤16 GB | nvidia, apple, cpu | LGPL-3.0-only | active |
| [CaptchaKraken v2 (Sunlight 0.8B, Twilight 2B, Midnight 4B)](#captchakraken-v2-sunlight-08b-twilight-2b-midnight-4b) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | LGPL-3.0 (stated on the Sunlight card; assumed the same for siblings) | active |
| [CaptchaMind-7B](#captchamind-7b) | neural-model | 6 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | maintained |
| [ddddocr](#ddddocr) | library | 0.5 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [hcaptcha-challenger](#hcaptcha-challenger) | library | 2 GB | ≤16 GB | cpu, nvidia | GPL-3.0 | active |
| [mage-captcha-solver](#mage-captcha-solver) | neural-model | 0.3 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [rwitz lfm3-vl-2b-recaptcha](#rwitz-lfm3-vl-2b-recaptcha) | neural-model | 2.5 GB | ≤16 GB | cpu, nvidia, apple | not stated | maintained |
| [trocr-base-printed_captcha_ocr](#trocr-base-printed_captcha_ocr) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia | MIT | maintained |

## Entries

### ALTCHA

**library** · by ALTCHA (community) · needs about 0.1 GB of memory (estimate) · runs on cpu, browser · licence: MIT · released unknown · active

- **What it does:** A self-hosted web-component CAPTCHA that uses background proof-of-work in the browser (PBKDF2 or memory-hard options), with server libraries in many languages.
- **Good at:** Cookie-free and fingerprint-free; accessibility-conscious; version 3 is current.
- **Weak at:** An image or audio code fallback needs the separate Sentinel product or a custom server.
- **What people say:** About 2.9k stars; the README stresses privacy and WCAG compliance as the selling points.
- **Links:** [Repo](https://github.com/altcha-org/altcha)
- **Discussion:** [1](https://github.com/altcha-org/altcha)
- **Popularity:** 2,932 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/altcha-org/altcha/issues/53) · [2](https://github.com/altcha-org/altcha/issues/7)

### anuashok/ocr-captcha-v3 (TrOCR fine-tune)

**neural-model** · by anuashok · 0.3B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released unknown · maintained

- **What it does:** A TrOCR-base-printed model fine-tuned to read one style of text CAPTCHA.
- **Good at:** Easy to load with Transformers; the most downloaded CAPTCHA model on the Hub.
- **Weak at:** Specialised to the style shown on its card; no stated behaviour on other styles; F32 weights.
- **What people say:** Widely reused in tutorials and demo Spaces; its popularity is a reminder that simple distorted-text CAPTCHAs are no longer a barrier.
- **Links:** [Hugging Face](https://huggingface.co/anuashok/ocr-captcha-v3)
- **Family** (as declared on Hugging Face): fine-tuned from [microsoft/trocr-base-printed](https://huggingface.co/microsoft/trocr-base-printed)
- **Discussion:** [1](https://huggingface.co/anuashok/ocr-captcha-v3)
- **Popularity:** 43 Hugging Face likes · 62,098 recent downloads · licence on record: apache-2.0

### Anubis

**tool-app** · by TecharoHQ · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · active

- **What it does:** A Go reverse-proxy web firewall that challenges incoming requests to throttle AI scrapers, with a policy file for allowing known good bots.
- **Good at:** Protects small self-hosted sites from scraper floods without a third-party CAPTCHA.
- **Weak at:** The README calls it a 'bit of a nuclear response'; can block smaller scrapers and legitimate bots.
- **What people say:** About 24.6k stars and over 300 open issues, so very widely deployed and busy.
- **Links:** [Repo](https://github.com/TecharoHQ/anubis)
- **Discussion:** [1](https://github.com/TecharoHQ/anubis)
- **Popularity:** 24,582 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Anubis is a Web AI Firewall Utility that weighs the soul of your connection using one or more challenges in order to protect upstream resources from scraper bots.” [source](https://github.com/TecharoHQ/anubis)
- **Discussions that name it:** [1](https://github.com/TecharoHQ/anubis/issues/95) · [2](https://github.com/TecharoHQ/anubis/issues/94) · [3](https://github.com/TecharoHQ/anubis/pull/1684)

### Buster

**tool-app** · by Armin Sebastian · memory need unknown · runs on browser · licence: GPL-3.0 · released 2018 · active

- **What it does:** A free browser extension that completes reCAPTCHA audio challenges using speech recognition, with an optional desktop helper that simulates user interaction.
- **Good at:** Built as an accessibility aid for people who cannot do the visual challenge; works on Chrome, Edge, Firefox and Opera.
- **Weak at:** The README does not say which speech engine is used or whether it is local; depends on the challenge type still being offered.
- **What people say:** About 9.4k stars and 52 open issues. Its popularity is evidence that audio fallbacks are as exposed as image grids.
- **Links:** [Repo](https://github.com/dessant/buster)
- **Discussion:** [1](https://github.com/dessant/buster)
- **Popularity:** 9,425 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/dessant/buster/issues/2) · [2](https://github.com/dessant/buster/issues/173) · [3](https://github.com/dessant/buster/issues/217) · [4](https://github.com/dessant/buster/issues/27)

### Cap

**library** · by tiagozip · needs about 0.1 GB of memory (estimate) · runs on cpu, browser · licence: Apache-2.0 · released unknown · active

- **What it does:** A self-hosted CAPTCHA alternative that makes the visitor's browser do proof-of-work (GPU-resistant) with optional instrumentation checks aimed at bots and autonomous AI agents.
- **Good at:** No image puzzles to solve; deploys with Docker or on edge workers; says bunny.net and AdGuard use it.
- **Weak at:** Proof-of-work slows bots but does not tell humans from bots; instrumentation checks are an arms race.
- **What people say:** About 8.6k stars and few open issues; a popular self-hosted choice for people leaving Google reCAPTCHA.
- **Links:** [Repo](https://github.com/tiagozip/cap)
- **Discussion:** [1](https://github.com/tiagozip/cap)
- **Popularity:** 8,616 GitHub stars
- **Discussions that name it:** [1](https://github.com/tiagozip/cap/pull/94) · [2](https://github.com/tiagozip/cap/pull/206)

### CaptchaKraken v1.2

**neural-model** · by CaptchaKraken (individual developer) · 9B params · needs about 7 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: LGPL-3.0-only · released 2026 · active

- **What it does:** A Qwen3.5-9B vision-language model with a merged adapter, shipped as GGUF for Ollama and llama.cpp, covering dozens of puzzle types across ten vendors including animated and typed-text challenges.
- **Good at:** Runs locally from a 5.6 GB Q4_K_M file plus a 0.9 GB vision projector; wide vendor coverage in one model.
- **Weak at:** GGUF builds lose some accuracy versus vLLM, mostly on grid and path puzzles; Ollama's default small context is too short for animated challenges; thinking mode must be off.
- **What people say:** The card is candid that the overall score is a graded measure, not a percentage solved, and that the quantised version is a little worse. It says nothing about legal use.
- **Links:** [Hugging Face](https://huggingface.co/CaptchaKraken/CaptchaKraken-v1.2-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen3.5 small family (0.8B, 2B, 4B, 9B) and Qwen3-4B-Instruct-2507](../agents-safety/tool-function-calling-small-llms.md#qwen35-small-family-08b-2b-4b-9b-and-qwen3-4b-instruct-2507)
- **Discussion:** [1](https://huggingface.co/CaptchaKraken/CaptchaKraken-v1.2-GGUF) · [2](https://huggingface.co/CaptchaKraken)
- **Popularity:** 5 Hugging Face likes · 2,460 recent downloads · licence on record: lgpl-3.0

### CaptchaKraken v2 (Sunlight 0.8B, Twilight 2B, Midnight 4B)

**neural-model** · by CaptchaKraken (individual developer) · 0.8B to 4B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: LGPL-3.0 (stated on the Sunlight card; assumed the same for siblings) · released 2026 · active

- **What it does:** Smaller Qwen3.5-based captcha models plus separate 'pointer' heads for click, drag, slider, press-and-hold and grid challenges across many vendors.
- **Good at:** The 0.8B Q4_K_M file is about 0.5 GB with a 0.2 GB vision encoder and runs on CPU in a second or two per board.
- **Weak at:** GGUF alone is not enough: the pointer heads are separate and need a matching client version; some vendors (for example Yandex SmartCaptcha) are not solved at all, and mobile and animated puzzles are weaker.
- **What people say:** The author reports honest per-vendor failures on the card and says its accuracy table was carried over from the previous build rather than re-run.
- **Links:** [Hugging Face](https://huggingface.co/CaptchaKraken/SunlightV2-0.8B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [CaptchaKraken/SunlightV2-0.8B](https://huggingface.co/CaptchaKraken/SunlightV2-0.8B)
- **Discussion:** [1](https://huggingface.co/CaptchaKraken/SunlightV2-0.8B-GGUF) · [2](https://huggingface.co/CaptchaKraken)
- **Popularity:** 670 recent downloads · licence on record: lgpl-3.0

### CaptchaMind-7B

**neural-model** · by ATH-MaaS · 8B (listed; name says 7B) params · needs about 6 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released unknown · maintained

- **What it does:** A Hub-hosted vision-language model for CAPTCHA tasks with a community GGUF quantisation from mradermacher; the card is empty.
- **Good at:** Permissive licence; quantised builds fit a 16 GB machine.
- **Weak at:** No documentation, challenge types or evaluation; the base model is not named on the card.
- **What people say:** Modest downloads. Treat the 6 GB footprint as my estimate for a Q4 GGUF.
- **Links:** [Hugging Face](https://huggingface.co/ATH-MaaS/CaptchaMind-7B)
- **Discussion:** [1](https://huggingface.co/ATH-MaaS/CaptchaMind-7B)
- **Popularity:** 7 Hugging Face likes · 148 recent downloads · licence on record: apache-2.0

### ddddocr

**library** · by community (sml2h3 and kerlomz) · small ONNX models params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released unknown · active

- **What it does:** Offline Python library for general CAPTCHA recognition: text OCR, object detection for click targets, and slider-gap matching, with a FastAPI server and custom-model support.
- **Good at:** Plain-text and simple-distortion CAPTCHAs; tiny, CPU-only, runs on Windows, Linux and macOS; large user base (about 15k stars).
- **Weak at:** Struggles with complex or semantic challenges, rare characters, decoy sliders and maths puzzles; dependency conflicts with newer Python and numpy.
- **What people say:** Issues are full of install and version-compat errors, requests for newer Python support, and reports that custom models trained with its trainer return empty strings. Users also ask about challenges that even humans find hard.
- **Links:** [Repo](https://github.com/sml2h3/ddddocr)
- **Discussion:** [1](https://github.com/sml2h3/ddddocr/issues) · [2](https://github.com/sml2h3/ddddocr/issues/289) · [3](https://github.com/sml2h3/ddddocr/issues/303)
- **Popularity:** 14,995 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/sml2h3/ddddocr/issues/5) · [2](https://github.com/sml2h3/ddddocr/issues/99) · [3](https://github.com/sml2h3/ddddocr/issues/293) · [4](https://github.com/sml2h3/ddddocr/issues/72)

### hcaptcha-challenger

**library** · by community (QIN2DIM) · ONNX ResNet/YOLOv8/ViT plus an optional multimodal LLM params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: GPL-3.0 · released unknown · active

- **What it does:** A Playwright-based open-source project that tackles hCaptcha with a mix of local ONNX models for several challenge types and an agentic multimodal-LLM workflow for others.
- **Good at:** Shows the whole pipeline of a modern 'AI vs AI' solver in one repo.
- **Weak at:** The README does not say whether the LLM stage is local or a cloud API; chasing a moving target; GPL licence.
- **What people say:** About 2.6k stars with 42 open issues. Its existence is the standard cited example when people argue image CAPTCHAs are obsolete.
- **Links:** [Repo](https://github.com/QIN2DIM/hcaptcha-challenger)
- **Discussion:** [1](https://github.com/QIN2DIM/hcaptcha-challenger)
- **Popularity:** 2,602 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43569005) · [2](https://github.com/QIN2DIM/hcaptcha-challenger/issues/752) · [3](https://github.com/QIN2DIM/hcaptcha-challenger/issues/714) · [4](https://github.com/QIN2DIM/hcaptcha-challenger/issues/725) · [5](https://github.com/QIN2DIM/hcaptcha-challenger/issues/873) · [6](https://github.com/QIN2DIM/hcaptcha-challenger/issues/696)

### mage-captcha-solver

**neural-model** · by kirmorozov · small TF-Keras CNN params · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released unknown · maintained

- **What it does:** A Keras model that reads the default 200x50 Magento / Adobe Commerce text CAPTCHA.
- **Good at:** Illustrates how a store-default CAPTCHA falls to a small model trained on tens of thousands of samples.
- **Weak at:** Only that one default image style; card says it is meant to assist testing.
- **What people say:** Low downloads, but a useful warning for shop owners using stock Magento CAPTCHAs.
- **Links:** [Hugging Face](https://huggingface.co/kirmorozov/mage-captcha-solver)
- **Discussion:** [1](https://huggingface.co/kirmorozov/mage-captcha-solver)
- **Popularity:** 10 Hugging Face likes · 15 recent downloads · licence on record: apache-2.0

### rwitz lfm3-vl-2b-recaptcha

**neural-model** · by rwitz · 2B params · needs about 2.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: not stated · released unknown · maintained

- **What it does:** A 2B vision-language model fine-tune with a Q8 GGUF (1.85 GB) whose name indicates reCAPTCHA solving; no model card.
- **Good at:** Small enough to run on a laptop through llama.cpp, LM Studio or Ollama.
- **Weak at:** No card, licence, base model or evaluation.
- **What people say:** A handful of downloads; shows that anyone can LoRA a small VLM on challenge screenshots.
- **Links:** [Hugging Face](https://huggingface.co/rwitz/lfm3-vl-2b-recaptcha-gguf-q8)
- **Discussion:** [1](https://huggingface.co/rwitz/lfm3-vl-2b-recaptcha-gguf-q8)
- **Popularity:** 143 recent downloads

### trocr-base-printed_captcha_ocr

**neural-model** · by DunnBC22 · about 0.3B (TrOCR-base) params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released unknown · maintained

- **What it does:** TrOCR-base-printed fine-tuned on a Kaggle text-CAPTCHA dataset.
- **Good at:** Reading that dataset's style; an example of how cheap fine-tuning is.
- **Weak at:** The author calls it a demonstration; the training data has its own licence terms.
- **What people say:** Used mostly as a tutorial starting point; no notable threads.
- **Links:** [Hugging Face](https://huggingface.co/DunnBC22/trocr-base-printed_captcha_ocr)
- **Discussion:** [1](https://huggingface.co/DunnBC22/trocr-base-printed_captcha_ocr)
- **Popularity:** 9 Hugging Face likes · 483 recent downloads · licence on record: mit

## Where to watch

- huggingface.co/CaptchaKraken
- github.com/sml2h3/ddddocr
- github.com/QIN2DIM/hcaptcha-challenger
- arXiv cs.CR: CAPTCHA breaking (for example 2409.08831)
- github.com/TecharoHQ/anubis, tiagozip/cap, altcha-org/altcha (defence side)
