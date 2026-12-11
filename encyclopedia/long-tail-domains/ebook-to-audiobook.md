# Ebook to audiobook

*Family: [Long-tail domains](README.md) · 21 entries · maturity: moving-fast · researched 2026-12-10*

Splits an ebook into chapters, cleans the text and reads it aloud with a local text-to-speech model, producing chaptered audio files such as M4B.

**Uses:** Listening to your own non-DRM ebooks offline; Accessibility reading for low-vision readers; Feeding Audiobookshelf or Plex libraries; Multi-voice narrated fiction experiments

## State of play

The app layer is crowded and the engines churn. ebook2audiobook (50+ TTS engines, voice cloning, Docker), audiblez and abogen (both on Kokoro-82M, Apache-2.0, 82M parameters), Pandrator, epub2tts-kokoro and a Piper-based CLI cover the field. Kokoro and Piper run on CPU in reasonable time, while larger engines (XTTS-v2, Qwen3-TTS, F5-TTS, Chatterbox) want a GPU; ebook2audiobook says it can run on 2 GB RAM and 1 GB VRAM minimum but that modern engines are slow on CPU. Chatterbox's own repo now says it is retired and unmaintained as of August 2026 and the Supertonic repo is archived. Users say Kokoro voices are clear but emotionless, and chapter detection and GPU setup are the common support issues. Multi-voice character casting with an LLM (audiobook-creator, Castwright) is the newer frontier.

## What's still missing

