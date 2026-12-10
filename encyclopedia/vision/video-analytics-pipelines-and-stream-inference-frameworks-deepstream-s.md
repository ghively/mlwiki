# Video analytics pipelines and stream inference frameworks (DeepStream, Savant, GStreamer, Roboflow Inference)

*Family: [Vision](README.md) · 9 entries · maturity: mature · researched 2026-12-10*

Runs a chain of video decoding, neural inference, tracking and analytics stages over camera streams on one machine, usually as a GStreamer or similar graph.

**Uses:** running several detectors and a tracker over a set of RTSP camera feeds on one GPU; counting people or vehicles crossing zones in a live video stream; reading licence plates or attributes from detected crops on an edge box; decoding and inferring on Intel CPUs or NPUs for a low-power kiosk; re-encoding or restreaming processed video while running analytics

## State of play

Pipeline frameworks for streaming video are well established. NVIDIA DeepStream is built on GStreamer and is the usual choice on NVIDIA GPUs and Jetson boards; its documentation now describes parts of the SDK as open source since version 9.2, while the binary libraries stay proprietary. Savant is an open-source Python and YAML layer that runs on top of DeepStream. Intel's DL Streamer adds OpenVINO inference elements to GStreamer under an MIT licence. Roboflow Inference is a server for running vision models, with an Apache-2.0 core. Ingest and restreaming tools such as MediaMTX and go2rtc sit in front of these pipelines to handle camera protocols. Most local deployments combine one of the GStreamer-based frameworks with a separate ingest server.

## What's still missing

