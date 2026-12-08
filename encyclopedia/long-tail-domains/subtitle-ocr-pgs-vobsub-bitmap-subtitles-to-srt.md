# Subtitle OCR (PGS/VobSub bitmap subtitles to SRT)

*Family: [Long-tail domains](README.md) · 7 entries · maturity: mature · researched 2026-12-02*

Reads the picture-based subtitle tracks on Blu-ray (PGS) and DVD (VobSub) discs and turns them into editable text subtitle files such as SRT.

**Uses:** Converting subtitle tracks from ripped Blu-rays so Plex, Jellyfin or Kodi can show them without burning them in; Making searchable or translatable text from foreign-language disc subtitles; Cleaning up old DVD rips that only carry image subtitles

## State of play

Almost every tool in this space is a thin wrapper that extracts the bitmap subtitle frames and hands them to Tesseract, with a language-specific dictionary and a replace list to fix typical mistakes. Subtitle Edit is the GUI most people reach for when they want to review and correct the result; pgsrip and PgsToSrt are the command-line options for batch jobs on PGS, and VobSub2SRT or subtile-ocr cover DVD VobSub. Newer tools are starting to offer other OCR back ends (pgsrip can fall back to RapidOCR and mentions an OpenAI-compatible vision-model engine; Subtitle Edit has a PaddleOCR option), but nothing in this area is a purpose-trained neural subtitle recogniser. Users report that PGS usually OCRs better than VobSub and that some fonts read much better than others, so a human proofreading pass is still normal. Burned-in (hard-coded) subtitles are a different problem and not covered by these tools.

## What's still missing

