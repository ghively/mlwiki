# Qualcomm AI Hub

*Family: [Ecosystems, hubs & catalogs](README.md) · 19 entries · maturity: moving-fast · researched 2026-12-02*

A catalog of open models that Qualcomm has already converted, quantized and tested for Snapdragon and Dragonwing NPUs, plus the Python tooling and hosted Workbench used to compile your own.

**Uses:** phone and Snapdragon X laptop speech, vision and LLM features on the NPU; industrial and robotics cameras on Dragonwing and QCS boards; automotive perception on SA-series chips; benchmarking a model on real Snapdragon hardware before shipping

## State of play

The qualcomm/ai-hub-models repo (BSD-3 code, release 0.68.0 on 2026-12-02) lists about 273 models and 714 device variants across audio, vision, multimodal and generative AI, and every Hugging Face card under the qualcomm org carries the upstream model's own licence rather than BSD. Coverage has swung toward generative models: Qwen3 and Qwen3.5, Gemma 4 E2B and E4B, Llama 3.2, Phi-4-mini, LFM2.5 and LFM3, Granite 4.0 and Qwen3-VL ship as w4a16 bundles, and the older Genie runtime is being replaced by GenieX (QAIRT or llama.cpp backends). Classic edge models are the deepest part of the catalog: YOLO families, MediaPipe ports, Whisper, Real-ESRGAN, depth, segmentation and pose. Compile, quantize, profile and on-device evaluation run through the hosted AI Hub Workbench, so a Qualcomm ID is needed even though the resulting assets run locally. The loudest community complaints are that the model list lags the newest releases, that big LLM bundles can wedge the Hexagon NPU on Snapdragon X, and that some YOLO ports carry AGPL terms.

## What's still missing

