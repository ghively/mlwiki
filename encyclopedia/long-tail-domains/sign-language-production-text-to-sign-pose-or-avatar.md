# Sign language production (text to sign pose or avatar)

*Family: [Long-tail domains](README.md) · 7 entries · maturity: research-only · researched 2026-12-02*

Turns written or spoken-language text into a sequence of sign-language poses, or a rendered video or avatar of someone signing.

**Uses:** Showing signed versions of announcements, subtitles or transit information; Learning aids that animate a sign from text or notation; Research data generation for sign recognition models

## State of play

Open code is mostly research prototypes. The most usable stack is the sign-language-processing organisation's pipeline: text to gloss, lookup in a lexicon of real signed poses, smooth and concatenate, and optionally render to video, with demos at sign.mt. A sign-language lexicon pipeline gives a lexical plan, not fluent grammar. End-to-end neural generators such as Progressive Transformers (2020) work on one German weather-forecast corpus. SignLLM's dataset and tools are public, but its README does not release the model code. Hugging Face is dominated by sign recognition (image and video classifiers), not production.

## What's still missing

No open model produces fluent, grammatical sign output with facial and spatial grammar; open lexicon pipelines are limited to a few languages and non-manual features are not handled. Photoreal rendering is research-grade only.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [pose-format](#pose-format) | library | 0.5 GB | ≤16 GB | cpu, browser | MIT | active |
| [pose-to-video](#pose-to-video) | neural-model | 6 GB | ≤16 GB | nvidia | unknown (LICENSE file not shown on the page) | maintained |
| [Prompt2Sign (SignLLM dataset and tools)](#prompt2sign-signllm-dataset-and-tools) | library | ? | ? | cpu | unknown (LICENSE file not shown on the page) | active |
| [sign/translate (sign.mt)](#signtranslate-signmt) | tool-app | ? | ? | browser, phone | CC BY-NC-SA 4.0 (non-commercial) | active |
| [spoken-to-signed-translation](#spoken-to-signed-translation) | library | 2 GB | ≤16 GB | cpu | MIT | maintained |
| [Progressive Transformers for End-to-End Sign Language Production](#progressive-transformers-for-end-to-end-sign-language-production) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | unknown (see LICENSE.md in the repo) | stale |
| [signwriting-animation](#signwriting-animation) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | MIT | stale |

## Entries

### pose-format

**library** · by sign-language-processing (community) · needs about 0.5 GB of memory (estimate) · runs on cpu, browser · licence: MIT · released unknown · active

- **What it does:** File format and Python/JavaScript toolkit for pose sequences: convert video to .pose with MediaPipe, import OpenPose or AlphaPose JSON, normalise, augment, interpolate and render.
- **Good at:** The shared plumbing that most open sign tools use for pose data.
- **Weak at:** A format library, not a generator.
- **What people say:** Contributors have recently added AlphaPose WholeBody JSON import, a recursive folder mode for video-to-pose conversion, and multiprocessing for batch video processing. The format-detection function was still in draft when the pull request was opened.
- **Links:** [Repo](https://github.com/sign-language-processing/pose)
- **Discussion:** [1](https://github.com/sign-language-processing/pose/pull/191) · [2](https://github.com/sign-language-processing/pose/pull/126) · [3](https://github.com/sign-language-processing/pose/pull/130) · [4](https://github.com/sign-language-processing/pose/pull/144)
- **Popularity:** 117 GitHub stars · licence on record: MIT

### pose-to-video

**neural-model** · by sign-language-processing (community) · unknown params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: unknown (LICENSE file not shown on the page) · released unknown · maintained

- **What it does:** Renders a .pose file as video with either a Pix2Pix generator (256 by 256) or a MediaPipe-based Stable Diffusion ControlNet, with optional upscaling and AnimateDiff smoothing.
- **Good at:** Giving skeleton output a human-looking rendering.
- **Weak at:** Small project with few stars; footprint figure is my estimate for ControlNet on a consumer GPU; temporal consistency needs the extra post-processing step.
- **What people say:** Users report out-of-memory errors when running the ControlNet path, and dependency resolution breaks because the repo has no pinned requirements. Others ask how to swap in a different avatar and what the optional pix2pix install extra is.
- **Links:** [Repo](https://github.com/sign-language-processing/pose-to-video)
- **Discussion:** [1](https://github.com/sign-language-processing/pose-to-video/issues/11) · [2](https://github.com/sign-language-processing/pose-to-video/issues/5) · [3](https://github.com/sign-language-processing/pose-to-video/issues/6) · [4](https://github.com/sign-language-processing/pose-to-video/issues/1)
- **Popularity:** 19 GitHub stars
- **Discussions that name it:** [1](https://github.com/sign-language-processing/pose-to-video/issues/9) · [2](https://github.com/sign-language-processing/pose-to-video/issues/4)

### Prompt2Sign (SignLLM dataset and tools)

**library** · by SignLLM authors · memory need unknown · runs on cpu · licence: unknown (LICENSE file not shown on the page) · released 2024 · active

- **What it does:** Multilingual sign-language dataset and a video-to-pose processing pipeline (DWPose-based) that accompany the SignLLM sign-language-production paper. Covers ASL, German, Swiss, Argentine, Korean and Turkish sign languages.
- **Good at:** Training data and preprocessing for pose-based sign models.
- **Weak at:** The README does not release the SignLLM model code; it only promises a future application.
- **Research note (no link, unverified):** The paper was accepted to an ICCV 2025 workshop per the README; I found no independent replication threads.
- **Links:** [Repo](https://github.com/SignLLM/Prompt2Sign)
- **Popularity:** 227 GitHub stars
- **Discussions that name it:** [1](https://github.com/SignLLM/Prompt2Sign/issues/3) · [2](https://github.com/SignLLM/Prompt2Sign/issues/2) · [3](https://github.com/SignLLM/Prompt2Sign/issues/1)

### sign/translate (sign.mt)

**tool-app** · by community (sign-language-processing) · memory need unknown · runs on browser, phone · licence: CC BY-NC-SA 4.0 (non-commercial) · released unknown · active

- **What it does:** Open web app for real-time sign language translation. Its production side takes spoken text and shows a pose sequence in a skeleton viewer or on a 3D avatar.
- **Good at:** A visible end-user demo of the open text-to-pose stack.
- **Weak at:** Non-commercial licence; the repo page names no specific models; coverage follows the lexicons available.
- **Research note (no link, unverified):** Referenced as the public demo of the spoken-to-signed pipeline.
- **Links:** [Repo](https://github.com/sign/translate)
- **Popularity:** 802 GitHub stars
- **Discussions that name it:** [1](https://github.com/sign/translate/issues/144) · [2](https://github.com/sign/translate/issues/129) · [3](https://github.com/sign/translate/issues/107)

### spoken-to-signed-translation

**library** · by sign-language-processing (community, Amit Moryossef and contributors) · needs about 2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2023 · maintained

- **What it does:** Text-to-gloss-to-pose-to-video pipeline: pick a glosser (simple, spaCy lemma, rule-based reordering, or NMT), look up each gloss in a sign lexicon, crop, concatenate and smooth poses, fingerspell missing words, and optionally render video. Includes an HTTP service.
- **Good at:** A working, inspectable baseline for Swiss German, Swiss French and Swiss Italian Sign Language using SignSuisse lexicons.
- **Weak at:** Rules-based output is a lexical plan, not fluent signing; German and British lexicons are marked coming soon; video rendering needs a separate package.
- **What people say:** Users find the lexicon download very large and report it failing partway, and ask for ASL lexicons. A beginner suggests publishing to PyPI because installing from GitHub is awkward for prototypes.
- **Links:** [Repo](https://github.com/sign-language-processing/spoken-to-signed-translation) · [Paper](https://arxiv.org/abs/2305.17714)
- **Discussion:** [1](https://github.com/sign-language-processing/spoken-to-signed-translation/issues/12) · [2](https://github.com/sign-language-processing/spoken-to-signed-translation/issues/57) · [3](https://github.com/sign-language-processing/spoken-to-signed-translation/issues/9)
- **Popularity:** 105 GitHub stars · licence on record: MIT

### Progressive Transformers for End-to-End Sign Language Production

**neural-model** · by University of Surrey researchers (Saunders, Camgoz, Bowden) · unknown params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: unknown (see LICENSE.md in the repo) · released 2020 · stale

- **What it does:** Transformer that generates skeleton pose sequences (150 joint values per frame) from German text, trained on the RWTH-PHOENIX-2014T weather corpus.
- **Good at:** The classic reference for end-to-end text-to-pose.
- **Weak at:** One small domain and one language; processed data is available only on request or by rebuilding it; back-translation evaluation code was still marked coming soon.
- **Research note (no link, unverified):** Repo has 18 open issues and no recent activity shown; widely cited as the baseline later work compares against.
- **Links:** [Repo](https://github.com/BenSaunders27/ProgressiveTransformersSLP)
- **Popularity:** 128 GitHub stars
- **Discussions that name it:** [1](https://github.com/BenSaunders27/ProgressiveTransformersSLP/issues/17) · [2](https://github.com/BenSaunders27/ProgressiveTransformersSLP/issues/34) · [3](https://github.com/BenSaunders27/ProgressiveTransformersSLP/issues/60) · [4](https://github.com/BenSaunders27/ProgressiveTransformersSLP/issues/28)

### signwriting-animation

**neural-model** · by sign-language-processing (community) · unknown params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released unknown · stale

- **What it does:** Converts a SignWriting notation string into a skeletal pose animation, with planned diffusion and translation-based approaches.
- **Good at:** Notation-to-pose research baseline.
- **Weak at:** The repository was archived in August 2026 and it is unclear which approaches were finished.
- **Research note (no link, unverified):** No outside discussion found.
- **Links:** [Repo](https://github.com/sign-language-processing/signwriting-animation)
- **Popularity:** 6 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “This project aims to automatically animate SignWriting into skeletal poses.” [source](https://github.com/sign-language-processing/signwriting-animation)
- **Discussions that name it:** [1](https://github.com/sign-language-processing/signwriting-animation/pull/16) · [2](https://github.com/sign-language-processing/signwriting-animation/pull/17)

## Where to watch

- sign-language-processing organisation on GitHub
- sign.mt
- ACL, ICCV and SLTAT workshop proceedings on sign language
- RWTH-PHOENIX-2014T and How2Sign dataset pages
