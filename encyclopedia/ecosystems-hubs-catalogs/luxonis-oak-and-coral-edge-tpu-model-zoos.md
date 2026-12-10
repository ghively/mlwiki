# Luxonis OAK and Coral Edge TPU model zoos

*Family: [Ecosystems, hubs & catalogs](README.md) · 11 entries · maturity: mature · researched 2026-12-02*

The conversion tools, runtime libraries and pre-converted model collections that prepare neural networks for Luxonis OAK cameras (Myriad X and newer VPUs) and for Google Coral Edge TPU devices.

**Uses:** depth cameras; embedded detection; legacy Coral Frigate installs; Converting a YOLO detector into a format an OAK camera can run; Running a pipeline with DepthAI on a camera on the host Python program; Compiling a quantised TensorFlow Lite model for a Coral USB or M.2 accelerator; Running a Coral-accelerated object detector in the Frigate NVR

## State of play

Luxonis publishes DepthAI, its Python library for OAK cameras, and a model zoo on its Hub that its own docs describe as working with DepthAI V3; the older blobconverter package is still on PyPI but has not been released since early 2024. Luxonis also documents a conversion tool for YOLO v5 through v8 and Gold YOLO. On the Coral side, the Edge TPU compiler turns a quantised TensorFlow Lite model into an Edge TPU file, PyCoral is the supported Python API, and Google's Coral test-data repository holds sample models. Coral's older Edge TPU Python API is marked deprecated, and Frigate continues to ship a Coral detector that uses TensorFlow Lite and PyCoral packages.

## What's still missing

