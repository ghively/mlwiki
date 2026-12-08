# 3D-print failure detection

*Family: [Long-tail domains](README.md) · 15 entries · maturity: moving-fast · researched 2026-12-02*

Watches a printer camera (or compares frames to the expected layer) and flags or pauses a print that has turned to spaghetti, come loose, or otherwise failed.

**Uses:** Pause an overnight print when it spaghettifies; Send a snapshot alert to a phone or Home Assistant; Run a local watchdog next to Klipper, OctoPrint or an Elegoo/Bambu printer without any cloud

## State of play

Obico (the old Spaghetti Detective) is still the best-known open option, but its detector is a roughly 200 MB YOLO-style model and it officially targets OctoPrint and Klipper. In 2026 a wave of lighter local tools appeared. PrintGuard (v3, Nov 2026) distilled its model to a ConvNeXt-Atto of about 13 MB that runs on a Raspberry Pi CPU, and other projects now reuse its weights. Most small tools only detect spaghetti well; layer shifts, warping and stringing usually need a bigger model or a cloud LLM judge. Every project warns that false alarms on unusual parts (Gridfinity bins, shiny enclosure walls) and missed failures both happen, so shadow mode and alert-only first is the common advice. Bambu printers have closed on-printer detection, so Bambu owners run the Obico model through Home Assistant or MQTT bridges. There is no independent, shared benchmark; each author tests on their own frames.

## What's still missing

