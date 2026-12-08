# Image denoise and low-light enhancement

*Family: [Long-tail domains](README.md) · 24 entries · maturity: mature · researched 2026-12-02*

Removes sensor noise from photos and brightens dark images while recovering detail and colour.

**Uses:** High-ISO raw photo cleanup; Phone night shots; Dark security camera frames; Preprocessing before detection or OCR; Cleaning scanned or compressed images

## State of play

Denoising is a mature area with a clear tiering. Classical methods (non-local means, wavelets, BM3D) ship in every raw developer and remain the safe default. Small CNN and transformer restorers (DnCNN, SwinIR, SCUNet, Restormer, NAFNet) are the standard neural choices and now have LiteRT, GGUF and MLX ports that run on phones and laptops. The big 2026 change for photographers is that darktable added a neural restore module (raw denoise, denoise and 2x/4x upscale) built on the NIND and RawNIND research models, bringing learned raw denoising into a free raw developer. Low-light enhancement is the faster-moving half: tiny curve-estimation networks (Zero-DCE, CPGA-Net, SCI) run in milliseconds on phones, while 2023 to 2025 challenge winners (Retinexformer, HVI-CIDNet, DarkIR) give better quality at a few million parameters. Open problems: low-light methods amplify noise and need a separate denoiser, neural denoisers can smooth real skin and texture, and many research weights are non-commercial.

## What's still missing