No open model trained specifically on bitmap subtitle fonts; everything leans on general Tesseract. Burned-in subtitle extraction, and PGS support in the DVD-focused tools, are thin. I did not find a head-to-head comparison of the OCR engines on subtitles.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [pgsrip](#pgsrip) | library | 0.5 GB | ≤16 GB | cpu | MIT (the pgsrip name and logo are excluded) | active |
| [PgsToSrt](#pgstosrt) | library | 0.5 GB | ≤16 GB | cpu | AGPL-3.0 | maintained |
| [subtile-ocr](#subtile-ocr) | library | 0.3 GB | ≤16 GB | cpu | unknown (not stated on the docs page) | maintained |
| [Subtitle Edit](#subtitle-edit) | tool-app | 0.5 GB | ≤16 GB | cpu | MIT | active |
| [sup-to-srt](#sup-to-srt) | library | 0.3 GB | ≤16 GB | cpu | unknown (none stated in the repo page) | maintained |
| [sup2srt](#sup2srt) | library | 0.3 GB | ≤16 GB | cpu | MIT | active |
| [VobSub2SRT](#vobsub2srt) | library | 0.3 GB | ≤16 GB | cpu | GPL-3.0 | stale |

## Entries

### pgsrip

**library** · by community (ratoaq2) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT (the pgsrip name and logo are excluded) · released 2021 · active

- **What it does:** Python command-line tool that pulls PGS tracks out of MKV, MKS or SUP files and writes an SRT next to the video. Uses Tesseract by default, can use RapidOCR instead, and also lists an OpenAI-compatible vision engine and plug-in engines.
- **Good at:** Batch conversion of PGS across a folder; has a Docker image; fits into media-server automation.
- **Weak at:** PGS only, no VobSub. OCR mistakes still appear and existing SRT files are skipped unless you force it.
- **What people say:** Suggested in the Plex thread as the command-line alternative to Subtitle Edit for PGS. The author asks users to report persistent OCR errors with a sample.
- **Links:** [Repo](https://github.com/ratoaq2/pgsrip) · [Home](https://pypi.org/project/pgsrip/)
- **Discussion:** [1](https://forums.plex.tv/t/introduction-convert-image-based-subtitles-to-srt-with-subtitle-edit/636187)
- **Popularity:** 83 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Convert image-based Blu-ray subtitles (PGS) in .mkv, .mks, and .sup files to text .srt files, with OCR.” [source](https://github.com/ratoaq2/pgsrip)
- **Discussions that name it:** [1](https://github.com/ratoaq2/pgsrip/issues/80) · [2](https://github.com/ratoaq2/pgsrip/issues/11) · [3](https://github.com/ratoaq2/pgsrip/issues/9)

### PgsToSrt

**library** · by community (Tentacule) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 · released 2019 · maintained

- **What it does:** .NET command-line tool that reads PGS from an MKV track or an extracted .sup file and writes SRT using Tesseract 4 or 5 through a .NET wrapper. Ships a Docker image that can download a language on demand.
- **Good at:** Scripted PGS to SRT on Windows or Linux with any Tesseract language.
- **Weak at:** Needs .NET 8 and per-language Tesseract data. No VobSub (an open request). Docker users who do not mount a tessdata folder re-download languages every run.
- **What people say:** Open issues include a report that one release produced more empty subtitles than an earlier one, requests for bulk conversion and VobSub support, and a broken build-all target.
- **Links:** [Repo](https://github.com/Tentacule/PgsToSrt)
- **Discussion:** [1](https://github.com/Tentacule/PgsToSrt/issues)
- **Popularity:** 114 GitHub stars · licence on record: AGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Convert PGS subtitles to SRT using OCR.” [source](https://github.com/Tentacule/PgsToSrt)
- **Discussions that name it:** [1](https://github.com/Tentacule/PgsToSrt/issues/1) · [2](https://github.com/Tentacule/PgsToSrt/issues/51) · [3](https://github.com/Tentacule/PgsToSrt/issues/41) · [4](https://github.com/Tentacule/PgsToSrt/issues/19) · [5](https://github.com/Tentacule/PgsToSrt/issues/53)

### subtile-ocr

**library** · by community · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: unknown (not stated on the docs page) · released unknown · maintained

- **What it does:** Rust fork of vobsubocr that turns DVD VobSub (.idx/.sub) into SRT with Tesseract. It preprocesses the images and splits each line into its own image, which it says helps non-English languages. The crate also exposes a PGS function.
- **Good at:** VobSub with non-English text; a modern replacement for VobSub2SRT.
- **Weak at:** Needs the Tesseract and Leptonica development libraries to build; the usage docs focus on VobSub only.
- **Research note (no link, unverified):** Described by its own docs as the closest tool to VobSub2SRT with better output for non-English languages; no independent threads found.
- **Links:** [Home](https://docs.rs/subtile-ocr)

### Subtitle Edit

**tool-app** · by community (Nikse and contributors) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released 2014 · active

- **What it does:** Open-source subtitle editor with a built-in OCR step for PGS, VobSub and other image subtitles, plus a review screen with a spell-check style list of unknown words. Windows, macOS and Linux builds exist (Linux needs mpv and ffmpeg for video features).
- **Good at:** Interactive correction: you see the bitmap next to the recognised text, fix the unknown words and save as SRT or many other formats. Handles both PGS and VobSub.
- **Weak at:** Not made for unattended batch conversion of whole libraries. Quality depends on the OCR engine and language data you pick.
- **What people say:** Plex forum users call its OCR good and simple but stress checking the unknown-words list, picking the right language data and not over-filling the dictionary. Recent GitHub issues show ongoing fixes for accents, split letters and the nOCR and Tesseract back ends.
- **Links:** [Repo](https://github.com/SubtitleEdit/subtitleedit)
- **Discussion:** [1](https://forums.plex.tv/t/introduction-convert-image-based-subtitles-to-srt-with-subtitle-edit/636187) · [2](https://github.com/SubtitleEdit/subtitleedit/issues?q=ocr)
- **Popularity:** 15,205 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=8972340) · [2](https://github.com/SubtitleEdit/subtitleedit/issues/3209)

### sup-to-srt

**library** · by community (diogo464) · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: unknown (none stated in the repo page) · released 2025 · maintained

- **What it does:** Rust tool that converts PGS .sup subtitles to SRT with Tesseract, packaged as a container image you can pipe a .sup file into.
- **Good at:** Simple pipe-in, SRT-out use in a container.
- **Weak at:** Small, little-used project with no stated licence and no documented language handling.
- **What people say:** A user automating Blu-ray rips asked whether the converter works for French subtitles, since it had no language option.
- **Links:** [Repo](https://github.com/diogo464/sup-to-srt)
- **Discussion:** [1](https://github.com/diogo464/sup-to-srt/issues/1)

### sup2srt

**library** · by community (Frank Hoffmann) · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: MIT · released 2026-06 · active

- **What it does:** Small Python package that converts PGS .sup files to SRT with Tesseract, with batch mode, multithreading and several languages. Marked alpha on PyPI.
- **Good at:** Lightweight scripted conversion when you already have .sup files.
- **Weak at:** Very new and alpha; Tesseract and language packs must be installed separately; the author notes OCR works best on dark text on white, so preprocessing matters.
- **Research note (no link, unverified):** No community discussion found yet; it is a recent release.
- **Links:** [Home](https://pypi.org/project/sup2srt/)

### VobSub2SRT

**library** · by community (ruediger) · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2010 · stale

- **What it does:** Original command-line converter from VobSub (.idx/.sub, optionally .ifo) to SRT using Tesseract. Can list languages and dump the subtitle images to check what the OCR saw.
- **Good at:** Quick DVD subtitle conversion on Linux.
- **Weak at:** No image preprocessing (still on its to-do list), build notes mention very old Ubuntu releases, Chinese and some other languages need manual Tesseract language settings.
- **Research note (no link, unverified):** The repo has many open issues and pull requests and the last code push was in 2023; users still use it but newer forks such as subtile-ocr are pitched as improvements.
- **Links:** [Repo](https://github.com/ruediger/VobSub2SRT)
- **Popularity:** 319 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/ruediger/VobSub2SRT/issues/34) · [2](https://github.com/ruediger/VobSub2SRT/issues/67) · [3](https://github.com/ruediger/VobSub2SRT/issues/73) · [4](https://github.com/ruediger/VobSub2SRT/issues/33) · [5](https://github.com/ruediger/VobSub2SRT/issues/81)

## Where to watch

- SubtitleEdit/subtitleedit on GitHub
- ratoaq2/pgsrip
- Tesseract and RapidOCR releases (the engines under all of these)
- Plex, Jellyfin and Kodi forums for subtitle workflow threads
