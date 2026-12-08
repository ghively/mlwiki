# Few-shot camera-state sensors (Local vision)

*Family: [Ecosystems, hubs & catalogs](README.md) · 8 entries · maturity: early · researched 2026-12-02*

Turns a handful of example frames per state (garage door open, car parked, meter reading) into a sensor, without training a big model or sending images to a cloud.

**Uses:** Garage door, gate and mailbox-flag state sensors; Parked-car and bin-at-curb detection; Reading water, gas and power meters from a camera; Smoke-alarm and doorbell sound sensors from a camera microphone

## State of play

A cluster of small projects appeared in late 2026. Frigate 0.17 added built-in state and object classification that trains a small MobileNetV2 on your own crops. Outside Frigate, Local vision (HACS, with the tarsius library) and VisionState (a Home Assistant app) both compare frames of a chosen region against a few examples you confirm, and both add experimental meter reading. VisionState uses DINOv2 features with a tiny per-sensor classifier and also does objects, faces, plates and sounds; tarsius uses ncnn image features and an edge-based baseline. Older routes still in use are AI-on-the-edge-device on an ESP32-CAM for utility meters (with a non-commercial licence), Teachable Machine models loaded into Home Assistant, and classical HOG plus random-forest classifiers. Open problems are drift across light, seasons and infrared night mode, and the fact that most projects have a single maintainer.

## What's still missing