No open, commercial-friendly learned raw denoiser that is a drop-in for photographers other than the GPL darktable work; low-light models almost never ship a built-in denoiser, and several of the lightest ones (Zero-DCE, SCI) have no commercial licence.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [BM3D](#bm3d) | classical-method | 0.5 GB | ≤16 GB | cpu | non-commercial (TAU limited licence, research and education only) | maintained |
| [CAREamics (Noise2Void, N2V2, CARE)](#careamics-noise2void-n2v2-care) | library | 2 GB | ≤16 GB | cpu, nvidia, apple | BSD-3-Clause | active |
| [CLAHE, gamma and multi-scale Retinex (OpenCV)](#clahe-gamma-and-multi-scale-retinex-opencv) | classical-method | 50 MB | ≤16 GB | cpu, phone, browser, mcu | Apache-2.0 (OpenCV) | maintained |
| [CPGA-Net](#cpga-net) | neural-model | 10 MB | ≤16 GB | cpu, nvidia, phone, browser, npu | MIT | maintained |
| [DarkIR](#darkir) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | MIT (GitHub code); the Hugging Face weights card says CC-BY-4.0 | maintained |
| [darktable denoise (profiled) and RawTherapee noise reduction](#darktable-denoise-profiled-and-rawtherapee-noise-reduction) | classical-method | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple | GPL-3.0 | active |
| [darktable neural restore](#darktable-neural-restore) | tool-app | ? | ? | cpu, nvidia, amd, apple | GPL-3.0 (app); each model has its own licence | active |
| [HVI-CIDNet](#hvi-cidnet) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | MIT | active |
| [Intel Open Image Denoise (OIDN)](#intel-open-image-denoise-oidn) | library | 1 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Ivme-Denoise-v1](#ivme-denoise-v1) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [mlx-community NAFNet and Restormer ports](#mlx-community-nafnet-and-restormer-ports) | neural-model | 1 GB | ≤16 GB | apple | MIT | active |
| [NAFNet](#nafnet) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple, phone | MIT per the README (GitHub reports no standard licence; BasicSR parts are Apache-2.0) | maintained |
| [OpenCV fastNlMeansDenoising](#opencv-fastnlmeansdenoising) | classical-method | 0.1 GB | ≤16 GB | cpu, phone | Apache-2.0 | maintained |
| [RawNIND and nind-denoise (Natural Image Noise Dataset models)](#rawnind-and-nind-denoise-natural-image-noise-dataset-models) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | GPL-3.0 | maintained |
| [Real-ESRGAN](#real-esrgan) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | BSD-3-Clause | maintained |
| [Restormer](#restormer) | neural-model | 2 GB | ≤16 GB | nvidia, cpu, apple | MIT | maintained |
| [Retinexformer](#retinexformer) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | MIT | active |
| [SCI (Self-Calibrated Illumination)](#sci-self-calibrated-illumination) | neural-model | 10 MB | ≤16 GB | cpu, nvidia, phone | not stated (no licence file) | maintained |
| [KAIR toolbox: DnCNN, FFDNet and DRUNet](#kair-toolbox-dncnn-ffdnet-and-drunet) | library | 0.5 GB | ≤16 GB | cpu, nvidia, phone | MIT (KAIR and DPIR) | stale |
| [Learning to See in the Dark (SID)](#learning-to-see-in-the-dark-sid) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | MIT | superseded |
| [MIRNet and MIRNet-v2](#mirnet-and-mirnet-v2) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | custom academic licence (GitHub shows no standard licence); treat as non-commercial | stale |
| [SCUNet](#scunet) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 | stale |
| [SwinIR](#swinir) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | stale |
| [Zero-DCE and Zero-DCE++](#zero-dce-and-zero-dce) | neural-model | 50 MB | ≤16 GB | cpu, nvidia, phone, browser | non-commercial (academic research only, CC BY-NC 4.0 on the extension repo); the LiteRT port is tagged Apache-2.0 but the weights likely carry the original terms | stale |

## Entries

### BM3D

**classical-method** · by Tampere University (Foi et al.) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: non-commercial (TAU limited licence, research and education only) · released 2007 · maintained

- **What it does:** Block-matching and 3D collaborative filtering, the best-known classical denoiser; the maintained bm3d Python package (4.0.3, September 2024) also handles correlated noise.
- **Good at:** Strong Gaussian denoise without any training; the standard classical baseline.
- **Weak at:** Licence forbids industrial use; slow on large images; assumes a known noise level.
- **What people say:** Practitioners treat BM3D as the classic denoiser to compare against, and one notes that it performs best in an opponent colour space. Users have asked for wavelet support in a related library so they can experiment with BM3D denoising.
- **Links:** [Repo](https://pypi.org/project/bm3d/) · [Home](https://webpages.tuni.fi/foi/GCF-BM3D/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=36799929) · [2](https://news.ycombinator.com/item?id=10009093)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=22913352)

### CAREamics (Noise2Void, N2V2, CARE)

**library** · by CAREamics / Jug lab · small U-Nets, ~1-5M params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: BSD-3-Clause · released 2023-02 · active

- **What it does:** Python library for self-supervised and supervised denoising of microscopy and scientific images; Noise2Void trains on the noisy images alone with no clean targets.
- **Good at:** Denoising when no clean ground truth exists, including 3D stacks; very small trainable models.
- **Weak at:** Assumes noise is independent per pixel, so it fails on structured noise; models are trained per dataset, not general-purpose.
- **Research note (no link, unverified):** Widely used in life-science imaging (Fiji, ZeroCostDL4Mic and BioImage Model Zoo integrations); the original n2v repo is stale (last push 2024-12) and CAREamics is the active successor. I did not find a forum thread to quote.
- **Links:** [Repo](https://github.com/CAREamics/careamics) · [Paper](https://arxiv.org/abs/1811.10980)
- **Popularity:** 162 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/CAREamics/careamics/pull/396) · [2](https://github.com/CAREamics/careamics/pull/180) · [3](https://github.com/CAREamics/careamics/pull/1055) · [4](https://github.com/CAREamics/careamics/pull/240) · [5](https://github.com/CAREamics/careamics/pull/653)

### CLAHE, gamma and multi-scale Retinex (OpenCV)

**classical-method** · by community (OpenCV) · needs about 50 MB of memory (estimate) · runs on cpu, phone, browser, mcu · licence: Apache-2.0 (OpenCV) · released 1987 · maintained

- **What it does:** Histogram equalisation with a contrast limit, gamma curves and Retinex-style illumination correction to brighten dark images with no learned model.
- **Good at:** Instant, tiny, predictable brightening and a sensible preprocessing step before detection or OCR.
- **Weak at:** Raises noise and clips highlights; no understanding of the scene.
- **Research note (no link, unverified):** No substantial fresh community discussion found; used as the baseline all learned enhancers are measured against.
- **Links:** [Repo](https://github.com/opencv/opencv)
- **Popularity:** 91,819 GitHub stars · licence on record: Apache-2.0

### CPGA-Net

**neural-model** · by community (Shyandram); LiteRT port by the LiteRT-Models zoo · 0.025M params · needs about 10 MB of memory (estimate) · runs on cpu, nvidia, phone, browser, npu · licence: MIT · released 2024 · maintained

- **What it does:** A very small low-light enhancement network using a channel prior and gamma correction; the LiteRT port is 0.1 MB in fp16 and the smallest model in its zoo.
- **Good at:** Millisecond-class brightening on phone GPU or NPU and usable on a Raspberry Pi 5 CPU; browser WebGPU build exists.
- **Weak at:** Quality is bounded by its tiny size; no built-in noise handling.
- **Research note (no link, unverified):** Found mostly through the LiteRT port's measured on-device timings, which show it running comfortably on phones, a Pi 5 and WebGPU. No forum discussion found.
- **Links:** [Hugging Face](https://huggingface.co/litert-community/CPGA-Net-LowLight-LiteRT) · [Repo](https://github.com/Shyandram/CPGA-Net-Pytorch)
- **Popularity:** 14 GitHub stars · 151 recent downloads · licence on record: mit

### DarkIR

**neural-model** · by CIDAUT AI · 3.3M (m) and 13M (l) params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT (GitHub code); the Hugging Face weights card says CC-BY-4.0 · released 2025-01 · maintained

- **What it does:** A CVPR 2025 network that fixes low light, noise and motion blur together, which matters because night photos are usually dark and blurred at once.
- **Good at:** Joint enhance and deblur in one small model; a pull request added a CPU fallback.
- **Weak at:** Handles the specific degradations it was trained on; fewer ports than NAFNet.
- **What people say:** Open pull requests focus on CPU fallback and Hugging Face discoverability rather than bug reports. No substantial forum discussion found.
- **Links:** [Hugging Face](https://huggingface.co/Cidaut/DarkIR) · [Repo](https://github.com/cidautai/DarkIR)
- **Discussion:** [1](https://github.com/cidautai/DarkIR/pull/6)
- **Popularity:** 373 GitHub stars · 1 Hugging Face likes · licence on record: cc-by-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “While previous methods address these issues separately, DarkIR proposes the first all-in-one approach for low-light restoration, including illumination, noise, and blur enhancement with a single model.” “In this paper, we present an efficient and robust neural network for multi-task low-light image restoration.” [source](https://huggingface.co/Cidaut/DarkIR)
- **Discussions that name it:** [1](https://github.com/cidautai/DarkIR/pull/4)

### darktable denoise (profiled) and RawTherapee noise reduction

**classical-method** · by darktable and RawTherapee projects · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: GPL-3.0 · released 2011 · active

- **What it does:** Non-local means and wavelet denoisers that use measured noise profiles for over 300 camera models, picking the profile from EXIF camera and ISO and interpolating between ISOs.
- **Good at:** Predictable, fast, camera-aware denoise with no model download; the baseline every AI denoiser is compared with.
- **Weak at:** Less effective than AI denoisers at very high ISO; non-local means is resource heavy.
- **What people say:** In the darktable AI denoising request the reporter said profiled denoise does not do nearly as well as commercial AI denoisers. RawTherapee's long noise-reduction and wavelet threads show users still tune these by hand.
- **Links:** [Repo](https://github.com/RawTherapee/RawTherapee) · [Home](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/denoise-profiled/)
- **Discussion:** [1](https://github.com/darktable-org/darktable/issues/19310) · [2](https://github.com/RawTherapee/RawTherapee/issues/1039)
- **Popularity:** 4,320 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=33454731)

### darktable neural restore

**tool-app** · by darktable project · ONNX models chosen in AI preferences params · memory need unknown · runs on cpu, nvidia, amd, apple · licence: GPL-3.0 (app); each model has its own licence · released 2026 · active

- **What it does:** A darktable module with three tasks: raw denoise on sensor data (Bayer directly, X-Trans after demosaic), denoise on edited images with a strength slider, and 2x or 4x upscale with automatic tiling; outputs a new DNG or TIFF and never touches the original.
- **Good at:** Brings learned raw denoise into a free raw developer with GPU acceleration and batch processing.
- **Weak at:** Slow without a GPU; no full-image preview and no mono sensor support yet; outputs a separate file.
- **What people say:** A maintainer opened a design discussion after early adopters complained the preview patch was too small to judge strength. A photographer shooting live music at very high ISO called raw denoise a godsend after previously buying a commercial licence, while a core developer argued a darkroom-integrated module is too slow and not reproducible across model versions.
- **Links:** [Repo](https://github.com/darktable-org/darktable) · [Home](https://docs.darktable.org/usermanual/development/en/module-reference/utility-modules/shared/neural-restore/)
- **Discussion:** [1](https://github.com/darktable-org/darktable/issues/20922) · [2](https://github.com/darktable-org/darktable/issues/19310)
- **Popularity:** 13,553 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47762121)

### HVI-CIDNet

**neural-model** · by Qingsen Yan, Yixu Feng et al. · a few million params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2025-02 · active

- **What it does:** A low-light enhancer built around a new HVI colour space that separates brightness from colour to avoid colour shifts and noise; won the NTIRE 2025 low-light challenge and has FiveK and 8K UHD checkpoints.
- **Good at:** Colour-faithful enhancement and high-resolution variants; actively updated with a CIDNet+ upgrade.
- **Weak at:** Weights are distributed through Baidu and OneDrive links, which is awkward outside China.
- **What people say:** Users report training trouble, including all-black early outputs on LOLv2-real, runs that fail to reach the paper's results, and a model that would not start its first epoch.
- **Links:** [Repo](https://github.com/Fediory/HVI-CIDNet)
- **Discussion:** [1](https://github.com/Fediory/HVI-CIDNet/issues/16) · [2](https://github.com/Fediory/HVI-CIDNet/issues/51) · [3](https://github.com/Fediory/HVI-CIDNet/issues/45)
- **Popularity:** 857 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/Fediory/HVI-CIDNet/pull/61) · [2](https://github.com/Fediory/HVI-CIDNet/issues/49)

### Intel Open Image Denoise (OIDN)

**library** · by Intel · n/a (trained U-Net filters) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2019 · active

- **What it does:** A denoising library for ray-traced and path-traced renders that removes Monte Carlo noise from few-sample images; supports x86 and ARM64 CPUs and Intel, NVIDIA, AMD and Apple GPUs, with a memory cap parameter that tiles large images.
- **Good at:** Production renderer denoising (Blender and others) on almost any hardware with a permissive licence.
- **Weak at:** Built for rendered images, not camera photos.
- **What people say:** An Apple M1 crash on very high resolution images and older-CPU SSE4.1 crashes show up among the most discussed issues; the original Hacker News launch thread drew a long side discussion about CPUs versus GPUs.
- **Links:** [Repo](https://github.com/RenderKit/oidn) · [Home](https://www.openimagedenoise.org/)
- **Discussion:** [1](https://github.com/RenderKit/oidn/issues/257) · [2](https://news.ycombinator.com/item?id=19034022)
- **Popularity:** 2,131 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41731405) · [2](https://github.com/RenderKit/oidn/issues/140) · [3](https://github.com/RenderKit/oidn/issues/76) · [4](https://github.com/RenderKit/oidn/issues/23) · [5](https://news.ycombinator.com/item?id=23145809)

### Ivme-Denoise-v1

**neural-model** · by IvmeLabs · 2.97M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** A very small blind denoiser whose activations are derived from a Gaussian scale mixture; the card claims it beats DnCNN at lower cost and lands close to DRUNet and Restormer.
- **Good at:** Tiny footprint with permissive licence, for CPU and edge use.
- **Weak at:** Brand new, single-author, and the quality claims are the author's own with no independent testing yet.
- **Research note (no link, unverified):** Too new for substantial discussion; the Hub shows only a small number of downloads and likes so far.
- **Links:** [Hugging Face](https://huggingface.co/IvmeLabs/Ivme-Denoise-v1)
- **Popularity:** 8 Hugging Face likes · 137 recent downloads · licence on record: apache-2.0

### mlx-community NAFNet and Restormer ports

**neural-model** · by community (mlx-community) · NAFNet width64 ~116M; Restormer ~26M params · needs about 1 GB of memory (estimate) · runs on apple · licence: MIT · released 2026-06 · active

- **What it does:** Apple MLX conversions of NAFNet (SIDD denoise, GoPro deblur, REDS) and Restormer real-denoising weights so they run natively on Apple Silicon.
- **Good at:** Running these denoisers on a Mac without PyTorch MPS quirks.
- **Weak at:** Conversions are community-maintained and fp32; tiling logic for big photos is up to you.
- **Research note (no link, unverified):** Very small download counts (a few hundred each) so no real discussion yet.
- **Links:** [Hugging Face](https://huggingface.co/mlx-community/NAFNet-SIDD-width64)
- **Popularity:** 1 Hugging Face likes · 162 recent downloads · licence on record: mit

### NAFNet

**neural-model** · by Megvii Research · ~17M (width32) to ~68M (width64) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: MIT per the README (GitHub reports no standard licence; BasicSR parts are Apache-2.0) · released 2022-04 · maintained

- **What it does:** A simple U-Net style restorer with no conventional activation functions, released with real-camera denoise weights (SIDD) and a deblurring model; community ports now exist for LiteRT, MLX and GGUF.
- **Good at:** Strong real-image denoise and deblur for its cost; permissive licence; easy to port because the ops are simple.
- **Weak at:** Can emit checkerboard artefacts on some inputs and runs out of memory on large images unless tiled; the official repo has been quiet since 2024.
- **What people say:** Issues report checkerboard artefacts in the deblur model and CUDA out-of-memory on large frames; a Hacker News thread argued the 'nonlinear activation free' name is misleading because it still uses a multiplicative nonlinearity.
- **Links:** [Hugging Face](https://huggingface.co/litert-community/NAFNet-SIDD-width32-LiteRT) · [Repo](https://github.com/megvii-research/NAFNet)
- **Discussion:** [1](https://github.com/megvii-research/NAFNet/issues/83) · [2](https://github.com/megvii-research/NAFNet/issues/11) · [3](https://news.ycombinator.com/item?id=32344549)
- **Popularity:** 3,240 GitHub stars · 308 recent downloads · licence on record: mit

### OpenCV fastNlMeansDenoising

**classical-method** · by OpenCV · needs about 0.1 GB of memory (estimate) · runs on cpu, phone · licence: Apache-2.0 · released 2011 · maintained

- **What it does:** A non-local means denoiser in OpenCV for gray and colour images and image sequences, a permissively licensed classical option you can call in one line.
- **Good at:** Dependency-free denoise inside any OpenCV pipeline; fine for light noise and for preprocessing before OCR or detection.
- **Weak at:** Softens fine detail and needs a hand-tuned strength.
- **Research note (no link, unverified):** No substantial fresh community discussion found.
- **Links:** [Repo](https://github.com/opencv/opencv)
- **Popularity:** 91,819 GitHub stars · licence on record: Apache-2.0

### RawNIND and nind-denoise (Natural Image Noise Dataset models)

**neural-model** · by community (Benoit Brummer) · U-Net class (tens of millions) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: GPL-3.0 · released 2019 · maintained

- **What it does:** Denoisers trained on real photographs of the same scene at different ISOs, including a raw-domain model that performs joint denoise and demosaic; a darktable Lua script drove early use and the work fed darktable's neural restore module.
- **Good at:** Real camera noise rather than synthetic noise; the research line behind raw AI denoise in open-source raw developers.
- **Weak at:** Research-grade setup; GPL licence; large raw files are slow without a GPU.
- **What people say:** A darktable feature thread said the Lua prototype of these models was fantastic on real high-ISO shots, and a pixls.us feedback thread tracked its integration.
- **Links:** [Repo](https://github.com/trougnouf/nind-denoise) · [Home](https://commons.wikimedia.org/wiki/Natural_Image_Noise_Dataset)
- **Discussion:** [1](https://github.com/darktable-org/darktable/issues/19310) · [2](https://github.com/trougnouf/nind-denoise/pull/2)
- **Popularity:** 60 GitHub stars · licence on record: GPL-3.0

### Real-ESRGAN

**neural-model** · by xinntao (Xintao Wang) · ~17M (RRDBNet x4) params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: BSD-3-Clause · released 2021-07 · maintained

- **What it does:** Blind restoration and upscaling model trained on synthetic degradation that also removes noise and compression artefacts; ncnn-Vulkan builds run on almost any GPU.
- **Good at:** Cleaning old, compressed or noisy images in one pass; portable executables for non-NVIDIA GPUs and phones.
- **Weak at:** Strong smoothing can erase fine texture and give a plastic look, so it is a poor fit for faithful photo denoising; code last pushed 2024-08.
- **What people say:** Users say it turns small photos into crisp prints with little effort and is a free option for upscaling. It also appears in local mobile upscalers, and one user asks for fine-tuning checkpoints for 8x upsampling. An article warning against AI upscalers lists it alongside Topaz.
- **Links:** [Repo](https://github.com/xinntao/Real-ESRGAN)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43178104) · [2](https://github.com/xinntao/Real-ESRGAN/issues/233) · [3](https://news.ycombinator.com/item?id=47335064) · [4](https://news.ycombinator.com/item?id=46466134)
- **Popularity:** 37,881 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44987329) · [2](https://github.com/xinntao/Real-ESRGAN/issues/403)

### Restormer

**neural-model** · by Syed Waqas Zamir et al. · ~26M params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: MIT · released 2021-11 · maintained

- **What it does:** An efficient transformer for high-resolution restoration with separate models for real denoising, motion deblurring, defocus deblurring and deraining; MLX fp32 ports exist.
- **Good at:** High quality on real noise and blur with a permissive licence.
- **Weak at:** Memory hungry on large images without tiling; setup depends on the old basicsr package.
- **What people say:** Users report setup errors with the basicsr dependency and one thread where the denoise output looked identical to the input for several people.
- **Links:** [Hugging Face](https://huggingface.co/mlx-community/Restormer-real-denoising-fp32) · [Repo](https://github.com/swz30/Restormer)
- **Discussion:** [1](https://github.com/swz30/Restormer/issues/90) · [2](https://github.com/swz30/Restormer/issues/97)
- **Popularity:** 2,690 GitHub stars · licence on record: mit
- **Discussions that name it:** [1](https://github.com/swz30/Restormer/issues/92) · [2](https://github.com/swz30/Restormer/issues/33) · [3](https://github.com/swz30/Restormer/issues/121)

### Retinexformer

**neural-model** · by Yuanhao Cai et al. · ~1.6M params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2023-03 · active

- **What it does:** A one-stage Retinex-based transformer for low-light enhancement that also estimates and corrects corruptions; repeated winner of NTIRE low-light challenges and still updated in late 2026.
- **Good at:** Strong results for a few million parameters; permissive licence; a CPU demo flag exists.
- **Weak at:** Training reproduction is sensitive and some users report not matching published numbers.
- **What people say:** The most discussed issues are state-dict loading errors and users unable to reproduce published training results, plus a large share of Chinese-language threads showing a broad user base.
- **Links:** [Hugging Face](https://huggingface.co/CaiYuanhao/Retinexformer) · [Repo](https://github.com/caiyuanhao1998/Retinexformer)
- **Discussion:** [1](https://github.com/caiyuanhao1998/Retinexformer/issues/123) · [2](https://github.com/caiyuanhao1998/Retinexformer/issues/3)
- **Popularity:** 1,583 GitHub stars · 3 Hugging Face likes · 140 recent downloads · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Retinexformer enhances low-light images using a one-stage Retinex-based framework.” [source](https://huggingface.co/CaiYuanhao/Retinexformer)
- **Discussions that name it:** [1](https://github.com/caiyuanhao1998/Retinexformer/issues/35) · [2](https://github.com/caiyuanhao1998/Retinexformer/issues/143) · [3](https://github.com/caiyuanhao1998/Retinexformer/issues/81)

### SCI (Self-Calibrated Illumination)

**neural-model** · by Long Ma et al. · under 0.001M at inference params · needs about 10 MB of memory (estimate) · runs on cpu, nvidia, phone · licence: not stated (no licence file) · released 2022-04 · maintained

- **What it does:** A CVPR 2022 method that trains a multi-stage illumination estimator but keeps only a single tiny stage at test time, giving very fast low-light enhancement.
- **Good at:** Among the lightest learned enhancers; stable across scenes.
- **Weak at:** No licence, so it is unsafe for products; little noise suppression.
- **What people say:** A pull request adds a Docker environment and a Cog-based web demo so others can run the model more easily.
- **Links:** [Repo](https://github.com/vis-opt-group/SCI)
- **Discussion:** [1](https://github.com/vis-opt-group/SCI/pull/2)
- **Popularity:** 625 GitHub stars

### KAIR toolbox: DnCNN, FFDNet and DRUNet

**library** · by Kai Zhang (ETH Zurich) · 0.6M (DnCNN) to ~32M (DRUNet) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: MIT (KAIR and DPIR) · released 2017 · stale

- **What it does:** A PyTorch training and test collection for classic CNN denoisers; DnCNN and FFDNet are tiny and DRUNet is a stronger plug-and-play denoiser prior. Qualcomm AI Hub also publishes a phone-ready DnCNN under MIT.
- **Good at:** Very small, well understood denoisers you can retrain on your own noise; DnCNN fits on microcontroller-class budgets only in pruned form but phones easily.
- **Weak at:** Gaussian-noise trained models are weaker on real camera noise than the newer blind denoisers.
- **Research note (no link, unverified):** Used mainly as a reference and as a baseline in newer papers, for example a 2026 three-million-parameter denoiser compares itself against DnCNN. No substantial fresh community discussion found.
- **Links:** [Hugging Face](https://huggingface.co/qualcomm/DnCNN) · [Repo](https://github.com/cszn/KAIR)
- **Popularity:** 3,534 GitHub stars · 1 Hugging Face likes · licence on record: mit
- **Discussions that name it:** [1](https://github.com/cszn/KAIR/issues/99) · [2](https://github.com/cszn/KAIR/issues/31) · [3](https://github.com/cszn/KAIR/issues/84) · [4](https://github.com/cszn/KAIR/issues/108) · [5](https://github.com/cszn/KAIR/issues/147)

### Learning to See in the Dark (SID)

**neural-model** · by Chen Chen, Qifeng Chen, Jia Xu, Vladlen Koltun · ~8M params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2018-05 · superseded

- **What it does:** The pioneering raw-to-RGB network that turns extremely dark short-exposure raw frames into clean images, with the SID dataset that most later work uses.
- **Good at:** Shows what learned raw processing can do in near darkness; very permissive.
- **Weak at:** Tied to specific camera sensors and amplification ratios; later methods are much better and simpler to use.
- **Research note (no link, unverified):** Still cited as the origin of learned raw low-light work and starred more than 5,000 times; no active community discussion found.
- **Links:** [Repo](https://github.com/cchen156/Learning-to-See-in-the-Dark)
- **Popularity:** 5,568 GitHub stars · licence on record: MIT

### MIRNet and MIRNet-v2

**neural-model** · by Syed Waqas Zamir et al. (Inception Institute) · ~6M (MIRNet-v2) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: custom academic licence (GitHub shows no standard licence); treat as non-commercial · released 2020 · stale

- **What it does:** Multi-scale residual network for denoising, low-light enhancement and deblurring; the Keras example port made it the common tutorial model for low-light enhancement.
- **Good at:** Joint low-light and denoise in one small network; easy Keras tutorial path.
- **Weak at:** Superseded by Restormer, NAFNet and Retinexformer; repository untouched since 2024-04.
- **Research note (no link, unverified):** Mostly encountered through the keras-io low-light tutorial (dozens of Hub likes) rather than fresh discussion.
- **Links:** [Hugging Face](https://huggingface.co/keras-io/lowlight-enhance-mirnet) · [Repo](https://github.com/swz30/MIRNetv2)
- **Popularity:** 489 GitHub stars · 35 Hugging Face likes · 49 recent downloads

### SCUNet

**neural-model** · by Kai Zhang et al. · ~15M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 · released 2022-03 · stale

- **What it does:** A Swin-Conv-UNet blind denoiser trained on synthetic degradations so it handles unknown real-world noise; LiteRT, GGUF, CoreML, ONNX and MLX ports exist.
- **Good at:** Blind denoise of JPEGs and phone photos without knowing the noise level; permissive licence; easy to run through tiling.
- **Weak at:** Can smooth real skin texture; ONNX export with dynamic sizes is fiddly.
- **What people say:** One user warns it flattens skin texture when used to shrink or clean portraits, then found the result changed when the tile size was returned to default. Others struggle with ONNX export.
- **Links:** [Hugging Face](https://huggingface.co/Binjia/scunet-color-real-psnr-litert) · [Repo](https://github.com/cszn/SCUNet)
- **Discussion:** [1](https://github.com/cszn/SCUNet/issues/30) · [2](https://github.com/cszn/SCUNet/issues/25)
- **Popularity:** 839 GitHub stars · 815 recent downloads · licence on record: apache-2.0

### SwinIR

**neural-model** · by Jingyun Liang et al. · ~12M params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2021-08 · stale

- **What it does:** Swin-transformer restoration for denoising, JPEG artefact removal and super-resolution; widely used as a baseline and a building block.
- **Good at:** Reliable gray and colour denoise and compression-artefact cleanup with a long track record.
- **Weak at:** Surpassed by Restormer, NAFNet and SCUNet on real noise; last repo update May 2024.
- **Research note (no link, unverified):** Mostly encountered as a baseline and as the SR option in upscaler apps; no substantial fresh community discussion found.
- **Links:** [Repo](https://github.com/JingyunLiang/SwinIR)
- **Popularity:** 5,643 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “In this paper, we propose a strong baseline model SwinIR for image restoration based on the Swin Transformer.” “SwinIR consists of three parts: shallow feature extraction, deep feature extraction and high-quality image reconstruction.” [source](https://github.com/JingyunLiang/SwinIR)
- **When to use it, from the project's page** (picked by a model, not rewritten): “We conduct experiments on three representative tasks: image super-resolution (including classical, lightweight and real-world image super-resolution), image denoising (including grayscale and color image denoising) and JPEG compression artifact reduction.” [source](https://github.com/JingyunLiang/SwinIR)

### Zero-DCE and Zero-DCE++

**neural-model** · by Chongyi Li et al. · ~79K (Zero-DCE) and ~10K (Zero-DCE++) params · needs about 50 MB of memory (estimate) · runs on cpu, nvidia, phone, browser · licence: non-commercial (academic research only, CC BY-NC 4.0 on the extension repo); the LiteRT port is tagged Apache-2.0 but the weights likely carry the original terms · released 2020-01 · stale

- **What it does:** A tiny network that predicts per-pixel brightness curves to lift dark images without paired training data; the ++ version is built to run on mobile.
- **Good at:** Extremely light, real-time brightening; trivial to deploy on phones, browsers and the web.
- **Weak at:** Amplifies noise and block artefacts and leaves colour bands, as the author admits; licence is non-commercial.
- **What people say:** A user compared it with a commercial editor's plain brightness boost and found it not obviously better; the author answered that Zero-DCE cannot handle noise, blocking and artefacts and a product would need to couple it with denoising.
- **Links:** [Hugging Face](https://huggingface.co/mlboydaisuke/zero-dce-litert) · [Repo](https://github.com/Li-Chongyi/Zero-DCE)
- **Discussion:** [1](https://github.com/Li-Chongyi/Zero-DCE/issues/4)
- **Popularity:** 1,096 GitHub stars · 1 Hugging Face likes · 579 recent downloads · licence on record: apache-2.0

## Where to watch

- github.com/darktable-org/darktable (neural restore threads)
- discuss.pixls.us
- github.com/mv-lab/AISP (NTIRE challenge code)
- NTIRE low-light challenge reports at CVPR
- github.com/deepinv/deepinv
- huggingface.co/litert-community and huggingface.co/mlx-community for ports
