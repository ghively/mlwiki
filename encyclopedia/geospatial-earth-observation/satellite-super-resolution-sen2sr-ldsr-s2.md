# Satellite super-resolution (SEN2SR, LDSR-S2)

*Family: [Geospatial & earth observation](README.md) · 11 entries · maturity: moving-fast · researched 2026-12-02*

Increases the apparent spatial resolution of satellite images, for example turning Sentinel-2 10 m and 20 m bands into 2.5 m or 5 m imagery, using neural networks (single-image or multi-frame) or classical sharpening.

**Uses:** Sharper Sentinel-2 images for visual interpretation and field-scale mapping; Harmonising bands to one grid for downstream models; Boosting small-object detection when only free imagery is available; Pan-sharpening and multi-sensor fusion; Research on trustworthy generative restoration

## State of play

The most active open line is ESA OpenSR: SEN2SR (a lightweight U-Net-like Lite model and a Mamba-based full model, CC0) and LDSR-S2 (a latent diffusion model for RGB plus near-infrared) both reach 2.5 m from Sentinel-2. Other options include Ai2's Satlas ESRGAN models that power a global SR map, EVOLAND's 5 m model trained on Sen2Venus pairs, and older research code (DSen2, SR4RS, HighRes-Net). The main caveat is that these models invent plausible detail: users report strong hallucination in dense urban areas, and results depend on radiometric preprocessing (a Lite model produced broken images when inputs were not scaled by 10,000). Evidence for downstream accuracy gains is thin, so project teams build benchmarks such as OpenSR-test. Multi-frame super-resolution from several revisits is more physically grounded but less packaged. Full-size models can fit 16 GB, but Mamba variants need a recent CUDA toolchain.

## What's still missing

