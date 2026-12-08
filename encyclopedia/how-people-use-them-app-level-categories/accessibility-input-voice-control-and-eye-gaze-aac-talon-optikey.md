# Accessibility input: voice control and eye-gaze AAC (Talon, OptiKey)

*Family: [How people use them (app-level categories)](README.md) · 12 entries · maturity: mature · researched 2026-12-02*

Lets people who cannot use a keyboard or mouse operate a computer and communicate through voice commands, head or eye tracking, switches, or symbol and predictive-text boards.

**Uses:** Hands-free programming after RSI or injury; Eye-gaze typing and speech for ALS and motor neurone disease; AAC symbol boards for speech and language impairment; Voice-controlled mouse and games

## State of play

The tools people actually use are mostly hand-built, community-maintained programs rather than models: Talon with its community command set and Cursorless for voice coding, OptiKey for eye-gaze typing on Windows, and AAC apps such as Cboard and AsTeRICS Grid. Talon ships its own speech engine and optional eye-tracker mouse but is closed source, free with donation-based beta access. Open Linux options are thinner (Numen, nerd-dictation on Vosk, Dragonfly with Kaldi). Webcam and head-tracking pointers are fragile: Google's Project Gameface was archived in September 2025 and WebGazer's maintainers no longer guarantee updates. HN users say Dragon is outdated, accuracy of even 95 percent causes cascading corrections, good voice control needs a custom shorthand, and eye trackers are expensive and struggle in bright light.

## What's still missing