No standard benchmark or shared set of camera frames across seasons and infrared; most projects are single-maintainer and weeks to months old. No open few-shot option that handles on-demand triggering plus drift detection together.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AI-on-the-edge-device](#ai-on-the-edge-device) | tool-app | 0 MB | ≤16 GB | mcu | Dual Use License: free for private non-commercial use, commercial use needs a separate agreement | active |
| [Frigate object classification](#frigate-object-classification) | neural-model | ? | ? | cpu | MIT (Frigate) | active |
| [Frigate state classification](#frigate-state-classification) | neural-model | ? | ? | cpu | MIT (Frigate) | active |
| [Image Classifier RFHOG](#image-classifier-rfhog) | classical-method | ? | ? | cpu | no licence file stated in the repository | active |
| [Local vision](#local-vision) | tool-app | ? | ? | cpu | Apache-2.0 | active |
| [Snapshot Classifier (Teachable Machine)](#snapshot-classifier-teachable-machine) | tool-app | ? | ? | cpu | MIT | active |
| [tarsius](#tarsius) | library | ? | ? | cpu | Apache-2.0 | active |
| [VisionState](#visionstate) | tool-app | ? | ? | cpu | Apache-2.0 | active |

## Entries

### AI-on-the-edge-device

**tool-app** · by community (jomjol) · small TFLite digit and dial models on an ESP32-CAM params · needs about 0 MB of memory (estimate) · runs on mcu · licence: Dual Use License: free for private non-commercial use, commercial use needs a separate agreement · released 2020 · active

- **What it does:** ESP32-CAM firmware that photographs a water, gas or power meter, cuts regions of interest, reads them with TensorFlow Lite models and sends values to MQTT, InfluxDB or a REST API, with Home Assistant support.
- **Good at:** A cheap, battery-free way to digitise old meters; large user base; v16.1.0 was released in January 2026.
- **Weak at:** Non-commercial licence; ESP32 power and lighting constraints; training-data licensing questions were raised in 2026.
- **What people say:** VisionState users migrating from it say they like the concept; a 2026 issue asks for licence clarity on the training data repositories so someone can publish an inference service.
- **Links:** [Repo](https://github.com/jomjol/AI-on-the-edge-device) · [Home](https://jomjol.github.io/AI-on-the-edge-device-docs/)
- **Discussion:** [1](https://github.com/jomjol/AI-on-the-edge-device/issues/4041) · [2](https://github.com/oleost/VisionState/issues/32)
- **Popularity:** 9,039 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “This project demonstrates edge computing using the ESP32, a low-cost, AI-capable device, to digitize your analog meters—whether water, gas, or electricity.” [source](https://github.com/jomjol/AI-on-the-edge-device)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=34634702) · [2](https://news.ycombinator.com/item?id=39101362)

### Frigate object classification

**neural-model** · by Frigate · MobileNetV2 trained on your crops params · memory need unknown · runs on cpu · licence: MIT (Frigate) · released 2026 · active

- **What it does:** Custom classifier run on tracked objects to give a sub label (a pet's name) or an attribute (helmet on or off), accepted only if confidence is above a threshold and most attempts agree.
- **Good at:** Naming your own pets, vehicles or bins from detected crops with little data.
- **Weak at:** One sub label per object; crops need to be at least about 100 pixels; class imbalance biases borderline results.
- **What people say:** Users trying to pick which of three bins was set out found it unclear whether state or object classification fits; the docs steer such cases to attributes or state models.
- **Links:** [Repo](https://github.com/blakeblackshear/frigate) · [Home](https://docs.frigate.video/configuration/custom_classification/object_classification/)
- **Discussion:** [1](https://github.com/blakeblackshear/frigate/discussions/24114)
- **Popularity:** 38,170 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49963697) · [2](https://news.ycombinator.com/item?id=46998223)

### Frigate state classification

**neural-model** · by Frigate (Blake Blackshear and contributors) · MobileNetV2 trained on your crop params · memory need unknown · runs on cpu · licence: MIT (Frigate) · released 2026-02 · active

- **What it does:** Train a MobileNetV2 in the Frigate UI on a fixed crop of a camera (door open or closed, bins out, pool cover on) and run it on a schedule or on motion; the state goes to MQTT and Home Assistant.
- **Good at:** Lightweight on CPU after a 1 to 3 minute training run; built into software people already run.
- **Weak at:** Needs a CPU with AVX2 and internet for the first weight download; near-identical training frames overfit; tiny crops are unreliable; cannot be triggered on demand by an outside event.
- **What people say:** A user reported a classifier trained on a roughly 79 by 79 pixel gate crop returning the same state for every frame, traced to differing resize behaviour in training and inference. Another had training fail with an illegal-instruction error on a machine whose CPU lacked usable AVX2 support.
- **Links:** [Repo](https://github.com/blakeblackshear/frigate) · [Home](https://docs.frigate.video/configuration/custom_classification/state_classification/)
- **Discussion:** [1](https://github.com/blakeblackshear/frigate/discussions/24986) · [2](https://github.com/blakeblackshear/frigate/discussions/24778)
- **Popularity:** 38,170 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “A complete and local NVR designed for Home Assistant with AI object detection.” [source](https://github.com/blakeblackshear/frigate)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50451446)

### Image Classifier RFHOG

**classical-method** · by community (pbreuss, Smart Home Rewired) · n/a (HOG features plus random forest) params · memory need unknown · runs on cpu · licence: no licence file stated in the repository · released 2026 · active

- **What it does:** Home Assistant app that classifies a snapshot on demand with histogram-of-oriented-gradients features and a random forest trained on your own pictures, built to answer is there mail in the mailbox.
- **Good at:** Fixed-camera, fixed-scene, few-class questions on a small NAS with no GPU or cloud.
- **Weak at:** Not a general vision system; camera position and lighting must match training.
- **What people say:** The author asked if Frigate could do on-demand classification; a Frigate maintainer replied that 0.17 state classification covers similar needs but cannot be triggered by an outside event.
- **Links:** [Repo](https://github.com/pbreuss/smart-home-rewired)
- **Discussion:** [1](https://community.home-assistant.io/t/local-on-demand-image-classification-for-home-assistant-automations/1029726) · [2](https://github.com/blakeblackshear/frigate/discussions/24778)
- **Popularity:** 3 GitHub stars

### Local vision

**tool-app** · by community (RaHehl) · n/a (tarsius features, small classifier) params · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** HACS helper for Home Assistant 2026.10 or newer: pick a camera and region, teach one frame per state, and get a binary sensor (garage door, car, gate, mailbox flag). Also an experimental meter reader for mechanical wheels and pointer dials. Reads a frame every 5 minutes by default.
- **Good at:** No cloud, no account, no GPU; stays unknown until both states are taught; meter readings are rejected when wheels disagree or a value goes down.
- **Weak at:** Personal project, not official; needs light or infrared at night; meter suggestion of regions worked on about half of varied photos; no LCD meters.
- **What people say:** Only a handful of stars and one open meter-sample issue; no forum discussion found.
- **Links:** [Repo](https://github.com/RaHehl/local-vision)
- **Discussion:** [1](https://github.com/RaHehl/local-vision/issues/8)
- **Popularity:** 2 GitHub stars · licence on record: Apache-2.0

### Snapshot Classifier (Teachable Machine)

**tool-app** · by community (mauro-midolo) · n/a (user-trained Teachable Machine model) params · memory need unknown · runs on cpu · licence: MIT · released 2026 · active

- **What it does:** HACS integration that classifies camera snapshots locally with a Google Teachable Machine model you train in the browser, producing status, confidence and per-class sensors with an optional crop.
- **Good at:** Training with a point-and-click tool, then running without TensorFlow in Home Assistant.
- **Weak at:** Tiny project; relies on exporting models from a Google-hosted trainer.
- **Research note (no link, unverified):** No community threads found.
- **Links:** [Repo](https://github.com/mauro-midolo/Snapshot-Classifier-home-assistant)
- **Popularity:** 1 GitHub stars · licence on record: MIT

### tarsius

**library** · by community (RaHehl) · n/a (ncnn features, edge baseline, small wheel reader) params · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2026 · active

- **What it does:** Python library for training-free state detection of a camera region (confident, unsure or not ready) and for reading meters with wheels and dials plus a plausibility guard; works on Alpine and Home Assistant OS.
- **Good at:** Fast, small state classification from confirmed example frames; tolerates clutter and light change when using the ncnn backend.
- **Weak at:** Edge-only backend needs a tight region; meter models were trained by the author on generated meters and one public water-meter dataset, so other meter types may fail.
- **Research note (no link, unverified):** Author's own tests are on one household's two garage cameras and one water meter and are described as not a guarantee.
- **Links:** [Repo](https://github.com/RaHehl/tarsius) · [Home](https://pypi.org/project/tarsius/)
- **Popularity:** 1 GitHub stars · licence on record: Apache-2.0

### VisionState

**tool-app** · by community (oleost) · DINOv2 features, D-FINE objects, YuNet and SFace faces, CED-Tiny sounds params · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2026 · active

- **What it does:** Home Assistant app that makes sensors from cameras and microphones: states you teach with a few clicks, 80 objects, named people and your own cars, about 80 sounds, and meter readings (wheels and LCD digits) with an ESP32-CAM firmware. Runs on any CPU including Raspberry Pi 4 and 5 with no telemetry.
- **Good at:** Quick setup; garage-door states reached high confidence from small numbers of frames; checks values before publishing a meter reading.
- **Weak at:** Region and line-crossing triggers can cause false alerts; cannot ignore your own recognised cars by itself; sound sensor detects sound types, never speech.
- **What people say:** Forum users say detection is surprisingly fast, one trained a garage sensor on a few images and liked the small footprint, another got a gas meter running in about 15 minutes after days of failed DIY attempts. Another user compared migrating from AI-on-the-edge-device and needed a flash-then-capture trigger, which the author added in a beta.
- **Links:** [Repo](https://github.com/oleost/VisionState)
- **Discussion:** [1](https://community.home-assistant.io/t/visionstate-app-for-creating-sensors-from-camera-feed-example-garage-door-closed/1026733) · [2](https://community.home-assistant.io/t/finally-an-integration-not-just-for-pet-owners-visionstate-teach-a-local-ai-what-your-camera-sees-create-a-sensor-from-that/1027467) · [3](https://github.com/oleost/VisionState/issues/32)
- **Popularity:** 212 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/oleost/VisionState/issues/59) · [2](https://github.com/oleost/VisionState/issues/63) · [3](https://github.com/oleost/VisionState/issues/40)

## Where to watch

- github.com/RaHehl/local-vision and github.com/RaHehl/tarsius
- github.com/oleost/VisionState releases (beta channel)
- Frigate release notes for classification features
- community.home-assistant.io Share-your-projects
- jomjol/AI-on-the-edge-device releases