Catalog trails upstream by months for LLMs; no embedding or reranker models newer than MiniLM-v2; no open model for Qualcomm's Hexagon on Linux outside IoT boards; no transparent NPU memory pre-check before compile.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Depth and stereo on AI Hub (Depth-Anything-V2, Depth-Anything-V3, MiDaS, CREStereo, StereoNet)](#depth-and-stereo-on-ai-hub-depth-anything-v2-depth-anything-v3-midas-crestereo-stereonet) | neural-model | 0.5 GB | ≤16 GB | phone, npu | Depth-Anything-V3 Apache-2.0; Depth-Anything-V2 card says MIT (upstream larger sizes are non-commercial, so check) | active |
| [GenieX and Genie (Qualcomm LLM runtimes)](#geniex-and-genie-qualcomm-llm-runtimes) | library | ? | ? | npu, phone, cpu | Qualcomm SDK terms (QAIRT); not verified here, check before redistribution | active |
| [Image classification backbones on AI Hub (MobileNet v2 to v4, EfficientNet, ResNet, ConvNeXt, Swin, ViT, RepViT)](#image-classification-backbones-on-ai-hub-mobilenet-v2-to-v4-efficientnet-resnet-convnext-swin-vit-repvit) | neural-model | 0.1 GB | ≤16 GB | phone, npu | per upstream (mostly Apache-2.0, BSD and MIT) | maintained |
| [Image restoration on AI Hub (Real-ESRGAN, QuickSRNet, XLSR, SESR, NAFNet, DnCNN, LaMa, DDColor)](#image-restoration-on-ai-hub-real-esrgan-quicksrnet-xlsr-sesr-nafnet-dncnn-lama-ddcolor) | neural-model | 0.2 GB | ≤16 GB | phone, npu | Real-ESRGAN BSD-3-Clause; others per upstream | active |
| [MediaPipe model ports on AI Hub (face, hand, pose, selfie segmentation)](#mediapipe-model-ports-on-ai-hub-face-hand-pose-selfie-segmentation) | neural-model | 50 MB | ≤16 GB | phone, npu | Apache-2.0 | active |
| [OCR, translation and embeddings on AI Hub (EasyOCR, TrOCR, OpusMT pairs, MiniLM-v2, OpenAI-CLIP, SigLIP2)](#ocr-translation-and-embeddings-on-ai-hub-easyocr-trocr-opusmt-pairs-minilm-v2-openai-clip-siglip2) | neural-model | 0.5 GB | ≤16 GB | phone, npu | EasyOCR Apache-2.0; OpusMT CC-BY-4.0; MiniLM and SigLIP2 Apache-2.0 | active |
| [Pose, face and feature matching on AI Hub (RTMPose, MoveNet, HRNet, LiteHRNet, EyeGaze, SuperPoint, LightGlue)](#pose-face-and-feature-matching-on-ai-hub-rtmpose-movenet-hrnet-litehrnet-eyegaze-superpoint-lightglue) | neural-model | 0.2 GB | ≤16 GB | phone, npu | RTMPose Apache-2.0; others per upstream | active |
| [Qualcomm AI Hub Apps](#qualcomm-ai-hub-apps) | library | ? | ? | phone, npu | BSD-3-Clause | active |
| [Qualcomm AI Hub Models (qai-hub-models)](#qualcomm-ai-hub-models-qai-hub-models) | library | ? | ? | phone, npu, cpu | BSD-3-Clause for the code; each model keeps its upstream licence (Apache-2.0, MIT, CC-BY-4.0, AGPL-3.0, GPL-3.0 and Llama terms all appear) | active |
| [Qualcomm AI Hub Workbench](#qualcomm-ai-hub-workbench) | tool-app | ? | ? | phone, npu | Free hosted service under Qualcomm terms (Qualcomm ID required) | active |
| [Robotics and driving models on AI Hub (GR00T N1.5 and N1.7, Pi0.5, ACT, BEVFusion, BEVFormer, CenterPoint)](#robotics-and-driving-models-on-ai-hub-gr00t-n15-and-n17-pi05-act-bevfusion-bevformer-centerpoint) | neural-model | 6 GB | ≤16 GB | npu, phone | GR00T N1.7 Apache-2.0; others per upstream | active |
| [Segmentation on AI Hub (MobileSAM, EdgeTAM, FastSAM, Mask2Former, DeepLabV3+, FFNet)](#segmentation-on-ai-hub-mobilesam-edgetam-fastsam-mask2former-deeplabv3-ffnet) | neural-model | 0.5 GB | ≤16 GB | phone, npu | MobileSAM and EdgeTAM Apache-2.0; others per upstream | active |
| [Small LLMs on AI Hub (Qwen3, Qwen3.5, Gemma 4 E2B and E4B, Llama 3.2, Phi-4-mini, LFM, Granite 4.0 Micro)](#small-llms-on-ai-hub-qwen3-qwen35-gemma-4-e2b-and-e4b-llama-32-phi-4-mini-lfm-granite-40-micro) | neural-model | 3 GB | ≤16 GB | phone, npu | Qwen3, Gemma 4 and Qwen3-VL Apache-2.0; Phi-4-mini MIT; Llama 3.2 under Llama licence; LFM under Liquid licence | active |
| [Speech recognition beyond Whisper on AI Hub (Parakeet-TDT-0.6B-v3, Qwen3-ASR, Zipformer, FunASR)](#speech-recognition-beyond-whisper-on-ai-hub-parakeet-tdt-06b-v3-qwen3-asr-zipformer-funasr) | neural-model | 1.5 GB | ≤16 GB | phone, npu | Parakeet CC-BY-4.0; Qwen3-ASR Apache-2.0; others per upstream | active |
| [Stable Diffusion v1.5, v2.1 and ControlNet-Canny on AI Hub](#stable-diffusion-v15-v21-and-controlnet-canny-on-ai-hub) | neural-model | 4 GB | ≤16 GB | phone, npu | CreativeML Open RAIL-M | maintained |
| [TTS, VAD and diarization on AI Hub (MeloTTS, PiperTTS, NeuTTS-2E, Silero-VAD, Pyannote)](#tts-vad-and-diarization-on-ai-hub-melotts-pipertts-neutts-2e-silero-vad-pyannote) | neural-model | 0.5 GB | ≤16 GB | phone, npu, cpu | MeloTTS MIT; Piper MIT; NeuTTS-2E Apache-2.0; Silero-VAD MIT; Pyannote bundle MIT | active |
| [Vision-language models on AI Hub (Qwen3-VL 2B to 8B, Qwen2.5-VL-7B, SmolVLM2, Intern3.5-VL, LFM3-VL)](#vision-language-models-on-ai-hub-qwen3-vl-2b-to-8b-qwen25-vl-7b-smolvlm2-intern35-vl-lfm3-vl) | neural-model | 4 GB | ≤16 GB | phone, npu | Qwen3-VL Apache-2.0; others per upstream | active |
| [Whisper family on AI Hub (Tiny to Large-V3-Turbo, quantized and Distil)](#whisper-family-on-ai-hub-tiny-to-large-v3-turbo-quantized-and-distil) | neural-model | 1 GB | ≤16 GB | phone, npu, cpu | Apache-2.0 for Large-V3-Turbo; some cards say 'other' (Whisper-Tiny-En); original Whisper is MIT | active |
| [YOLO and DETR detectors on AI Hub (YOLO26, YOLOv11, v8, YOLOX, YOLO-World, RF-DETR, D-FINE, RTMDet)](#yolo-and-detr-detectors-on-ai-hub-yolo26-yolov11-v8-yolox-yolo-world-rf-detr-d-fine-rtmdet) | neural-model | 0.3 GB | ≤16 GB | phone, npu | Mixed: YOLOv11 and YOLO26 AGPL-3.0, YOLO-World GPL-3.0, RF-DETR Apache-2.0, YOLOX Apache-2.0 | active |

## Entries

### Depth and stereo on AI Hub (Depth-Anything-V2, Depth-Anything-V3, MiDaS, CREStereo, StereoNet)

**neural-model** · by Qualcomm (models by HKU/ByteDance, Intel ISL and others) · 25M to 100M params · needs about 0.5 GB of memory (estimate) · runs on phone, npu · licence: Depth-Anything-V3 Apache-2.0; Depth-Anything-V2 card says MIT (upstream larger sizes are non-commercial, so check) · released 2024-12 · active

- **What it does:** Monocular depth (relative) and stereo depth maps from phone cameras, precompiled for NPU.
- **Good at:** Portrait modes, AR occlusion and robotics obstacle awareness on a phone-class NPU.
- **Weak at:** Relative depth only for monocular models; scale needs calibration.
- **What people say:** One issue evaluates near and far ordering with Depth Anything V2 on Snapdragon, showing people use the port for ranking tasks.
- **Links:** [Hugging Face](https://huggingface.co/qualcomm/Depth-Anything-V2) · [Home](https://aihub.qualcomm.com/models/depth_anything_v2)
- **Discussion:** [1](https://github.com/qualcomm/ai-hub-models/issues/368)
- **Popularity:** 15 Hugging Face likes · 811 recent downloads · licence on record: mit

### GenieX and Genie (Qualcomm LLM runtimes)

**library** · by Qualcomm · memory need unknown · runs on npu, phone, cpu · licence: Qualcomm SDK terms (QAIRT); not verified here, check before redistribution · released unknown · active

- **What it does:** On-device LLM runtimes for Hexagon NPUs. The model cards now say Genie support will be deprecated soon and point to GenieX, which offers a QAIRT backend (precompiled context binaries) and a llama.cpp backend using plain GGUF files.
- **Good at:** The llama.cpp backend gives a universal GGUF fallback while the QAIRT backend targets the NPU for w4a16 models.
- **Weak at:** Multi-part context binaries have to fit the NPU memory budget; new models such as Qwen3.5 and gpt-oss-20b are requested in issues before they are supported.
- **What people say:** Users file requests to add GenieX-QAIRT support for gpt-oss-20b and Gemma 4 E2B, and report QAIRT 2.50 compile errors on Qwen3-0.6B w4a16.
- **Links:** [Hugging Face](https://huggingface.co/qualcomm/Qwen3-4B) · [Home](https://geniex.aihub.qualcomm.com/en/get-started/quickstart)
- **Discussion:** [1](https://github.com/qualcomm/ai-hub-models/issues/375) · [2](https://github.com/qualcomm/ai-hub-models/issues/370)
- **Popularity:** 3 Hugging Face likes · licence on record: apache-2.0

### Image classification backbones on AI Hub (MobileNet v2 to v4, EfficientNet, ResNet, ConvNeXt, Swin, ViT, RepViT)

**neural-model** · by Qualcomm (models from several labs) · 1M to 90M params · needs about 0.1 GB of memory (estimate) · runs on phone, npu · licence: per upstream (mostly Apache-2.0, BSD and MIT) · released 2024-02 · maintained

- **What it does:** About forty ImageNet classifiers precompiled for NPU, used mainly as backbones and for hardware profiling.
- **Good at:** Standard baselines that profile identically across Snapdragon chips.
- **Weak at:** ImageNet-1k labels are rarely what a product needs; newer SigLIP2 and CLIP bundles do more.
- **What people say:** A user who ran FP32 and INT8 variants on Snapdragon 8 Gen 3 reported that latency barely changed and peak memory even went up slightly, a reminder to measure on device rather than assume quantization helps.
- **Links:** [Hugging Face](https://huggingface.co/qualcomm/MNASNet05) · [Home](https://aihub.qualcomm.com/models)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47038969)
- **Popularity:** 698 recent downloads · licence on record: bsd-3-clause

### Image restoration on AI Hub (Real-ESRGAN, QuickSRNet, XLSR, SESR, NAFNet, DnCNN, LaMa, DDColor)

**neural-model** · by Qualcomm (models from several labs) · 0.05M to 17M params · needs about 0.2 GB of memory (estimate) · runs on phone, npu · licence: Real-ESRGAN BSD-3-Clause; others per upstream · released 2024-02 · active

- **What it does:** Super-resolution, deblur, denoise, inpainting and colourisation networks, with extremely small Qualcomm-designed super-resolution nets (QuickSRNet, XLSR, SESR).
- **Good at:** Real-time upscaling and camera cleanup that would otherwise drain CPU; Real-ESRGAN x4plus has more than 140 likes on its card.
- **Weak at:** Small super-resolution nets cannot invent detail like diffusion upscalers; tiles are needed for large images.
- **What people say:** One commenter built a free web photo colorizer on DDColor (optionally paired with GFPGAN) to bring old black-and-white family photos to life, aiming for something fast and open compared with paywalled tools. Another cautions that AI restoration can drift into imagination when much of the image is missing, so users must judge how much the tool is adding and say so.
- **Links:** [Hugging Face](https://huggingface.co/qualcomm/Real-ESRGAN-x4plus) · [Home](https://aihub.qualcomm.com/models/real_esrgan_x4plus)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45149368) · [2](https://news.ycombinator.com/item?id=49025192)
- **Popularity:** 141 Hugging Face likes · 448 recent downloads · licence on record: bsd-3-clause

### MediaPipe model ports on AI Hub (face, hand, pose, selfie segmentation)

**neural-model** · by Qualcomm (models by Google) · n/a (small) params · needs about 50 MB of memory (estimate) · runs on phone, npu · licence: Apache-2.0 · released 2024-02 · active

- **What it does:** Google's BlazeFace, hand, gesture, pose and selfie-segmentation networks recompiled for Hexagon, shipped without the MediaPipe graph framework.
- **Good at:** MediaPipe Pose Estimation is among the most-liked models in the qualcomm org; they are tiny and run fine on NPU.
- **Weak at:** You have to rebuild the MediaPipe tracking logic yourself because only the networks are ported.
- **Research note (no link, unverified):** Likes counts on the Hugging Face cards (115 for Pose, 43 for Hand Detection, 41 for Face Detection) show these are the models people actually open.
- **Links:** [Hugging Face](https://huggingface.co/qualcomm/MediaPipe-Pose-Estimation) · [Home](https://aihub.qualcomm.com/models)
- **Popularity:** 115 Hugging Face likes · 692 recent downloads · licence on record: apache-2.0

### OCR, translation and embeddings on AI Hub (EasyOCR, TrOCR, OpusMT pairs, MiniLM-v2, OpenAI-CLIP, SigLIP2)

**neural-model** · by Qualcomm (models from JaidedAI, Microsoft, Helsinki-NLP, Microsoft, OpenAI, Google) · 20M to 400M params · needs about 0.5 GB of memory (estimate) · runs on phone, npu · licence: EasyOCR Apache-2.0; OpusMT CC-BY-4.0; MiniLM and SigLIP2 Apache-2.0 · released 2025 · active

- **What it does:** Text recognition, 14 OpusMT translation directions between English and German, Spanish, French, Italian, Japanese, Korean and Chinese, sentence embeddings and image-text embedding models, all precompiled for NPU.
- **Good at:** Offline translation and photo search on a phone; EasyOCR is one of the more downloaded models in the org.
- **Weak at:** OpusMT quality trails large LLM translators; fixed language pairs.
- **Research note (no link, unverified):** No dedicated threads found; TrOCR and EasyOCR downloads are among the higher counts in the org.
- **Links:** [Hugging Face](https://huggingface.co/qualcomm/EasyOCR) · [Home](https://aihub.qualcomm.com/models/easyocr)
- **Popularity:** 42 Hugging Face likes · 321 recent downloads · licence on record: apache-2.0

### Pose, face and feature matching on AI Hub (RTMPose, MoveNet, HRNet, LiteHRNet, EyeGaze, SuperPoint, LightGlue)

**neural-model** · by Qualcomm (models from several labs) · 1M to 70M params · needs about 0.2 GB of memory (estimate) · runs on phone, npu · licence: RTMPose Apache-2.0; others per upstream · released 2024 · active

- **What it does:** Body, face and head pose, gaze estimation, face and plate detection, and local feature extraction and matching for SLAM or AR.
- **Good at:** Covers the full vision pipeline for fitness, driver monitoring and AR from one source.
- **Weak at:** Per-model licences and training data restrictions vary and some are research-only upstream.
- **Research note (no link, unverified):** No notable community threads found.
- **Links:** [Hugging Face](https://huggingface.co/qualcomm/RTMPose-Body2d) · [Home](https://aihub.qualcomm.com/models)
- **Popularity:** 11 Hugging Face likes · 28 recent downloads · licence on record: apache-2.0

### Qualcomm AI Hub Apps

**library** · by Qualcomm · memory need unknown · runs on phone, npu · licence: BSD-3-Clause · released 2024-02 · active

- **What it does:** Native sample apps and tutorials (for example LLM on Genie) that run catalog models with their pre- and post-processing on device.
- **Good at:** Copy-ready pipelines for camera, speech and LLM use on Snapdragon.
- **Weak at:** Samples are reference quality; the Genie tutorial is marked for deprecation in favour of GenieX.
- **Research note (no link, unverified):** No notable community threads beyond issues filed against the main models repo.
- **Links:** [Repo](https://github.com/qualcomm/ai-hub-apps)
- **Popularity:** 487 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/qualcomm/ai-hub-apps/issues/34) · [2](https://github.com/qualcomm/ai-hub-apps/issues/31) · [3](https://github.com/qualcomm/ai-hub-apps/issues/24) · [4](https://github.com/qualcomm/ai-hub-apps/issues/120) · [5](https://github.com/qualcomm/ai-hub-apps/issues/58)

### Qualcomm AI Hub Models (qai-hub-models)

**library** · by Qualcomm · n/a (about 273 models, 714 variants) params · memory need unknown · runs on phone, npu, cpu · licence: BSD-3-Clause for the code; each model keeps its upstream licence (Apache-2.0, MIT, CC-BY-4.0, AGPL-3.0, GPL-3.0 and Llama terms all appear) · released 2024-02 · active

- **What it does:** Python package and CLI that browses the catalog, downloads precompiled assets (LiteRT, ONNX, QNN context binaries, Genie bundles) and exports, quantizes and evaluates models for Snapdragon, Dragonwing and automotive chips.
- **Good at:** Getting a recognisable open model onto a Snapdragon NPU without writing QNN code; asset downloads are per-chipset and per-precision.
- **Weak at:** Custom export needs a hosted Workbench account; Windows on Arm needs an x64 Python for the full package; catalog trails upstream releases.
- **What people say:** At launch Hacker News readers asked why Whisper-base was actually the tiny-en checkpoint, and a Qualcomm engineer promised a fix. A 2026 issue complains that all current models look a year old compared with Gemma 4 and Qwen, and Qualcomm replied that the list is driven by customer requests.
- **Links:** [Hugging Face](https://huggingface.co/qualcomm) · [Repo](https://github.com/qualcomm/ai-hub-models) · [Home](https://aihub.qualcomm.com/models)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39537995) · [2](https://github.com/qualcomm/ai-hub-models/issues/299) · [3](https://github.com/qualcomm/ai-hub-models/issues/221)
- **Popularity:** 1,280 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=39539393) · [2](https://github.com/qualcomm/ai-hub-models/issues/164) · [3](https://github.com/qualcomm/ai-hub-models/issues/62)

### Qualcomm AI Hub Workbench

**tool-app** · by Qualcomm · memory need unknown · runs on phone, npu · licence: Free hosted service under Qualcomm terms (Qualcomm ID required) · released 2024-02 · active

- **What it does:** Cloud service that quantizes, compiles, profiles and runs inference on real hosted Snapdragon devices for models you upload; outputs are files you deploy locally.
- **Good at:** Seeing how a model behaves on a specific phone or laptop chip without owning one, and bringing your own PyTorch or ONNX model (BYOM).
- **Weak at:** The compile step is cloud-only and account-gated; very large uploads (a 30 GB checkpoint) are an open question for users; compile can succeed but produce a bundle the device cannot load.
- **What people say:** A Snapdragon X Plus user documented a 4.35 GB Phi-4-mini bundle that compiled fine, then wedged the Hexagon NPU on load until reboot, and asked for a pre-flight memory check. A Rubik Pi 3 user's YOLO conversion via the BYOM notebook failed on dependency versions.
- **Links:** [Repo](https://github.com/qualcomm/ai-hub-models) · [Home](https://workbench.aihub.qualcomm.com)
- **Discussion:** [1](https://github.com/qualcomm/ai-hub-models/issues/374) · [2](https://github.com/qualcomm/ai-hub-models/issues/237)
- **Popularity:** 1,280 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/qualcomm/ai-hub-models/issues/164)

### Robotics and driving models on AI Hub (GR00T N1.5 and N1.7, Pi0.5, ACT, BEVFusion, BEVFormer, CenterPoint)

**neural-model** · by Qualcomm (models from NVIDIA, Physical Intelligence, Tsinghua and others) · 30M to 3B params · needs about 6 GB of memory (estimate) · runs on npu, phone · licence: GR00T N1.7 Apache-2.0; others per upstream · released 2026 · active

- **What it does:** Vision-language-action robot policies and bird's-eye-view driving perception networks compiled for Dragonwing IoT and SA-series automotive chips.
- **Good at:** Prototyping manipulation or perception stacks on Qualcomm robotics boards.
- **Weak at:** Robot policies need task-specific fine-tuning and a real robot; automotive models target specific SA chips.
- **Research note (no link, unverified):** No community threads found; this section is new and sparsely used.
- **Links:** [Hugging Face](https://huggingface.co/qualcomm/GR00TN1.7) · [Home](https://aihub.qualcomm.com/models/grootn17)
- **Popularity:** licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “GR00T N1.7 is a vision-language-action (VLA) model for generalist robot control.” [source](https://huggingface.co/qualcomm/GR00TN1.7)

### Segmentation on AI Hub (MobileSAM, EdgeTAM, FastSAM, Mask2Former, DeepLabV3+, FFNet)

**neural-model** · by Qualcomm (models from several labs) · 10M to 200M params · needs about 0.5 GB of memory (estimate) · runs on phone, npu · licence: MobileSAM and EdgeTAM Apache-2.0; others per upstream · released 2025-04 · active

- **What it does:** Promptable segmentation (MobileSAM, EdgeTAM video tracker, FastSAM) and classic semantic and panoptic segmenters recompiled for the NPU.
- **Good at:** On-device cut-outs and video object tracking in camera apps.
- **Weak at:** Mask quality below full SAM models; some ports split encoder and decoder across files.
- **Research note (no link, unverified):** No major complaint threads found; the full Segment-Anything-Model port is the most downloaded segmentation bundle in the org.
- **Links:** [Hugging Face](https://huggingface.co/qualcomm/MobileSam) · [Home](https://aihub.qualcomm.com/models/mobilesam)
- **Popularity:** 13 Hugging Face likes · 532 recent downloads · licence on record: apache-2.0

### Small LLMs on AI Hub (Qwen3, Qwen3.5, Gemma 4 E2B and E4B, Llama 3.2, Phi-4-mini, LFM, Granite 4.0 Micro)

**neural-model** · by Qualcomm (models from Alibaba, Google, Meta, Microsoft, Liquid AI, IBM) · 0.6B to 8B (gpt-oss-20B also listed) params · needs about 3 GB of memory (estimate) · runs on phone, npu · licence: Qwen3, Gemma 4 and Qwen3-VL Apache-2.0; Phi-4-mini MIT; Llama 3.2 under Llama licence; LFM under Liquid licence · released 2026 · active

- **What it does:** w4a16 quantized language models compiled as multi-part context binaries for Snapdragon 8 Elite, X Elite, X2 Elite and Dragonwing chips, plus a GGUF path through the GenieX llama.cpp backend.
- **Good at:** Private on-device assistants on a phone or Copilot+ PC with the NPU doing the work.
- **Weak at:** Catalog lags upstream (Qwen3.5 and newer Gemma sizes arrive by request); one memory-heavy bundle wedged the NPU until reboot; 8B-class models need most of a laptop's RAM budget.
- **What people say:** A frustrated user said every model looked outdated and asked for the latest Qwen, Gemma and Arcee, even though Gemma 4 had shipped. Qualcomm replied the list is request-driven and that they are working on more. Another community thread tracks Snapdragon X NPU LLM work by hobbyists getting 3B and 8B models running.
- **Links:** [Hugging Face](https://huggingface.co/qualcomm/Qwen3-4B) · [Home](https://aihub.qualcomm.com/models/qwen3_4b)
- **Discussion:** [1](https://github.com/qualcomm/ai-hub-models/issues/299) · [2](https://github.com/qualcomm/ai-hub-models/issues/374) · [3](https://news.ycombinator.com/item?id=42150933)
- **Popularity:** 3 Hugging Face likes · licence on record: apache-2.0

### Speech recognition beyond Whisper on AI Hub (Parakeet-TDT-0.6B-v3, Qwen3-ASR, Zipformer, FunASR)

**neural-model** · by Qualcomm (models by NVIDIA, Alibaba and others) · 0.1B to 1.7B params · needs about 1.5 GB of memory (estimate) · runs on phone, npu · licence: Parakeet CC-BY-4.0; Qwen3-ASR Apache-2.0; others per upstream · released 2026 · active

- **What it does:** Newer ASR bundles: Parakeet TDT 0.6B v3 (marked real-time on the card), Qwen3-ASR 0.6B and 1.7B, Zipformer, FunASR Conformer-EN, DeepSpeech2 and Wav2Vec2-Conformer.
- **Good at:** Gives Snapdragon developers a choice of ASR families rather than only Whisper.
- **Weak at:** Smaller user base than Whisper bundles; some run through the generic QNN runtime only.
- **Research note (no link, unverified):** No dedicated threads found; the presence of Parakeet and Qwen3-ASR mirrors Mac and Windows dictation apps that have moved off Whisper.
- **Links:** [Hugging Face](https://huggingface.co/qualcomm/Parakeet-TDT-0.6B-v3) · [Home](https://aihub.qualcomm.com/models/parakeet_tdt)
- **Popularity:** licence on record: cc-by-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Parakeet-TDT-0.6B-v3 is a 600M-parameter ASR model by NVIDIA using TDT architecture with a FastConformer encoder and 2-layer LSTM predictor, split into Encoder, Decoder, and Joint components for efficient on-device inference across English and 25 European languages.” [source](https://huggingface.co/qualcomm/Parakeet-TDT-0.6B-v3)

### Stable Diffusion v1.5, v2.1 and ControlNet-Canny on AI Hub

**neural-model** · by Qualcomm (models by Stability AI and Zhang et al.) · about 1B total pipeline params · needs about 4 GB of memory (estimate) · runs on phone, npu · licence: CreativeML Open RAIL-M · released 2024 · maintained

- **What it does:** Text-to-image pipelines split into text encoder, UNet and VAE components compiled to run on Snapdragon.
- **Good at:** Demonstrates image generation fully on a phone NPU.
- **Weak at:** SD 1.5 and 2.1 are two generations behind current small image models; the licence restricts some uses.
- **Research note (no link, unverified):** ControlNet shows 11 likes and SD v2.1 28, small compared with Real-ESRGAN, so the catalog's image-generation side is less used.
- **Links:** [Hugging Face](https://huggingface.co/qualcomm/Stable-Diffusion-v2.1) · [Home](https://aihub.qualcomm.com/models/stable_diffusion_v2_1)
- **Popularity:** 28 Hugging Face likes · licence on record: creativeml-openrail-m

### TTS, VAD and diarization on AI Hub (MeloTTS, PiperTTS, NeuTTS-2E, Silero-VAD, Pyannote)

**neural-model** · by Qualcomm (models by MyShell, Rhasspy, Neuphonic, Silero, pyannote) · 1M to 150M params · needs about 0.5 GB of memory (estimate) · runs on phone, npu, cpu · licence: MeloTTS MIT; Piper MIT; NeuTTS-2E Apache-2.0; Silero-VAD MIT; Pyannote bundle MIT · released 2025 · active

- **What it does:** Voice building blocks ported to the NPU: MeloTTS in English, Spanish, Japanese, Korean and Chinese, Piper voices in English, German and Italian, NeuTTS-2E, Silero VAD and pyannote speaker diarization.
- **Good at:** A complete on-device voice stack (VAD, ASR, TTS) from one catalog.
- **Weak at:** Piper and Melo voices sound older than Kokoro-class models; diarization quality depends on audio conditions.
- **Research note (no link, unverified):** No community threads found for these specific bundles.
- **Links:** [Hugging Face](https://huggingface.co/qualcomm/MeloTTS-EN) · [Home](https://aihub.qualcomm.com/models/melotts_en)
- **Popularity:** licence on record: mit

### Vision-language models on AI Hub (Qwen3-VL 2B to 8B, Qwen2.5-VL-7B, SmolVLM2, Intern3.5-VL, LFM3-VL)

**neural-model** · by Qualcomm (models from Alibaba, Hugging Face, Shanghai AI Lab, Liquid AI) · 2B to 8B params · needs about 4 GB of memory (estimate) · runs on phone, npu · licence: Qwen3-VL Apache-2.0; others per upstream · released 2026 · active

- **What it does:** Image-and-text models precompiled for the NPU so a phone can describe or answer questions about its camera feed.
- **Good at:** Offline visual question answering in the 2B to 4B range.
- **Weak at:** 8B VLMs eat most of a 16 GB device's memory; slow prefill on image tokens.
- **What people say:** No dedicated threads found; the same NPU-memory failure reports for large bundles apply.
- **Links:** [Hugging Face](https://huggingface.co/qualcomm/Qwen3-VL-4B-Instruct) · [Home](https://aihub.qualcomm.com/models/qwen3_vl_4b_instruct)
- **Discussion:** [1](https://github.com/qualcomm/ai-hub-models/issues/374)
- **Popularity:** 1 Hugging Face likes · licence on record: apache-2.0

### Whisper family on AI Hub (Tiny to Large-V3-Turbo, quantized and Distil)

**neural-model** · by Qualcomm (model by OpenAI) · 39M to 809M params · needs about 1 GB of memory (estimate) · runs on phone, npu, cpu · licence: Apache-2.0 for Large-V3-Turbo; some cards say 'other' (Whisper-Tiny-En); original Whisper is MIT · released 2024-03 · active

- **What it does:** Speech recognition models precompiled to QNN ONNX or LiteRT, including quantized Small, Medium and Large-V3-Turbo variants, intended to run through Qualcomm's Voice AI SDK.
- **Good at:** Snapdragon laptops and phones that want Whisper-quality transcription on the NPU instead of the CPU.
- **Weak at:** Needs the Voice AI SDK from Qualcomm Package Manager; Whisper itself hallucinates on silence.
- **What people say:** Whisper-Tiny-En remains the most downloaded model in the whole qualcomm HF org. The launch-day HN criticism that Whisper-base was really tiny-en was acknowledged and later fixed with proper Base and Small releases.
- **Links:** [Hugging Face](https://huggingface.co/qualcomm/Whisper-Large-V3-Turbo) · [Home](https://aihub.qualcomm.com/models/whisper_large_v3_turbo)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39537995)
- **Popularity:** 3 Hugging Face likes · licence on record: apache-2.0

### YOLO and DETR detectors on AI Hub (YOLO26, YOLOv11, v8, YOLOX, YOLO-World, RF-DETR, D-FINE, RTMDet)

**neural-model** · by Qualcomm (models by Ultralytics, Roboflow, Megvii and others) · 2M to 100M params · needs about 0.3 GB of memory (estimate) · runs on phone, npu · licence: Mixed: YOLOv11 and YOLO26 AGPL-3.0, YOLO-World GPL-3.0, RF-DETR Apache-2.0, YOLOX Apache-2.0 · released 2024 · active

- **What it does:** Dozens of object detectors (and segmentation and pose variants) precompiled for NPUs, covering classic YOLO v3 to v10, the new YOLO26, open-vocabulary YOLO-World and OWL-ViT, and transformer detectors.
- **Good at:** Fastest route to a real-time detector on a Snapdragon camera device.
- **Weak at:** Ultralytics-derived weights are AGPL, which is a trap for closed-source apps; accuracy depends on how the model was quantized.
- **What people say:** Qualcomm's own HF cards show the AGPL-3.0 and GPL-3.0 tags plainly. PhotonVision users on Rubik Pi 3 report the YOLO export notebook breaking on dependencies.
- **Links:** [Hugging Face](https://huggingface.co/qualcomm/YOLO26-Detection) · [Home](https://aihub.qualcomm.com/models)
- **Discussion:** [1](https://github.com/qualcomm/ai-hub-models/issues/237)
- **Popularity:** 1 Hugging Face likes · licence on record: agpl-3.0

## Where to watch

- github.com/qualcomm/ai-hub-models releases and issue #221 (model request list)
- huggingface.co/qualcomm
- github.com/qualcomm/ai-hub-apps
- aihub.qualcomm.com/community/slack
- geniex.aihub.qualcomm.com (LLM runtime docs)
