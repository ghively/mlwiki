# Optical music recognition (sheet music to MusicXML)

*Family: [Long-tail domains](README.md) · 19 entries · maturity: moving-fast · researched 2026-12-02*

Reads an image of a printed (or handwritten) score and outputs machine-readable notation such as MusicXML, MEI, ABC or Humdrum kern.

**Uses:** Digitising a PDF or phone photo of a score into an editor; Practice and play-along apps; Archive and library digitisation; Converting lead sheets into MIDI

## State of play

Audiveris, a rule-based Java engine, is still the practical open workhorse and every neural paper compares against it. For photos, oemer and homr (oemer-style segmentation plus a TrOMR-style transformer) are the common Python options. The big change in 2025-2026 is end-to-end transformers that read a whole system or page at once: Sheet Music Transformer (11M parameters), LEGATO and LEGATO-2, Transcoda, page-omr, Clarity-OMR and Zeus, with rokot-omr-2b (a Qwen3-VL-2B fine-tune) for system-level reading. Many of these are trained on synthetic scores rendered by Verovio or MuseScore and distribute as safetensors or GGUF, but several carry non-commercial or gated licences. Handwritten music, orchestral scores with many staves and non-Western notation remain open problems, and a June 2026 paper notes there is no open training dataset of Common Western Music Notation manuscript images.

## What's still missing

