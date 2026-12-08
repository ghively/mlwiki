# Content provenance and C2PA credentials for audio, image and video (c2patool, c2pa-rs)

*Family: [Security & ops](README.md) · 6 entries · maturity: moving-fast · researched 2026-12-02*

Reads, validates and writes signed C2PA 'Content Credentials' manifests that record who made or edited a media file and how, so a viewer can check the history instead of guessing from pixels.

**Uses:** Checking whether a photo, clip or audio file carries a valid signed edit history; Signing the output of a local generator or editing pipeline with a manifest; Showing a provenance badge in a web page or newsroom tool; Capturing signed photos on a phone for later proof

## State of play

C2PA is a metadata and signature standard, not a classifier, so the 'models' here are mostly Rust/Python/JS libraries and CLIs with no GPU need. The reference implementation is the Content Authenticity Initiative's c2pa-rs (MIT or Apache-2.0, still 0.x with breaking changes batched on a roughly two-monthly release train), with Python, Node, browser-WASM and C bindings built on top. Format coverage is broad: many image types, MP4/MOV/AVI video, WAV/MP3/M4A/FLAC audio and PDF. The open problems are practical rather than algorithmic: manifests are stripped by most social platforms and re-encoders, trust depends on who is on the signer trust list, and the issue tracker is full of edge cases (large WAVs held whole in memory, BigTIFF, ODF files that LibreOffice refuses once a manifest is added, sidecar hashes breaking when a tag is added). A missing manifest proves nothing, which is why people pair C2PA with invisible watermarks as a soft binding.

## What's still missing

