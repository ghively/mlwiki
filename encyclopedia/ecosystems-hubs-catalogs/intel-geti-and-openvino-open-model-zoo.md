# Intel Geti and OpenVINO Open Model Zoo

*Family: [Ecosystems, hubs & catalogs](README.md) · 15 entries · maturity: moving-fast · researched 2026-12-02*

Intel's open-source stack for computer-vision and generative models on Intel CPUs, GPUs and NPUs: the Geti platform and getitune library to train custom vision models, the OpenVINO runtime to run them, and the older Open Model Zoo of pretrained detectors and recognisers.

**Uses:** training a custom detector or segmenter from a few hundred labelled images and exporting to OpenVINO; retail, traffic and safety cameras on Intel CPUs and iGPUs; factory anomaly detection from only good samples; running small LLMs, Whisper, TTS and VLMs on Intel laptops and NPUs; int4 and int8 compression of models before deployment

## State of play

Intel's model story has moved. The Open Model Zoo repo is in maintenance mode and its README points users to the OpenVINO Notebooks, though commits still land (October 2026 added a Fun-ASR path to the accuracy checker and a fix landed on 2026-11-27); its 2019-2021 era Intel face, person, vehicle, pose, text and super-resolution nets remain the smallest ready-made models for Intel CPUs. Geti (open-edge-platform/geti, Apache-2.0, app 3.3.1 on 2026-11-30) is now a fully open-source end-to-end vision platform with a Windows MSIX app, Docker image and a Python library called getitune; it ships recipes for modern detectors (RF-DETR, D-FINE, DEIMv2, EdgeCrafter, RT-DETR, YOLOX), segmenters, RTMPose and classifiers, with Ultralytics YOLO available only through an AGPL-3.0 extra. The Geti SDK for v2.x is archived and deprecated. Generative and speech models arrive through OpenVINO GenAI, the OpenVINO/ Hugging Face org of pre-converted int4 and int8 models, and 100-plus notebooks (the 2026.5.0 release added Gemma 4, Qwen3.5, LFM3, PP-OCR-v6, Fun-ASR-Nano and NPU support for several mid-size models). Complaints concentrate on Windows and NPU setup, abrupt deprecations, and Ultralytics licence friction.

## What's still missing