No open super-resolution model is validated against real 2.5 m ground truth at global scale, and none of them gives dependable per-pixel uncertainty; the ones that look best also hallucinate most in cities.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [EVOLAND sentinel2_superresolution](#evoland-sentinel2_superresolution) | neural-model | 3 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [Landsat-8 and Sentinel-2 harmonization and super-resolution](#landsat-8-and-sentinel-2-harmonization-and-super-resolution) | neural-model | 3 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [LDSR-S2 (opensr-model)](#ldsr-s2-opensr-model) | neural-model | 6 GB | ≤16 GB | nvidia, cpu | MIT base repository with a CompVis-derived file (see LICENSE) | active |
| [Pan-sharpening and interpolation (Orfeo ToolBox, bicubic or Lanczos)](#pan-sharpening-and-interpolation-orfeo-toolbox-bicubic-or-lanczos) | classical-method | 1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Satlas super-resolution (ESRGAN family)](#satlas-super-resolution-esrgan-family) | neural-model | 3 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [SEN2SR (SEN2SRLite and SEN2SR)](#sen2sr-sen2srlite-and-sen2sr) | neural-model | 4 GB | ≤16 GB | cpu, nvidia | CC0-1.0 | active |
| [SR4RS](#sr4rs) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [DSen2](#dsen2) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | GPL-3.0 | superseded |
| [HighRes-Net and WorldStrat](#highres-net-and-worldstrat) | neural-model | 4 GB | ≤16 GB | nvidia | HighRes-Net licence unspecified on GitHub; WorldStrat dataset BSD-3-Clause | stale |
| [L1BSR](#l1bsr) | neural-model | 3 GB | ≤16 GB | nvidia, cpu | GPL-3.0 | stale |
| [opensr-test](#opensr-test) | library | 1 GB | ≤16 GB | cpu | MIT | stale |

## Entries

### EVOLAND sentinel2_superresolution

**neural-model** · by EVOLAND Horizon Europe project (CESBIO / CNES) · single-image network trained on Sen2Venus params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2024-03 · maintained

- **What it does:** Generates 5 m imagery for ten Sentinel-2 bands from Theia L2A products using a network trained on Venus-Sentinel-2 pairs (the Sen2Venus dataset), with extra models in the repository.
- **Good at:** Radiometrically faithful 5 m super-resolution across ten bands, including the 20 m ones.
- **Weak at:** Install pulls from a French GitLab with a GPU extra that can fail; expects L2A in Theia format.
- **What people say:** One issue is a pip installation failure for the GPU extra due to a redirect; another clarifies radiometric offsets are not applied beforehand.
- **Links:** [Repo](https://github.com/Evoland-Land-Monitoring-Evolution/sentinel2_superresolution)
- **Discussion:** [1](https://github.com/Evoland-Land-Monitoring-Evolution/sentinel2_superresolution/issues/2) · [2](https://github.com/Evoland-Land-Monitoring-Evolution/sentinel2_superresolution/issues/7)
- **Popularity:** 117 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/Evoland-Land-Monitoring-Evolution/sentinel2_superresolution/issues/9) · [2](https://github.com/Evoland-Land-Monitoring-Evolution/sentinel2_superresolution/issues/10)

### Landsat-8 and Sentinel-2 harmonization and super-resolution

**neural-model** · by venkatesh-thiru (GitHub) · small CNN params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2024-12 · maintained

- **What it does:** Code for a deep-learning method that harmonises Landsat-8 imagery to Sentinel-2 characteristics and increases its resolution.
- **Good at:** Building denser multi-sensor time series.
- **Weak at:** Research code, single-author repo.
- **What people say:** One user reports that the loss and plotting modules named in the inference code cannot be found in the repo as published.
- **Links:** [Repo](https://github.com/venkatesh-thiru/Deep-Harmonization)
- **Discussion:** [1](https://github.com/venkatesh-thiru/Deep-Harmonization/issues/2)
- **Popularity:** 40 GitHub stars · licence on record: MIT

### LDSR-S2 (opensr-model)

**neural-model** · by ESA OpenSR · latent diffusion model, RGB plus NIR params · needs about 6 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT base repository with a CompVis-derived file (see LICENSE) · released 2023-10 · active

- **What it does:** A latent diffusion super-resolution model for Sentinel-2 RGB and NIR bands, with a few-step DPM-Solver++ sampler by default and uncertainty-aware tooling.
- **Good at:** Higher-fidelity RGB-NIR super-resolution with measurable uncertainty; used together with SEN2SR for the other bands.
- **Weak at:** Diffusion sampling is slower than a feed-forward model; hallucination risk; tiling issues on large scenes.
- **What people say:** Issues report mamba-ssm taking very long to build on Colab (the maintainer removed that dependency for this notebook), patches missing on large-scene processing, and questions about data splits.
- **Links:** [Repo](https://github.com/ESAOpenSR/opensr-model)
- **Discussion:** [1](https://github.com/ESAOpenSR/opensr-model/issues/19) · [2](https://github.com/ESAOpenSR/opensr-model/issues/20)
- **Popularity:** 159 GitHub stars
- **Discussions that name it:** [1](https://github.com/ESAOpenSR/opensr-model/issues/17)

### Pan-sharpening and interpolation (Orfeo ToolBox, bicubic or Lanczos)

**classical-method** · by Orfeo ToolBox community · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2015 · active

- **What it does:** Standard non-neural resolution enhancement: resampling and pan-sharpening applications that fuse a high-resolution panchromatic band with multispectral bands.
- **Good at:** Spectrally faithful and deterministic, with no hallucinated structures.
- **Weak at:** Needs a panchromatic band for sharpening; interpolation only smooths.
- **What people say:** One practitioner argues that interpolation-based 'superresolution' only increases edge response and adds no real resolution, which is the concern with plain resampling and pan-sharpening.
- **Links:** [Repo](https://github.com/orfeotoolbox/OTB)
- **Discussion:** [1](https://news.ycombinator.com/item?id=34836651)
- **Popularity:** 397 GitHub stars · licence on record: Apache-2.0

### Satlas super-resolution (ESRGAN family)

**neural-model** · by Allen Institute for AI (Ai2) · ESRGAN-style generators params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2023-07 · maintained

- **What it does:** Training and inference code and weights for the single-image and multi-image models that generate the global Satlas super-resolution map from Sentinel-2.
- **Good at:** Strong visual results in rural and suburban areas; weights and training sets are published.
- **Weak at:** Hallucination in dense urban areas.
- **What people say:** A researcher reported that, in dense built-up parts of Buenos Aires, the released ESRGAN checkpoint hallucinated heavily and differed greatly from the Satlas map shown on the website.
- **Links:** [Repo](https://github.com/allenai/satlas-super-resolution)
- **Discussion:** [1](https://github.com/allenai/satlas-super-resolution/issues/27)
- **Popularity:** 349 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/allenai/satlas-super-resolution/issues/5) · [2](https://github.com/allenai/satlas-super-resolution/issues/41) · [3](https://github.com/allenai/satlas-super-resolution/issues/19)

### SEN2SR (SEN2SRLite and SEN2SR)

**neural-model** · by ESA OpenSR (IPL-UV, University of Valencia, and partners) · Lite model very small (~10 MB), full Mamba model ~0.6 GB params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: CC0-1.0 · released 2025-05 · active

- **What it does:** A Python package (pip install sen2sr) that super-resolves Sentinel-2 bands to 2.5 m using neural models trained for radiometric and spatial consistency. The Lite version runs on CPU; the full version uses the Mamba architecture and needs a CUDA 12 GPU.
- **Good at:** Consistent multi-band super-resolution that preserves original band values; colab notebooks available; CC0 licence.
- **Weak at:** Full model needs mamba-ssm with a GPU build, which is slow to install; no ground truth at 2.5 m means gains are hard to verify.
- **What people say:** An early user got broken images until noticing the input must be divided by 10,000; another asked about vegetation-boundary detection and was told boundaries are enhanced but that using LDSR-S2 for RGB-NIR plus SEN2SR for the rest is the recommended route. Maintainers invite reports on downstream tasks.
- **Links:** [Hugging Face](https://huggingface.co/tacofoundation/SEN2SR) · [Repo](https://github.com/ESAOpenSR/SEN2SR)
- **Discussion:** [1](https://github.com/ESAOpenSR/SEN2SR/issues/3) · [2](https://github.com/ESAOpenSR/SEN2SR/issues/4)
- **Popularity:** 210 GitHub stars · 5 Hugging Face likes · licence on record: cc0-1.0
- **Discussions that name it:** [1](https://github.com/ESAOpenSR/SEN2SR/issues/1) · [2](https://github.com/ESAOpenSR/SEN2SR/issues/2)

### SR4RS

**neural-model** · by Remi Cresson (INRAE) with Orfeo ToolBox and OTBTF · GAN generator, small to medium params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2020-03 · maintained

- **What it does:** An open tool for training and applying super-resolution to remote sensing images, with a pretrained model that turns Sentinel-2 into 1.5 m style imagery learned from pansharpened SPOT-6/7.
- **Good at:** Easy to retrain for your own sensor pair via OTBTF; docker images provided.
- **Weak at:** Requires OTBTF and docker; a sharp-looking output may not be spectrally faithful.
- **What people say:** Issues include a user getting poor results from the saved model on their own Sentinel-2 data and GPU kernel compatibility errors in training.
- **Links:** [Repo](https://github.com/remicres/sr4rs)
- **Discussion:** [1](https://github.com/remicres/sr4rs/issues/57) · [2](https://github.com/remicres/sr4rs/issues/26)
- **Popularity:** 216 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/remicres/sr4rs/issues/54) · [2](https://github.com/remicres/sr4rs/issues/37) · [3](https://github.com/remicres/sr4rs/issues/46)

### DSen2

**neural-model** · by Charis Lanaras et al. (ETH Zurich) · residual CNN (~few million) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: GPL-3.0 · released 2018-03 · superseded

- **What it does:** An early deep residual network that super-resolves the 20 m and 60 m Sentinel-2 bands to 10 m using the 10 m bands as guidance.
- **Good at:** A small, reproducible baseline for band sharpening.
- **Weak at:** Old Keras code and no packaged install; targets 10 m, not 2.5 m.
- **What people say:** Early issues are about installation steps and demo errors; replaced by SEN2SR in practice.
- **Links:** [Repo](https://github.com/lanha/DSen2)
- **Discussion:** [1](https://github.com/lanha/DSen2/issues/4)
- **Popularity:** 274 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/lanha/DSen2/issues/8) · [2](https://github.com/lanha/DSen2/issues/11) · [3](https://github.com/lanha/DSen2/issues/32)

### HighRes-Net and WorldStrat

**neural-model** · by ServiceNow Research and WorldStrat authors · multi-frame fusion network params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: HighRes-Net licence unspecified on GitHub; WorldStrat dataset BSD-3-Clause · released 2019 · stale

- **What it does:** A multi-frame super-resolution network that fuses several low-resolution revisits into one sharper frame, plus the WorldStrat dataset that pairs Sentinel-2 time series with high-resolution imagery.
- **Good at:** Physically grounded detail recovery from multiple dates.
- **Weak at:** Research code, not maintained since about 2022.
- **Links:** [Repo](https://github.com/ServiceNow/HighRes-Net)
- **Popularity:** 289 GitHub stars
- **Discussions that name it:** [1](https://github.com/ServiceNow/HighRes-net/issues/7) · [2](https://github.com/ServiceNow/HighRes-net/issues/1) · [3](https://github.com/ServiceNow/HighRes-net/issues/12) · [4](https://github.com/ServiceNow/HighRes-net/issues/9) · [5](https://github.com/ServiceNow/HighRes-net/issues/15)

### L1BSR

**neural-model** · by Centre Borelli (ENS Paris-Saclay) · single-image SR network params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: GPL-3.0 · released 2023-06 · stale

- **What it does:** Self-supervised single-image super-resolution for Sentinel-2 L1B imagery that exploits detector overlap and band parallax to avoid needing high-resolution ground truth.
- **Good at:** A ground-truth-free approach for real Sentinel-2 data.
- **Weak at:** Works on L1B products which few people have; not updated since 2023.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/centreborelli/L1BSR)
- **Popularity:** 42 GitHub stars · licence on record: GPL-3.0

### opensr-test

**library** · by ESA OpenSR · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2023-07 · stale

- **What it does:** A benchmark and metric toolkit for real-world Sentinel-2 super-resolution, built to check consistency and hallucination rather than just sharpness.
- **Good at:** Checking whether a super-resolution model invents detail before trusting its output.
- **Weak at:** Last updated in 2025; focuses on Sentinel-2.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/ESAOpenSR/opensr-test)
- **Popularity:** 58 GitHub stars · licence on record: MIT

## Where to watch

- ESAOpenSR GitHub org and the OpenSR workshops
- Ai2 Satlas
- Hugging Face tag for super-resolution plus Sentinel-2
- EVOLAND and CESBIO
- IEEE GRSS super-resolution challenges
