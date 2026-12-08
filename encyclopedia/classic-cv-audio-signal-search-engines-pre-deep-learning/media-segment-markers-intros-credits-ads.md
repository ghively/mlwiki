# Media segment markers (intros, credits, ads)

*Family: [Classic CV, audio signal & search engines (pre-deep-learning)](README.md) · 17 entries · maturity: moving-fast · researched 2026-12-02*

Finds the timestamps where a TV episode or movie has an intro, recap, credits, preview or ad break, so players can offer a skip button or cut them out.

**Uses:** skip-intro and skip-credits buttons in Jellyfin and Plex; removing commercials from DVR recordings; auto-skipping sponsor segments in online video; adding chapter marks to recordings; splitting video into shots or scenes

## State of play

Jellyfin now has a native MediaSegments API, and the Intro Skipper plugin (Jellyfin 12.x) publishes detected intros, credits, recaps, previews and commercials into it using Chromaprint audio matching, black-frame analysis, chapter names and subtitle patterns; crowdsourced databases such as TheIntroDB feed the same API. Plex does its own server-side detection (intros, credits, commercials are Plex Pass features per a third-party tool's README) and tools such as PlexAutoSkip act on those markers. For live-TV recordings Comskip, a long-lived GPL detector using black frames, logos, silence, aspect ratio, closed captions and scene changes, is still the open standard. Shot-boundary tools (PySceneDetect, TransNetV2) cover scene cuts, and SponsorBlock shows the crowdsourced alternative for online video. Open problems are credits detection without matching episodes, movies, and sharing markers between servers without legal friction.

## What's still missing

No open model detects credits and recaps inside a single movie or one-off episode reliably without matching other episodes; most open detection is rule-based (audio match, black frames, chapters). There is no open, shareable, local-first marker database equivalent to a licensed commercial one.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AniSkip](#aniskip) | tool-app | 50 MB | ≤16 GB | browser | MIT | active |
| [Comskip](#comskip) | tool-app | 0.5 GB | ≤16 GB | cpu | GPL-2.0 | maintained |
| [FFmpeg detection filters (blackdetect, silencedetect, freezedetect, scdet)](#ffmpeg-detection-filters-blackdetect-silencedetect-freezedetect-scdet) | library | 0.1 GB | ≤16 GB | cpu, nvidia, apple, phone | LGPL-2.1+ (GPL if built with GPL components) | active |
| [Intro Skipper (Jellyfin plugin)](#intro-skipper-jellyfin-plugin) | tool-app | 1 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [Jellyfin MediaSegments API](#jellyfin-mediasegments-api) | tool-app | 1 GB | ≤16 GB | cpu, nvidia, amd, apple | GPL-2.0 | active |
| [Plex Media Server markers (intro, credits, ads)](#plex-media-server-markers-intro-credits-ads) | tool-app | 1 GB | ≤16 GB | cpu, nvidia, apple, phone | Proprietary closed source; the server is free to run, marker detection is described as a Plex Pass feature by third-party tools | active |
| [PlexAutoSkip](#plexautoskip) | tool-app | 0.1 GB | ≤16 GB | cpu | MIT | maintained |
| [Podly (podcast ad removal)](#podly-podcast-ad-removal) | tool-app | 6 GB | ≤16 GB | nvidia, amd, cpu | MIT | active |
| [PySceneDetect](#pyscenedetect) | library | 0.3 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [SponsorBlock](#sponsorblock) | tool-app | 50 MB | ≤16 GB | browser, phone | Extension GPL-3.0; server AGPL-3.0; database and API CC BY-NC-SA 4.0 | active |
| [TheIntroDB and its Jellyfin plugin](#theintrodb-and-its-jellyfin-plugin) | tool-app | 0.1 GB | ≤16 GB | cpu | Plugin GPL-3.0-or-later; database terms not stated on the pages read | active |
| [AutoShot](#autoshot) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | MIT | stale |
| [comchap and comcut](#comchap-and-comcut) | tool-app | 0.1 GB | ≤16 GB | cpu | MIT | stale |
| [jellyfin-plugin-media-analyzer](#jellyfin-plugin-media-analyzer) | tool-app | 1 GB | ≤16 GB | cpu | GPL-3.0 | superseded |
| [Original ConfusedPolarBear intro-skipper](#original-confusedpolarbear-intro-skipper) | tool-app | 1 GB | ≤16 GB | cpu | GPL-3.0 | superseded |
| [TransNet V2](#transnet-v2) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | MIT | stale |
| [Xenova SponsorBlock text classifiers](#xenova-sponsorblock-text-classifiers) | neural-model | 0.5 GB | ≤16 GB | cpu, browser | not stated on the model card | stale |

## Entries

### AniSkip

**tool-app** · by AniSkip contributors · needs about 50 MB of memory (estimate) · runs on browser · licence: MIT · released 2021-01 · active

- **What it does:** A browser extension that skips anime openings and endings using a crowdsourced timestamp database.
- **Good at:** Anime-specific coverage where audio matching across episodes is awkward.
- **Weak at:** Streaming sites only; depends on community submissions.
- **Research note (no link, unverified):** No forum thread read for this entry.
- **Links:** [Repo](https://github.com/aniskip/aniskip-extension)
- **Popularity:** 94 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/aniskip/aniskip-extension/pull/1167) · [2](https://github.com/aniskip/aniskip-extension/issues/370)

### Comskip

**tool-app** · by Erik Kaashoek · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: GPL-2.0 · released unknown · maintained

- **What it does:** A free commercial detector that processes recorded TV and outputs cut lists. Its default combines black frames, channel logos, resolution change, aspect ratio, silence and closed captions, with scene changes as an extra cue.
- **Good at:** Mature, scriptable, supports many output formats and is wrapped by DVR front ends; recent code activity (merge in November 2026, release V0.83 in February 2025).
- **Weak at:** Needs per-channel tuning and logo or caption cues; build and codec issues recur.
- **What people say:** Its issue tracker is mostly build and codec trouble (Windows cross-compile, unsupported codec errors, infinite loops on some H.264 files), which reflects how long it has depended on old FFmpeg APIs.
- **Links:** [Repo](https://github.com/erikkaashoek/Comskip)
- **Discussion:** [1](https://github.com/erikkaashoek/Comskip/issues/71) · [2](https://github.com/erikkaashoek/Comskip/issues/31)
- **Popularity:** 718 GitHub stars · licence on record: GPL-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9399617) · [2](https://news.ycombinator.com/item?id=8641753) · [3](https://news.ycombinator.com/item?id=40686843) · [4](https://github.com/erikkaashoek/Comskip/issues/92)

### FFmpeg detection filters (blackdetect, silencedetect, freezedetect, scdet)

**library** · by FFmpeg project · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: LGPL-2.1+ (GPL if built with GPL components) · released 2012 · active

- **What it does:** Built-in filters that log black frames, silence, frozen video and scene changes with timestamps; the basic cues behind commercial and credit detectors, and the Jellyfin ffmpeg fork also carries Chromaprint.
- **Good at:** Zero extra dependencies, scriptable, the raw cues for custom marker pipelines.
- **Weak at:** Cues only; you must combine and threshold them yourself.
- **What people say:** Used as building blocks for detection work: one commenter ran scene-change detection to split a long lesson video into chapters before OCR on the frames, and another used silenceremove to cut silence from long recordings, noting the thresholds need fiddling. Several people say the filter-graph syntax is hard to learn at first.
- **Links:** [Repo](https://github.com/FFmpeg/FFmpeg) · [Home](https://ffmpeg.org)
- **Discussion:** [1](https://news.ycombinator.com/item?id=21910892) · [2](https://news.ycombinator.com/item?id=37341475) · [3](https://news.ycombinator.com/item?id=45567064) · [4](https://news.ycombinator.com/item?id=42706095)
- **Popularity:** 68,756 GitHub stars

### Intro Skipper (Jellyfin plugin)

**tool-app** · by intro-skipper community (originally ConfusedPolarBear) · needs about 1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2023-10 · active

- **What it does:** Analyses audio and video of episodes and movies to find intros, credits, previews, recaps and commercials, and publishes them through Jellyfin's native MediaSegments provider. It requires Jellyfin's ffmpeg fork with Chromaprint.
- **Good at:** Free, fully local, multiple detectors (Chromaprint, chapter patterns, black-frame, silence refinement, subtitle recap and preview patterns), per-client and per-user auto-skip, editable timestamps.
- **Weak at:** Intro matching needs several episodes with the same theme; users report overshoots, slow scans on large libraries and caches that grow into many thousands of files; scheduled tasks have occasionally reprocessed the whole library.
- **What people say:** A forum user with about 2 TB of shows said cached scanning took roughly 3 hours but worried about 20,000-plus Chromaprint files; a GitHub bug report says a scheduled run redid the entire library with ffmpeg taking days; a maintainer's reply to a settings question was that the defaults are the best settings.
- **Links:** [Repo](https://github.com/intro-skipper/intro-skipper) · [Home](https://github.com/intro-skipper/intro-skipper/wiki)
- **Discussion:** [1](https://forum.jellyfin.org/t-introskipper?pid=55552) · [2](https://github.com/intro-skipper/intro-skipper/issues/834) · [3](https://github.com/orgs/intro-skipper/discussions/529)
- **Popularity:** 2,984 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=39236557) · [2](https://news.ycombinator.com/item?id=36381967)

### Jellyfin MediaSegments API

**tool-app** · by Jellyfin project · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: GPL-2.0 · released 2024 · active

- **What it does:** A server-side data model and plugin interface (introduced around Jellyfin 10.10, current in 12.4) that stores skippable segments per item and lets clients show skip buttons; providers such as Intro Skipper and TheIntroDB fill it.
- **Good at:** One shared segment format for all clients and providers instead of plugins modifying the web UI.
- **Weak at:** Needs a provider; segments appear only after the Media Segment Scan task has run, and SyncPlay skipping is client-controlled.
- **What people say:** Intro Skipper's maintainers say that as of Jellyfin 10.10 the plugin no longer modifies the UI, and in a discussion explained that it cannot know when another provider's timestamps will be ready, so users who rely only on external segments should disable its tasks.
- **Links:** [Repo](https://github.com/jellyfin/jellyfin) · [Home](https://jellyfin.org)
- **Discussion:** [1](https://github.com/orgs/intro-skipper/discussions/1050)
- **Popularity:** 60,008 GitHub stars · licence on record: GPL-2.0

### Plex Media Server markers (intro, credits, ads)

**tool-app** · by Plex Inc. · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Proprietary closed source; the server is free to run, marker detection is described as a Plex Pass feature by third-party tools · released unknown · active

- **What it does:** The Plex server detects intro, credits, commercial and advertisement markers locally and its players show skip buttons.
- **Good at:** Works out of the box for Plex users and exposes markers over its API.
- **Weak at:** Closed; exact detection method and plan requirements are not open and can change; remote sessions limit third-party skip tools.
- **What people say:** PlexAutoSkip's README says its markers are Intros, Commercials, Advertisements and Credits 'with Plex Pass' and that development is winding down because Plex is moving native skipping to the client.
- **Links:** [Home](https://www.plex.tv)
- **Discussion:** [1](https://github.com/mdhiggins/PlexAutoSkip)

### PlexAutoSkip

**tool-app** · by Michael Higgins (mdhiggins) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2022-01 · maintained

- **What it does:** A Python script that watches Plex sessions on the LAN and automatically presses skip for intros, credits, commercials and chapters, with offsets, per-user filters and custom markers.
- **Good at:** Auto-skip with fine controls and custom markers when Plex's own detection misses.
- **Weak at:** LAN sessions only; the author says no major new features because Plex is adding native skipping.
- **What people say:** Reports are mostly about specific clients: it works on iOS and Windows Plex, but users hit errors or 404s on Android TV and on a Fire TV Stick 4K. Others report that auto-next only worked on the first episode, or repeated the final episode of a series.
- **Links:** [Repo](https://github.com/mdhiggins/PlexAutoSkip)
- **Discussion:** [1](https://github.com/mdhiggins/PlexAutoSkip/issues/48) · [2](https://github.com/mdhiggins/PlexAutoSkip/issues/33) · [3](https://github.com/mdhiggins/PlexAutoSkip/issues/36) · [4](https://github.com/mdhiggins/PlexAutoSkip/issues/14) · [5](https://github.com/mdhiggins/PlexAutoSkip/issues/39)
- **Popularity:** 218 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/mdhiggins/PlexAutoSkip/issues/3)

### Podly (podcast ad removal)

**tool-app** · by Podly project (community) · Whisper plus local LLM params · needs about 6 GB of memory (estimate) · runs on nvidia, amd, cpu · licence: MIT · released 2025 · active

- **What it does:** Builds an ad-free podcast RSS feed by transcribing with Whisper, having an LLM label ad segments and cutting them; the free tier runs entirely locally.
- **Good at:** Fully local, private option for podcast ads; Docker for CPU, NVIDIA and ROCm.
- **Weak at:** Quality depends on the LLM you point it at; hardware needs not stated.
- **What people say:** Users run it on local stacks: one commenter runs a local whisper server plus a local OpenAI-compatible LLM for scoring and reports it working for a couple of weeks, and another runs gemma2 on Ollama with faster-whisper-server and reports great results. Pull requests add Groq Whisper support as a cheaper transcription option and split the transcription and scoring clients so they can point at different hosts.
- **Links:** [Repo](https://github.com/jdrbc/podly_pure_podcasts)
- **Discussion:** [1](https://github.com/podly-pure-podcasts/podly_pure_podcasts/pull/29) · [2](https://github.com/podly-pure-podcasts/podly_pure_podcasts/issues/24) · [3](https://github.com/podly-pure-podcasts/podly_pure_podcasts/pull/71)
- **Popularity:** 537 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50411571) · [2](https://news.ycombinator.com/item?id=50215870)

### PySceneDetect

**library** · by Brandon Castellano · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2014-06 · active

- **What it does:** Detects cuts and fades in video using content change, threshold and adaptive detectors on OpenCV frames, with CLI, Python API and FFmpeg or mkvmerge splitting.
- **Good at:** Easy shot and scene lists to chapter or skip around, very active (v0.7.3 in November 2026).
- **Weak at:** Detects shot changes, not what a segment is; fast TikTok-style editing and strobing cause errors; split-video off-by-frames historically.
- **What people say:** The v0.7 notes describe a breaking release to handle variable-frame-rate video properly, and a user asked about cut-detection precision on TikToks and reels, which remains a hard case. Its repo page shows a v0.7.3 release dated November 2026, a content detector, an adaptive two-pass detector and a threshold detector for fades.
- **Links:** [Repo](https://github.com/Breakthrough/PySceneDetect)
- **Discussion:** [1](https://github.com/Breakthrough/PySceneDetect/discussions/549) · [2](https://github.com/Breakthrough/PySceneDetect/discussions/538)
- **Popularity:** 5,734 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46139755) · [2](https://news.ycombinator.com/item?id=45894902) · [3](https://github.com/Breakthrough/PySceneDetect/issues/93) · [4](https://github.com/Breakthrough/PySceneDetect/issues/159) · [5](https://github.com/Breakthrough/PySceneDetect/pull/592)

### SponsorBlock

**tool-app** · by Ajay Ramachandran and contributors · needs about 50 MB of memory (estimate) · runs on browser, phone · licence: Extension GPL-3.0; server AGPL-3.0; database and API CC BY-NC-SA 4.0 · released 2019-07 · active

- **What it does:** A crowdsourced browser extension and public database of timestamps for sponsors, intros, outros and reminders in YouTube videos, with clients for TVs, phones and alternative front ends.
- **Good at:** Human-voted accuracy at huge scale, free downloadable database, many third-party clients (iSponsorBlockTV, NewPipe forks).
- **Weak at:** Not automatic detection; the non-commercial share-alike data licence limits reuse; it covers online video rather than your own library.
- **What people say:** On the Hacker News thread, users praise it and list TV and Android clients, a small YouTuber is conflicted about the impact on revenue, and another asks that submitters pick the correct segment type rather than labelling self-promotion as sponsors.
- **Links:** [Repo](https://github.com/ajayyy/SponsorBlock) · [Home](https://sponsor.ajay.app/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41222577)
- **Popularity:** 14,223 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “SponsorBlock is an open-source crowdsourced browser extension to skip sponsor segments in YouTube videos.” [source](https://github.com/ajayyy/SponsorBlock)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Segments in SponsorBlock cannot be detected consistently solely by captions, since the visual content and music and background audio are important to consider when making a precise skip.” [source](https://github.com/ajayyy/SponsorBlock)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50676013) · [2](https://news.ycombinator.com/item?id=50667797) · [3](https://news.ycombinator.com/item?id=50664817)

### TheIntroDB and its Jellyfin plugin

**tool-app** · by TheIntroDB community · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Plugin GPL-3.0-or-later; database terms not stated on the pages read · released 2026-02 · active

- **What it does:** A community-submitted database of intro, recap, credits and preview timestamps looked up by TVDB, TMDB or IMDb ID, with a Jellyfin plugin that writes them into MediaSegments during the Media Segment Scan task.
- **Good at:** Skip data without decoding your own media; averaged submissions; optional API key raises rate limits.
- **Weak at:** Coverage depends on submissions; needs accurate metadata IDs and Jellyfin 12; cloud lookup rather than local analysis.
- **What people say:** A user reported that the plugin would not install on Jellyfin 10.11.8, and another asked for it to submit Jellyfin's own detected intro and credit timestamps back to the database. A recent pull request moved it to API v4 to fix episode-number ordering, while another user questioned whether its server-side calls fit the database's client-only API rule.
- **Links:** [Repo](https://github.com/TheIntroDB/jellyfin-plugin)
- **Discussion:** [1](https://github.com/TheIntroDB/jellyfin-plugin/issues/6) · [2](https://github.com/TheIntroDB/jellyfin-plugin/issues/25) · [3](https://github.com/TheIntroDB/jellyfin-plugin/pull/33) · [4](https://github.com/TheIntroDB/jellyfin-plugin/issues/28)
- **Popularity:** 141 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “This plugin integrates TheIntroDB API with Jellyfin’s Media Segments feature.” [source](https://github.com/TheIntroDB/jellyfin-plugin)

### AutoShot

**neural-model** · by Wentao Zhu et al. · small params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2023-04 · stale

- **What it does:** A shot boundary detection network and short-video dataset from a CVPR workshop paper.
- **Good at:** Research reference for short-form video cuts.
- **Weak at:** No code push since April 2023.
- **Research note (no link, unverified):** No forum thread read for this entry.
- **Links:** [Repo](https://github.com/wentaozhu/AutoShot)
- **Popularity:** 269 GitHub stars · licence on record: MIT

### comchap and comcut

**tool-app** · by Brett Sheleski · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2016-09 · stale

- **What it does:** Shell scripts that run Comskip and write the result as chapters (comchap) or cut the commercials out (comcut) with FFmpeg.
- **Good at:** Simple post-processing for Plex DVR and similar recorders.
- **Weak at:** No code since 2023.
- **Research note (no link, unverified):** No forum thread read for this entry.
- **Links:** [Repo](https://github.com/BrettSheleski/comchap)
- **Popularity:** 156 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/BrettSheleski/comchap/issues/15) · [2](https://github.com/BrettSheleski/comchap/issues/7) · [3](https://github.com/BrettSheleski/comchap/issues/36) · [4](https://github.com/BrettSheleski/comchap/issues/9) · [5](https://github.com/BrettSheleski/comchap/issues/5)

### jellyfin-plugin-media-analyzer

**tool-app** · by endrl · needs about 1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2023-04 · superseded

- **What it does:** An earlier Jellyfin plugin fork that fingerprinted audio to find intros and outros, adding black-frame based credits detection; archived in November 2024.
- **Good at:** Historical bridge between the original Intro Skipper and the current community plugin.
- **Weak at:** Archived; replaced by the intro-skipper organisation's plugin.
- **Research note (no link, unverified):** No forum thread read for this entry.
- **Links:** [Repo](https://github.com/endrl/jellyfin-plugin-media-analyzer)
- **Popularity:** 185 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Analyzes Movies and TV Shows to detect Intros and Outros.” [source](https://github.com/endrl/jellyfin-plugin-media-analyzer)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Ending credits will only be detected if they are shorter than 4 minutes.” [source](https://github.com/endrl/jellyfin-plugin-media-analyzer)
- **Discussions that name it:** [1](https://github.com/endrl/jellyfin-plugin-media-analyzer/issues/3) · [2](https://github.com/endrl/jellyfin-plugin-media-analyzer/issues/11) · [3](https://github.com/endrl/jellyfin-plugin-media-analyzer/issues/8) · [4](https://github.com/endrl/jellyfin-plugin-media-analyzer/issues/5)

### Original ConfusedPolarBear intro-skipper

**tool-app** · by ConfusedPolarBear · needs about 1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2022-04 · superseded

- **What it does:** The first Jellyfin plugin to fingerprint audio with Chromaprint to detect and skip intros; its repository is archived and the community plugin continues the work.
- **Good at:** Proved that cross-episode audio matching can find intros locally.
- **Weak at:** Archived in September 2023; no credits or MediaSegments support.
- **Research note (no link, unverified):** A Hacker News Show HN of the project in 2022 drew almost no discussion, but it became the template for the current plugin.
- **Links:** [Repo](https://github.com/ConfusedPolarBear/intro-skipper)
- **Popularity:** 965 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/ConfusedPolarBear/intro-skipper/issues/34) · [2](https://github.com/ConfusedPolarBear/intro-skipper/issues/15) · [3](https://github.com/ConfusedPolarBear/intro-skipper/issues/63) · [4](https://github.com/ConfusedPolarBear/intro-skipper/issues/168)

### TransNet V2

**neural-model** · by Tomas Soucek and Jakub Lokoc (Charles University) · about 10M params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2020 · stale

- **What it does:** A small 3D-convolutional network that outputs the probability of a shot boundary for each frame, including gradual transitions.
- **Good at:** Handles dissolves and fades better than threshold methods; community PyTorch and ONNX ports exist.
- **Weak at:** Original code last pushed December 2023 and in TensorFlow; weights live in community mirrors.
- **Research note (no link, unverified):** No forum thread read for this entry; Hugging Face hosts several unofficial copies and ports with low download counts.
- **Links:** [Hugging Face](https://huggingface.co/MiaoshouAI/transnetv2-pytorch-weights) · [Repo](https://github.com/soCzech/TransNetV2)
- **Popularity:** 1,084 GitHub stars · 2 Hugging Face likes · licence on record: MIT

### Xenova SponsorBlock text classifiers

**neural-model** · by Xenova (Joshua Lochner) · small BERT-style params · needs about 0.5 GB of memory (estimate) · runs on cpu, browser · licence: not stated on the model card · released 2022-03 · stale

- **What it does:** BERT-style text classifiers that label transcript snippets as sponsor, self-promotion or interaction reminder, an experiment in predicting SponsorBlock segments from captions.
- **Good at:** Shows how transcripts can propose candidate segments for human review.
- **Weak at:** 2022 experiments with low downloads and no maintained pipeline.
- **Research note (no link, unverified):** No forum thread read; the model-card widget examples show the three labels it predicts.
- **Links:** [Hugging Face](https://huggingface.co/Xenova/sponsorblock-classifier-v2)
- **Popularity:** 150 recent downloads

## Where to watch

- github.com/intro-skipper
- github.com/jellyfin/jellyfin (MediaSegments)
- forum.jellyfin.org
- github.com/mdhiggins/PlexAutoSkip
- github.com/erikkaashoek/Comskip
- github.com/ajayyy/SponsorBlock
- r/jellyfin
- r/PleX
- r/selfhosted