There is no open, small model that 'detects' provenance: this is signed metadata, so stripped files stay unverifiable. Open tooling for audio-specific manifests in real workflows and for validating against the official trust list offline is thin. I did not find Reddit or Hacker News threads in this pass because web search was unavailable, so community voice comes from issue trackers.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [c2pa-js (c2pa-web) and c2pa-node](#c2pa-js-c2pa-web-and-c2pa-node) | library | 0.1 GB | ≤16 GB | browser, cpu | MIT | active |
| [c2pa-python](#c2pa-python) | library | 0.1 GB | ≤16 GB | cpu | MIT OR Apache-2.0 | active |
| [c2pa-rs](#c2pa-rs) | library | 0.1 GB | ≤16 GB | cpu, phone, browser | MIT OR Apache-2.0 | active |
| [c2patool](#c2patool) | tool-app | 0.1 GB | ≤16 GB | cpu | MIT OR Apache-2.0 | active |
| [ExifTool](#exiftool) | classical-method | 0.1 GB | ≤16 GB | cpu | Perl Artistic License or GPL (GitHub lists GPL-3.0) | active |
| [ProofMode](#proofmode) | tool-app | 0.1 GB | ≤16 GB | phone | GPL-3.0 | active |

## Entries

### c2pa-js (c2pa-web) and c2pa-node

**library** · by Content Authenticity Initiative · needs about 0.1 GB of memory (estimate) · runs on browser, cpu · licence: MIT · released unknown · active

- **What it does:** A monorepo with c2pa-web, a browser library (WASM) for reading and validating C2PA data client-side, and c2pa-node for reading, validating and signing in Node.js.
- **Good at:** Showing a provenance badge or verifying a file in the page without sending the file to a server.
- **Weak at:** Browser checks depend on the browser's networking for remote manifests, timestamps and revocation data; Node needs version 22 or later.
- **What people say:** The repo was reorganised in mid 2026: the node-v2 repo was merged in and the old browser repo became a deprecated 'legacy' repo, so older tutorials point at the wrong place.
- **Links:** [Repo](https://github.com/contentauth/c2pa-js)
- **Discussion:** [1](https://github.com/contentauth/c2pa-js)
- **Popularity:** 46 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/contentauth/c2pa-js/pull/153) · [2](https://github.com/contentauth/c2pa-js/pull/264)

### c2pa-python

**library** · by Content Authenticity Initiative · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT OR Apache-2.0 · released unknown · active

- **What it does:** Python bindings over c2pa-rs (pip name c2pa-python) for reading, validating, signing and attaching manifests, assertions and ingredients.
- **Good at:** Dropping provenance checks or signing into an existing Python media or generation pipeline; pulls a prebuilt native library by default.
- **Weak at:** Needs Python 3.10 or later; the README does not spell out every OS target; it inherits c2pa-rs format limits.
- **What people say:** Small, steady project; most questions in the wild are about building the native library or certificate setup rather than the API.
- **Links:** [Repo](https://github.com/contentauth/c2pa-python)
- **Discussion:** [1](https://github.com/contentauth/c2pa-python)
- **Popularity:** 111 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Read and validate C2PA manifest data from media files in supported formats.” “Create and sign manifest data, and attach it to media files in supported formats.” “Create and sign C2PA manifests using various signing algorithms.” [source](https://github.com/contentauth/c2pa-python)
- **Discussions that name it:** [1](https://github.com/contentauth/c2pa-python/pull/125) · [2](https://github.com/contentauth/c2pa-python/pull/140)

### c2pa-rs

**library** · by Content Authenticity Initiative (Adobe-led) · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser · licence: MIT OR Apache-2.0 · released unknown · active

- **What it does:** The reference Rust SDK for creating, signing, embedding and validating C2PA manifests, plus CAWG identity assertions and a C API for other languages.
- **Good at:** Broad container support across image, video, audio and PDF; one core that all the other bindings reuse; signing and validating fully offline.
- **Weak at:** Still beta with breaking changes between releases; large files can be held whole in memory when signing; some formats (BigTIFF, ODF, PDF update manifests, MP3/FLAC sidecars) have open bugs.
- **What people say:** The issue tracker is large and busy, mostly format edge cases, validation strictness and trust-list questions. Implementers treat it as the thing to build on rather than re-implement the spec.
- **Links:** [Repo](https://github.com/contentauth/c2pa-rs) · [Home](https://c2pa.org/)
- **Discussion:** [1](https://github.com/contentauth/c2pa-rs/issues) · [2](https://github.com/contentauth/c2pa-rs/blob/main/docs/supported-formats.md)
- **Popularity:** 462 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “The c2pa crate implements a subset of the C2PA technical specification and the CAWG identity assertion specification in the Rust programming language.” [source](https://github.com/contentauth/c2pa-rs)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Create, sign, and validate CAWG identity assertions in C2PA manifests.” [source](https://github.com/contentauth/c2pa-rs)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49540160) · [2](https://github.com/contentauth/c2pa-rs/pull/1355) · [3](https://github.com/contentauth/c2pa-rs/pull/437)

### c2patool

**tool-app** · by Content Authenticity Initiative · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT OR Apache-2.0 · released unknown · active

- **What it does:** Command-line tool to print a summary or full low-level report of the manifests in a file, and to add a manifest to a supported file.
- **Good at:** Quick inspection and scripted signing in a shell pipeline; prebuilt binaries for macOS, Windows and Linux, plus Homebrew.
- **Weak at:** Only as capable as the c2pa-rs it wraps; no GUI; signing needs your own certificate and key setup.
- **What people say:** It is the first tool people reach for to see whether a file has Content Credentials. It now lives in its own repository (versions up to 0.27.15 are on the c2pa-rs releases page), which trips up people following older guides.
- **Links:** [Repo](https://github.com/contentauth/c2patool)
- **Discussion:** [1](https://github.com/contentauth/c2patool)
- **Popularity:** 178 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “C2PA Tool, c2patool, is a command line tool for working with C2PA manifests and media assets (audio, image or video files).” [source](https://github.com/contentauth/c2patool)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=39458942) · [2](https://github.com/contentauth/c2patool/issues/195)

### ExifTool

**classical-method** · by Phil Harvey (community maintained) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Perl Artistic License or GPL (GitHub lists GPL-3.0) · released 2003 · active

- **What it does:** The standard Perl metadata reader and writer; it lists C2PA as read-only, so it can show the raw provenance block alongside camera, editing-software and timestamp tags.
- **Good at:** Spotting edit-software tags, missing or inconsistent camera metadata, and stripped fields; supports a huge range of formats.
- **Weak at:** Reads C2PA but does not validate signatures or trust; metadata is trivially removed or forged.
- **What people say:** A staple of claim-photo and receipt triage as the cheap first check before any model is run. It is a hint, not proof.
- **Links:** [Repo](https://github.com/exiftool/exiftool)
- **Discussion:** [1](https://github.com/exiftool/exiftool)
- **Popularity:** 5,347 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=8641575) · [2](https://github.com/exiftool/exiftool/issues/104) · [3](https://github.com/exiftool/exiftool/issues/374)

### ProofMode

**tool-app** · by Guardian Project · needs about 0.1 GB of memory (estimate) · runs on phone · licence: GPL-3.0 · released unknown · active

- **What it does:** An Android camera and share utility that signs photos and videos with an OpenPGP key and records a sensor-data snapshot; version 3.x claims C2PA conformance.
- **Good at:** Capturing media on a phone with signed proof of when and where it was taken, aimed at journalists and human-rights work.
- **Weak at:** Capture-side only; it does not judge whether other people's files are authentic; the trust value depends on the signing key and device integrity.
- **What people say:** Seen as the practical open-source answer for capture provenance, with the GitHub repo being a mirror of the GitLab primary. I did not find independent user threads in this pass.
- **Links:** [Repo](https://github.com/guardianproject/proofmode-android)
- **Discussion:** [1](https://github.com/guardianproject/proofmode-android)
- **Popularity:** 268 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/guardianproject/proofmode-android/issues/69) · [2](https://github.com/guardianproject/proofmode-android/issues/108) · [3](https://github.com/guardianproject/proofmode-android/issues/10) · [4](https://github.com/guardianproject/proofmode-android/issues/81) · [5](https://github.com/guardianproject/proofmode-android/issues/122) · [6](https://news.ycombinator.com/item?id=34365084)

## Where to watch

- github.com/contentauth (c2pa-rs, c2patool, c2pa-python, c2pa-js)
- c2pa.org conformance programme and trust list
- Content Authenticity Initiative Discord
- github.com/guardianproject
