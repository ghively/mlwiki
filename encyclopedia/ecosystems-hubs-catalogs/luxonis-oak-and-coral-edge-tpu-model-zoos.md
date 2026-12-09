# Luxonis OAK and Coral Edge TPU model zoos

*Family: [Ecosystems, hubs & catalogs](README.md) · 3 entries · maturity: mature · researched 2026-12-02*

Pre-compiled vision models for camera modules (Luxonis OAK) and Google Coral Edge TPU accelerators.

**Uses:** depth cameras; embedded detection; legacy Coral Frigate installs

## State of play

Luxonis now publishes a Model Zoo at models.luxonis.com for DepthAI V3, with dozens of vision models (YOLO, MediaPipe ports, Depth Anything V2, RF-DETR Nano, OCR, denoising) and has deprecated its old depthai-model-zoo repo. Google's Coral test_data repo with EfficientDet-Lite, EfficientNet-EdgeTPU and DeepLab was archived in April 2026, signalling that Coral is in maintenance only.

## What's still missing

Coral toolchain unmaintained.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Luxonis Model Zoo (HubAI)](#luxonis-model-zoo-hubai) | library | ? | ? | npu | varies per model; not stated on the catalog page | active |
| [depthai-model-zoo (legacy)](#depthai-model-zoo-legacy) | library | ? | ? | npu | MIT | superseded |
| [Google Coral Edge TPU models (google-coral/test_data)](#google-coral-edge-tpu-models-google-coraltest_data) | library | ? | ? | npu | Apache-2.0 | stale |

## Entries

### Luxonis Model Zoo (HubAI)

**library** · by Luxonis · memory need unknown · runs on npu · licence: varies per model; not stated on the catalog page · released 2024 · active

- **What it does:** Catalog of pre-trained vision models converted for OAK cameras covering detection, keypoints, segmentation, classification, OCR, depth, embeddings and low-light enhancement.
- **Good at:** Models ready for DepthAI V3 on OAK devices.
- **Weak at:** Per-model licences not shown on the index; tied to Luxonis hardware.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://models.luxonis.com/)

### depthai-model-zoo (legacy)

**library** · by Luxonis · memory need unknown · runs on npu · licence: MIT · released 2021 · superseded

- **What it does:** Older open collection of OAK models and datasets; repo now flagged deprecated in favour of the new zoo.
- **Good at:** Historical reference with blobconverter.
- **Weak at:** Deprecated.
- **Links:** [Repo](https://github.com/luxonis/depthai-model-zoo)
- **Popularity:** 44 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/luxonis/depthai-model-zoo/pull/20) · [2](https://github.com/luxonis/depthai-model-zoo/issues/26)

### Google Coral Edge TPU models (google-coral/test_data)

**library** · by Google · memory need unknown · runs on npu · licence: Apache-2.0 · released 2019 · stale

- **What it does:** TFLite and Edge-TPU-compiled EfficientDet-Lite, EfficientNet-EdgeTPU, DeepLab v3, MobileNet, Inception and PoseNet files used with the Coral runtime.
- **Good at:** Cheap USB and PCIe INT8 detection for NVRs.
- **Weak at:** Repository archived read-only on 2026-04-19; INT8 TFLite only.
- **Links:** [Repo](https://github.com/google-coral/test_data)
- **Popularity:** 57 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/google-coral/test_data/issues/1) · [2](https://github.com/google-coral/test_data/pull/3) · [3](https://github.com/google-coral/test_data/issues/4)

## Where to watch

- Luxonis docs
- google-coral GitHub
- Frigate docs
