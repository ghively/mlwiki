# Swipe-keyboard decoding

*Family: [Documents & text](README.md) · 11 entries · maturity: moving-fast · researched 2026-12-02*

Turns the path of a finger gliding over a touchscreen keyboard into the word the person meant, using geometric path matching and, increasingly, small neural models plus a language model.

**Uses:** gesture or glide typing on phones; swipe typing on Linux touchscreen keyboards (KDE, Phosh, Steam Deck); accessibility and one-handed input; research on text entry; privacy-first offline keyboards

## State of play

The best-known open decoder is Google's glide library, which is closed source: HeliBoard cannot ship it and asks users to import it, while FUTO declined to support importing it on legal and security grounds. Open alternatives take two routes. Geometric template matching in the SHARK2 tradition (Urik, CleverKeys' second engine, AnySoftKeyboard) needs no model; and neural decoders (a 2.9 MB CTC model in CleverKeys, a Yandex-Cup-derived transformer by proshian, FUTO's own swipe model reported on HN in 2026-06) are small enough for phones. Community reports in 2026 say FUTO's new swipe model feels close to Gboard for some users, while earlier comments called it merely tolerable. Desktop Linux just gained OpenSwipe for KDE Plasma and Glissando for Phosh. Open problems are non-Latin scripts, personalised vocabularies, evaluation on real swipes and licence-clean training data.

## What's still missing

No open, permissively licensed decoder equal to Google's closed glide library that is bundled by default in a major open keyboard; training data for swipes is scarce and licence-clean data is rarer still. Reddit threads could not be read in this run.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AnySoftKeyboard](#anysoftkeyboard) | tool-app | 0.1 GB | ≤16 GB | phone | Apache-2.0 | active |
| [CleverKeys](#cleverkeys) | tool-app | 50 MB | ≤16 GB | phone | GPL-3.0 | active |
| [Community FUTO-style keyboard language models](#community-futo-style-keyboard-language-models) | neural-model | 0.1 GB | ≤16 GB | phone, cpu | CC-BY-SA-4.0 or Apache-2.0 depending on repo | active |
| [FlorisBoard](#florisboard) | tool-app | 0.1 GB | ≤16 GB | phone | Apache-2.0 | maintained |
| [FUTO Keyboard](#futo-keyboard) | tool-app | 0.2 GB | ≤16 GB | phone | FUTO Source First License 1.1 (source-available, not OSI open source; paid with indefinite trial) | active |
| [Glissando, Expressive Keyboard and OpenSwift](#glissando-expressive-keyboard-and-openswift) | tool-app | 0.1 GB | ≤16 GB | phone | GPL-3.0 (Glissando); MIT (Expressive Keyboard, OpenSwift) | active |
| [HeliBoard](#heliboard) | tool-app | 0.1 GB | ≤16 GB | phone | GPL-3.0 | active |
| [OpenSwipe (KDE Plasma)](#openswipe-kde-plasma) | tool-app | 0.1 GB | ≤16 GB | cpu | see repo (GitHub reports no single SPDX id) | active |
| [proshian neural-swipe-typing](#proshian-neural-swipe-typing) | neural-model | 0.1 GB | ≤16 GB | phone, cpu, nvidia | no licence declared | active |
| [SHARK2 and template-matching decoders](#shark2-and-template-matching-decoders) | classical-method | 10 MB | ≤16 GB | cpu, phone, mcu, browser | algorithm (implementations vary) | maintained |
| [Urik](#urik) | tool-app | 50 MB | ≤16 GB | phone | GPL-3.0 | active |

## Entries

### AnySoftKeyboard

**tool-app** · by community (Menny Even Danan) · needs about 0.1 GB of memory (estimate) · runs on phone · licence: Apache-2.0 · released 2012-04 · active

- **What it does:** Long-running offline Android keyboard with gesture typing among many languages.
- **Good at:** Wide language support and long maintenance history.
- **Weak at:** Gesture accuracy is less discussed than newer neural options.
- **What people say:** Users like it as an offline, open-source Android keyboard, one praising its Dvorak and Workman layout support and a one-touch way to disable autocorrect. One commenter notes it has glide typing even though they do not use it, and another says it is the only one of these keyboards that is open source under the OSI definition.
- **Links:** [Repo](https://github.com/AnySoftKeyboard/AnySoftKeyboard)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46772496) · [2](https://news.ycombinator.com/item?id=41802099) · [3](https://news.ycombinator.com/item?id=41003715) · [4](https://news.ycombinator.com/item?id=40833230)
- **Popularity:** 3,402 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42403813) · [2](https://news.ycombinator.com/item?id=41797047)

### CleverKeys

**tool-app** · by tribixbite (community) · 2.9 MB CTC swipe encoder (ONNX) plus beam search decoding in Kotlin params · needs about 50 MB of memory (estimate) · runs on phone · licence: GPL-3.0 · released 2025-09 · active

- **What it does:** Android keyboard with two selectable swipe engines: a layout-agnostic CTC neural model trained from scratch on MIT-licensed real swipe data, and a geometric SHARK2-style decoder. Covers seven bundled Latin languages and six non-Latin scripts.
- **Good at:** A genuinely open, tiny neural swipe decoder with sub-200 ms predictions; per-language packs and importable dictionaries.
- **Weak at:** Several languages have no real-swipe validation; project dropped its earlier QWERTY-only transformer in v1.6.0.
- **What people say:** Users report swipe typing that works during settings calibration but not in normal use. Other issues include wrong word picks with a Dutch pack, next-word prediction failing on Cyrillic layouts, and no password manager autofill.
- **Links:** [Repo](https://github.com/tribixbite/CleverKeys)
- **Discussion:** [1](https://github.com/tribixbite/CleverKeys/issues/127)
- **Popularity:** 517 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “CleverKeys is a feature-rich open-source keyboard for Android.” [source](https://github.com/tribixbite/CleverKeys)
- **Discussions that name it:** [1](https://github.com/tribixbite/CleverKeys/issues/63)

### Community FUTO-style keyboard language models

**neural-model** · by community (HF uploaders) · tens of millions of parameters params · needs about 0.1 GB of memory (estimate) · runs on phone, cpu · licence: CC-BY-SA-4.0 or Apache-2.0 depending on repo · released 2024-09 · active

- **What it does:** Small language models in the format FUTO Keyboard loads for word prediction and swipe ranking, uploaded for French, Russian, Greek, Danish and Portuguese among others.
- **Good at:** Gives non-English users prediction models for open keyboards.
- **Weak at:** Quality and licensing vary by uploader.
- **Research note (no link, unverified):** Regular uploads through 2026-11 show active grassroots training.
- **Links:** [Hugging Face](https://huggingface.co/baltoche/futo-keyboard-lm-fr)
- **Popularity:** 1 Hugging Face likes · 403 recent downloads · licence on record: cc-by-sa-4.0

### FlorisBoard

**tool-app** · by community (patrickgold) · needs about 0.1 GB of memory (estimate) · runs on phone · licence: Apache-2.0 · released 2020-04 · maintained

- **What it does:** Open-source Android keyboard that had glide typing in beta versions and has been reworking its language processing; the feature history is documented in long-running issues.
- **Good at:** Permissive Apache-2.0 base to build from.
- **Weak at:** Glide typing availability varies by release; issue tracker shows bugs such as glide not working on empty fields.
- **What people say:** An issue thread notes FlorisBoard once had very functional gesture typing but removed it to redo it with new language processing, and that a contributor was helping reimplement it.
- **Links:** [Repo](https://github.com/florisboard/florisboard)
- **Discussion:** [1](https://github.com/florisboard/florisboard/issues/139) · [2](https://github.com/florisboard/florisboard/issues/847)
- **Popularity:** 8,824 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47236214) · [2](https://github.com/florisboard/florisboard/issues/2362) · [3](https://news.ycombinator.com/item?id=49868545)

### FUTO Keyboard

**tool-app** · by FUTO · swipe model plus transformer language model (sizes not published in README) params · needs about 0.2 GB of memory (estimate) · runs on phone · licence: FUTO Source First License 1.1 (source-available, not OSI open source; paid with indefinite trial) · released 2024-05 · active

- **What it does:** Offline Android keyboard forked from AOSP LatinIME with gesture typing, a small transformer language model for prediction and its own swipe model; community fine-tuned language models exist on the Hub.
- **Good at:** Fully offline with a modern prediction model; swipe has improved over time.
- **Weak at:** Not OSI licensed; earlier swipe quality complaints; does not support loading Google's glide library.
- **What people say:** HN comments range from 'bad for swipe typing' (2025-12) and 'tolerable swipe typing' (2026-03) to a 2026-06 report that with the new swipe model it is the first Android keyboard the commenter did not feel was a compromise against Gboard. A maintainer closed a request to import Google's library as 'not planned', citing legal and security risk.
- **Links:** [Repo](https://github.com/futo-org/android-keyboard) · [Home](https://keyboard.futo.tech/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48651014) · [2](https://news.ycombinator.com/item?id=47256982) · [3](https://news.ycombinator.com/item?id=46241820) · [4](https://github.com/futo-org/android-keyboard/issues/1867)
- **Popularity:** 3,550 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50408859) · [2](https://news.ycombinator.com/item?id=50009323) · [3](https://news.ycombinator.com/item?id=49778290)

### Glissando, Expressive Keyboard and OpenSwift

**tool-app** · by community · needs about 0.1 GB of memory (estimate) · runs on phone · licence: GPL-3.0 (Glissando); MIT (Expressive Keyboard, OpenSwift) · released 2025-12 · active

- **What it does:** Newer open keyboards advertising glide typing: Glissando for Phosh and postmarketOS, Expressive Keyboard with Material 3 and JavaScript plugins, and OpenSwift with offline prediction.
- **Good at:** Signs of a growing ecosystem beyond the big projects.
- **Weak at:** Young single-maintainer repos; decoding method not documented in the places read.
- **What people say:** A pull request says the Phosh session requires the keyboard to register with gnome-session, and the change fixes a session failure there. Planned work includes signed arm64 packages and an APT repository for updates.
- **Links:** [Repo](https://github.com/x-vlad-x/glissando) · [Home](https://github.com/kotlalipopus/Expressive-Keyboard)
- **Discussion:** [1](https://github.com/x-vlad-x/glissando/pull/1) · [2](https://github.com/x-vlad-x/glissando/issues/16) · [3](https://github.com/x-vlad-x/glissando/issues/21)
- **Popularity:** 4 GitHub stars · licence on record: GPL-3.0

### HeliBoard

**tool-app** · by community (Helium314) · n/a (AOSP LatinIME based) params · needs about 0.1 GB of memory (estimate) · runs on phone · licence: GPL-3.0 · released 2022-03 · active

- **What it does:** Privacy-focused open-source Android keyboard whose glide typing works only with a closed-source library the user supplies; an open reimplementation is being tracked in the issue tracker.
- **Good at:** Many users call its glide typing, with Google's library imported, the most accurate available; strong customisation.
- **Weak at:** Glide typing depends on a proprietary native library the project cannot distribute; breakages with OS updates were reported.
- **What people say:** HN users repeatedly recommend it and say its glide typing is the best they have found once the Gboard library is added. Issues include garbage suggestions from glide typing, a breakage after a GrapheneOS update, and a long thread by a contributor mapping out a library-free implementation.
- **Links:** [Repo](https://github.com/HeliBorg/HeliBoard)
- **Discussion:** [1](https://github.com/HeliBorg/HeliBoard/issues/668) · [2](https://github.com/HeliBorg/HeliBoard/issues/48) · [3](https://news.ycombinator.com/item?id=46092952) · [4](https://news.ycombinator.com/item?id=47251493)
- **Popularity:** 6,739 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “HeliBoard is a privacy-conscious and customizable open-source keyboard, based on AOSP / OpenBoard.” [source](https://github.com/HeliBorg/HeliBoard)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49592222) · [2](https://news.ycombinator.com/item?id=49594027) · [3](https://news.ycombinator.com/item?id=49593001)

### OpenSwipe (KDE Plasma)

**tool-app** · by itsdestin · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: see repo (GitHub reports no single SPDX id) · released 2026-10 · active

- **What it does:** Adds swipe typing, suggestions and spelling help to KDE Plasma's on-screen keyboard on Wayland, for English, French, German and Spanish, including Steam Deck and Bazzite.
- **Good at:** Brings swipe to the Linux desktop and handheld gaming.
- **Weak at:** Test release; four languages; Plasma on Wayland only.
- **What people say:** A GitHub issue reports that the package cannot be enabled on Fedora KDE 42 with Plasma Keyboard on Wayland.
- **Links:** [Repo](https://github.com/itsdestin/openswipe)
- **Discussion:** [1](https://github.com/itsdestin/openswipe/issues/27)
- **Popularity:** 22 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Swipe typing, word suggestions and spelling help on KDE Plasma's on-screen keyboard.” [source](https://github.com/itsdestin/openswipe)

### proshian neural-swipe-typing

**neural-model** · by proshian (Yandex Cup 2023 solution, now standalone) · transformer encoder-decoder (small) params · needs about 0.1 GB of memory (estimate) · runs on phone, cpu, nvidia · licence: no licence declared · released 2023-10 · active

- **What it does:** Transformer that turns swipe curves into word candidates with a new swipe-point embedding built from a weighted sum of key embeddings and a dictionary-masked beam search; includes an ExecuTorch Android integration.
- **Good at:** Open training and evaluation code with a live web demo and a research report.
- **Weak at:** Android library is out of date and no licence is stated; needs a swipe dataset.
- **Research note (no link, unverified):** Maintained actively in 2026-12 but small following.
- **Links:** [Repo](https://github.com/proshian/neural-swipe-typing)
- **Popularity:** 21 GitHub stars

### SHARK2 and template-matching decoders

**classical-method** · by research tradition (Kristensson and Zhai) · needs about 10 MB of memory (estimate) · runs on cpu, phone, mcu, browser · licence: algorithm (implementations vary) · released 2004 · maintained

- **What it does:** Geometric word-gesture recognition: compares the swipe path to ideal paths of dictionary words (shape and location channels) and ranks candidates with a language model.
- **Good at:** No model files, tiny memory, explainable.
- **Weak at:** Ambiguity on short words and sloppy swipes; needs good dictionary and language model for ranking.
- **Research note (no link, unverified):** Named by CleverKeys as the design of its layout-agnostic geometric engine; Urik and others use similar geometric matching.
- **Links:** [Repo](https://github.com/tribixbite/CleverKeys)
- **Popularity:** 517 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/tribixbite/CleverKeys/issues/127) · [2](https://github.com/tribixbite/CleverKeys/issues/63)

### Urik

**tool-app** · by urikdev · n/a (geometric) params · needs about 50 MB of memory (estimate) · runs on phone · licence: GPL-3.0 · released 2025-09 · active

- **What it does:** Privacy-focused Android keyboard with swipe typing based on geometric path matching and vertex detection, no network permission.
- **Good at:** Model-free swipe decoding that is simple to audit.
- **Weak at:** Geometric decoders struggle with ambiguous short words compared with neural models.
- **What people say:** Announced on HN in 2025-12 as an open beta on Google Play awaiting F-Droid; pushed in 2026-09.
- **Links:** [Repo](https://github.com/urikdev/Urik)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46221227)
- **Popularity:** 416 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Privacy-focused Android keyboard with swipe typing, custom layouts, and password manager support.” [source](https://github.com/urikdev/Urik)
- **Discussions that name it:** [1](https://github.com/urikdev/Urik/issues/807) · [2](https://github.com/urikdev/Urik/issues/380)

## Where to watch

- github.com/futo-org/android-keyboard
- github.com/HeliBorg/HeliBoard issue 668
- github.com/tribixbite/CleverKeys
- github.com/proshian/neural-swipe-typing
- F-Droid keyboard listings
- NLnet NGI Mobifree (funds HeliBoard)
- r/Android and r/androidapps (not directly readable by this run)