No modern open speech model built for voice control: Talon's engine is closed, and Whisper-class models are batch dictation engines that are poor for short commands. No open webcam eye-gaze system matches dedicated trackers, and the Google and Brown efforts are archived or unmaintained. Overlaps existing Gaze tracking, Desktop dictation and Constrained-phrase recognition categories. Public Reddit threads could not be read in this run.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AsTeRICS Grid](#asterics-grid) | tool-app | ? | ? | browser, phone | AGPL-3.0 (docs CC BY-SA; ResponsiveVoice text-to-speech is free for non-commercial use only) | active |
| [Cboard](#cboard) | tool-app | ? | ? | browser, phone | GPL-3.0 (ARASAAC symbols CC BY-NC-SA, Mulberry CC BY-SA) | active |
| [Cursorless](#cursorless) | tool-app | ? | ? | cpu | MIT | active |
| [Dasher](#dasher) | tool-app | ? | ? | cpu | GPL-2.0 | maintained |
| [Dragonfly (dragonfly2)](#dragonfly-dragonfly2) | library | ? | ? | cpu | LGPL-3.0 | maintained |
| [nerd-dictation](#nerd-dictation) | tool-app | ? | ? | cpu | GPL-3.0 | maintained |
| [Numen](#numen) | tool-app | ? | ? | cpu | free (libre) software; exact licence not stated on the page read | maintained |
| [OptiKey](#optikey) | tool-app | ? | ? | cpu | GPL-3.0 | maintained |
| [Talon community command set](#talon-community-command-set) | tool-app | ? | ? | cpu, apple | MIT | maintained |
| [Talon Voice](#talon-voice) | tool-app | ? | ? | cpu, apple | Closed source, free to use; beta features via Patreon donations | active |
| [Project Gameface](#project-gameface) | tool-app | 0.5 GB | ≤16 GB | cpu, phone | Apache-2.0 | stale |
| [WebGazer.js](#webgazerjs) | library | 0.2 GB | ≤16 GB | browser, cpu | GPL-3.0 (LGPL-3.0 for companies under a valuation limit) | stale |

## Entries

### AsTeRICS Grid

**tool-app** · by AsTeRICS Foundation · memory need unknown · runs on browser, phone · licence: AGPL-3.0 (docs CC BY-SA; ResponsiveVoice text-to-speech is free for non-commercial use only) · released unknown · active

- **What it does:** Grid-based AAC app with offline use, eye-gaze, head-tracking, switch and scanning input, word prediction, pictogram search and smart-home control.
- **Good at:** Wide input-method support; funded research development through 2028; installs from the browser.
- **Weak at:** Needs external trackers for gaze; speech output uses a licensed TTS component.
- **Research note (no link, unverified):** No forum thread read.
- **Links:** [Repo](https://github.com/asterics/AsTeRICS-Grid)
- **Popularity:** 128 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://github.com/asterics/Asterics-AAC/pull/550)

### Cboard

**tool-app** · by Cboard community · memory need unknown · runs on browser, phone · licence: GPL-3.0 (ARASAAC symbols CC BY-NC-SA, Mulberry CC BY-SA) · released unknown · active

- **What it does:** Open AAC web app that builds symbol boards from Mulberry, ARASAAC and Global Symbols and speaks them with the browser speech synthesiser.
- **Good at:** Free, works in a browser, over 40 languages, installable as a PWA or Docker image.
- **Weak at:** Translations are mostly machine-generated; speech voices depend on the platform; eye tracking is not described on the page read.
- **Research note (no link, unverified):** No forum thread read.
- **Links:** [Repo](https://github.com/cboard-org/cboard)
- **Popularity:** 770 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9399485) · [2](https://github.com/cboard-org/cboard/pull/925)

### Cursorless

**tool-app** · by cursorless-dev (community) · memory need unknown · runs on cpu · licence: MIT · released unknown · active

- **What it does:** A spoken language for structural code editing: it decorates every token in VS Code so you can say short commands to select, move or delete semantic units.
- **Good at:** Fast code edits by voice without reading symbols aloud.
- **Weak at:** Depends on Talon today (a keyboard version is only planned); VS Code focus.
- **Research note (no link, unverified):** No forum thread read; the repo shows 524 open issues and ongoing releases.
- **Links:** [Repo](https://github.com/cursorless-dev/cursorless)
- **Popularity:** 1,346 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Cursorless is a spoken language for structural code editing, enabling developers to code by voice at speeds not possible with a keyboard.” [source](https://github.com/cursorless-dev/cursorless)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49986831) · [2](https://news.ycombinator.com/item?id=48373631) · [3](https://news.ycombinator.com/item?id=47001319) · [4](https://news.ycombinator.com/item?id=44173663)

### Dasher

**tool-app** · by Dasher project · n/a (statistical language model) params · memory need unknown · runs on cpu · licence: GPL-2.0 · released unknown · maintained

- **What it does:** Zooming predictive text-entry interface driven by pointer motion, aimed at people who cannot use a keyboard.
- **Good at:** Fast text entry with only a pointing input; supports many languages.
- **Weak at:** Learning curve; the README read gives no tracker or hardware details.
- **What people say:** Mentioned as an alternative to OptiKey in the OptiKey HN thread; no direct review read.
- **Links:** [Repo](https://github.com/dasher-project/dasher)
- **Discussion:** [1](https://news.ycombinator.com/item?id=10198899)
- **Popularity:** 177 GitHub stars · licence on record: GPL-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9344821) · [2](https://news.ycombinator.com/item?id=9340432)

### Dragonfly (dragonfly2)

**library** · by community (dictation-toolbox) · memory need unknown · runs on cpu · licence: LGPL-3.0 · released unknown · maintained

- **What it does:** Python framework for custom voice commands on top of Dragon NaturallySpeaking, Windows Speech Recognition, Kaldi or CMU Pocket Sphinx.
- **Good at:** Lets you use open engines like Kaldi instead of Dragon; basis of older voice-coding setups.
- **Weak at:** Linux support only on X11; Dragon support stops at version 16.
- **Research note (no link, unverified):** No forum thread read.
- **Links:** [Repo](https://github.com/dictation-toolbox/dragonfly)
- **Popularity:** 418 GitHub stars · licence on record: LGPL-3.0

### nerd-dictation

**tool-app** · by community (ideasman42) · n/a (uses VOSK models) params · memory need unknown · runs on cpu · licence: GPL-3.0 · released unknown · maintained

- **What it does:** Simple offline dictation for desktop Linux using the VOSK API, typing via xdotool, ydotool, dotool or wtype and customised by a Python config script.
- **Good at:** Hackable, no background process, spoken numbers to digits.
- **Weak at:** VOSK output is all lowercase; slow first start on slow disks; proper-noun capitalisation unsolved.
- **Research note (no link, unverified):** No forum thread read; the README lists its own caveats.
- **Links:** [Repo](https://github.com/ideasman42/nerd-dictation)
- **Popularity:** 1,951 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41555360) · [2](https://news.ycombinator.com/item?id=32378504) · [3](https://news.ycombinator.com/item?id=31423792) · [4](https://news.ycombinator.com/item?id=30618316) · [5](https://news.ycombinator.com/item?id=30118224) · [6](https://github.com/ideasman42/nerd-dictation/issues/4)

### Numen

**tool-app** · by community (John Gebbie) · memory need unknown · runs on cpu · licence: free (libre) software; exact licence not stated on the page read · released unknown · maintained

- **What it does:** Offline, modal voice control for Linux that works as a context-free keyboard alternative.
- **Good at:** Fully local and free; recommended for people with broken wrists.
- **Weak at:** Linux only; docs read do not state engine or detailed features.
- **What people say:** The developer himself recommends it on HN for people with broken wrists; no outside review was read.
- **Links:** [Home](https://numenvoice.org/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=36432982)

### OptiKey

**tool-app** · by Julius Sweetland and community · memory need unknown · runs on cpu · licence: GPL-3.0 · released 2015 · maintained

- **What it does:** Free on-screen keyboard for Windows that lets people with motor neurone disease type, speak and control the computer with a low-cost eye tracker, mouse or webcam.
- **Good at:** Works with consumer eye trackers; dwell selection; also supports switches and Glassouse; a Tobii Eye Tracker 5 plugin exists.
- **Weak at:** Windows only; the repo shows a v4.1.1 release in September 2024; docs read do not list tracker models.
- **What people say:** On HN a commenter whose mother has ALS says eye trackers work better in dim rooms because sunlight disturbs the infrared camera, another found Tobii software tracks one eye, and trackers are expensive; Dasher, head tracking and voice programming are mentioned as alternatives.
- **Links:** [Repo](https://github.com/OptiKey/OptiKey) · [Home](http://www.optikey.org)
- **Discussion:** [1](https://news.ycombinator.com/item?id=10198899)
- **Popularity:** 4,434 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “OptiKey is an on-screen keyboard that is designed to help Motor Neuron Disease (MND) patients interact with Windows computers.” “When used with an eye-tracking device, OptiKey's on-screen keyboard allows MND patients to complete tasks, such as email composition, using only their eyes.” [source](https://github.com/OptiKey/OptiKey)
- **When to use it, from the project's page** (picked by a model, not rewritten): “When used with an eye-tracking device, OptiKey's on-screen keyboard allows MND patients to complete tasks, such as email composition, using only their eyes.” [source](https://github.com/OptiKey/OptiKey)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=37279287) · [2](https://news.ycombinator.com/item?id=32712293)

### Talon community command set

**tool-app** · by talonhub (community) · memory need unknown · runs on cpu, apple · licence: MIT · released unknown · maintained

- **What it does:** Community-supported voice command set for Talon (formerly knausj_talon) covering the alphabet, keys, symbols, formatters, mouse, editing, window management, terminals and programming-language support.
- **Good at:** The standard starting point for new Talon users; works with Cursorless and Rango.
- **Weak at:** Maintainers say they reply as time and health permit, so issues can sit.
- **Research note (no link, unverified):** No separate thread read; sits behind the Talon discussions.
- **Links:** [Repo](https://github.com/talonhub/community)
- **Popularity:** 889 GitHub stars · licence on record: MIT

### Talon Voice

**tool-app** · by Talon (Ryan Hileman, Patreon-funded) · n/a (own speech engine) params · memory need unknown · runs on cpu, apple · licence: Closed source, free to use; beta features via Patreon donations · released unknown · active

- **What it does:** Scriptable hands-free input: voice commands defined in .talon files, noise commands such as pop to click and hiss to scroll, and eye-tracking mouse control, on Windows, macOS and Linux (X11).
- **Good at:** Deeply customisable; large community of programmers; one user says it felt as comfortable as a keyboard after a few weeks.
- **Weak at:** Closed source with thin documentation per some commenters; eye tracking needs a Tobii tracker (Tobii 4 or 5 recommended); Linux limited to X11; steep setup.
- **What people say:** HN threads call it very nice to work with and a lifesaver for RSI, while others wish it were open source and one could not get eye tracking working without hardware.
- **Links:** [Repo](https://github.com/talonhub/community) · [Home](https://talonvoice.com)
- **Discussion:** [1](https://news.ycombinator.com/item?id=24978733) · [2](https://news.ycombinator.com/item?id=30117383) · [3](https://news.ycombinator.com/item?id=36432982)
- **Popularity:** 889 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49986831) · [2](https://news.ycombinator.com/item?id=49004770)

### Project Gameface

**tool-app** · by Google · small (MediaPipe face landmarks and blendshapes) params · needs about 0.5 GB of memory (estimate) · runs on cpu, phone · licence: Apache-2.0 · released unknown · stale

- **What it does:** Head-movement and facial-gesture mouse control for Windows and Android built on MediaPipe face landmark detection.
- **Good at:** Works from an ordinary webcam with no special tracker.
- **Weak at:** The repository was archived and is read-only since 2025-09; not meant for life-critical use.
- **Research note (no link, unverified):** A search for HN discussion returned no threads; no community commentary was found.
- **Links:** [Repo](https://github.com/google/project-gameface)
- **Popularity:** 631 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Project Gameface helps gamers control their mouse cursor using their head movement and facial gestures.” [source](https://github.com/google/project-gameface)
- **Discussions that name it:** [1](https://github.com/google/project-gameface/issues/5) · [2](https://news.ycombinator.com/item?id=42187522)

### WebGazer.js

**library** · by Brown HCI · n/a (regression over eye features) params · needs about 0.2 GB of memory (estimate) · runs on browser, cpu · licence: GPL-3.0 (LGPL-3.0 for companies under a valuation limit) · released 2016 · stale

- **What it does:** Webcam eye-tracking in the browser that learns the mapping from eye features to screen position from your clicks.
- **Good at:** No server or hardware; runs locally in JavaScript.
- **Weak at:** Maintainers say updates are no longer guaranteed; accuracy varies by setup and calibration.
- **Research note (no link, unverified):** No fresh community thread was read.
- **Links:** [Repo](https://github.com/brownhci/WebGazer)
- **Popularity:** 3,923 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “WebGazer.js is an eye tracking library that uses common webcams to infer the eye-gaze locations of web visitors on a page in real time.” [source](https://github.com/brownhci/WebGazer)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=23183533) · [2](https://news.ycombinator.com/item?id=23863669)

## Where to watch

- talon.wiki and the Talon Slack
- OptiKey GitHub issues
- AsTeRICS Foundation
- r/accessibility and r/ALS communities
- Cursorless repo