Coral's software has not kept pace with newer Python releases; PyCoral is distributed mainly through Coral's apt repository on Debian, and the PyPI package called pycoral is an unrelated project. The Edge TPU only runs models quantised to int8 with operators it supports, and the compiler decides what falls back to the CPU. The tflite-runtime package is old and its successor is not fully documented in Coral's own guides. OAK model conversion has moved to the Hub, so older blob-based guides and the legacy depthai-model-zoo may not match current DepthAI releases. Licences for the compiler and the sample models are not stated in the metadata gathered for this entry.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [DepthAI Python library](#depthai-python-library) | library | ? | ? | cpu | MIT | active |
| [Edge TPU Compiler (edgetpu_compiler)](#edge-tpu-compiler-edgetpu_compiler) | tool-app | ? | ? | cpu | unknown (check Coral documentation) | active |
| [Frigate Edge TPU detector](#frigate-edge-tpu-detector) | tool-app | ? | ? | npu | unknown (check the Frigate repository) | active |
| [Luxonis Model Zoo (HubAI)](#luxonis-model-zoo-hubai) | library | ? | ? | npu | varies per model; not stated on the catalog page | active |
| [Luxonis YOLO export tool](#luxonis-yolo-export-tool) | tool-app | ? | ? | cpu | unknown (check Luxonis documentation) | active |
| [PyCoral library](#pycoral-library) | library | ? | ? | cpu, npu | unknown (check Coral documentation) | maintained |
| [blobconverter](#blobconverter) | tool-app | ? | ? | cpu | MIT | stale |
| [depthai-model-zoo (legacy)](#depthai-model-zoo-legacy) | library | ? | ? | npu | MIT | superseded |
| [Edge TPU Python API (deprecated)](#edge-tpu-python-api-deprecated) | library | ? | ? | cpu, npu | unknown | superseded |
| [Google Coral Edge TPU models (google-coral/test_data)](#google-coral-edge-tpu-models-google-coraltest_data) | library | ? | ? | npu | Apache-2.0 | stale |
| [tflite-runtime](#tflite-runtime) | library | ? | ? | cpu | Apache-2.0 | stale |

## Entries

### DepthAI Python library

**library** · by Luxonis · memory need unknown · runs on cpu · licence: MIT · released 2020-09 · active

- **What it does:** Host-side Python API for OAK cameras that builds pipelines, streams camera and depth data, and runs neural networks on the camera's VPU.
- **Good at:** Gives one pipeline API across OAK-D and related devices, with on-device inference.
- **Weak at:** Major version changes break older pipeline code; the host needs a supported Python version.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/luxonis/depthai-core) · [Home](https://docs.luxonis.com/software/ai-inference/)

### Edge TPU Compiler (edgetpu_compiler)

**tool-app** · by Google · memory need unknown · runs on cpu · licence: unknown (check Coral documentation) · released unknown · active

- **What it does:** Command-line tool that compiles a quantised TensorFlow Lite model into a file the Edge TPU can execute.
- **Good at:** Makes the operator support decision explicit, so the output shows which parts run on the TPU.
- **Weak at:** Needs a 64-bit Debian-based Linux host; models must be int8-quantised and use supported operators.
- **What people say:** One commenter reports that the Edge TPU compiler now fails to convert larger models, where older versions fell back to the CPU for some layers. They doubt it beats a well-trained MobileNet SSD, and find quantised TensorFlow training tricky.
- **Links:** [Home](https://coral.ai/docs/edgetpu/compiler/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=31918646)

### Frigate Edge TPU detector

**tool-app** · by community (Frigate project) · memory need unknown · runs on npu · licence: unknown (check the Frigate repository) · released unknown · active

- **What it does:** Frigate NVR detector backend that runs TensorFlow Lite models on Coral Edge TPU USB, Mini PCIe or M.2 hardware through the Coral delegate.
- **Good at:** Gives a documented route for camera object detection on a low-power Coral accelerator.
- **Weak at:** Uses the models Frigate supports; the Coral packages it depends on must be installed on the host.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://docs.frigate.video/configuration/object_detectors/)

### Luxonis Model Zoo (HubAI)

**library** · by Luxonis · memory need unknown · runs on npu · licence: varies per model; not stated on the catalog page · released 2024 · active

- **What it does:** Catalog of pre-trained vision models converted for OAK cameras covering detection, keypoints, segmentation, classification, OCR, depth, embeddings and low-light enhancement.
- **Good at:** Models ready for DepthAI V3 on OAK devices.
- **Weak at:** Per-model licences not shown on the index; tied to Luxonis hardware.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://models.luxonis.com/)

### Luxonis YOLO export tool

**tool-app** · by Luxonis · memory need unknown · runs on cpu · licence: unknown (check Luxonis documentation) · released unknown · active

- **What it does:** Conversion tool that exports YOLO object detectors from v5 through v8 and Gold YOLO into formats for Luxonis devices, as its documentation describes.
- **Good at:** Covers several YOLO generations with one export path, and it is linked from the Luxonis docs.
- **Weak at:** Supports only the YOLO variants the docs list; custom heads need manual work.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://docs.luxonis.com/software/ai-inference/)

### PyCoral library

**library** · by Google · memory need unknown · runs on cpu, npu · licence: unknown (check Coral documentation) · released unknown · maintained

- **What it does:** Python library for running TensorFlow Lite models on Edge TPU devices; Coral's documented replacement for the deprecated Edge TPU Python API.
- **Good at:** Simple inference calls for classification and detection models on Coral hardware.
- **Weak at:** On Debian it is installed from Coral's apt repository rather than pip, and the PyPI package named pycoral is an unrelated project.
- **What people say:** One thread reports that installing the PyCoral package on Ubuntu 20.04 failed with unmet dependency errors, and asks whether PyCoral is needed to run Frigate in Docker.
- **Links:** [Home](https://coral.ai/software/)
- **Discussion:** [1](https://stackoverflow.com/questions/72639213)

### blobconverter

**tool-app** · by Luxonis · memory need unknown · runs on cpu · licence: MIT · released 2024-02 · stale

- **What it does:** Command-line converter that turned neural network files into the MyriadX blob format used by OAK devices.
- **Good at:** Converted models for older OAK workflows without a local compiler install.
- **Weak at:** Last released in early 2024; the Luxonis model zoo page says the newer zoo works with DepthAI V3, so use the current conversion path for new work.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/luxonis/blobconverter) · [Home](https://pypi.org/pypi/blobconverter/json)

### depthai-model-zoo (legacy)

**library** · by Luxonis · memory need unknown · runs on npu · licence: MIT · released 2021 · superseded

- **What it does:** Older open collection of OAK models and datasets; repo now flagged deprecated in favour of the new zoo.
- **Good at:** Historical reference with blobconverter.
- **Weak at:** Deprecated.
- **Links:** [Repo](https://github.com/luxonis/depthai-model-zoo)
- **Popularity:** 44 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/luxonis/depthai-model-zoo/pull/20) · [2](https://github.com/luxonis/depthai-model-zoo/issues/26)

### Edge TPU Python API (deprecated)

**library** · by Google · memory need unknown · runs on cpu, npu · licence: unknown · released unknown · superseded

- **What it does:** Older Python API for Edge TPU inference, now documented by Coral as deprecated and succeeded by PyCoral.
- **Good at:** Still appears in older Coral example code.
- **Weak at:** Coral announced in November 2020 that it would release no further updates to this library; use PyCoral for new work.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://coral.ai/news/updates-11-2020)

### Google Coral Edge TPU models (google-coral/test_data)

**library** · by Google · memory need unknown · runs on npu · licence: Apache-2.0 · released 2019 · stale

- **What it does:** TFLite and Edge-TPU-compiled EfficientDet-Lite, EfficientNet-EdgeTPU, DeepLab v3, MobileNet, Inception and PoseNet files used with the Coral runtime.
- **Good at:** Cheap USB and PCIe INT8 detection for NVRs.
- **Weak at:** Repository archived read-only on 2026-04-19; INT8 TFLite only.
- **Links:** [Repo](https://github.com/google-coral/test_data)
- **Popularity:** 57 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/google-coral/test_data/issues/1) · [2](https://github.com/google-coral/test_data/pull/3) · [3](https://github.com/google-coral/test_data/issues/4)

### tflite-runtime

**library** · by TensorFlow (Google) · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2023-10 · stale

- **What it does:** Minimal TensorFlow Lite interpreter package for Python, used by Coral and Frigate setups that load TensorFlow Lite models.
- **Good at:** Small install footprint for running TensorFlow Lite models on Linux.
- **Weak at:** Last released in late 2023; third-party guides describe it as deprecated and point to Google's LiteRT packages, which Coral's own docs do not fully confirm.
- **What people say:** One thread reports that pip could not find tflite-runtime 2.11.0 on Ubuntu with Python 3.10, and asks why the latest version is not found.
- **Links:** [Home](https://www.tensorflow.org/lite/)
- **Discussion:** [1](https://stackoverflow.com/questions/74968761)

## Where to watch

- Luxonis docs
- google-coral GitHub
- Frigate docs
- <https://models.luxonis.com/>
- <https://docs.luxonis.com/software/ai-inference/>
- <https://pypi.org/pypi/depthai/json>
- <https://coral.ai/software/>
- <https://docs.frigate.video/configuration/object_detectors/>