Vendor SDKs tie performance to one hardware family, and the best-performing path on NVIDIA hardware depends on proprietary binaries. Model licences are a separate trap: several detector families that ship in these frameworks carry AGPL-3.0 or other restrictive terms, and Roboflow's own docs say commercial self-hosting of some models needs a separate licence. Cross-vendor pipelines that run the same graph on NVIDIA, Intel and AMD are still uncommon.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Frigate NVR](#frigate-nvr) | tool-app | ? | ? | cpu, nvidia | MIT (the name and logo are trademarks) | active |
| [go2rtc](#go2rtc) | tool-app | ? | ? | cpu | MIT (per the project's Go package listing) | active |
| [GStreamer](#gstreamer) | library | ? | ? | cpu, nvidia, amd, apple | LGPL | active |
| [Intel DL Streamer (Deep Learning Streamer)](#intel-dl-streamer-deep-learning-streamer) | library | ? | ? | cpu, npu | MIT | active |
| [MediaMTX](#mediamtx) | tool-app | ? | ? | cpu | unknown (licence text not confirmed) | active |
| [NVIDIA DeepStream SDK](#nvidia-deepstream-sdk) | tool-app | ? | ? | nvidia | NVIDIA proprietary for the binary libraries; some components open source from DeepStream 9.2 (see the monorepo FAQ) | active |
| [Roboflow Inference](#roboflow-inference) | tool-app | ? | ? | cpu, nvidia | Apache-2.0 for the core; enterprise code is under a separate licence; model licences vary (some AGPL-3.0) | active |
| [Savant](#savant) | library | ? | ? | nvidia | open source (licence text not confirmed from the project's own files) | active |
| [supervision](#supervision) | library | ? | ? | cpu, nvidia, apple | MIT | active |

## Entries

### Frigate NVR

**tool-app** · by Frigate, Inc. · memory need unknown · runs on cpu, nvidia · licence: MIT (the name and logo are trademarks) · released unknown · active

- **What it does:** A network video recorder that runs object detection on camera streams, using CPU, Coral, OpenVINO or NVIDIA detectors.
- **Good at:** Turning a set of IP cameras into a recorder with event detection, using a chosen detector backend.
- **Weak at:** Detector choice limits the models; only one detector family can be used for object detection at a time.
- **What people say:** Commenters use Frigate for home camera object detection on a range of hardware. One says Docker on macOS keeps Frigate from reaching the Apple Neural Engine and GPU, leaving CPU use high. Another uses an older Coral TPU, which they call more efficient but less flexible than a GPU, and a third says Frigate can share an Intel Arc GPU with other workloads.
- **Links:** [Home](https://frigate.video/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48357319) · [2](https://news.ycombinator.com/item?id=47621084) · [3](https://news.ycombinator.com/item?id=48587925)

### go2rtc

**tool-app** · by AlexxIT · memory need unknown · runs on cpu · licence: MIT (per the project's Go package listing) · released unknown · active

- **What it does:** A single-binary stream hub that converts and restreams camera feeds over RTSP, WebRTC, HLS and MP4, with FFmpeg for codec conversion.
- **Good at:** Small footprint and many protocols in one binary, which suits an ingest step before inference.
- **Weak at:** Does not run neural inference. Transcoding through FFmpeg adds CPU load.
- **What people say:** Commenters use go2rtc to ingest a single RTSP camera stream and share it with several applications, often alongside Frigate. Another suggests it as a proxy for cameras.
- **Links:** [Repo](https://github.com/AlexxIT/go2rtc) · [Home](https://go2rtc.org/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49519037) · [2](https://news.ycombinator.com/item?id=49528067)

### GStreamer

**library** · by GStreamer project · memory need unknown · runs on cpu, nvidia, amd, apple · licence: LGPL · released unknown · active

- **What it does:** The general-purpose multimedia graph framework that DeepStream, DL Streamer and many other analytics pipelines are built on.
- **Good at:** Wide codec and hardware-acceleration support across Linux, Windows, macOS and mobile, and bindings for Python and other languages.
- **Weak at:** Pipelines are verbose to write by hand, and debugging negotiation errors takes practice.
- **What people say:** One commenter says GStreamer's API is sane and far easier to extend than alternatives, and that it can wrap either FFmpeg or libav. Another says its FFmpeg plugin has been hard to build against both libraries.
- **Links:** [Home](https://gstreamer.freedesktop.org/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=9984944) · [2](https://news.ycombinator.com/item?id=9948614)

### Intel DL Streamer (Deep Learning Streamer)

**library** · by Intel (Open Edge Platform) · memory need unknown · runs on cpu, npu · licence: MIT · released unknown · active

- **What it does:** A GStreamer plugin set that runs OpenVINO inference inside media pipelines on Intel CPUs, GPUs and NPUs.
- **Good at:** Adds detection, classification and vision-language elements to ordinary GStreamer graphs on Intel hardware.
- **Weak at:** Best suited to Intel hardware. Older documentation describes an earlier Inference Engine setup that no longer matches current installs.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/open-edge-platform/dlstreamer) · [Home](https://docs.openedgeplatform.intel.com/2026.1/edge-ai-libraries/dlstreamer/elements/elements.html)

### MediaMTX

**tool-app** · by bluenviron · memory need unknown · runs on cpu · licence: unknown (licence text not confirmed) · released unknown · active

- **What it does:** A media server and proxy that accepts and re-serves RTSP, RTMP, SRT, WebRTC and LL-HLS streams.
- **Good at:** Acting as the ingest and restream layer in front of an analytics pipeline.
- **Weak at:** Does not run analytics. Licence should be checked from the repository before redistribution.
- **What people say:** Commenters use MediaMTX to publish home camera streams over WebRTC with HLS as a fallback, saying it makes offering both easy. One group built Media over QUIC support for it, and another suggests it as a drop-in WHIP/WHEP server.
- **Links:** [Repo](https://github.com/bluenviron/mediamtx) · [Home](https://mediamtx.org/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46368007) · [2](https://news.ycombinator.com/item?id=45005783) · [3](https://news.ycombinator.com/item?id=47923689)

### NVIDIA DeepStream SDK

**tool-app** · by NVIDIA · memory need unknown · runs on nvidia · licence: NVIDIA proprietary for the binary libraries; some components open source from DeepStream 9.2 (see the monorepo FAQ) · released unknown · active

- **What it does:** A GStreamer-based SDK for multi-stream video inference on NVIDIA GPUs and Jetson boards, with reference applications and plugins.
- **Good at:** Many camera streams per GPU, hardware decode and encode, and a large library of sample applications.
- **Weak at:** Works only on NVIDIA hardware. Parts of the stack remain closed binaries, so behaviour cannot be fully inspected.
- **What people say:** Users ask whether NVIDIA DeepStream can run on Windows Server, or whether models trained with it can run inference on Windows. The questions are about Docker and non-Docker options.
- **Links:** [Home](https://docs.nvidia.com/metropolis/deepstream/9.1/index.html)
- **Discussion:** [1](https://stackoverflow.com/questions/63031851) · [2](https://stackoverflow.com/questions/69296455)

### Roboflow Inference

**tool-app** · by Roboflow · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 for the core; enterprise code is under a separate licence; model licences vary (some AGPL-3.0) · released 2023-08 · active

- **What it does:** A self-hosted server and Python package that runs computer-vision models and multi-step workflows behind an HTTP API.
- **Good at:** Turning a trained model into a local endpoint with a workflow layer for detection, tracking and filtering.
- **Weak at:** Model licences differ from the code licence, so each model must be checked before commercial use. Some features need the Enterprise add-on.
- **What people say:** One thread asks how to pass numpy frames, rather than a video path, device id or RTSP stream, as the video_reference of an InferencePipeline.
- **Links:** [Repo](https://github.com/roboflow/inference) · [Home](https://inference.roboflow.com/)
- **Discussion:** [1](https://stackoverflow.com/questions/78155915)
- **Popularity:** 2,506 GitHub stars

### Savant

**library** · by insight-platform · memory need unknown · runs on nvidia · licence: open source (licence text not confirmed from the project's own files) · released unknown · active

- **What it does:** A high-level Python framework that declares DeepStream pipelines in YAML and adds custom Python logic and a client SDK for feeding frames into a running module.
- **Good at:** Describing pipelines declaratively, with Python hooks for custom logic and Docker-based deployment on Jetson or data-centre GPUs.
- **Weak at:** Tied to DeepStream and its version matrix, so upgrades must follow that compatibility table.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/insight-platform/Savant) · [Home](https://sourceforge.net/projects/savant-ai)

### supervision

**library** · by Roboflow · memory need unknown · runs on cpu, nvidia, apple · licence: MIT · released 2023-01 · active

- **What it does:** A model-agnostic Python toolkit for loading detections, drawing annotations, filtering, counting in zones and evaluating results.
- **Good at:** Glueing detector output to tracking, zone counting and annotation without tying to one model family.
- **Weak at:** Utility code only: it does not decode video or run a model by itself.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/roboflow/supervision) · [Home](https://supervision.roboflow.com/latest/)
- **Popularity:** 51,787 GitHub stars · licence on record: MIT

## Where to watch

- <https://docs.nvidia.com/deepstream/9.2/llms.txt>
- <https://docs.nvidia.com/deepstream/text/DS_Monorepo_FAQ.md>
- <https://github.com/insight-platform/Savant>
- <https://github.com/open-edge-platform/dlstreamer>
- <https://inference.roboflow.com/>
- <https://gstreamer.freedesktop.org/>
