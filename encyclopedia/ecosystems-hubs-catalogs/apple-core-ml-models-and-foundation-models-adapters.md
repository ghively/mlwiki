# Apple Core ML models and Foundation Models adapters

*Family: [Ecosystems, hubs & catalogs](README.md) · 17 entries · maturity: moving-fast · researched 2026-12-02*

Models converted to run on Apple silicon (CPU, GPU and Neural Engine) through Core ML or the newer Core AI, plus the toolkit that trains small LoRA adapters for Apple's on-device Foundation Models language model.

**Uses:** on-device dictation, diarization and TTS on Mac and iPhone; depth, segmentation and image-text search in photo apps; private LLM features through Apple's Foundation Models framework; porting a PyTorch model to run on the Neural Engine

## State of play

Apple's stack is in transition. Core ML (coremltools 9.0, Nov 2025) is the long-standing path, but OS 27 brings a new Core AI framework with its own PyTorch bridge (coreai-torch), compressor (coreai-optimization) and a model-export catalog (apple/coreai-models) covering Qwen, Gemma 4, Whisper, Parakeet, YOLO, SAM 3, Depth Anything and FLUX.2; those .aimodel files need macOS or iOS 27 and Xcode 27. Apple's own 3B on-device language model is reachable only through the Foundation Models framework and is closed weights, and the LoRA Adapter Training Toolkit (26.0.0, gated behind a developer-program agreement) is the last release: an Apple designer said on the forums that adapters are no longer supported as of OS 27. The open ecosystem is community-led: Argmax WhisperKit, FluidAudio (Parakeet, Kokoro, Silero VAD, diarization on the Neural Engine), Anemll for ANE LLMs, plus Apple Research releases on Hugging Face (Depth Pro 2, FastVLM, MobileCLIP, Sharp) that mostly ship under a research-only licence. Open problems are Neural Engine fallbacks to GPU, intermittent OS-level crashes on iOS 27 betas, and the Core ML to Core AI migration. The Apple system language model behind Foundation Models is closed-weights and is no longer listed here; only the open adapter-training and SDK tooling around it are kept.

## What's still missing