No new Intel-trained pretrained vision models since the zoo went into maintenance; there is no updated face, person or plate detector from Intel, and users are pointed to train their own with Geti or take third-party models. NPU coverage still trails CPU and GPU.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Anomalib](#anomalib) | library | 2 GB | ≤16 GB | cpu, nvidia, npu | Apache-2.0 | active |
| [Geti (open-source computer vision platform)](#geti-open-source-computer-vision-platform) | tool-app | ? | ? | cpu, nvidia, npu | Apache-2.0 (third-party notices include AGPL-3.0 Ultralytics YOLO as an optional extra) | active |
| [getitune (Geti training and optimisation library)](#getitune-geti-training-and-optimisation-library) | library | 2 GB | ≤16 GB | cpu, nvidia, npu | Apache-2.0 (Ultralytics YOLO extra is AGPL-3.0) | active |
| [NNCF, Optimum Intel and Intel AutoRound](#nncf-optimum-intel-and-intel-autoround) | library | ? | ? | cpu, nvidia, npu | Apache-2.0 | active |
| [OpenVINO GenAI](#openvino-genai) | library | ? | ? | cpu, npu | Apache-2.0 | active |
| [OpenVINO model hub on Hugging Face (LLMs, Whisper, Kokoro, rerankers as -ov repos)](#openvino-model-hub-on-hugging-face-llms-whisper-kokoro-rerankers-as--ov-repos) | neural-model | 1 GB | ≤16 GB | cpu, npu | Per upstream (Gemma 4 and Qwen3 Apache-2.0; Whisper MIT; Kokoro Apache-2.0; LFM3 under Liquid licence) | active |
| [OpenVINO Model Server and Model API](#openvino-model-server-and-model-api) | tool-app | ? | ? | cpu, npu | Apache-2.0 | active |
| [OpenVINO Notebooks](#openvino-notebooks) | library | ? | ? | cpu, npu | Apache-2.0 | active |
| [OpenVINO Open Model Zoo (repository, downloader and demos)](#openvino-open-model-zoo-repository-downloader-and-demos) | library | 0.1 GB | ≤16 GB | cpu, npu | Apache-2.0 for the repo; individual model READMEs were not all checked; public models keep their upstream licences | maintained |
| [OpenVINO toolkit (runtime)](#openvino-toolkit-runtime) | library | ? | ? | cpu, npu, browser | Apache-2.0 | active |
| [Geti SDK (v2.x client) and OpenVINO Training Extensions (OTX)](#geti-sdk-v2x-client-and-openvino-training-extensions-otx) | library | ? | ? | cpu | Apache-2.0 | superseded |
| [Intel Labs older Hugging Face models (DPT and ZoeDepth depth, neural-chat, sd-1.5 quantized)](#intel-labs-older-hugging-face-models-dpt-and-zoedepth-depth-neural-chat-sd-15-quantized) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 (DPT, ZoeDepth); CreativeML OpenRAIL-M (sd-1.5 quantized) | superseded |
| [Open Model Zoo face models (face-detection-0200 to 0206, retail-0004, adas-0001, landmarks, re-identification)](#open-model-zoo-face-models-face-detection-0200-to-0206-retail-0004-adas-0001-landmarks-re-identification) | neural-model | 50 MB | ≤16 GB | cpu, npu | Apache-2.0 repo licence (per-model READMEs not individually checked) | stale |
| [Open Model Zoo person, vehicle and re-identification detectors (person-detection-0200 to 0303, person-vehicle-bike-detection-2000 to 2004, vehicle-license-plate-detection-barrier-0106, person-reidentification-retail)](#open-model-zoo-person-vehicle-and-re-identification-detectors-person-detection-0200-to-0303-person-vehicle-bike-detection-2000-to-2004-vehicle-license-plate-detection-barrier-0106-person-reidentification-retail) | neural-model | 0.1 GB | ≤16 GB | cpu, npu | Apache-2.0 repo licence (per-model READMEs not individually checked) | stale |
| [Open Model Zoo pose, gaze, text and super-resolution models (human-pose-estimation-0001 to 0007, gaze-estimation-adas-0002, text-detection-0003/0004, single-image-super-resolution-1032/1033, text-image-super-resolution-0001, instance-segmentation-security)](#open-model-zoo-pose-gaze-text-and-super-resolution-models-human-pose-estimation-0001-to-0007-gaze-estimation-adas-0002-text-detection-00030004-single-image-super-resolution-10321033-text-image-super-resolution-0001-instance-segmentation-security) | neural-model | 0.1 GB | ≤16 GB | cpu, npu | Apache-2.0 repo licence (per-model READMEs not individually checked) | stale |

## Entries

### Anomalib

**library** · by Intel (open-edge-platform) · n/a (PatchCore, PaDiM, STFPM, EfficientAD, FastFlow, WinCLIP and others) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, npu · licence: Apache-2.0 · released 2022 · active

- **What it does:** Library of unsupervised anomaly-detection and localisation algorithms for visual inspection that need only normal images, with experiment management and OpenVINO export; release 2.8.0 on 2026-11-30.
- **Good at:** Factory defect detection where defects are rare; one API across many published methods; Intel XPU training works.
- **Weak at:** Exported ONNX or OpenVINO predictions can differ from engine predictions; v2 had a FIPS self-test failure on locked-down machines via cv2; CLI sub-command and padding bugs in older versions.
- **What people say:** A user asked why Padim predictions from an exported ONNX model differ from engine.predict, and the issue was closed as stale without a fix. A user who must run on FIPS-enabled devices reported the v2 package fails with a fatal FIPS self-test failure that was still open with cv2 still blamed.
- **Links:** [Repo](https://github.com/open-edge-platform/anomalib)
- **Discussion:** [1](https://github.com/open-edge-platform/anomalib/issues/2944) · [2](https://github.com/open-edge-platform/anomalib/issues/2613)
- **Popularity:** 6,449 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/open-edge-platform/anomalib/pull/1226) · [2](https://github.com/open-edge-platform/anomalib/pull/3263) · [3](https://github.com/open-edge-platform/anomalib/pull/2629) · [4](https://github.com/open-edge-platform/anomalib/pull/1686)

### Geti (open-source computer vision platform)

**tool-app** · by Intel (open-edge-platform) · memory need unknown · runs on cpu, nvidia, npu · licence: Apache-2.0 (third-party notices include AGPL-3.0 Ultralytics YOLO as an optional extra) · released 2022 · active

- **What it does:** No-code application (Windows MSIX, Docker or script install) that covers annotation, fine-tuning, optimisation and inference for detection, classification and segmentation with more than 1,600 model variants, optimised by OpenVINO and also running on CUDA.
- **Good at:** Small-team vision projects: label, train and export an OpenVINO model without writing training code; app release 3.3.1 on 2026-11-30.
- **Weak at:** Memory and disk needs are not stated plainly on the readme; Windows CUDA YOLO export hung in one user's report; the 2.x-era SDK was deprecated.
- **What people say:** A user reported that ONNX FP16 export of a YOLO26n-seg model hung indefinitely in Geti 3.3.0 on Windows CUDA and the trained model disappeared after about an hour. Other threads ask to fine-tune trained models and improve DINOv2 classification.
- **Links:** [Repo](https://github.com/open-edge-platform/geti) · [Home](https://docs.geti.intel.com/)
- **Discussion:** [1](https://github.com/open-edge-platform/geti/issues/7874) · [2](https://github.com/open-edge-platform/geti/issues/4288) · [3](https://github.com/open-edge-platform/geti/issues/601)
- **Popularity:** 1,384 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Geti™ enables users to start building deep-learning computer vision models with as few as 10-20 images and take them to production in one environment - annotate, train, optimize, run inference, and improve accuracy in a rapid train-predict-annotate loop.” [source](https://github.com/open-edge-platform/geti)
- **Discussions that name it:** [1](https://github.com/open-edge-platform/geti/pull/1390) · [2](https://github.com/open-edge-platform/geti/pull/2598)

### getitune (Geti training and optimisation library)

**library** · by Intel (open-edge-platform) · 0.3M to 300M (varies by recipe) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, npu · licence: Apache-2.0 (Ultralytics YOLO extra is AGPL-3.0) · released unknown · active

- **What it does:** Python library on PyPI with recipe YAMLs for detection (RF-DETR, D-FINE, DEIM and DEIMv2, EdgeCrafter, RT-DETR, YOLOX, ATSS, SSD), instance segmentation (Mask2Former, EoMT, MaskRCNN, RTMDet-Inst, RF-DETR-seg), semantic segmentation (SegNeXt, LiteHRNet, SegFormer-b0, DINOv2), keypoints (RTMPose-tiny) and classification (MobileNet, EfficientNet, ConvNeXtV2, DINOv3); trains then exports to OpenVINO with INT8 optimisation.
- **Good at:** One code path from dataset to INT8 OpenVINO model; training on Intel XPU, CUDA or CPU.
- **Weak at:** Intel-first documentation; Ultralytics models are intentionally not installed by default because of the AGPL licence.
- **What people say:** Maintainers added Ultralytics YOLO26 and YOLO12 as opt-in recipes, and a Windows CUDA user hit an ONNX export hang with them, which illustrates the friction of mixing AGPL models into an Apache stack.
- **Links:** [Repo](https://github.com/open-edge-platform/geti) · [Home](https://docs.geti.intel.com/docs/user-guide/library/get-started/intro)
- **Discussion:** [1](https://github.com/open-edge-platform/geti/issues/7874)
- **Popularity:** 1,384 GitHub stars · licence on record: Apache-2.0

### NNCF, Optimum Intel and Intel AutoRound

**library** · by Intel and Hugging Face · memory need unknown · runs on cpu, nvidia, npu · licence: Apache-2.0 · released 2020 · active

- **What it does:** NNCF compresses models for OpenVINO (3-bit weight compression and quantization-aware distillation in preview), Optimum Intel converts Hugging Face models, and Intel AutoRound produces int4 checkpoints published under the Intel/ HF org (Qwen3.5, Qwen3.6, Gemma 4).
- **Good at:** Accuracy-preserving int4 and int8 for CPUs, GPUs and NPUs; AutoRound is also used outside Intel hardware.
- **Weak at:** NNCF 3.0 removed TensorFlow and several experimental methods.
- **Research note (no link, unverified):** No forum threads found; adoption is visible in AutoRound repos on Hugging Face with tens of thousands of downloads.
- **Links:** [Hugging Face](https://huggingface.co/Intel) · [Repo](https://github.com/openvinotoolkit/nncf)
- **Popularity:** 1,224 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/openvinotoolkit/nncf/pull/2197) · [2](https://github.com/openvinotoolkit/nncf/pull/542) · [3](https://github.com/openvinotoolkit/nncf/pull/682) · [4](https://github.com/openvinotoolkit/nncf/pull/2117)

### OpenVINO GenAI

**library** · by Intel · memory need unknown · runs on cpu, npu · licence: Apache-2.0 · released 2024 · active

- **What it does:** C++ and Python API for text, vision-language, speech, image-generation and TTS pipelines on OpenVINO, with speculative decoding (MTP, DFlash), prefix caching, LoRA adapters and audio input for Gemma 4.
- **Good at:** Running int4 LLMs and Whisper on Intel CPUs, iGPUs and NPUs with a short API.
- **Weak at:** Frequent API removals (start_chat, static Whisper pipeline); NPU model coverage trails CPU and GPU.
- **What people say:** The long list of 'Good First Issue' threads (such as verifying individual LLMs) shows Intel is crowdsourcing model coverage.
- **Links:** [Repo](https://github.com/openvinotoolkit/openvino.genai)
- **Discussion:** [1](https://github.com/openvinotoolkit/openvino.genai/issues/268) · [2](https://github.com/openvinotoolkit/openvino.genai/issues/3805)
- **Popularity:** 635 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “OpenVINO™ GenAI is a library of the most popular Generative AI model pipelines, optimized execution methods, and samples that run on top of highly performant OpenVINO Runtime.” [source](https://github.com/openvinotoolkit/openvino.genai)

### OpenVINO model hub on Hugging Face (LLMs, Whisper, Kokoro, rerankers as -ov repos)

**neural-model** · by Intel (OpenVINO org) · 0.1B to 35B (many under 9B) params · needs about 1 GB of memory (estimate) · runs on cpu, npu · licence: Per upstream (Gemma 4 and Qwen3 Apache-2.0; Whisper MIT; Kokoro Apache-2.0; LFM3 under Liquid licence) · released 2024 · active

- **What it does:** Pre-converted int4, int8 and fp16 OpenVINO IR versions of Gemma 4 E4B (int8 is the org's most-downloaded), Qwen3 and Qwen3.5, Phi-4-mini, LFM3, Whisper tiny to large-v3-turbo, distil-whisper, Kokoro-82M, Qwen3 Embedding and Qwen3 Reranker.
- **Good at:** Skip-the-conversion downloads that work directly with OpenVINO GenAI or Optimum Intel; a quick way to get a small private assistant onto an Intel laptop.
- **Weak at:** Some entries are old (2024) or mirrors of larger models than 16 GB (27B and 35B MoE variants listed too); only Intel runtimes read them.
- **Research note (no link, unverified):** Gemma-4-E4B-it int8 has about 45k downloads, far above other repos in the org, so that is what people actually pull.
- **Links:** [Hugging Face](https://huggingface.co/OpenVINO/gemma-4-E4B-it-int8-ov) · [Home](https://huggingface.co/OpenVINO)
- **Family** (as declared on Hugging Face): quantized from [Gemma 4 (E2B, E4B, 12B, 26B-A4B)](../agents-safety/tool-function-calling-small-llms.md#gemma-4-e2b-e4b-12b-26b-a4b)
- **Popularity:** 5 Hugging Face likes · 44,572 recent downloads · licence on record: apache-2.0

### OpenVINO Model Server and Model API

**tool-app** · by Intel · memory need unknown · runs on cpu, npu · licence: Apache-2.0 · released unknown · active

- **What it does:** OVMS serves OpenVINO models over KServe and OpenAI-style APIs (now with audio and video input for VLMs); Model API is a small Python wrapper that runs Geti and anomaly models with simple code.
- **Good at:** Running a local OpenAI-compatible endpoint on Intel hardware.
- **Weak at:** TensorFlow Serving API and stateful Kaldi support were dropped in 2026.3; Kubernetes operator deprecated for KServe.
- **Research note (no link, unverified):** No community threads found.
- **Links:** [Repo](https://github.com/openvinotoolkit/model_server)
- **Popularity:** 974 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “OpenVINO Model Server (OVMS) is a production-grade, C++ inference server that exposes ML models over standard network APIs.” [source](https://github.com/openvinotoolkit/model_server)
- **Discussions that name it:** [1](https://github.com/openvinotoolkit/model_server/pull/320)

### OpenVINO Notebooks

**library** · by Intel · n/a (100-plus examples) params · memory need unknown · runs on cpu, npu · licence: Apache-2.0 · released unknown · active

- **What it does:** Jupyter tutorials that now function as the de facto model catalogue: Gemma 4, Granite 4.0, LFM3, MiniCPM-V and OCR, Kokoro and CosyVoice TTS, Laya decision models, Whisper, SAM, Depth Anything, Florence-2, PaddleOCR-style PP-OCR-v6, FLUX.2 and LTX video.
- **Good at:** Each notebook is a runnable conversion recipe, so it shows which new models have working OpenVINO paths.
- **Weak at:** Notebooks break when dependencies move; NPU notebooks need the right Windows driver.
- **What people say:** Recurring issues: hello-npu error, text-to-speech notebook not working, and low fps on many-core machines.
- **Links:** [Repo](https://github.com/openvinotoolkit/openvino_notebooks)
- **Discussion:** [1](https://github.com/openvinotoolkit/openvino_notebooks/issues/2167) · [2](https://github.com/openvinotoolkit/openvino_notebooks/issues/3278)
- **Popularity:** 3,258 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/openvinotoolkit/openvino_notebooks/pull/606) · [2](https://github.com/openvinotoolkit/openvino_notebooks/pull/676)

### OpenVINO Open Model Zoo (repository, downloader and demos)

**library** · by Intel · n/a (hundreds of small models) params · needs about 0.1 GB of memory (estimate) · runs on cpu, npu · licence: Apache-2.0 for the repo; individual model READMEs were not all checked; public models keep their upstream licences · released 2019 · maintained

- **What it does:** Collection of Intel pre-trained models and links to public ones, plus a Model Downloader, an Accuracy Checker and C++ and Python demos. The README says it is in maintenance mode as a source of models and points to the OpenVINO Notebooks.
- **Good at:** Smallest ready-made face, person, vehicle, plate, pose and text models for Intel CPUs; the Accuracy Checker is still extended for new models.
- **Weak at:** Old architectures (many are 2019 era); not the place for new models; some demos break on current OpenVINO, and Myriad (NCS2) support is gone.
- **What people say:** Issues are mainly build and demo breakages, for example a Raspberry Pi 64-bit plus NCS2 user who could not load the Myriad plugin. The repo still got a Fun-ASR accuracy-checker commit in October 2026, so it is not abandoned.
- **Links:** [Repo](https://github.com/openvinotoolkit/open_model_zoo) · [Home](https://docs.openvino.ai)
- **Discussion:** [1](https://github.com/openvinotoolkit/open_model_zoo/issues/3703)
- **Popularity:** 4,446 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/openvinotoolkit/open_model_zoo/pull/1639) · [2](https://github.com/openvinotoolkit/open_model_zoo/pull/639)

### OpenVINO toolkit (runtime)

**library** · by Intel · memory need unknown · runs on cpu, npu, browser · licence: Apache-2.0 · released 2018 · active

- **What it does:** Inference runtime and converters for PyTorch, ONNX, TensorFlow and GGUF models on Intel CPUs, integrated and discrete GPUs and NPUs; version 2026.5.0 shipped 2026-11-30.
- **Good at:** Good CPU and iGPU performance on ordinary laptops without a discrete GPU; a developer on an Intel 258V laptop says OpenVINO has come a very long way; used to embed the entire HN archive on an iGPU with EmbeddingGemma 2.
- **Weak at:** NPU setup and driver errors on Windows; frequent removal of deprecated APIs (the runtime namespace, TF Serving, Python 3.10 support); ARM and Raspberry Pi builds historically difficult.
- **What people say:** Users report that the hello-npu notebook fails at compile_model(NPU) until a workaround is applied. Raspberry Pi users found the old CMake build route and the Myriad plugin gone by 2023.
- **Links:** [Repo](https://github.com/openvinotoolkit/openvino) · [Home](https://docs.openvino.ai)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49926773) · [2](https://news.ycombinator.com/item?id=50290767) · [3](https://github.com/openvinotoolkit/openvino_notebooks/issues/2167)
- **Popularity:** 13,637 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Open-source software toolkit for optimizing and deploying deep learning models.” [source](https://github.com/openvinotoolkit/openvino)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43069541) · [2](https://news.ycombinator.com/item?id=43076931) · [3](https://news.ycombinator.com/item?id=32642730)

### Geti SDK (v2.x client) and OpenVINO Training Extensions (OTX)

**library** · by Intel · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2022 · superseded

- **What it does:** The Python SDK for the older Geti 2.x server is archived and marked deprecated; the OTX training_extensions repo now redirects into the Geti repo and became getitune.
- **Good at:** Reference for how to drive a Geti 2.x server from scripts.
- **Weak at:** Archived since mid-2026; only works with Geti v2.x.
- **Research note (no link, unverified):** No new discussion; the archive notice is the news.
- **Links:** [Repo](https://github.com/open-edge-platform/geti-sdk)
- **Popularity:** 124 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/open-edge-platform/geti-sdk/pull/243)

### Intel Labs older Hugging Face models (DPT and ZoeDepth depth, neural-chat, sd-1.5 quantized)

**neural-model** · by Intel · 0.1B to 7B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 (DPT, ZoeDepth); CreativeML OpenRAIL-M (sd-1.5 quantized) · released 2022 · superseded

- **What it does:** Intel Labs depth estimators (DPT-hybrid-MiDaS, DPT-large, ZoeDepth) and a 7B neural-chat model; the DPT family still pulls tens of thousands of downloads.
- **Good at:** DPT-hybrid-MiDaS is the stock Hugging Face monocular-depth example.
- **Weak at:** Succeeded by Depth Anything V2 and V3; neural-chat-7b is from 2023.
- **Research note (no link, unverified):** DPT-hybrid-midas has 110 likes and 88k downloads, so it is still the reference many tutorials load.
- **Links:** [Hugging Face](https://huggingface.co/Intel/dpt-hybrid-midas)
- **Popularity:** 110 Hugging Face likes · 88,734 recent downloads · licence on record: apache-2.0

### Open Model Zoo face models (face-detection-0200 to 0206, retail-0004, adas-0001, landmarks, re-identification)

**neural-model** · by Intel · 0.2M to 70M (0206 is the large one) params · needs about 50 MB of memory (estimate) · runs on cpu, npu · licence: Apache-2.0 repo licence (per-model READMEs not individually checked) · released unknown · stale

- **What it does:** Family of face detectors from sub-1 GFLOP nets (0200 to 0205) to a large 0206, plus 35- and 98-point landmark models, face re-identification and head-pose, age-gender and emotion recognisers.
- **Good at:** Real-time face finding on CPU-only cameras with tiny models that run on an old laptop.
- **Weak at:** Old training data and low accuracy compared with modern detectors; emotion and age-gender classifiers have fairness concerns; no active development.
- **What people say:** Appears in OpenVINO tutorials and legacy interactive-face-detection demos; community questions today are about getting the old demos to build.
- **Links:** [Repo](https://github.com/openvinotoolkit/open_model_zoo/tree/master/models/intel) · [Home](https://docs.openvino.ai)
- **Discussion:** [1](https://github.com/openvinotoolkit/open_model_zoo/issues/3703)
- **Popularity:** 4,446 GitHub stars · licence on record: Apache-2.0

### Open Model Zoo person, vehicle and re-identification detectors (person-detection-0200 to 0303, person-vehicle-bike-detection-2000 to 2004, vehicle-license-plate-detection-barrier-0106, person-reidentification-retail)

**neural-model** · by Intel · 0.2M to 70M params · needs about 0.1 GB of memory (estimate) · runs on cpu, npu · licence: Apache-2.0 repo licence (per-model READMEs not individually checked) · released unknown · stale

- **What it does:** Ready-made detectors for people, vehicles, bikes and plates in retail, ADAS and crossroad scenes, plus appearance embedding nets for tracking people across cameras.
- **Good at:** Lightweight multi-class counting and tracking pipelines on CPU.
- **Weak at:** Trained on specific camera views; modern YOLO, RT-DETR and RF-DETR models trained with Geti are more accurate.
- **What people say:** Geti users now ask to fine-tune a trained model and to add MobileNetV4 backbones for small-dataset performance, showing the community expects newer models than the zoo ships.
- **Links:** [Repo](https://github.com/openvinotoolkit/open_model_zoo/tree/master/models/intel)
- **Discussion:** [1](https://github.com/open-edge-platform/geti/issues/4289)
- **Popularity:** 4,446 GitHub stars · licence on record: Apache-2.0

### Open Model Zoo pose, gaze, text and super-resolution models (human-pose-estimation-0001 to 0007, gaze-estimation-adas-0002, text-detection-0003/0004, single-image-super-resolution-1032/1033, text-image-super-resolution-0001, instance-segmentation-security)

**neural-model** · by Intel · 0.003M to 100M params · needs about 0.1 GB of memory (estimate) · runs on cpu, npu · licence: Apache-2.0 repo licence (per-model READMEs not individually checked) · released unknown · stale

- **What it does:** Compact networks for body pose, gaze direction, scene text detection and recognition, road and instance segmentation, and single-image upscaling (including a text-image super-resolution net of about 3K parameters).
- **Good at:** CPU-only prototypes where a few MB of model is a requirement.
- **Weak at:** Dated architectures; text recognition limited to older Latin and Chinese models.
- **Research note (no link, unverified):** No active community discussion found; the OpenVINO Notebooks now steer new users toward PP-OCR-v6, Florence-2 and RTMPose instead.
- **Links:** [Repo](https://github.com/openvinotoolkit/open_model_zoo/tree/master/models/intel)
- **Popularity:** 4,446 GitHub stars · licence on record: Apache-2.0

## Where to watch

- github.com/open-edge-platform/geti releases (app and getitune)
- github.com/openvinotoolkit/openvino release notes (2026.5.0)
- github.com/openvinotoolkit/openvino_notebooks (new model recipes)
- huggingface.co/OpenVINO and huggingface.co/Intel
- github.com/open-edge-platform/anomalib
- docs.geti.intel.com