No open model for handwritten full scores, orchestral scores with many parts, or non-Western notation; no high-quality open benchmark corpus and no open real-scan CWMN manuscript dataset; most newest models are non-commercial or gated; no tool produces clean MusicXML without human correction on hard pages.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Andromr](#andromr) | tool-app | 1 GB | ≤16 GB | phone | AGPL-3.0 | active |
| [Audiveris](#audiveris) | classical-method | 1 GB | ≤16 GB | cpu | AGPL-3.0 | active |
| [Clarity-OMR](#clarity-omr) | neural-model | 0.8 GB | ≤16 GB | nvidia, cpu | CC-BY-SA-4.0 | active |
| [copisteria (copista)](#copisteria-copista) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia | Apache-2.0 code (weights hosted on Hugging Face, licence not stated in the README) | active |
| [CrispEmbed OMR GGUF set (SMT, TrOMR, Transcoda, Flova)](#crispembed-omr-gguf-set-smt-tromr-transcoda-flova) | library | 0.3 GB | ≤16 GB | cpu, nvidia, apple, amd | per-model; each GGUF card restates the upstream licence | active |
| [homr](#homr) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, amd | AGPL-3.0 (see LICENSE_FAQ for training-data terms) | active |
| [LEGATO-2](#legato-2) | neural-model | 2.5 GB | ≤16 GB | nvidia | Llama 3.2 Community License for the weights, AGPL-3.0 for the YOLO segmenter; repo is gated | active |
| [LEGATO-small](#legato-small) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia | MIT (gated repo) | maintained |
| [NoteLite](#notelite) | tool-app | ? | ? | cpu, apple | MIT | active |
| [page-omr](#page-omr) | neural-model | 0.8 GB | ≤16 GB | nvidia, cpu | MIT | active |
| [rokot-omr-2b](#rokot-omr-2b) | neural-model | 2.6 GB | ≤16 GB | nvidia, apple, amd, cpu | CC-BY-NC-4.0 (non-commercial; commercial licences sold separately) | active |
| [Sheet Music Scanner (Finder and Reader)](#sheet-music-scanner-finder-and-reader) | neural-model | 0.1 GB | ≤16 GB | phone, apple | MIT | active |
| [Sheet Music Transformer (SMT and SMT++)](#sheet-music-transformer-smt-and-smt) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [Transcoda (59M zero-shot and v2.1)](#transcoda-59m-zero-shot-and-v21) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple | v1: CC-BY-4.0 on the main repo, while the GGUF conversion flags non-commercial because the encoder came from ConvNeXt V2 ImageNet weights; v2.1: CC-BY-NC-4.0 | active |
| [Zeus and LMX (OmniOMR)](#zeus-and-lmx-omniomr) | neural-model | 0.5 GB | ≤16 GB | nvidia, cpu | MIT | active |
| [Moonlight (TensorFlow)](#moonlight-tensorflow) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | superseded |
| [oemer](#oemer) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [omr_transformer (handwritten and whiteboard)](#omr_transformer-handwritten-and-whiteboard) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |
| [Polyphonic-TrOMR](#polyphonic-tromr) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |

## Entries

### Andromr

**tool-app** · by aicelen · homr engine on LiteRT and ONNX Runtime params · needs about 1 GB of memory (estimate) · runs on phone · licence: AGPL-3.0 · released 2026 · active

- **What it does:** Android app that runs the homr OMR models on the phone and exports MusicXML; nothing leaves the device.
- **Good at:** Scan and convert on a phone; multi-page PDFs.
- **Weak at:** About 30 seconds per page on recent phones; app must stay in the foreground; quality equals homr.
- **What people say:** No threads found.
- **Links:** [Repo](https://github.com/aicelen/Andromr)
- **Discussion:** [1](https://github.com/aicelen/Andromr)
- **Popularity:** 26 GitHub stars · licence on record: AGPL-3.0

### Audiveris

**classical-method** · by Audiveris community · n/a (rules plus classifiers) params · needs about 1 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 · released 2016 · active

- **What it does:** Latest-generation open-source OMR engine in Java: reads scanned scores and exports MusicXML, with a GUI for manual correction. Installers bundle a Java runtime for Windows, Linux and macOS.
- **Good at:** Clean printed scans and PDFs, with full manual correction tools; no GPU.
- **Weak at:** Struggles with photos and skewed pages without preprocessing, drum notation, implicit tuplets and unusual layouts; beware imitator websites on the .com and .net domains (the README warns about them).
- **What people say:** Issues show users asking for drum-notation support (hundreds of comments), help with complicated rhythms such as implicit tuplets, and faster manual correction tools; it is the benchmark every newer tool compares against.
- **Links:** [Repo](https://github.com/Audiveris/audiveris) · [Home](https://audiveris.github.io/audiveris)
- **Discussion:** [1](https://github.com/Audiveris/audiveris/issues/33) · [2](https://github.com/Audiveris/audiveris/issues/279)
- **Popularity:** 3,029 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=35433580) · [2](https://github.com/Audiveris/audiveris/issues/430)

### Clarity-OMR

**neural-model** · by community (clquwu) · 167M (DaViT base) plus a YOLO staff detector params · needs about 0.8 GB of memory (estimate) · runs on nvidia, cpu · licence: CC-BY-SA-4.0 · released 2026-03 · active

- **What it does:** Image-to-MusicXML model that the author compared with Audiveris on a set of piano pieces (The Entertainer, Moonlight Sonata third movement, La Campanella and others) using mir_eval.
- **Good at:** Piano repertoire; ships a staff detector with the model.
- **Weak at:** Single-author evaluation on public MuseScore pieces.
- **Research note (no link, unverified):** No independent reports read.
- **Links:** [Hugging Face](https://huggingface.co/clquwu/Clarity-OMR)
- **Family** (as declared on Hugging Face): fine-tuned from [timm/davit_base.msft_in1k](https://huggingface.co/timm/davit_base.msft_in1k)
- **Popularity:** 7 Hugging Face likes · 57 recent downloads · licence on record: cc-by-sa-4.0

### copisteria (copista)

**neural-model** · by KobiMusic · copista-28m (28.7M detector, 30.7M with evidence model) and copista-2m (about 4M) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 code (weights hosted on Hugging Face, licence not stated in the README) · released 2026 · active

- **What it does:** Printed-score reader: a 270-class symbol detector plus a 2M evidence transformer that corrects readings in context, outputting MusicXML, a JSON trace and a Verovio HTML viewer.
- **Good at:** Small enough for CPU; good transparency (per-symbol reading log); handles string-quartet scans better than piano.
- **Weak at:** Unmarked triplets read as plain notes; text relies on a separate OCR; weaker on dense piano pages; the README admits a human-unreadable page stays unreadable.
- **What people say:** Only the repo README read; no community threads found.
- **Links:** [Repo](https://github.com/kobimusic/copisteria)
- **Discussion:** [1](https://github.com/topics/optical-music-recognition)
- **Popularity:** 39 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “KobiMusic's copisteria optical music recognition reader: a scanned page of sheet music in, MusicXML out.” [source](https://github.com/kobimusic/copisteria)
- **Discussions that name it:** [1](https://github.com/kobimusic/copisteria/issues/1) · [2](https://github.com/kobimusic/copisteria/issues/8)

### CrispEmbed OMR GGUF set (SMT, TrOMR, Transcoda, Flova)

**library** · by community (CrispStrobe) · ggml conversions of several OMR models params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: per-model; each GGUF card restates the upstream licence · released 2026-04 · active

- **What it does:** Single C++ ggml binary that runs OCR, embedding and several OMR models (SMT, Polyphonic-TrOMR, Transcoda, the Flova handwritten model) without Python or ONNX, with GGUF conversions on Hugging Face.
- **Good at:** Dependency-light deployment on CPU, Metal, CUDA or Vulkan.
- **Weak at:** Conversion layer by one maintainer; licences differ per model.
- **What people say:** Users report the CrispEmbed binary failing on some setups: the server exits with code 127 on Linux, and got-ocr2 and DBNet abort on macOS Metal. A later release made the PP-OCRv6 pipeline slower on the CPU and Metal path, and a user found that --ocr-prompt does not change the output.
- **Links:** [Hugging Face](https://huggingface.co/cstr/smt-grandstaff-GGUF) · [Repo](https://github.com/CrispStrobe/CrispEmbed)
- **Family** (as declared on Hugging Face): quantized from [antoniorv6/smt-grandstaff](https://huggingface.co/antoniorv6/smt-grandstaff)
- **Discussion:** [1](https://github.com/CrispStrobe/CrispEmbed/issues/42) · [2](https://github.com/CrispStrobe/CrispEmbed/issues/25) · [3](https://github.com/CrispStrobe/CrispEmbed/issues/45) · [4](https://github.com/CrispStrobe/CrispEmbed/issues/56)
- **Popularity:** 83 GitHub stars · 205 recent downloads · licence on record: mit

### homr

**neural-model** · by community (liebharc) · UNet segmentation plus TrOMR-style transformer params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd · licence: AGPL-3.0 (see LICENSE_FAQ for training-data terms) · released 2024-05 · active

- **What it does:** Turns camera photos or PDFs of sheet music into MusicXML: oemer-derived segmentation, per-staff dewarping, then a transformer based on Polyphonic-TrOMR. Runs on CPU, CUDA or ROCm; has an online demo and a desktop GUI.
- **Good at:** Phone photos of printed scores with the staff-by-staff transformer; very actively developed through late 2026.
- **Weak at:** Symbols such as octave lines, octave clefs, beams and glissandos are not covered; slurs were historically weak; AGPL licence.
- **What people say:** The community added ONNX inference and an AMD GPU Dockerfile; pull requests discuss improving slur handling and swapping in ConvNeXt.
- **Links:** [Repo](https://github.com/liebharc/homr) · [Home](https://homr.site)
- **Discussion:** [1](https://github.com/liebharc/homr/issues/108) · [2](https://github.com/liebharc/homr/pull/86)
- **Popularity:** 504 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50170236) · [2](https://github.com/liebharc/homr/pull/22)

### LEGATO-2

**neural-model** · by guang-yang · 0.95B params · needs about 2.5 GB of memory (estimate) · runs on nvidia · licence: Llama 3.2 Community License for the weights, AGPL-3.0 for the YOLO segmenter; repo is gated · released 2026-10 · active

- **What it does:** Full-page OMR: a YOLO line detector finds systems and a transcriber reads each one in order, using the ABC already produced as context. Outputs ABC notation.
- **Good at:** Full pages with context from earlier systems; part of a model family that includes a tiny MIT variant.
- **Weak at:** Gated access and mixed licences; card has no limitations section; ABC rather than MusicXML directly.
- **What people say:** One commenter groups LEGATO 2 with a few small open sheet-music models and argues that a custom small model is a better fit for a narrow task than a general LLM.
- **Links:** [Hugging Face](https://huggingface.co/guang-yang/legato-2) · [Paper](https://arxiv.org/pdf/2607.05769)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50170236)
- **Popularity:** 52 Hugging Face likes · 346 recent downloads · licence on record: other

### LEGATO-small

**neural-model** · by guang-yang · 10.9M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT (gated repo) · released 2025-05 · maintained

- **What it does:** Small LEGATO variant reading sheet music to ABC notation.
- **Good at:** Tiny and permissively licensed.
- **Weak at:** Gated repo; the larger family members are stronger.
- **Research note (no link, unverified):** No forum feedback read.
- **Links:** [Hugging Face](https://huggingface.co/guang-yang/legato-small)
- **Popularity:** 4 Hugging Face likes · 42 recent downloads · licence on record: mit

### NoteLite

**tool-app** · by community (Lucas0623z) · memory need unknown · runs on cpu, apple · licence: MIT · released 2026-04 · active

- **What it does:** Open-source desktop (with Apple clients) app that turns sheet-music PDFs and images into MusicXML and MIDI, lets you refine the score and practise with MIDI or microphone feedback.
- **Good at:** A polished end-user wrapper around OMR with practice features.
- **Weak at:** Which recogniser it uses internally was not confirmed in this pass.
- **Research note (no link, unverified):** One of the more starred new OMR apps; no outside forum read.
- **Links:** [Repo](https://github.com/Lucas0623z/NoteLite)
- **Popularity:** 1,082 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “NoteLite builds on the Audiveris optical music recognition engine, keeping the original desktop editor and adding a separate practice mode.” [source](https://github.com/Lucas0623z/NoteLite)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Turn printed music into scores you can refine, listen to, and practice.” [source](https://github.com/Lucas0623z/NoteLite)

### page-omr

**neural-model** · by community (Tobias Hornbogen) · 184M (DINOv2-base encoder plus 12-layer decoder) params · needs about 0.8 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2026-07 · active

- **What it does:** Full-page OMR model from the paper 'Measure for Measure' (ISMIR 2026) trained on a heavily randomised render set built from PDMX; transcribes pages to kern or ABC. Code, training and evaluation pipeline are open.
- **Good at:** Full-page reading with MIT code and weights.
- **Weak at:** Very new, tiny community, research pipeline.
- **Research note (no link, unverified):** No forum threads read; the README compares itself with LEGATO.
- **Links:** [Hugging Face](https://huggingface.co/tobiashornbogen/page-omr-a1-kern) · [Repo](https://github.com/tobiashornbogen/page-omr)
- **Popularity:** 2 GitHub stars · 472 recent downloads · licence on record: mit

### rokot-omr-2b

**neural-model** · by RokoTMIDI · 2.1B (Qwen3-VL-2B full fine-tune) params · needs about 2.6 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: CC-BY-NC-4.0 (non-commercial; commercial licences sold separately) · released 2026-07 · active

- **What it does:** Reads one cropped system of printed music (single staff or grand staff, up to two voices per staff) and writes rokot-ABC, a canonical ABC profile that converts to MusicXML. Handles chord symbols, lyrics with several verses, repeats, ties and grace notes. GGUF Q8_0 plus a vision projector run in LM Studio or llama.cpp.
- **Good at:** Lead sheets and piano music with chord symbols and lyrics, easy local serving.
- **Weak at:** One system at a time (you need your own page segmentation), no orchestral multi-part scores, no percussion or TAB, handwriting not yet supported; the authors say 4-bit quantisation hurt output so only Q8_0 and f16 are published.
- **Research note (no link, unverified):** Third-party GGUF quants exist and it is the most-downloaded recent VLM-style OMR model on the Hub; I found no independent forum reports.
- **Links:** [Hugging Face](https://huggingface.co/rokotmidi/rokot-omr-2b)
- **Family** (as declared on Hugging Face): quantized from [Qwen3-VL-2B-Instruct](../documents-text/document-question-answering-legacy.md#qwen3-vl-2b-instruct)
- **Popularity:** 5 Hugging Face likes · 1,108 recent downloads · licence on record: cc-by-nc-4.0

### Sheet Music Scanner (Finder and Reader)

**neural-model** · by community (gregology) · 7.8M total (U-Net finder plus CTC transformer reader) params · needs about 0.1 GB of memory (estimate) · runs on phone, apple · licence: MIT · released 2026-11 · active

- **What it does:** Two small Core ML networks for single-instrument pages: a U-Net finds each staff in a phone photo, a CTC transformer reads each straightened staff. Trained only on pages rendered in Blender from music with known scores.
- **Good at:** Fully on-device iPhone and iPad reading with no server; the author says it reads real iPhone photos better than its synthetic test set.
- **Weak at:** Single-instrument pages; the author is a non-musician asking for pointers; Apple-only packaging.
- **Research note (no link, unverified):** Interesting example of the synthetic-only training trend; no outside reports.
- **Links:** [Hugging Face](https://huggingface.co/gregology/sheet-music-scanner)
- **Popularity:** 132 recent downloads · licence on record: mit

### Sheet Music Transformer (SMT and SMT++)

**neural-model** · by PRAIG, University of Alicante · about 11M params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2024-01 · active

- **What it does:** Autoregressive end-to-end OMR beyond monophonic music: transcribes pianoform full pages (grand staff) without separate staff detection. Checkpoints for grandstaff, camera-degraded and full-page variants are on Hugging Face.
- **Good at:** Tiny model, MIT licence, strong research lineage for pianoform pages.
- **Weak at:** Trained mostly on synthetic and pianoform data; not for orchestral scores.
- **What people say:** A user loading the camera-grandstaff checkpoint got a warning that several decoder layers were newly initialised rather than loaded from the checkpoint, and the model did not work for them.
- **Links:** [Hugging Face](https://huggingface.co/PRAIG/smt-fp-grandstaff) · [Repo](https://github.com/antoniorv6/SMT) · [Paper](https://arxiv.org/pdf/2405.12105v4)
- **Discussion:** [1](https://github.com/antoniorv6/SMT/issues/26)
- **Popularity:** 92 GitHub stars · 123,373 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/antoniorv6/SMT/issues/19) · [2](https://github.com/antoniorv6/SMT/issues/5)

### Transcoda (59M zero-shot and v2.1)

**neural-model** · by btrkeks · 59M (v1), 108M (v2.1) params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: v1: CC-BY-4.0 on the main repo, while the GGUF conversion flags non-commercial because the encoder came from ConvNeXt V2 ImageNet weights; v2.1: CC-BY-NC-4.0 · released 2026-05 · active

- **What it does:** ConvNeXt V2 Tiny encoder plus transformer decoder that turns full-page printed scores into Humdrum **kern, trained only on synthetic pages from PDMX, GrandStaff and KernScores.
- **Good at:** Compact page-level reading trained without any real scans; works on historical scans in the author's tests.
- **Weak at:** Ties, slurs, articulations, dynamics, lyrics and repeat structures are omitted; piano and Chopin-heavy training set; the licence story is confusing.
- **What people say:** One commenter lists Transcoda among small open OMR models, next to LEGATO 2 and SMT++, and argues that a custom small model is a better fit for a narrow task than a general LLM.
- **Links:** [Hugging Face](https://huggingface.co/btrkeks/transcoda-59M-zeroshot-v1)
- **Family** (as declared on Hugging Face): fine-tuned from [facebook/convnextv2-tiny-22k-224](https://huggingface.co/facebook/convnextv2-tiny-22k-224)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50170236)
- **Popularity:** 455 recent downloads · licence on record: cc-by-4.0

### Zeus and LMX (OmniOMR)

**neural-model** · by OmniOMR / OMR-Research · pianoform stave and grandstaff reader params · needs about 0.5 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2026-06 · active

- **What it does:** Zeus is a Python package with CLI and API for reading staves and grandstaves; LMX is a MusicXML tokenisation package. They are the refactored successors of the OLiMPiC ICDAR 2024 pianoform OMR code.
- **Good at:** Clean, trainable research baseline for pianoform OMR with standard MusicXML tokens.
- **Weak at:** Research packages with tiny user bases.
- **Research note (no link, unverified):** The OLiMPiC repo points users to Zeus and LMX for training and inference.
- **Links:** [Repo](https://github.com/OmniOMR/zeus)
- **Popularity:** 3 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Zeus is a deep learning model for reading staves and grandstaves of music notation.” [source](https://github.com/OmniOMR/zeus)

### Moonlight (TensorFlow)

**neural-model** · by Google (TensorFlow) · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2018-04 · superseded

- **What it does:** Experimental TensorFlow OMR engine that read PNG scores and wrote MusicXML. The repository is archived.
- **Good at:** Historical reference.
- **Weak at:** Archived since 2022 and superseded by everything above.
- **Research note (no link, unverified):** Listed in OMR surveys as an early deep-learning engine.
- **Links:** [Repo](https://github.com/tensorflow/moonlight)
- **Popularity:** 331 GitHub stars · licence on record: Apache-2.0

### oemer

**neural-model** · by community (BreezeWhite) · two U-Nets plus SVM classifiers params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2021-11 · stale

- **What it does:** End-to-end OMR for phone-taken photos: two U-Nets (staff lines versus symbols, symbol types) and SVMs, outputting MusicXML. Trained on CvcMuscima-Distortions and DeepScores-extended.
- **Good at:** Skewed phone photos of simple printed music; pip install and Colab notebook.
- **Weak at:** Last release activity was April 2025; recurring numpy and edge-case errors, missing system breaks, limited polyphony.
- **What people say:** Issues include 'numpy has no attribute int' crashes and MusicXML missing system-break elements on a phone photo of a cello piece; its segmentation models were reused by homr.
- **Links:** [Repo](https://github.com/BreezeWhite/oemer) · [Home](https://breezewhite.github.io/oemer/)
- **Discussion:** [1](https://github.com/BreezeWhite/oemer/issues/42) · [2](https://github.com/BreezeWhite/oemer/issues/15)
- **Popularity:** 835 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “End-to-end Optical Music Recognition system build on top of deep learning models and machine learning techniques.” [source](https://github.com/BreezeWhite/oemer)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The models were trained to identify *Western Music Notation*, which could mean the system will probably not work on transcribing hand-written scores or other notation types.” [source](https://github.com/BreezeWhite/oemer)

### omr_transformer (handwritten and whiteboard)

**neural-model** · by Flova (University of Hamburg robotics students) · about 143M (Donut Swin encoder) params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2023-03 · stale

- **What it does:** Donut-based image-to-text model that predicts simple monophonic notes in LilyPond format from artificial, handwritten and whiteboard images (built for a marimba-playing robot).
- **Good at:** The one permissively licensed end-to-end model for handwritten simple notes; GGUF builds in Q4_K exist.
- **Weak at:** Monophonic simple notes only, not full scores.
- **Research note (no link, unverified):** No forum threads read.
- **Links:** [Hugging Face](https://huggingface.co/Flova/omr_transformer)
- **Popularity:** 14 Hugging Face likes · 84 recent downloads · licence on record: apache-2.0

### Polyphonic-TrOMR

**neural-model** · by NetEase · transformer encoder-decoder params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2022-10 · stale

- **What it does:** Transformer-based polyphonic OMR (TrOMR) code used in the paper; inference code was released, training code promised later. It underlies homr and a GGUF conversion.
- **Good at:** Per-staff polyphonic recognition of printed music; permissive licence on the code.
- **Weak at:** No commits since January 2023; training code never fully released.
- **Research note (no link, unverified):** Seen mostly as an ancestor of homr.
- **Links:** [Repo](https://github.com/NetEase/Polyphonic-TrOMR)
- **Popularity:** 93 GitHub stars · licence on record: Apache-2.0

## Where to watch

- omr-research.github.io (bibliography)
- ISMIR, ICDAR-MusicOMR and the Reading Music Systems workshop
- huggingface.co tag optical-music-recognition
- github.com/OMR-Research
- PRAIG (Alicante) and CVC (Barcelona) OMR groups
- Audiveris GitHub discussions
