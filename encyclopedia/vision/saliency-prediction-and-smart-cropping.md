# Saliency prediction and smart cropping

*Family: [Vision](README.md) · 10 entries · maturity: mature · researched 2026-12-02*

Predicts where people will look in an image, or finds the most important object, so software can crop thumbnails and previews around what matters.

**Uses:** Automatic thumbnail cropping; Ad and layout attention analysis; Background removal and subject masks; Photo gallery previews; UX attention heatmaps

## State of play

Eye-fixation models (UniSal, TranSalNet, MSI-Net, DeepGaze) are mature research code, several now archived or tied to old TensorFlow or PyTorch, but small ports to LiteRT and OpenVINO exist. For practical cropping, people mostly use classic non-neural libraries (smartcrop.js, thumbor with face detection) or salient-object segmentation models (U2-Net, IS-Net, BiRefNet) that the background-removal ecosystem keeps alive. Twitter released its cropping-analysis code after its saliency crop was found biased, which pushed many teams toward user-controlled crops. Open problems are subject-aware crops that respect text and faces, and a fair, maintained neural alternative to smartcrop.js (its author is seeking a dataset for one).

## What's still missing

No maintained, permissively licensed neural smart-crop model that handles faces, text and subjects together; saliency repos are mostly archived.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [BiRefNet](#birefnet) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | MIT | active |
| [DeepGaze (IIE, III)](#deepgaze-iie-iii) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | not shown on the repo page read | maintained |
| [smartcrop.js](#smartcropjs) | classical-method | 0.1 GB | ≤16 GB | cpu, browser | MIT | maintained |
| [thumbor](#thumbor) | library | 0.5 GB | ≤16 GB | cpu | MIT | active |
| [IS-Net / DIS](#is-net--dis) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, browser | Apache-2.0 code; DIS5K dataset has separate terms | stale |
| [MSI-Net](#msi-net) | neural-model | 1 GB | ≤16 GB | nvidia, cpu, browser | MIT | stale |
| [TranSalNet](#transalnet) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | MIT | stale |
| [Twitter image-crop-analysis](#twitter-image-crop-analysis) | library | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |
| [U2-Net](#u2-net) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, browser, phone | Apache-2.0 | stale |
| [UniSal](#unisal) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, phone, browser, npu | Apache-2.0 | stale |

## Entries

### BiRefNet

**neural-model** · by Peng Zheng et al. · Swin-L backbone default, Swin-T lite option params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2024 · active

- **What it does:** High-resolution salient and dichotomous segmentation covering camouflaged objects and matting; inference needs about 3.5 GB in FP16 and about 4.8 GB in FP32.
- **Good at:** High-resolution foreground masks for crops and cut-outs.
- **Weak at:** Larger than U2-Net; training needs 24 GB or more of VRAM.
- **What people say:** Background-removal users call BiRefNet one of the best pretrained segmentation models and use it most often through rembg. One user found BiRefNet v2 traced kids' drawings slightly better than SAM3, and another asked for a CoreML conversion to run it on Apple devices.
- **Links:** [Repo](https://github.com/ZhengPeng7/BiRefNet)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45986203) · [2](https://news.ycombinator.com/item?id=47766646) · [3](https://news.ycombinator.com/item?id=49427056) · [4](https://github.com/ZhengPeng7/BiRefNet/issues/45)
- **Popularity:** 4,478 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45989592) · [2](https://news.ycombinator.com/item?id=49074829)

### DeepGaze (IIE, III)

**neural-model** · by Matthias Kuemmerer et al. · unknown params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: not shown on the repo page read · released 2021 · maintained

- **What it does:** PyTorch implementations of fixation-density (IIE), scanpath (III) and CLIP/DINOv2-based (MSDB) models of where people look.
- **Good at:** Well-regarded for predicting fixation locations and viewing order.
- **Weak at:** Pre-MSDB models assume MIT1003 viewing geometry; III needs earlier fixations as input.
- **What people say:** Users report a conv1d input-shape RuntimeError when calling the model with image and center-bias tensors, and an HTTP 300 error when torch.hub loads densenet201 while building IIE. Others ask whether the code can be used commercially and how to predict scanpaths with DeepGaze III.
- **Links:** [Repo](https://github.com/matthias-k/DeepGaze)
- **Discussion:** [1](https://github.com/matthias-k/DeepGaze/issues/3) · [2](https://github.com/matthias-k/DeepGaze/issues/4) · [3](https://github.com/matthias-k/DeepGaze/issues/15) · [4](https://github.com/matthias-k/DeepGaze/issues/9)
- **Popularity:** 217 GitHub stars

### smartcrop.js

**classical-method** · by Jonas Wagner · needs about 0.1 GB of memory (estimate) · runs on cpu, browser · licence: MIT · released 2014 · maintained

- **What it does:** Content-aware cropper using edge detection, skin tone and saturation scoring and a sliding window, in browser and Node.
- **Good at:** Zero-model, instant crops on thumbnails; add your own face boxes to bias results.
- **Weak at:** Can miss the real subject; no built-in face detection; author calls it fairly dumb image processing.
- **Research note (no link, unverified):** Around 13k stars. The author is looking for a manually cropped dataset to build a machine-learning successor.
- **Links:** [Repo](https://github.com/jwagner/smartcrop.js)
- **Popularity:** 12,962 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Smartcrop.js implements an algorithm to find good crops for images.” [source](https://github.com/jwagner/smartcrop.js)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=16281332) · [2](https://news.ycombinator.com/item?id=11955967)

### thumbor

**library** · by thumbor community · n/a (OpenCV face and feature detectors) params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released 2011 · active

- **What it does:** Image service that crops using face and feature detection (OpenCV optional) to avoid severed heads.
- **Good at:** Self-hosted on-the-fly smart crops for websites.
- **Weak at:** Classical detectors, not trained saliency; extras need installing.
- **Links:** [Repo](https://github.com/thumbor/thumbor)
- **Popularity:** 10,536 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9243925) · [2](https://news.ycombinator.com/item?id=9502248)

### IS-Net / DIS

**neural-model** · by Xuebin Qin et al. · unknown params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: Apache-2.0 code; DIS5K dataset has separate terms · released 2022 · stale

- **What it does:** Highly accurate dichotomous image segmentation; the isnet-general-use weights are widely used in background removal and ONNX ports.
- **Good at:** Cleaner object edges than U2-Net for cropping to a subject.
- **Weak at:** Released model trained on DIS V1.0 and may fail on animals, people and cars.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/imgly/isnet-general-onnx) · [Repo](https://github.com/xuebinqin/DIS)
- **Popularity:** 2,597 GitHub stars · 2,225 recent downloads · licence on record: mit

### MSI-Net

**neural-model** · by Alexander Kroner et al. · lightweight backbone (count not stated) params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu, browser · licence: MIT · released 2020 · stale

- **What it does:** Encoder-decoder with multi-scale dilated convolutions for saliency; a browser demo and newer TensorFlow 2 weights exist.
- **Good at:** Simple, lightweight saliency baseline.
- **Weak at:** Original code needs Python 3.6 and TensorFlow 1.13.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/alexanderkroner/saliency)
- **Popularity:** 217 GitHub stars · licence on record: MIT

### TranSalNet

**neural-model** · by Jianxun Lou et al. · ResNet-50 and DenseNet-161 backbones params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2022 · stale

- **What it does:** CNN plus transformer saliency predictor fine-tuned on SALICON, with notebooks for testing and training.
- **Good at:** Perceptually relevant saliency maps for still images.
- **Weak at:** Fixed 384x288 input; weights on Google Drive and BaiduYun; old Python 3.8 and PyTorch 1.7.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/LJOVO/TranSalNet)
- **Popularity:** 76 GitHub stars · licence on record: MIT
- **When to use it, from the project's page** (picked by a model, not rewritten): “It can be used to compute and obtain the visual saliency maps of input images.” [source](https://github.com/LJOVO/TranSalNet)

### Twitter image-crop-analysis

**library** · by Twitter Research · saliency model details not given on the page read params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2021 · stale

- **What it does:** Code and notebooks behind Twitter's published analysis of its saliency-based cropping bias, including a cropping walkthrough.
- **Good at:** A reference for how a saliency crop is built and audited.
- **Weak at:** Analysis code, not a maintained cropper.
- **Research note (no link, unverified):** The accompanying paper on fairness metrics for cropping is the main reference.
- **Links:** [Repo](https://github.com/twitter-research/image-crop-analysis)
- **Popularity:** 254 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=31166636)

### U2-Net

**neural-model** · by Xuebin Qin et al. · U2NET 176 MB file, U2NETP 4.7 MB file params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, browser, phone · licence: Apache-2.0 · released 2020 · stale

- **What it does:** Salient-object detector that powers many background-removal tools; the 4.7 MB variant is tiny and runs in the browser and on phones.
- **Good at:** Finding the main subject for cropping and cut-outs.
- **Weak at:** Hair-level accuracy is limited; needs 320x320 input for best results; 232 open issues.
- **What people say:** One commenter says it is easy to run for free, client-side or server-side, and pretty trivial to implement. Another notes it is an older 2022 open-source model and suggests newer options such as BiRefNet are worth switching to.
- **Links:** [Hugging Face](https://huggingface.co/BritishWerewolf/U-2-Netp) · [Repo](https://github.com/xuebinqin/U-2-Net)
- **Discussion:** [1](https://news.ycombinator.com/item?id=36067921) · [2](https://news.ycombinator.com/item?id=41364405)
- **Popularity:** 9,905 GitHub stars · 8 Hugging Face likes · 5,687 recent downloads · licence on record: apache-2.0

### UniSal

**neural-model** · by Richard Droste et al. (Oxford) · 3.7M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, phone, browser, npu · licence: Apache-2.0 · released 2020 · stale

- **What it does:** Unified image and video saliency model with a MobileNetV2 encoder; a LiteRT conversion runs in a few milliseconds on phones and in browsers.
- **Good at:** Tiny, fast attention maps for images and video.
- **Weak at:** Original repo archived October 2026 with PyTorch 1.0-era pins.
- **Research note (no link, unverified):** The LiteRT port card records on-device timings across phone, Raspberry Pi 5 and browser.
- **Links:** [Hugging Face](https://huggingface.co/litert-community/UniSal-Saliency-LiteRT) · [Repo](https://github.com/rdroste/unisal)
- **Popularity:** 159 GitHub stars · 2 Hugging Face likes · 262 recent downloads · licence on record: apache-2.0

## Where to watch

- github.com/xuebinqin
- github.com/ZhengPeng7
- litert-community on Hugging Face (saliency ports)
- MIT/Tuebingen saliency benchmarks pages