No open-weights or adapter-capable Apple on-device LLM; adapters are deprecated on OS 27 with no stated replacement. Core AI's Neural Engine path is described as immature and few Core AI models are published as ready downloads.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Anemll (LLMs on the Apple Neural Engine)](#anemll-llms-on-the-apple-neural-engine) | library | 2 GB | ≤16 GB | apple, phone | Not detected by GitHub; check repo | active |
| [Apple Core ML gallery vision models (FastViT, MobileNetV2, ResNet-50, DeepLabV3, DETR-ResNet50 segmentation, YOLOv3)](#apple-core-ml-gallery-vision-models-fastvit-mobilenetv2-resnet-50-deeplabv3-detr-resnet50-segmentation-yolov3) | neural-model | 0.2 GB | ≤16 GB | apple, phone | Not stated on the gallery page; check each model's source repo | maintained |
| [Core AI and coreai-torch, coreai-optimization](#core-ai-and-coreai-torch-coreai-optimization) | library | ? | ? | apple, phone | BSD-3-Clause (the Python and Swift tooling); framework ships with macOS and iOS 27 | active |
| [Core AI Models (apple/coreai-models export recipes)](#core-ai-models-applecoreai-models-export-recipes) | library | ? | ? | apple, phone | BSD-3-Clause for the recipes; each exported model keeps its upstream licence | active |
| [Core ML and coremltools](#core-ml-and-coremltools) | library | ? | ? | apple, phone | BSD-3-Clause (coremltools); Core ML framework ships with Apple OSes | maintained |
| [Depth Anything V2 Small (Core ML) and BERT-SQuAD and Updatable Drawing Classifier](#depth-anything-v2-small-core-ml-and-bert-squad-and-updatable-drawing-classifier) | neural-model | 0.3 GB | ≤16 GB | apple, phone | Depth Anything V2 Core ML Apache-2.0; others not stated | maintained |
| [Depth Pro 2 (S, B, L, H) and Core ML packages](#depth-pro-2-s-b-l-h-and-core-ml-packages) | neural-model | 2 GB | ≤16 GB | apple, nvidia, cpu | Apple Machine Learning Research Model License (research purposes only, no commercial use) | active |
| [FastVLM (0.5B, 1.5B, 7B) and MobileCLIP / MobileCLIP2](#fastvlm-05b-15b-7b-and-mobileclip--mobileclip2) | neural-model | 1 GB | ≤16 GB | apple, phone, cpu, nvidia | Apple Machine Learning Research Model License (research only); MobileCLIP Core ML under Apple sample-code licence | maintained |
| [FluidAudio (Parakeet, Kokoro, Silero VAD and diarization as Core ML)](#fluidaudio-parakeet-kokoro-silero-vad-and-diarization-as-core-ml) | library | 1 GB | ≤16 GB | apple, phone | Apache-2.0 for the SDK; models Apache-2.0, MIT or CC-BY-4.0 (the diarization repo uses a scoped CC-BY-4.0) | active |
| [Foundation Models SDK for Python (apple-fm-sdk)](#foundation-models-sdk-for-python-apple-fm-sdk) | library | ? | ? | apple | Apache-2.0 | active |
| [MLX (Apple array framework and mlx-community conversions)](#mlx-apple-array-framework-and-mlx-community-conversions) | library | ? | ? | apple | MIT | active |
| [SAM 2.1 Core ML (tiny and small)](#sam-21-core-ml-tiny-and-small) | neural-model | 0.5 GB | ≤16 GB | apple, phone | Apache-2.0 | maintained |
| [SHARP (single-image view synthesis to 3D Gaussians)](#sharp-single-image-view-synthesis-to-3d-gaussians) | neural-model | 4 GB | ≤16 GB | nvidia, apple, cpu | Apple Machine Learning Research Model License (research purposes only) | active |
| [WhisperKit and Argmax open-source Swift speech kits](#whisperkit-and-argmax-open-source-swift-speech-kits) | library | 1 GB | ≤16 GB | apple, phone | MIT (kits and whisperkit-coreml models); Pro variants are commercial | active |
| [Core ML Stable Diffusion (apple/ml-stable-diffusion) and coreml-community SD models](#core-ml-stable-diffusion-appleml-stable-diffusion-and-coreml-community-sd-models) | library | 4 GB | ≤16 GB | apple, phone | MIT (Apple code); model weights keep CreativeML OpenRAIL-M | stale |
| [Foundation Models Adapter Training Toolkit](#foundation-models-adapter-training-toolkit) | library | ? | ? | apple, nvidia | Gated: Apple Developer Program membership and toolkit terms; bundled base weights may only be used to train adapters | superseded |
| [OpenELM (270M to 3B)](#openelm-270m-to-3b) | neural-model | 0.6 GB | ≤16 GB | cpu, apple, nvidia | Apple Machine Learning Research Model License plus sample code licence | superseded |

## Entries

### Anemll (LLMs on the Apple Neural Engine)

**library** · by Anemll · 0.6B to 27B (small models fit in 16 GB) params · needs about 2 GB of memory (estimate) · runs on apple, phone · licence: Not detected by GitHub; check repo · released 2025 · active

- **What it does:** Open library and converted model repos that put Qwen, Llama and Gemma models on the Apple Neural Engine for low-power inference, with a test app for iPad and iPhone.
- **Good at:** Neural Engine-only inference at low power; offers Gemma 3 QAT int4 and Qwen3 builds.
- **Weak at:** Older M1/A14 chips limited to 512-context monolithic models; transfers to Core AI debated; some features such as stateful models behaved differently on ANE than CPU or GPU.
- **What people say:** Maintainers push back that the Neural Engine route is hard to keep from falling back to the GPU, and users ask for TTS and STT support.
- **Links:** [Hugging Face](https://huggingface.co/anemll) · [Repo](https://github.com/Anemll/Anemll)
- **Discussion:** [1](https://github.com/Anemll/Anemll/issues/58) · [2](https://github.com/Anemll/Anemll/issues/27) · [3](https://github.com/Anemll/Anemll/issues/34)
- **Popularity:** 1,711 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49348106) · [2](https://news.ycombinator.com/item?id=49679242)

### Apple Core ML gallery vision models (FastViT, MobileNetV2, ResNet-50, DeepLabV3, DETR-ResNet50 segmentation, YOLOv3)

**neural-model** · by Apple (models from several labs) · 3M to 60M params · needs about 0.2 GB of memory (estimate) · runs on apple, phone · licence: Not stated on the gallery page; check each model's source repo · released unknown · maintained

- **What it does:** Apple's own model gallery of ready .mlmodel files: classifiers, segmentation, a YOLOv3 80-class detector with Tiny and int8 lookup-table variants, and a 395 KB MNIST digit classifier.
- **Good at:** Tiny starter models that open in Xcode with no conversion step.
- **Weak at:** Gallery has only ten entries and has not kept pace with modern detectors.
- **Research note (no link, unverified):** Developers use these mainly as tutorial and testing models; no community praise or complaint threads found.
- **Links:** [Home](https://developer.apple.com/machine-learning/models/)

### Core AI and coreai-torch, coreai-optimization

**library** · by Apple · memory need unknown · runs on apple, phone · licence: BSD-3-Clause (the Python and Swift tooling); framework ships with macOS and iOS 27 · released 2026 · active

- **What it does:** Apple's OS 27 framework for running models on-device with its own model format (.aimodel), a PyTorch converter (coreai-torch, which can also author ops with inline Metal kernels) and a compression library (coreai-opt: palettization, quantization, pruning).
- **Good at:** Direct PyTorch to device path with GPU-first execution and per-layer compression; Anemll maintainers say it is aimed primarily at the GPU.
- **Weak at:** Requires macOS or iOS 27 and Xcode 27; Neural Engine path is not mature according to ANE developers; early OS 27 betas had crashes in the Metal and BNNS routes.
- **What people say:** Anemll's maintainer answered a request to migrate to Core AI by saying it is primarily for the GPU and that the ANE path was not mature when tested, while another commenter showed you can configure it to prefer the ANE. FluidAudio reported libBNNS and MPSGraph crashes on iOS 27 beta that block both of its Kokoro routes.
- **Links:** [Repo](https://github.com/apple/coreai-torch) · [Home](https://developer.apple.com/documentation/coreai)
- **Discussion:** [1](https://github.com/Anemll/Anemll/issues/58) · [2](https://github.com/FluidInference/FluidAudio/issues/889)
- **Popularity:** 189 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/apple/coreai-torch/pull/59) · [2](https://github.com/apple/coreai-torch/pull/43) · [3](https://github.com/apple/coreai-torch/pull/71) · [4](https://github.com/apple/coreai-torch/pull/121)

### Core AI Models (apple/coreai-models export recipes)

**library** · by Apple · n/a (catalog of open models) params · memory need unknown · runs on apple, phone · licence: BSD-3-Clause for the recipes; each exported model keeps its upstream licence · released 2026 · active

- **What it does:** Export recipes, Python primitives and a Swift runtime package that convert open models from Hugging Face or ModelScope into Core AI .aimodel bundles, with presets for iOS and macOS. Catalog includes Qwen2 and Qwen3 and 3.5, Gemma 3 and 4, Phi, SmolLM, Mistral, OLMo2, gpt-oss, Whisper, Parakeet, Wav2Vec2, CLAP, CLIP, SAM 3, YOLO, Depth Anything, EDSR, FLUX.2, Wan, SANA, T5 and embeddings.
- **Good at:** The first-party list of which open models are known to export cleanly; one-command LLM export that picks compression and context length for known presets.
- **Weak at:** Only models in the catalog or registry are supported; needs OS 27; open issues show ANE compile errors that crash the host app instead of returning an error.
- **What people say:** Early issues report FLUX failing spuriously until the iPad is restarted, an ANE compile failure that kills the app with an MPSGraph assertion, and an O(N squared) streaming detokenization cost.
- **Links:** [Repo](https://github.com/apple/coreai-models)
- **Discussion:** [1](https://github.com/apple/coreai-models/issues/387) · [2](https://github.com/apple/coreai-models/issues/77) · [3](https://github.com/apple/coreai-models/issues/341)
- **Popularity:** 2,402 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50477904) · [2](https://github.com/apple/coreai-models/pull/160) · [3](https://github.com/apple/coreai-models/pull/114)

### Core ML and coremltools

**library** · by Apple · memory need unknown · runs on apple, phone · licence: BSD-3-Clause (coremltools); Core ML framework ships with Apple OSes · released 2017 · maintained

- **What it does:** Apple's on-device inference framework and the Python converter that turns PyTorch, TensorFlow and ONNX models into .mlpackage files with quantization, palettization and pruning options.
- **Good at:** Mature route to the Neural Engine with stateful model support and a very large body of converted models.
- **Weak at:** Missing PyTorch operators force manual workarounds; the Neural Engine silently falls back to GPU or CPU; coremltools 9.0 dates from Nov 2025 and attention has shifted to Core AI.
- **What people say:** Long-running coremltools threads are about unsupported PyTorch ops (for example rfftn) and framework load errors. The ANE-for-LLMs community says the Neural Engine path is hard to keep on the ANE and often lands on the GPU.
- **Links:** [Repo](https://github.com/apple/coremltools) · [Home](https://developer.apple.com/machine-learning/core-ml/)
- **Discussion:** [1](https://github.com/apple/coremltools/issues/1311) · [2](https://github.com/Anemll/Anemll/issues/58)
- **Popularity:** 5,467 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=17720713) · [2](https://news.ycombinator.com/item?id=45170619) · [3](https://news.ycombinator.com/item?id=48452712)

### Depth Anything V2 Small (Core ML) and BERT-SQuAD and Updatable Drawing Classifier

**neural-model** · by Apple (Depth Anything by HKU and TikTok) · 25M (Depth Anything V2 Small); 110M (BERT-SQuAD) params · needs about 0.3 GB of memory (estimate) · runs on apple, phone · licence: Depth Anything V2 Core ML Apache-2.0; others not stated · released 2024-06 · maintained

- **What it does:** Apple-hosted Core ML packages: Depth Anything V2 Small in fp16 and 6-bit palettised forms (19 to 50 MB), the 218 MB BERT-SQuAD question answerer, and an on-device updatable KNN drawing classifier.
- **Good at:** Quick depth maps in a photo app; the updatable classifier can learn new classes on the device.
- **Weak at:** Relative depth only; the QA model is an old extractive BERT.
- **Research note (no link, unverified):** The Core ML Depth Anything V2 repo is one of the most-downloaded under the apple org on Hugging Face (29,920 downloads, 106 likes).
- **Links:** [Hugging Face](https://huggingface.co/apple/coreml-depth-anything-v2-small) · [Home](https://developer.apple.com/machine-learning/models/)
- **Popularity:** 106 Hugging Face likes · 29,662 recent downloads · licence on record: apache-2.0

### Depth Pro 2 (S, B, L, H) and Core ML packages

**neural-model** · by Apple · 24M (S); B, L and H are larger params · needs about 2 GB of memory (estimate) · runs on apple, nvidia, cpu · licence: Apple Machine Learning Research Model License (research purposes only, no commercial use) · released 2026-11 · active

- **What it does:** Sharp, temporally consistent metric depth from a single camera for photos and video, with a separate field-of-view estimator for cameras that do not report focal length; Core ML packages from 51 MB (S) to 1.6 GB (H) with a 4-frame temporal window.
- **Good at:** Video-stable metric depth on a Mac; Apple says the S model needs about 1.5 GB at 854x480 and L about 4 GB, so a 16 GB Mac should use S or B.
- **Weak at:** Research-only licence blocks products; memory grows fast with resolution (L needs about 18 GB at 1280x720); Apple silicon and macOS 15 required for Core ML.
- **Research note (no link, unverified):** Depth Pro 2 (all sizes) was released in November 2026 and the umbrella repo has 584 likes; the first Depth Pro had 569, so interest carries over. Too new for sustained forum feedback.
- **Links:** [Hugging Face](https://huggingface.co/apple/DepthPro2-coreml) · [Repo](https://github.com/apple-aiml-research/ml-depth-pro-2)
- **Popularity:** 924 GitHub stars · 16 Hugging Face likes · 1,052 recent downloads · licence on record: other

### FastVLM (0.5B, 1.5B, 7B) and MobileCLIP / MobileCLIP2

**neural-model** · by Apple · 0.5B to 7B (FastVLM); several small sizes (MobileCLIP) params · needs about 1 GB of memory (estimate) · runs on apple, phone, cpu, nvidia · licence: Apple Machine Learning Research Model License (research only); MobileCLIP Core ML under Apple sample-code licence · released 2024 · maintained

- **What it does:** FastVLM uses a hybrid vision encoder (FastViTHD) that emits few image tokens, so a small VLM answers high-resolution image questions fast. MobileCLIP is a family of small image-text encoders with Core ML and OpenCLIP builds.
- **Good at:** Low time-to-first-token VLM on a Mac or phone; MobileCLIP gives open-vocabulary photo search on-device.
- **Weak at:** Research-only terms prevent shipping in a commercial app.
- **Research note (no link, unverified):** FastVLM-0.5B has 408 likes, high for a research-licensed model. The MobileCLIP Core ML repo has 56 likes and thousands of downloads.
- **Links:** [Hugging Face](https://huggingface.co/apple/FastVLM-0.5B) · [Repo](https://github.com/apple-aiml-research/ml-mobileclip) · [Paper](https://www.arxiv.org/abs/2412.13303)
- **Popularity:** 1,692 GitHub stars · 408 Hugging Face likes · 21,192 recent downloads · licence on record: apple-amlr

### FluidAudio (Parakeet, Kokoro, Silero VAD and diarization as Core ML)

**library** · by FluidInference · 0.1B to 0.6B params · needs about 1 GB of memory (estimate) · runs on apple, phone · licence: Apache-2.0 for the SDK; models Apache-2.0, MIT or CC-BY-4.0 (the diarization repo uses a scoped CC-BY-4.0) · released 2025-06 · active

- **What it does:** Swift SDK plus Hugging Face Core ML conversions that run Parakeet TDT 0.6B v2 and v3, a real-time end-of-utterance Parakeet, Silero VAD, speaker diarization, Sortformer streaming diarization and Kokoro TTS on the Neural Engine.
- **Good at:** Always-on speech tasks with low CPU and GPU use; popular in Mac dictation apps such as Hex, VoiceInk and Spokenly.
- **Weak at:** Kokoro on the ANE hit libBNNS and MPSGraph crashes on iOS 27 betas; model-support requests pile up (a 92-comment thread).
- **What people say:** HN users call Parakeet V3 on a Mac with Hex 'stunningly fast' and 'much faster than Handy', and one says Hex leverages CoreML and the Neural Engine. The repo's support-request thread is its most active.
- **Links:** [Hugging Face](https://huggingface.co/FluidInference/parakeet-tdt-0.6b-v3-coreml) · [Repo](https://github.com/FluidInference/FluidAudio)
- **Family** (as declared on Hugging Face): quantized from [Parakeet TDT 0.6B v3 (and v2)](../ecosystems-hubs-catalogs/nvidia-ngc-riva-tao.md#parakeet-tdt-06b-v3-and-v2)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46731068) · [2](https://news.ycombinator.com/item?id=46999285) · [3](https://github.com/FluidInference/FluidAudio/issues/49) · [4](https://github.com/FluidInference/FluidAudio/issues/889)
- **Popularity:** 3,352 GitHub stars · 57 Hugging Face likes · 313,997 recent downloads · licence on record: cc-by-4.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49100991) · [2](https://news.ycombinator.com/item?id=48948979) · [3](https://news.ycombinator.com/item?id=50015975)

### Foundation Models SDK for Python (apple-fm-sdk)

**library** · by Apple · memory need unknown · runs on apple · licence: Apache-2.0 · released 2025 · active

- **What it does:** Python bindings that let you run batch inference, guided generation and transcript analysis against the same on-device model, mostly for evaluating Swift app features.
- **Good at:** Evaluating prompts and outputs of a Foundation Models feature in a notebook.
- **Weak at:** Needs macOS 26 and an Apple Intelligence-enabled Mac; not taking contributions yet.
- **Research note (no link, unverified):** No notable forum threads found.
- **Links:** [Repo](https://github.com/apple/python-apple-fm-sdk)
- **Popularity:** 1,398 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The Foundation Models SDK for Python provides a Pythonic interface to Apple's Foundation Models framework.” [source](https://github.com/apple/python-apple-fm-sdk)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47626409) · [2](https://github.com/apple/python-apple-fm-sdk/issues/2) · [3](https://github.com/apple/python-apple-fm-sdk/issues/13) · [4](https://github.com/apple/python-apple-fm-sdk/issues/6)

### MLX (Apple array framework and mlx-community conversions)

**library** · by Apple · memory need unknown · runs on apple · licence: MIT · released 2023-12 · active

- **What it does:** NumPy-like array framework for Apple silicon with unified memory; the mlx-community Hugging Face org hosts thousands of converted LLM, speech, vision and diffusion models.
- **Good at:** The default Mac path for running and fine-tuning open LLMs outside Core ML.
- **Weak at:** Mac-only and not a Core ML or Core AI artifact; no Neural Engine use.
- **Research note (no link, unverified):** About 29,000 GitHub stars and pushes within the last day (checked 2026-12-02) make it the most-starred repo in this category.
- **Links:** [Hugging Face](https://huggingface.co/mlx-community) · [Repo](https://github.com/ml-explore/mlx)
- **Popularity:** 29,356 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/ml-explore/mlx/pull/3531) · [2](https://github.com/ml-explore/mlx/pull/735)

### SAM 2.1 Core ML (tiny and small)

**neural-model** · by Apple (model by Meta) · 39M and 46M params · needs about 0.5 GB of memory (estimate) · runs on apple, phone · licence: Apache-2.0 · released 2024-10 · maintained

- **What it does:** Core ML conversions of Meta's SAM 2.1 promptable segmentation models for images and video on Apple silicon.
- **Good at:** Tap-to-segment and video masks in iOS and macOS apps.
- **Weak at:** Only tiny and small sizes; SAM 3 export is now in the Core AI catalog instead.
- **Research note (no link, unverified):** Quiet repos with a few thousand downloads; community has produced further w8 Core AI conversions.
- **Links:** [Hugging Face](https://huggingface.co/apple/coreml-sam2.1-tiny)
- **Popularity:** 10 Hugging Face likes · 5,044 recent downloads · licence on record: apache-2.0

### SHARP (single-image view synthesis to 3D Gaussians)

**neural-model** · by Apple · needs about 4 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apple Machine Learning Research Model License (research purposes only) · released 2025-12 · active

- **What it does:** Predicts a metric 3D Gaussian scene from one photo in a single forward pass, so you can render nearby viewpoints in real time.
- **Good at:** Turning a still photo into a parallax-able 3D scene in under a second on a GPU.
- **Weak at:** Only nearby viewpoints; research-only licence; not a Core ML package.
- **Research note (no link, unverified):** 434 likes on Hugging Face, among the most-liked in the Apple org, so people try it even under the research licence.
- **Links:** [Hugging Face](https://huggingface.co/apple/Sharp) · [Repo](https://github.com/apple-aiml-research/ml-sharp) · [Paper](https://arxiv.org/abs/2512.10685)
- **Popularity:** 9,402 GitHub stars · 434 Hugging Face likes · 20,312 recent downloads · licence on record: apple-amlr

### WhisperKit and Argmax open-source Swift speech kits

**library** · by Argmax · 39M to 809M params · needs about 1 GB of memory (estimate) · runs on apple, phone · licence: MIT (kits and whisperkit-coreml models); Pro variants are commercial · released 2024-02 · active

- **What it does:** Swift package (now argmax-oss-swift) that runs Whisper as Core ML on the Neural Engine, with companions SpeakerKit (diarization) and TTSKit, and published Core ML model repos that have been downloaded more than 100 million times.
- **Good at:** Production-grade Whisper on iPhone and Mac; many open dictation apps are built on it.
- **Weak at:** Initialization errors on some devices; memory leak reports with the GPU compute option on M1; non-English quality issues reported in early issues.
- **What people say:** Show HN dictation apps such as AIYO Wisper (open source) and Pindrop advertise WhisperKit as their engine. GitHub issues cover an 'unknown error' on model initialisation and a memory leak with cpuAndGPU on the Turbo model on M1.
- **Links:** [Hugging Face](https://huggingface.co/argmaxinc/whisperkit-coreml) · [Repo](https://github.com/argmaxinc/argmax-oss-swift)
- **Discussion:** [1](https://github.com/argmaxinc/argmax-oss-swift/issues/265) · [2](https://github.com/argmaxinc/argmax-oss-swift/issues/39) · [3](https://news.ycombinator.com/item?id=47728834) · [4](https://news.ycombinator.com/item?id=46828586)
- **Popularity:** 6,480 GitHub stars · 217 Hugging Face likes · 106,335,267 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/argmaxinc/argmax-oss-swift/pull/463) · [2](https://github.com/argmaxinc/argmax-oss-swift/pull/200)

### Core ML Stable Diffusion (apple/ml-stable-diffusion) and coreml-community SD models

**library** · by Apple and community · about 1B params · needs about 4 GB of memory (estimate) · runs on apple, phone · licence: MIT (Apple code); model weights keep CreativeML OpenRAIL-M · released 2022-12 · stale

- **What it does:** Swift and Python package plus converted Stable Diffusion 1.x and 2.x checkpoints (many community fine-tunes on the coreml-community HF org) for on-device image generation.
- **Good at:** Historical reference for putting diffusion on the Neural Engine.
- **Weak at:** SD 1.5-era only; community repos date from December 2022; newer diffusion (FLUX.2, SANA) is now exported through Core AI.
- **Research note (no link, unverified):** It remains one of the most-starred Apple ML repos (about 18k) but receives mainly maintenance.
- **Links:** [Hugging Face](https://huggingface.co/coreml-community) · [Repo](https://github.com/apple-aiml-research/ml-stable-diffusion)
- **Popularity:** 17,956 GitHub stars · licence on record: MIT

### Foundation Models Adapter Training Toolkit

**library** · by Apple · n/a (adapter about 160 MB, base model not stated) params · memory need unknown · runs on apple, nvidia · licence: Gated: Apple Developer Program membership and toolkit terms; bundled base weights may only be used to train adapters · released 2025-06 · superseded

- **What it does:** Python toolkit with sample training code, system model assets and exporters that produce .fmadapter LoRA packages (about 160 MB each) for Apple's on-device model; deployment needs a separate entitlement.
- **Good at:** Teaching the system model a narrow tone or format without shipping a whole model.
- **Weak at:** Needs a Mac with 32 GB or more or a Linux GPU box; each adapter matches one exact base model version; 26.0.0 is the last release and does not work on OS 27; adapter identifiers with hyphens failed validation in the 26 betas.
- **What people say:** An Apple designer wrote on the forums: 'Sorry, we're no longer supporting adapters as of OS 27. I'll update the page.' Developers hit a confusing 'adapter is not compatible with the system base model' error that turned out to be a hyphen in the adapter name.
- **Links:** [Home](https://developer.apple.com/apple-intelligence/foundation-models-adapter)
- **Discussion:** [1](https://developer.apple.com/forums/thread/831314) · [2](https://developer.apple.com/forums/thread/794839)

### OpenELM (270M to 3B)

**neural-model** · by Apple · 0.27B to 3B params · needs about 0.6 GB of memory (estimate) · runs on cpu, apple, nvidia · licence: Apple Machine Learning Research Model License plus sample code licence · released 2024-04 · superseded

- **What it does:** Apple's open small language models with layer-wise scaling, released with the CoreNet training framework and instruct variants.
- **Good at:** A fully open training recipe (weights, logs, code) that researchers can study.
- **Weak at:** Long overtaken by Qwen3, Gemma and SmolLM at the same sizes; research-style licence.
- **Research note (no link, unverified):** The 270M instruct model has 146 likes yet only hundreds of monthly downloads, so it is cited more than used.
- **Links:** [Hugging Face](https://huggingface.co/apple/OpenELM-270M-Instruct)
- **Popularity:** 146 Hugging Face likes · 734 recent downloads · licence on record: apple-amlr

## Where to watch

- github.com/apple/coreai-models, coreai-torch and coreai-optimization
- github.com/apple/coremltools releases
- huggingface.co/apple (research releases and Core ML packages)
- huggingface.co/FluidInference and huggingface.co/argmaxinc
- developer.apple.com/forums (Foundation Models, Core ML, Core AI tags)
- github.com/Anemll/Anemll issues