No shared public benchmark or common test frames; no open small model that reliably covers layer shifts, stringing and first-layer problems; no robust fix for printer-specific false alarms apart from per-user review loops.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [3d-print-failure-mobilevit-xxs](#3d-print-failure-mobilevit-xxs) | neural-model | 50 MB | ≤16 GB | cpu, phone, browser | Apache-2.0 | maintained |
| [Forgetti](#forgetti) | neural-model | ? | ? | cpu | MIT | maintained |
| [Frame-difference and SSIM stall checks](#frame-difference-and-ssim-stall-checks) | classical-method | 0.1 GB | ≤16 GB | cpu, mcu | n/a (OpenCV / scikit-image, Apache-2.0 or BSD) | maintained |
| [ha-bambu-lab-p1-spaghetti-detection](#ha-bambu-lab-p1-spaghetti-detection) | tool-app | ? | ? | cpu, nvidia | GPL-3.0 | maintained |
| [ha-elegoo-spaghetti-detection](#ha-elegoo-spaghetti-detection) | tool-app | ? | ? | cpu, nvidia | GPL-3.0 | maintained |
| [klipper-print-failure-detection](#klipper-print-failure-detection) | neural-model | ? | ? | cpu | unspecified | maintained |
| [Obico (obico-server ML API)](#obico-obico-server-ml-api) | neural-model | ? | ? | cpu, nvidia, npu | AGPL-3.0 | active |
| [obico-bambu](#obico-bambu) | tool-app | ? | ? | cpu | MIT | maintained |
| [OctoPrint PrintSheriff](#octoprint-printsheriff) | neural-model | ? | ? | cpu | AGPL-3.0-or-later | active |
| [OctoPrint-PiNozCam](#octoprint-pinozcam) | neural-model | 0.5 GB | ≤16 GB | cpu, npu, nvidia, apple | AGPL-3.0 | active |
| [Print-monitor (YOLOv8 + SSIM)](#print-monitor-yolov8--ssim) | neural-model | ? | ? | cpu, nvidia | unspecified | maintained |
| [PrintGuard](#printguard) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, apple, npu | GPL-2.0-only app; Standard/Light weights moving to AGPL-3.0 plus a commercial licence (maintainer, v3.0.2 plan) | active |
| [Scythe-Spaghetti-detection](#scythe-spaghetti-detection) | neural-model | ? | ? | cpu | unspecified | active |
| [3D-Print-Sentinel](#3d-print-sentinel) | neural-model | ? | ? | cpu | MIT | superseded |
| [3dprintfails-yolo5vs](#3dprintfails-yolo5vs) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, phone | Apache-2.0 | stale |

## Entries

### 3d-print-failure-mobilevit-xxs

**neural-model** · by Masamsa · 0.96M params · needs about 50 MB of memory (estimate) · runs on cpu, phone, browser · licence: Apache-2.0 · released 2026-04 · maintained

- **What it does:** Image classifier fine-tuned from Apple's MobileViT-XX-Small to label a print frame as failed or fine.
- **Good at:** Tiny enough for a phone, a browser or an MCU-class board
- **Weak at:** No model card detail on training data or error cases; classification only, no localisation
- **Research note (no link, unverified):** About 67 downloads; no discussion found.
- **Links:** [Hugging Face](https://huggingface.co/Masamsa/3d-print-failure-mobilevit-xxs)
- **Family** (as declared on Hugging Face): quantized from [apple/mobilevit-xx-small](https://huggingface.co/apple/mobilevit-xx-small)
- **Popularity:** 68 recent downloads · licence on record: apache-2.0

### Forgetti

**neural-model** · by willuhmjs · unknown params · memory need unknown · runs on cpu · licence: MIT · released 2024-01 · maintained

- **What it does:** Docker-deployed alternative to Obico-style failure detection; the repo carries a models list and docs site.
- **Good at:** Permissive MIT licence and a Docker-compose install
- **Weak at:** README gives no model, hardware or printer details, so fit has to be checked on the docs site
- **Research note (no link, unverified):** Only 20 stars and no outside discussion found.
- **Links:** [Repo](https://github.com/willuhmjs/forgetti)
- **Popularity:** 20 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/willuhmjs/forgetti/issues/1) · [2](https://github.com/willuhmjs/forgetti/issues/12)

### Frame-difference and SSIM stall checks

**classical-method** · by community · needs about 0.1 GB of memory (estimate) · runs on cpu, mcu · licence: n/a (OpenCV / scikit-image, Apache-2.0 or BSD) · released unknown · maintained

- **What it does:** Compares each camera frame to the previous one, to an empty-bed reference, or to a G-code layer render; large unexplained changes or no change for too long raise an alert. Used as a cheap second opinion beside neural detectors, for example in the Print-monitor repo and an MQTT stall watchdog.
- **Good at:** Needs no training data, runs on a microcontroller-class camera board, catches a part knocked off the bed or a stalled print
- **Weak at:** Cannot tell spaghetti from normal infill motion without a model; sensitive to lighting changes
- **Research note (no link, unverified):** Appears as the non-AI layer in several small repos; no standalone threads found.
- **Links:** [Repo](https://github.com/Jusatoker/print-monitor)
- **Popularity:** 2 GitHub stars

### ha-bambu-lab-p1-spaghetti-detection

**tool-app** · by nberktumer · uses Obico model params · memory need unknown · runs on cpu, nvidia · licence: GPL-3.0 · released 2024-01 · maintained

- **What it does:** Home Assistant integration that sends Bambu P1 camera frames to a local Obico ML server (add-on or Docker) and pauses the print on spaghetti.
- **Good at:** The most-starred way to get local spaghetti detection on Bambu printers
- **Weak at:** Needs a separate Obico ML server; last pushed in April 2025; a user reported the predict action timing out
- **What people say:** Popular in the Bambu and Home Assistant crowd; one open issue reports no response from the predict action.
- **Links:** [Repo](https://github.com/nberktumer/ha-bambu-lab-p1-spaghetti-detection)
- **Discussion:** [1](https://github.com/nberktumer/ha-bambu-lab-p1-spaghetti-detection/issues/31)
- **Popularity:** 326 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/nberktumer/ha-bambu-lab-p1-spaghetti-detection/issues/7) · [2](https://github.com/nberktumer/ha-bambu-lab-p1-spaghetti-detection/issues/28) · [3](https://github.com/nberktumer/ha-bambu-lab-p1-spaghetti-detection/pull/26) · [4](https://github.com/nberktumer/ha-bambu-lab-p1-spaghetti-detection/issues/50) · [5](https://github.com/nberktumer/ha-bambu-lab-p1-spaghetti-detection/issues/16)

### ha-elegoo-spaghetti-detection

**tool-app** · by hepter · uses Obico model params · memory need unknown · runs on cpu, nvidia · licence: GPL-3.0 · released 2026-05 · maintained

- **What it does:** Home Assistant integration for Elegoo FDM printers that uses a local Obico ML server on camera snapshots. It reports results and does not directly control the printer.
- **Good at:** Fills the Elegoo (Centauri) gap with a local-only option
- **Weak at:** Depends on an Obico server; entity names depend on how you name the printer
- **Research note (no link, unverified):** Small project (19 stars); no outside threads found.
- **Links:** [Repo](https://github.com/hepter/ha-elegoo-spaghetti-detection)
- **Popularity:** 19 GitHub stars · licence on record: GPL-3.0

### klipper-print-failure-detection

**neural-model** · by CookiezRGood · YOLO-based TFLite, size unknown params · memory need unknown · runs on cpu · licence: unspecified · released 2025-11 · maintained

- **What it does:** Local TensorFlow Lite detector for Klipper hosts using Moonraker and Crowsnest cameras; looks for spaghetti, blobs, cracks and warping.
- **Good at:** Covers more failure types than most small tools; integrates with Mobileraker notifications
- **Weak at:** No metrics or dataset description; you must tune your own trigger threshold; no licence file; checking during bed leveling hogs the CPU
- **Research note (no link, unverified):** No outside discussion found; the README admits you need to find your own threshold by testing.
- **Links:** [Repo](https://github.com/CookiezRGood/klipper-print-failure-detection)
- **Popularity:** 38 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “This plugin uses an optimized TensorFlow Lite model to detect print failures in real time.” “AI Failure Detection: Uses a .tflite YOLO-based model to identify failures such as spaghetti, blobs, cracks, and warping.” [source](https://github.com/CookiezRGood/klipper-print-failure-detection)

### Obico (obico-server ML API)

**neural-model** · by TheSpaghettiDetective / Obico · YOLO-style detector, ~200 MB weights params · memory need unknown · runs on cpu, nvidia, npu · licence: AGPL-3.0 · released 2019 · active

- **What it does:** Self-hostable server that checks webcam snapshots with a deep-learning spaghetti detector and pauses OctoPrint or Klipper prints. Accelerated by CUDA, OpenVINO or the RK3588 NPU.
- **Good at:** Largest user base and longest history; many other projects reuse its model; works with Mainsail, Fluidd and Creality K1
- **Weak at:** Heavy compared with newer tools; official docs list no Bambu support; setup needs Docker and an SMTP account; the vendor's own comparison blog gives no accuracy data
- **What people say:** Long-standing issues show false alarms from metallic enclosure walls and similar scenes, and users lower sensitivity to cope. Home Assistant users commonly run its ML API standalone behind Bambu and Elegoo integrations.
- **Links:** [Repo](https://github.com/TheSpaghettiDetective/obico-server) · [Home](https://www.obico.io/blog/best-3d-printer-failure-detection/)
- **Discussion:** [1](https://github.com/TheSpaghettiDetective/obico-server/issues/170) · [2](https://github.com/TheSpaghettiDetective/obico-server/issues/305)
- **Popularity:** 1,940 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=37196275) · [2](https://github.com/TheSpaghettiDetective/obico-server/issues/552) · [3](https://github.com/TheSpaghettiDetective/obico-server/issues/33)

### obico-bambu

**tool-app** · by Fexiven · Obico model in a tiny container params · memory need unknown · runs on cpu · licence: MIT · released 2026-04 · maintained

- **What it does:** Runs the Obico model in a small container and publishes failure alerts to MQTT with Home Assistant auto-discovery for Bambu printers, with no cloud and no Obico account.
- **Good at:** Cloud-free Bambu path that avoids the full Obico stack
- **Weak at:** One-star project; inherits the Obico model's blind spots
- **Research note (no link, unverified):** No outside discussion found.
- **Links:** [Repo](https://github.com/Fexiven/obico-bambu)
- **Popularity:** 1 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Connects to your printer's camera, runs the Obico ML model on every frame, and serves an MJPEG stream with a live overlay showing print telemetry and detection bounding boxes.” [source](https://github.com/Fexiven/obico-bambu)

### OctoPrint PrintSheriff

**neural-model** · by xeonqq · unknown (TFLite) params · memory need unknown · runs on cpu · licence: AGPL-3.0-or-later · released 2026-09 · active

- **What it does:** OctoPrint plugin that scores timelapse frames with an on-device TensorFlow Lite model and sends an ntfy push alert with the frame after several consecutive failed frames.
- **Good at:** Fully offline once the model is cached; simple alert pipeline for Pi/OctoPi
- **Weak at:** Alerts only, it does not pause the print; needs timelapse enabled; spaghetti only; the model is downloaded from the author's server
- **Research note (no link, unverified):** Brand new and tiny (no stars), so there is no community feedback yet; opt-in frame uploads are deleted after 14 days according to the README.
- **Links:** [Repo](https://github.com/xeonqq/octoprint_printsheriff)
- **Popularity:** licence on record: AGPL-3.0

### OctoPrint-PiNozCam

**neural-model** · by DrAlexLiu · unknown params · needs about 0.5 GB of memory (estimate) · runs on cpu, npu, nvidia, apple · licence: AGPL-3.0 · released 2023-09 · active

- **What it does:** OctoPrint plugin that runs a failure model on the Pi itself (or an NPU, Jetson or Apple Neural Engine) and can alert, pause or stop. Designed around a nozzle camera or an overview camera.
- **Good at:** Very low footprint: OctoPrint plus the plugin stays under 512 MB; masks (undetect zones) for clips and logos
- **Weak at:** Model architecture is not disclosed; no Windows, Intel Mac or Octo4a support; sends images to Telegram/Discord if you enable them
- **What people say:** Users report the Pi 4 hits full CPU during snapshots, which pauses print head movement, and some see false detections on certain printers. Installation fails on some setups because the onnxruntime dependency is unavailable for their Python or OS, and the plugin does not restart automatically when a new print begins.
- **Links:** [Repo](https://github.com/DrAlexLiu/OctoPrint-PiNozCam)
- **Discussion:** [1](https://github.com/DrAlexLiu/OctoPrint-PiNozCam/issues/11) · [2](https://github.com/DrAlexLiu/OctoPrint-PiNozCam/issues/24) · [3](https://github.com/DrAlexLiu/OctoPrint-PiNozCam/issues/16) · [4](https://github.com/DrAlexLiu/OctoPrint-PiNozCam/issues/31)
- **Popularity:** 65 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://github.com/DrAlexLiu/OctoPrint-PiNozCam/issues/18)

### Print-monitor (YOLOv8 + SSIM)

**neural-model** · by Jusatoker · YOLOv8 (size not stated) params · memory need unknown · runs on cpu, nvidia · licence: unspecified · released 2026-04 · maintained

- **What it does:** Docker monitor for the Elegoo Centauri Carbon that combines YOLOv8 detection of spaghetti, warping, stringing and layer shifts with SSIM comparison of the live camera against a layer render from the G-code, plus a Telegram bot for control.
- **Good at:** Mixes a neural detector with a classical structural-similarity check against the expected layer
- **Weak at:** Tied to one printer model; no licence; tiny community
- **Research note (no link, unverified):** Two stars; no outside feedback found.
- **Links:** [Repo](https://github.com/Jusatoker/print-monitor)
- **Popularity:** 2 GitHub stars

### PrintGuard

**neural-model** · by oliverbravery · ConvNeXt-Atto (Standard ~13 MB); Light and Legacy are smaller params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, apple, npu · licence: GPL-2.0-only app; Standard/Light weights moving to AGPL-3.0 plus a commercial licence (maintainer, v3.0.2 plan) · released 2025 · active

- **What it does:** Self-hosted hub that watches printer cameras locally, scores frames with a tiny classifier, and pauses or cancels the print through OctoPrint, Klipper, Creality, Elegoo, Prusa, Bambu or Ultimaker. Ships as Docker (amd64, arm64, Intel and NVIDIA tags) and as macOS/Windows apps.
- **Good at:** Runs on a Raspberry Pi CPU, supports many printer brands, has a review flow for false positives and Home Assistant/MQTT discovery
- **Weak at:** Its own vendor-run test caught only about half of the failed prints in a curated set; no user logins so it must sit behind a tunnel or auth proxy
- **What people say:** A Centauri Carbon 2 owner reported it flagged Gridfinity bins as failures until v3 retrained the model; another project replaced Obico's 200 MB model with it and saw much smaller and faster CPU inference. Weights licensing was changing at v3.0.2.
- **Links:** [Repo](https://github.com/oliverbravery/PrintGuard)
- **Discussion:** [1](https://github.com/oliverbravery/PrintGuard/issues/204) · [2](https://github.com/oliverbravery/PrintGuard/issues/217)
- **Popularity:** 412 GitHub stars · licence on record: GPL-2.0
- **Discussions that name it:** [1](https://github.com/oliverbravery/PrintGuard/issues/64) · [2](https://github.com/oliverbravery/PrintGuard/issues/27) · [3](https://github.com/oliverbravery/PrintGuard/issues/16) · [4](https://github.com/oliverbravery/PrintGuard/issues/15) · [5](https://github.com/oliverbravery/PrintGuard/pull/185)

### Scythe-Spaghetti-detection

**neural-model** · by DarkEden-coding · small bundled local model params · memory need unknown · runs on cpu · licence: unspecified · released 2023-09 · active

- **What it does:** Python watcher for any Moonraker printer with a web dashboard, Discord alerts and Tailscale remote access. Offers a bundled local model (spaghetti only) or an LLM decision model through OpenRouter or self-hosted Ollama.
- **Good at:** Lightweight and Pi-friendly; the optional LLM mode catches layer shifts, warping and stringing too
- **Weak at:** The recommended LLM mode can go through a cloud API; the fully local model catches only spaghetti; author says it is early-stage
- **Research note (no link, unverified):** The README warns not to trust it with a long print yet. No outside threads found.
- **Links:** [Repo](https://github.com/DarkEden-coding/Scythe-Spaghetti-detection)
- **Popularity:** 9 GitHub stars
- **Discussions that name it:** [1](https://github.com/DarkEden-coding/Scythe-Spaghetti-detection/issues/7)

### 3D-Print-Sentinel

**neural-model** · by oliverbravery · unknown params · memory need unknown · runs on cpu · licence: MIT · released 2024-09 · superseded

- **What it does:** Earlier Docker-based monitor from the PrintGuard author, combining Home Assistant, OctoPrint and on-device machine learning with secure remote access.
- **Good at:** Historical reference for the PrintGuard design
- **Weak at:** Last pushed in September 2024; PrintGuard replaced it
- **Research note (no link, unverified):** No community discussion found.
- **Links:** [Repo](https://github.com/oliverbravery/3D-Print-Sentinel)
- **Popularity:** 73 GitHub stars · licence on record: MIT

### 3dprintfails-yolo5vs

**neural-model** · by Javiai · YOLOv5s (about 7M) params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: Apache-2.0 · released 2023-10 · stale

- **What it does:** Hugging Face YOLOv5-small object detector for 3D-print failure types.
- **Good at:** Small and easy to drop into a custom pipeline
- **Weak at:** Not updated since 2023; classes and data are undocumented in the card summary I could read
- **Research note (no link, unverified):** Seven likes; no threads found.
- **Links:** [Hugging Face](https://huggingface.co/Javiai/3dprintfails-yolo5vs)
- **Popularity:** 7 Hugging Face likes · 23 recent downloads · licence on record: apache-2.0

## Where to watch

- github.com/oliverbravery/PrintGuard (releases and issues)
- github.com/TheSpaghettiDetective/obico-server
- Home Assistant community forum 3D printer threads
- r/3Dprinting and r/klippers (not searched this run)
- r/BambuLab and r/ElegooCentauri (not searched this run)
