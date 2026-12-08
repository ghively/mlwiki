# Audio watermarking

*Family: [Speech & audio](README.md) · 9 entries · maturity: moving-fast · researched 2026-12-02*

Embeds an inaudible mark (or a short message) in audio so it can later be detected, usually to label AI-generated or licensed audio.

**Uses:** mark synthetic speech from your TTS; attribute leaked audio to a recipient; provenance for generated music; detect partial AI edits; broadcast and licensing tracking

## State of play

AudioSeal (Meta, MIT including weights) is the reference neural watermark: sample-level localisation, fast detection and streaming support in v0.2. WavMark and SilentCipher are older neural alternatives; Resemble's Perth ships inside its Chatterbox TTS; audiowmark is the classical spread-spectrum open tool; newer entries such as AWARE and IDEAW target edit robustness. Benchmarks and surveys (AudioMarkBench, RAW-Bench, an SoK study) agree that none of the open schemes survive physical re-recording and neural codec resynthesis, and watermark removal toolkits are already public. Practitioners test whether the detector gives false positives on clean audio or survives voice cloning.

## What's still missing

No open audio watermark is shown to survive neural-codec re-synthesis or voice cloning, and removal tools are already public. A detector that is robust, public and has low false positives is missing; open signing standards for audio provenance are not covered here.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AudioSeal](#audioseal) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | MIT (code and weights) | active |
| [audiowmark](#audiowmark) | classical-method | 0.2 GB | ≤16 GB | cpu | GPL-3.0 | maintained |
| [AWARE (Audio Watermarking via Adversarial Resistance to Edits)](#aware-audio-watermarking-via-adversarial-resistance-to-edits) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [Perth (Resemble)](#perth-resemble) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [RAW-Bench and AudioMarkBench](#raw-bench-and-audiomarkbench) | library | ? | ? | cpu, nvidia | MIT (RAW-Bench); MPL-2.0 (AudioMarkBench) | active |
| [vocoder watermark detectors (small and large)](#vocoder-watermark-detectors-small-and-large) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | unknown | early |
| [IDEAW](#ideaw) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |
| [SilentCipher](#silentcipher) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [WavMark](#wavmark) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | MIT | stale |

## Entries

### AudioSeal

**neural-model** · by Meta FAIR · small generator and detector params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT (code and weights) · released 2024-02 · active

- **What it does:** A localised watermark: a generator adds an imperceptible mark and a detector flags watermarked fragments at sample level in one fast pass, with optional multi-bit messages and a v0.2 streaming mode.
- **Good at:** Fast detection (orders of magnitude faster than earlier neural marks), localisation of AI-edited segments, permissive licence, GGUF port.
- **Weak at:** Some users reported false positives on audio that was not marked; does not survive aggressive neural resynthesis.
- **What people say:** The highest-traffic issue in the repo is a user who built a detector app and saw positives on clean audio and cloned voices; Meta's maintainer asked for reproduction samples and could not reproduce on their own samples.
- **Links:** [Hugging Face](https://huggingface.co/facebook/audioseal) · [Repo](https://github.com/facebookresearch/audioseal) · [Paper](https://arxiv.org/pdf/2401.17264)
- **Discussion:** [1](https://github.com/facebookresearch/audioseal/issues/14) · [2](https://github.com/facebookresearch/audioseal/issues/52)
- **Popularity:** 812 GitHub stars · 45 Hugging Face likes · 205,881 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “It jointly trains a generator that embeds a watermark in the audio, and a detector that detects the watermarked fragments in longer audios, even in the presence of editing.” [source](https://huggingface.co/facebook/audioseal)
- **Discussions that name it:** [1](https://github.com/facebookresearch/audioseal/issues/40)

### audiowmark

**classical-method** · by Stefan Westerfeld · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2018 · maintained

- **What it does:** A command-line spread-spectrum watermarker with error correction that embeds a 128-bit message into music, using no neural network.
- **Good at:** Well tested on large music sets, runs anywhere, robust to common compression, and is the best open non-neural option.
- **Weak at:** Audible artefacts or non-detection on some files; build problems on Windows and with libgcrypt.
- **What people say:** A user who calls it the best open-source audio watermarking software reports noise even at low strength on one flute-like file; the author says he has never found an unmarkable file and asks for the sample; others report compile errors.
- **Links:** [Repo](https://github.com/swesterfeld/audiowmark)
- **Discussion:** [1](https://github.com/swesterfeld/audiowmark/issues/48) · [2](https://github.com/swesterfeld/audiowmark/issues/45)
- **Popularity:** 606 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=38321497) · [2](https://github.com/swesterfeld/audiowmark/issues/72) · [3](https://github.com/swesterfeld/audiowmark/issues/7)

### AWARE (Audio Watermarking via Adversarial Resistance to Edits)

**neural-model** · by deepmark · small params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2026 · active

- **What it does:** A pip-installable watermark with a 20-bit payload designed to resist edits, with a mode that embeds per second of audio and built-in BER and PESQ metrics.
- **Good at:** Edit-focused design with an easy API.
- **Weak at:** New, few independent tests, needs a C compiler to install some dependencies.
- **What people say:** The first PyPI release is being prepared as aware 2.0.0 because the PyPI name is held by an unrelated 2012 package, and pip would otherwise pick that older version over a 0.x release.
- **Links:** [Repo](https://github.com/deepmark/aware)
- **Discussion:** [1](https://github.com/deepmark/aware/pull/9)
- **Popularity:** 11 GitHub stars · licence on record: MIT

### Perth (Resemble)

**neural-model** · by Resemble AI · small params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2023 · maintained

- **What it does:** An open audio watermarking tool whose implicit watermarker is embedded in Resemble's Chatterbox TTS output and detectable with the same library.
- **Good at:** Free, simple pip package, used in a widely downloaded TTS.
- **Weak at:** Requests about the detection code and custom marks show the open surface is thin.
- **What people say:** Issues ask whether the detection code would be published and how to add a custom watermark, and a dependency problem thread is the most active.
- **Links:** [Repo](https://github.com/resemble-ai/Perth)
- **Discussion:** [1](https://github.com/resemble-ai/Perth/issues/1) · [2](https://github.com/resemble-ai/Perth/issues/7)
- **Popularity:** 548 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Perth is a comprehensive Python library for audio watermarking and detection.” “Perth enables you to embed imperceptible watermarks in audio files and later detect them, even after the audio has undergone various transformations or manipulations.” [source](https://github.com/resemble-ai/Perth)

### RAW-Bench and AudioMarkBench

**library** · by Sony Research; Duke researchers · memory need unknown · runs on cpu, nvidia · licence: MIT (RAW-Bench); MPL-2.0 (AudioMarkBench) · released 2024 · active

- **What it does:** Benchmark suites that attack watermarked audio with compression, noise, resampling and neural codecs to test whether a watermark survives; RAW-Bench has a PyPI package and an erratum for its DAC and MP3 attack numbers.
- **Good at:** Lets you test any watermark against a realistic attack list before you rely on it.
- **Weak at:** Not a watermark itself; RAW-Bench published an erratum for some attack implementations.
- **What people say:** Papers using them conclude that none of the open schemes tested hold up against physical re-recording or neural-codec resynthesis.
- **Links:** [Repo](https://github.com/SonyResearch/raw_bench) · [Paper](https://arxiv.org/pdf/2406.06979) · [Home](https://github.com/mileskuo42/AudioMarkBench)
- **Discussion:** [1](https://arxiv.org/html/2503.19176v1)
- **Popularity:** 11 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/SonyResearch/raw_bench/issues/4) · [2](https://github.com/SonyResearch/raw_bench/issues/2) · [3](https://github.com/SonyResearch/raw_bench/issues/1)

### vocoder watermark detectors (small and large)

**neural-model** · by mlr2000 (community) · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: unknown · released 2026-07 · early

- **What it does:** Hub models that detect whether audio was produced by a watermarked vocoder.
- **Good at:** Tiny detector checkpoints.
- **Weak at:** Almost no documentation or usage.
- **Research note (no link, unverified):** Not discussed anywhere I found.
- **Links:** [Hugging Face](https://huggingface.co/mlr2000/vocoder-small-watermark-detector)
- **Popularity:** 16 recent downloads · licence on record: cc-by-4.0

### IDEAW

**neural-model** · by academic (PecholaL) · small params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-11 · stale

- **What it does:** Robust neural audio watermarking with invertible dual embedding, adding a locator so the watermark can be found even after cropping or editing.
- **Good at:** Handles localisation after edits.
- **Weak at:** Research code, no updates since late 2024.
- **Research note (no link, unverified):** Mostly cited in surveys.
- **Links:** [Repo](https://github.com/PecholaL/IDEAW)
- **Popularity:** 32 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/PecholaL/IDEAW/issues/4) · [2](https://github.com/PecholaL/IDEAW/issues/3)

### SilentCipher

**neural-model** · by Sony Research · small params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024-06 · stale

- **What it does:** A deep-learning watermark for 44.1 kHz audio (and a 16 kHz model) that embeds a short message in a way designed to survive compression and filtering.
- **Good at:** Works at full-band 44.1 kHz.
- **Weak at:** Repo quiet since mid-2024, training code requested, awkward sampling-rate handling.
- **What people say:** Issues ask how to encode messages for the 16 kHz model and for training code.
- **Links:** [Hugging Face](https://huggingface.co/Sony/SilentCipher) · [Repo](https://github.com/sony/silentcipher)
- **Discussion:** [1](https://github.com/sony/silentcipher/issues/3) · [2](https://github.com/sony/silentcipher/issues/4)
- **Popularity:** 111 GitHub stars · 7 Hugging Face likes · 38,612 recent downloads · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/sony/silentcipher/issues/2)

### WavMark

**neural-model** · by Renmin University researchers · small invertible network params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023 · stale

- **What it does:** A neural watermark that hides 32 bits per second in 16 kHz mono audio using an invertible network and decodes with a matching network.
- **Good at:** High capacity, good survival of common edits and compression.
- **Weak at:** Not designed for clone attacks; repo quiet since January 2024; 16 kHz mono only.
- **What people say:** An issue reports it did not survive cloning by a commercial voice service and one of the authors answered that clone attacks were not considered, pointing to AudioSeal instead.
- **Links:** [Repo](https://github.com/wavmark/wavmark)
- **Discussion:** [1](https://github.com/wavmark/wavmark/issues/10)
- **Popularity:** 324 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/wavmark/wavmark/issues/23) · [2](https://github.com/wavmark/wavmark/issues/19) · [3](https://github.com/wavmark/wavmark/issues/8)

## Where to watch

- facebookresearch/audioseal releases
- Sony Research (SilentCipher, RAW-Bench)
- deepmark repos
- arXiv watermark robustness and removal papers
- C2PA and content-credential work