No open pipeline that gives audiobook-grade emotional narration with reliable chapter and dialogue handling and also runs fast on a CPU; no robust open ebook-to-audio sync (read-along) in the main apps beyond captions; engine projects (Chatterbox, Supertonic) are being retired.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [abogen](#abogen) | tool-app | 1.5 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [audiblez](#audiblez) | tool-app | 1.5 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [audiobook-creator](#audiobook-creator) | tool-app | 6 GB | ≤16 GB | nvidia, cpu | no SPDX id detected (check repo) | maintained |
| [Calibre and Audiobookshelf](#calibre-and-audiobookshelf) | tool-app | 0.5 GB | ≤16 GB | cpu | GPL-3.0 (both) | active |
| [Castwright](#castwright) | tool-app | ? | ? | nvidia, cpu | no SPDX id detected (check repo) | active |
| [ebook2audiobook (E2A)](#ebook2audiobook-e2a) | tool-app | 2 GB | ≤16 GB | cpu, nvidia, amd, apple, npu | Apache-2.0 | active |
| [epub2tts-kokoro](#epub2tts-kokoro) | tool-app | 1.5 GB | ≤16 GB | cpu, nvidia, apple | GPL-3.0 | maintained |
| [Fish Audio S2 Pro](#fish-audio-s2-pro) | neural-model | 11 GB | ≤16 GB | nvidia | Fish Audio Research License (non-commercial use only, per the model card) | active |
| [folivox](#folivox) | tool-app | 7.6 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 (CosyVoice 3 weights Apache-2.0; Fish Audio S2 Pro and Drama 3 under the Fish Audio Community Licence) | active |
| [Kokoro-82M](#kokoro-82m) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | active |
| [Lue](#lue) | tool-app | 0.5 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [OmniVoice](#omnivoice) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu | Code Apache-2.0; model weights CC-BY-NC (non-commercial), per the model card | active |
| [Pandrator](#pandrator) | tool-app | 4 GB | ≤16 GB | nvidia, cpu | MIT | active |
| [Piper](#piper) | neural-model | 0.2 GB | ≤16 GB | cpu, phone, mcu | GPL-3.0 for piper1-gpl; the archived original rhasspy/piper was MIT | active |
| [QuickPiperAudiobook](#quickpiperaudiobook) | tool-app | 0.5 GB | ≤16 GB | cpu | AGPL-3.0 | maintained |
| [Qwen3-TTS](#qwen3-tts) | neural-model | ? | ? | nvidia | Apache-2.0 | active |
| [VibeVoice 7B (bf16)](#vibevoice-7b-bf16) | neural-model | 20 GB | 32 GB class | nvidia | MIT | maintained |
| [Voice Dream Reader](#voice-dream-reader) | tool-app | ? | ? | phone, apple | proprietary paid app (subscription on iOS per Hacker News commenters) | active |
| [VoxCPM2](#voxcpm2) | neural-model | 5.5 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [Chatterbox TTS](#chatterbox-tts) | neural-model | ? | ? | nvidia, apple | MIT | superseded |
| [Supertonic](#supertonic) | neural-model | 0.3 GB | ≤16 GB | cpu, browser, phone | MIT | stale |

## Entries

### abogen

**tool-app** · by community (denizsafak) · Kokoro-82M and Supertonic engines params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2025-04 · active

- **What it does:** Converts EPUBs, PDFs and text to audio with synchronised captions, with a Windows installer, PyPI package and web UI, Kokoro by default and Supertonic support.
- **Good at:** Subtitle and caption output next to the audio; active development.
- **Weak at:** Frequent CUDA not detected reports on Windows; voice choice limited to what is wired in.
- **What people say:** A 349-point Hacker News launch thread discussed celebrity voices and Firefox playback; issues show users asking for more voice models and Supertonic 3 support, and several reports of CUDA not being detected.
- **Links:** [Repo](https://github.com/denizsafak/abogen) · [Home](https://pypi.org/project/abogen/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44853064) · [2](https://github.com/denizsafak/abogen/issues/32) · [3](https://github.com/denizsafak/abogen/issues/163)
- **Popularity:** 6,302 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Abogen is a powerful text-to-speech conversion tool that makes it easy to turn ePub, PDF, text, markdown, or subtitle files into high-quality audio with matching subtitles in seconds.” [source](https://github.com/denizsafak/abogen)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45536633) · [2](https://news.ycombinator.com/item?id=44862674) · [3](https://news.ycombinator.com/item?id=44857953)

### audiblez

**tool-app** · by community (Alessandro Santini) · Kokoro-82M engine params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2025-01 · maintained

- **What it does:** Generates M4B audiobooks from EPUB files using Kokoro-82M, with a v4 graphical interface, CUDA support and many languages.
- **Good at:** Works out of the box and creates chapters automatically.
- **Weak at:** Voices sound flat; chapter detection follows internal HTML rather than the table of contents in some books; CUDA detection fails on some Windows setups.
- **What people say:** On Hacker News a user reported it worked out of the box with many languages and automatic chapters, but that the voices are emotionless and the conversion has limits; another confirmed the same and said to update past v0.4.7 for a non-ASCII fix.
- **Links:** [Repo](https://github.com/santinic/audiblez) · [Home](https://claudio.uk/posts/audiblez-v4.html)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43078741) · [2](https://github.com/santinic/audiblez/issues/80)
- **Popularity:** 8,926 GitHub stars · licence on record: MIT
- **When to use it, from the project's page** (picked by a model, not rewritten): “Sometimes you want to manually select which chapters/sections in the e-book to read out loud.” [source](https://github.com/santinic/audiblez)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43137654) · [2](https://news.ycombinator.com/item?id=44853345) · [3](https://news.ycombinator.com/item?id=44861123) · [4](https://github.com/santinic/audiblez/issues/29) · [5](https://github.com/santinic/audiblez/issues/55)

### audiobook-creator

**tool-app** · by community (prakharsr) · LLM plus TTS params · needs about 6 GB of memory (estimate) · runs on nvidia, cpu · licence: no SPDX id detected (check repo) · released 2025-02 · maintained

- **What it does:** Converts books (EPUB, PDF, TXT) into fully voiced audiobooks with LLM-based character voice attribution so different characters get different voices.
- **Good at:** Multi-voice fiction.
- **Weak at:** Needs an LLM on top of TTS; heavier; last updated November 2025.
- **What people say:** Linked from an Ask HN thread about running ePub to audiobook locally as a promising option.
- **Links:** [Repo](https://github.com/prakharsr/audiobook-creator)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43078741)
- **Popularity:** 536 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43759641) · [2](https://github.com/prakharsr/audiobook-creator/issues/7)

### Calibre and Audiobookshelf

**tool-app** · by Kovid Goyal / advplyr · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 (both) · released 2013 · active

- **What it does:** Calibre converts and cleans ebook formats (ebook-convert is the front end for many CLI audiobook tools) and Audiobookshelf is the self-hosted audiobook and podcast server where finished M4B files end up.
- **Good at:** The two ends of every local audiobook pipeline.
- **Weak at:** Neither synthesises speech.
- **What people say:** Commenters recommend Calibre's built-in read-aloud viewer and Audiobookshelf libraries in the HN threads.
- **Links:** [Repo](https://github.com/kovidgoyal/calibre) · [Home](https://audiobookshelf.org)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41762586)
- **Popularity:** 26,609 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=35463805) · [2](https://news.ycombinator.com/item?id=44857953) · [3](https://news.ycombinator.com/item?id=34273899) · [4](https://news.ycombinator.com/item?id=49218324)

### Castwright

**tool-app** · by community (dudarenok-maker) · LLM casting plus TTS params · memory need unknown · runs on nvidia, cpu · licence: no SPDX id detected (check repo) · released 2026 · active

- **What it does:** Local multi-voice audiobook generator where an LLM casts each character in its own voice and keeps it consistent across the book.
- **Good at:** Consistent character voices.
- **Weak at:** Very new; small user base.
- **Research note (no link, unverified):** Seen in repository listings only.
- **Links:** [Repo](https://github.com/dudarenok-maker/Castwright)
- **Popularity:** 32 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Seven languages — performs English, Russian, Spanish, French, German, Chinese, and Japanese end-to-end, with the manuscript's language detected on import.” [source](https://github.com/dudarenok-maker/Castwright)

### ebook2audiobook (E2A)

**tool-app** · by community (Drew Thomasson) · n/a (orchestrates 50+ TTS engines) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, npu · licence: Apache-2.0 · released 2024-01 · active

- **What it does:** GUI and CLI converter from ebooks to audiobooks with chapters and metadata, supporting engines such as XTTSv2, Bark, Piper, Fairseq, VITS, Chatterbox and others, voice cloning and 1696 languages. Ships Docker images for CUDA, ROCm, XPU and Jetson.
- **Good at:** Widest engine and language coverage; runs on a 2 GB RAM and 1 GB VRAM minimum (8 GB and 4 GB recommended).
- **Weak at:** Install and GPU stack problems; modern engines are slow on CPU; for non-DRM books only.
- **What people say:** The issue tracker is huge: a pinned thread collects all CUDA, XPU, ROCm, MPS and Jetson problems, with reports of Docker XPU profile building CUDA PyTorch, Windows torch install failures and memory leaks.
- **Links:** [Repo](https://github.com/DrewThomasson/ebook2audiobook)
- **Discussion:** [1](https://github.com/DrewThomasson/ebook2audiobook/issues/1240) · [2](https://github.com/DrewThomasson/ebook2audiobook/issues/2055)
- **Popularity:** 20,748 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42710461) · [2](https://github.com/DrewThomasson/ebook2audiobook/issues/1771) · [3](https://github.com/DrewThomasson/ebook2audiobook/issues/2180)

### epub2tts-kokoro

**tool-app** · by community (aedocw) · Kokoro-82M engine params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: GPL-3.0 · released 2025-02 · maintained

- **What it does:** Python app that builds M4B audiobooks from EPUB or text with Kokoro, automatic chapter detection, cover art and resume-where-you-left-off.
- **Good at:** Clean M4B with chapters and resume.
- **Weak at:** Kokoro only; GPL.
- **What people say:** Users ask for small fixes, such as a pause after chapter titles, and report installs failing on WSL Ubuntu 24.04 and pip builds breaking with newer setuptools. One reports that reading speed varies with paragraph length because whole paragraphs are sent to Kokoro.
- **Links:** [Repo](https://github.com/aedocw/epub2tts-kokoro)
- **Discussion:** [1](https://github.com/aedocw/epub2tts-kokoro/issues/16) · [2](https://github.com/aedocw/epub2tts-kokoro/issues/14) · [3](https://github.com/aedocw/epub2tts-kokoro/pull/11) · [4](https://github.com/aedocw/epub2tts-kokoro/issues/3)
- **Popularity:** 47 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/aedocw/epub2tts-kokoro/pull/13)

### Fish Audio S2 Pro

**neural-model** · by Fish Audio · 4.6B params · needs about 11 GB of memory (estimate) · runs on nvidia · licence: Fish Audio Research License (non-commercial use only, per the model card) · released 2026-03 · active

- **What it does:** Text-to-speech model with inline control of prosody and emotion, multi-speaker generation and streaming output, trained on many languages.
- **Good at:** Expressive, multi-speaker narration with fine control of delivery, supported by a streaming inference engine.
- **Weak at:** Requires a CUDA GPU for practical use, and the research licence restricts commercial use.
- **What people say:** One commenter says it gave some of the best results among several TTS models they tried. A maintainer of a Swift speech toolkit uses it for TTS on a MacBook Pro.
- **Links:** [Hugging Face](https://huggingface.co/fishaudio/s2-pro)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49820311) · [2](https://news.ycombinator.com/item?id=48771377)
- **Popularity:** 1,537 Hugging Face likes · 33,444 recent downloads · licence on record: other

### folivox

**tool-app** · by vatavale · CosyVoice 3 default; Fish Audio Drama 3 optional (about 7.6 GB of models) params · needs about 7.6 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 (CosyVoice 3 weights Apache-2.0; Fish Audio S2 Pro and Drama 3 under the Fish Audio Community Licence) · released 2026 · active

- **What it does:** Converts FB2, EPUB, DOCX, PDF and TXT into chaptered M4B/MP3 with voice cloning, multi-voice speaker marking, Whisper quality-checking of each fragment, crash resume and text normalisation for 10 languages.
- **Good at:** Quality control loop (Whisper re-check, keeps best take) and resume; fully offline; web studio plus CLI.
- **Weak at:** AMD and Intel GPUs only experimental; CPU is slow; optional cloud engines need your own keys.
- **What people say:** Newer and more polished than most GitHub audiobook-generator topic entries (121 stars at reading).
- **Links:** [Repo](https://github.com/vatavale/folivox)
- **Discussion:** [1](https://github.com/topics/audiobook-generator)
- **Popularity:** 121 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Folivox turns a whole book, many hours of it, into a finished audiobook.” [source](https://github.com/vatavale/folivox)
- **Discussions that name it:** [1](https://github.com/vatavale/folivox/issues/5) · [2](https://github.com/vatavale/folivox/issues/9) · [3](https://github.com/vatavale/folivox/issues/2) · [4](https://github.com/vatavale/folivox/issues/6)

### Kokoro-82M

**neural-model** · by hexgrad · 82M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2025-01 · active

- **What it does:** Open-weight small TTS model that most open audiobook tools use as their default engine; the kokoro pip package is the inference library.
- **Good at:** Clear speech on CPU; many voices and languages.
- **Weak at:** Flat, emotionless delivery over long text; needs espeak-ng for some languages.
- **What people say:** A Hacker News post on making audiobooks with Kokoro-82M reached 420 points; commenters compared paid apps like Voice Dream Reader.
- **Links:** [Hugging Face](https://huggingface.co/hexgrad/Kokoro-82M) · [Repo](https://github.com/hexgrad/kokoro)
- **Family** (as declared on Hugging Face): fine-tuned from [yl4579/StyleTTS2-LJSpeech](https://huggingface.co/yl4579/StyleTTS2-LJSpeech); others here built on it: [MediaPipe Text-to-Speech (Kokoro-82M, PocketTTS, Phonon-31M)](../ecosystems-hubs-catalogs/mediapipe-task-bundles.md#mediapipe-text-to-speech-kokoro-82m-pockettts-phonon-31m), [Kokoro-82M ONNX (Transformers.js)](../ecosystems-hubs-catalogs/browser-runtimes-webllm-transformers-js-litert-lm.md#kokoro-82m-onnx-transformersjs)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42708773)
- **Popularity:** 10,542 GitHub stars · 7,397 Hugging Face likes · 13,923,369 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50683909) · [2](https://news.ycombinator.com/item?id=50169984) · [3](https://news.ycombinator.com/item?id=50233586)

### Lue

**tool-app** · by community (superstarryeyes / paulilaaso) · pluggable TTS engines params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2025-08 · active

- **What it does:** Terminal ebook reader that starts reading aloud immediately and handles EPUB, PDF, DOCX, HTML, RTF and text; engines are modular.
- **Good at:** Instant read-aloud with progress saved; skips footnotes and headers better than scripts.
- **Weak at:** The first release defaulted to Edge TTS, which is a cloud service, so check the engine you pick is local.
- **What people say:** On Hacker News readers were wary of a new account, asked for Termux support and said they would rather use the terminal reader part than the TTS.
- **Links:** [Repo](https://github.com/paulilaaso/lue)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44925597)
- **Popularity:** 824 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Lue is a versatile terminal eBook and document reader that is designed to seamlessly blend reading and listening.” [source](https://github.com/paulilaaso/lue)
- **Discussions that name it:** [1](https://github.com/paulilaaso/lue/issues/12) · [2](https://github.com/paulilaaso/lue/issues/5)

### OmniVoice

**neural-model** · by k2-fsa · 0.6B params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu · licence: Code Apache-2.0; model weights CC-BY-NC (non-commercial), per the model card · released 2026-03 · active

- **What it does:** Small multilingual text-to-speech model with voice cloning, covering a very large set of languages, that generates speech from text.
- **Good at:** Very small footprint and broad language coverage; the model card lists support for many languages.
- **Weak at:** The weights are non-commercial, so commercial audiobook production is not covered by the licence.
- **What people say:** Commenters call it pretty good and point to its wide language coverage. One is building an open-source studio around it for voice cloning and dubbing.
- **Links:** [Hugging Face](https://huggingface.co/k2-fsa/OmniVoice)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3 0.6B and 1.7B](../how-people-use-them-app-level-categories/background-task-models-for-chat-apps.md#qwen3-06b-and-17b); others here built on it: [Reverb-TTS](../speech-audio/voice-cloning-and-expressive-speech.md#reverb-tts)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50172551) · [2](https://news.ycombinator.com/item?id=47748995) · [3](https://news.ycombinator.com/item?id=48089567)
- **Popularity:** 1,766 Hugging Face likes · 4,336,317 recent downloads

### Pandrator

**tool-app** · by community (Lukasz Liniewicz) · local TTS models params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2024-03 · active

- **What it does:** One workspace to make audiobooks from PDFs and EPUBs, dub subtitles or videos with translation, and generate voiceovers, using local models.
- **Good at:** Combines audiobook, dubbing and voice cloning with a GUI.
- **Weak at:** Heavier install; GPU recommended.
- **What people say:** A Windows user reports that Pandrator v0.2 would not start after an update, failing with conda and pip errors during the requirements install.
- **Links:** [Repo](https://github.com/lukaszliniewicz/Pandrator) · [Home](https://pandrator.liniewicz.eu/)
- **Discussion:** [1](https://github.com/lukaszliniewicz/Pandrator/issues/46)
- **Popularity:** 652 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/lukaszliniewicz/Pandrator/issues/29)

### Piper

**neural-model** · by Open Home Foundation (originally rhasspy) · VITS-based voices, tens of millions params · needs about 0.2 GB of memory (estimate) · runs on cpu, phone, mcu · licence: GPL-3.0 for piper1-gpl; the archived original rhasspy/piper was MIT · released 2023-01 · active

- **What it does:** Fast local neural TTS engine that embeds espeak-ng, with many languages and voices; Calibre's viewer uses it for read-aloud.
- **Good at:** Runs in real time on a Raspberry Pi class CPU; huge language list.
- **Weak at:** Less natural than newer models; repo moved and licence changed to GPL.
- **What people say:** In the QuickPiperAudiobook HN thread a commenter notes Calibre's ebook viewer reads aloud with Piper.
- **Links:** [Repo](https://github.com/OHF-Voice/piper1-gpl) · [Home](https://rhasspy.github.io/piper-samples/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41762586)
- **Popularity:** 6,500 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “A fast and local neural text-to-speech engine that embeds \[espeak-ng\]\[\] for phonemization.” [source](https://github.com/OHF-Voice/piper1-gpl)
- **Discussions that name it:** [1](https://github.com/OHF-Voice/piper1-gpl/issues/7) · [2](https://github.com/OHF-Voice/piper1-gpl/issues/81) · [3](https://github.com/OHF-Voice/piper1-gpl/issues/16)

### QuickPiperAudiobook

**tool-app** · by community (C-Loftus) · any Piper voice params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 · released 2024-07 · maintained

- **What it does:** One-command Linux CLI that converts epub, mobi, PDF, docx and more through Calibre's ebook-convert and reads them with any Piper voice, fully offline.
- **Good at:** Runs on a plain CPU with many languages; very simple.
- **Weak at:** Piper voices are less expressive than newer models; Linux-focused.
- **What people say:** On Hacker News the author said he had read about thirty books this way; readers asked about multi-speaker support (none public) and about syncing ebook and audio position.
- **Links:** [Repo](https://github.com/C-Loftus/QuickPiperAudiobook)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41762586)
- **Popularity:** 1,071 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41507306) · [2](https://github.com/C-Loftus/QuickPiperAudiobook/issues/9)

### Qwen3-TTS

**neural-model** · by Alibaba Qwen · series (sizes vary) params · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** Open TTS series with stable, expressive, streaming generation; used by newer ebook converters such as lalo for EPUB to audiobook.
- **Good at:** More expressive than Kokoro-class engines.
- **Weak at:** Needs a GPU; smaller sizes were not checked.
- **Research note (no link, unverified):** Seen in new audiobook tools.
- **Links:** [Repo](https://github.com/QwenLM/Qwen3-TTS)
- **Popularity:** 14,841 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Extreme Low-Latency Streaming Generation: Based on the innovative Dual-Track hybrid streaming generation architecture, a single model supports both streaming and non-streaming generation.” [source](https://github.com/QwenLM/Qwen3-TTS)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Qwen3-TTS covers 10 major languages (Chinese, English, Japanese, Korean, German, French, Russian, Portuguese, Spanish, and Italian) as well as multiple dialectal voice profiles to meet global application needs.” “Intelligent Text Understanding and Voice Control: Supports speech generation driven by natural language instructions, allowing for flexible control over multi-dimensional acoustic attributes such as timbre, emotion, and prosody.” [source](https://github.com/QwenLM/Qwen3-TTS)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50177267) · [2](https://news.ycombinator.com/item?id=50069881) · [3](https://github.com/QwenLM/Qwen3-TTS/issues/89) · [4](https://github.com/QwenLM/Qwen3-TTS/issues/27) · [5](https://github.com/QwenLM/Qwen3-TTS/issues/179) · [6](https://github.com/QwenLM/Qwen3-TTS/issues/39)

### VibeVoice 7B (bf16)

**neural-model** · by Microsoft (community mirror) · 7B params · needs about 20 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2025-09 · maintained

- **What it does:** Long-form speech synthesis with multiple speakers in one pass.
- **Good at:** Podcast-style or chaptered narration with consistent voices.
- **Weak at:** Heavy for its output; the original Microsoft release was restricted, so rely on mirrors; CUDA-centric.
- **What people say:** Users ask whether this release is the same as an earlier version, and a reply says it is the same model. A thread reports background noise and music artifacts in generated speech, including with custom voices, and one reply says raising the CFG value sometimes helps.
- **Links:** [Hugging Face](https://huggingface.co/vibevoice/VibeVoice-7B)
- **Discussion:** [1](https://huggingface.co/vibevoice/VibeVoice-7B/discussions/2) · [2](https://huggingface.co/vibevoice/VibeVoice-7B/discussions/1)
- **Popularity:** 218 Hugging Face likes · 19,073 recent downloads · licence on record: mit

### Voice Dream Reader

**tool-app** · by Voice Dream · memory need unknown · runs on phone, apple · licence: proprietary paid app (subscription on iOS per Hacker News commenters) · released 2012 · active

- **What it does:** Long-standing commercial ebook reader that reads EPUB and other formats aloud with built-in and external voices on iOS and macOS.
- **Good at:** Polished reading experience that many people compare open tools against.
- **Weak at:** Paid and closed; commenters say its voices are dated and the price jumped.
- **What people say:** On the Kokoro audiobook HN thread, commenters called it a solid reader but complained about an $80 per year subscription and said Apple's free voices are now similar.
- **Links:** [Home](https://www.voicedream.com/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42708773)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42709035) · [2](https://news.ycombinator.com/item?id=42728235) · [3](https://news.ycombinator.com/item?id=42083349) · [4](https://news.ycombinator.com/item?id=9546500)

### VoxCPM2

**neural-model** · by OpenBMB · 2.3B params · needs about 5.5 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** Text-to-speech model with voice cloning that produces spoken audio from text, usable as the voice engine for turning long text into an audiobook.
- **Good at:** Open licence that allows commercial use, and a footprint small enough for a single consumer GPU.
- **Weak at:** Narration of very long books needs chunking and a driver script; the model itself does not handle chapters or EPUB parsing.
- **What people say:** One commenter fine-tuned it with a LoRA adapter to build a custom voice for an internal assistant, and shared audio demos.
- **Links:** [Hugging Face](https://huggingface.co/openbmb/VoxCPM2)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49623246)
- **Popularity:** 1,339 Hugging Face likes · 1,078,220 recent downloads · licence on record: apache-2.0

### Chatterbox TTS

**neural-model** · by Resemble AI · about 0.5B (not verified) params · memory need unknown · runs on nvidia, apple · licence: MIT · released 2025-04 · superseded

- **What it does:** Voice-cloning TTS used by audiobook generators such as Chatterblez. The repo now states that as of August 2026 Chatterbox is retired research and no longer maintained.
- **Good at:** Expressive voice cloning (while it lasted).
- **Weak at:** Retired and unmaintained.
- **What people say:** The Show HN for Chatterblez presented it as an NVIDIA audiobook generator; the retirement notice is on the repo itself.
- **Links:** [Repo](https://github.com/resemble-ai/chatterbox)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44622383)
- **Popularity:** 28,410 GitHub stars · licence on record: MIT

### Supertonic

**neural-model** · by Supertone · small ONNX model params · needs about 0.3 GB of memory (estimate) · runs on cpu, browser, phone · licence: MIT · released 2025-11 · stale

- **What it does:** Lightning-fast on-device multilingual TTS running natively via ONNX; abogen added support. The repository is now archived with development ended.
- **Good at:** Very fast CPU inference, 31 languages in version 3.
- **Weak at:** Archived; no updates or security fixes.
- **What people say:** An abogen issue asked for Supertonic 3 support for its language coverage.
- **Links:** [Repo](https://github.com/supertone-inc/supertonic)
- **Discussion:** [1](https://github.com/denizsafak/abogen/issues/163)
- **Popularity:** 13,761 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Supertonic is a lightning-fast, on-device multilingual text-to-speech system designed for local inference with minimal overhead.” “Supertonic 3 is designed for practical on-device inference: compact enough to run locally, while staying competitive with much larger open TTS systems.” [source](https://github.com/supertone-inc/supertonic)

## Where to watch

- github.com/DrewThomasson/ebook2audiobook releases
- r/LocalLLaMA and r/selfhosted audiobook threads
- huggingface.co text-to-speech trending
- Audiobookshelf community forum
- hexgrad Kokoro and OHF-Voice Piper
