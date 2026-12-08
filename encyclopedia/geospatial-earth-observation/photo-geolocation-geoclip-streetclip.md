# Photo geolocation (GeoCLIP, StreetCLIP)

*Family: [Geospatial & earth observation](README.md) · 13 entries · maturity: moving-fast · researched 2026-12-02*

Estimates where on Earth a ground-level photo was taken, either as a GPS coordinate, a country/city label, or a probability map, by matching the image against learned location representations or an indexed set of street-view images.

**Uses:** OSINT and journalism verification of where a photo or video was shot; Tagging untagged personal photo libraries with a rough location; Visual place recognition and relocalization against a street-level image index; Geo-aware image search and dataset curation; GeoGuessr-style research and game bots

## State of play

Open geolocation models fall into two families. Global models (GeoCLIP, StreetCLIP, the OSV-5M baseline, PLONK) take any photo and return a coordinate or a country/region guess; they are small (tens of millions to a few hundred million parameters) and run on a laptop GPU or CPU. Retrieval pipelines (CosPlace, EigenPlaces, SALAD, MegaLoc, and OSINT tools built on them such as Netryx) match a photo against a pre-built index of street-view panoramas and can reach street level, but only inside areas you have indexed. The strongest published global system, PIGEON/PIGEOTTO, keeps its weights behind a request process for privacy reasons, so it is not a drop-in open model. Licences are a recurring friction: StreetCLIP is non-commercial and several OSINT tools ship without a licence file. Cloud services (Gemini or GPT-based pipelines, Picarta, GeoSpy) are left out of this catalog.

## What's still missing

No open, high-quality global model fine-tuned from a modern vision-language model is available as weights: PIGEON/PIGEOTTO weights are request-only, and the strongest results in the literature rely on closed multimodal APIs. There is also no permissively licensed street-level retrieval index; every open tool makes you crawl and index your own panoramas.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Community GeoGuessr classifiers on the Hub](#community-geoguessr-classifiers-on-the-hub) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | varies per repository (check each card) | active |
| [CosPlace](#cosplace) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [EigenPlaces](#eigenplaces) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [EXIF GPS extraction (ExifLooter and ExifTool)](#exif-gps-extraction-exiflooter-and-exiftool) | classical-method | 0.1 GB | ≤16 GB | cpu, phone | ExifLooter Apache-2.0; ExifTool is Perl open source | active |
| [GeoCLIP](#geoclip) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, browser | MIT | maintained |
| [GeoCLIP ONNX (Xenova build)](#geoclip-onnx-xenova-build) | neural-model | 4 GB | ≤16 GB | browser, cpu | MIT | maintained |
| [MegaLoc](#megaloc) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [Netryx Astra V2](#netryx-astra-v2) | tool-app | ? | ? | nvidia, apple, amd, cpu | no licence file found on the repo (README calls it open source); depends on MASt3R, which is non-commercial | active |
| [PLONK (Around the World in 80 Timesteps)](#plonk-around-the-world-in-80-timesteps) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [SALAD](#salad) | neural-model | 3 GB | ≤16 GB | cpu, nvidia | GPL-3.0 | maintained |
| [Netryx (original, CosPlace + ALIKED/DISK + LightGlue)](#netryx-original-cosplace--alikeddisk--lightglue) | tool-app | ? | ? | nvidia, apple, amd, cpu | MIT | superseded |
| [OSV-5M baseline](#osv-5m-baseline) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [StreetCLIP](#streetclip) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, browser | CC-BY-NC-4.0 (non-commercial) | stale |

## Entries

### Community GeoGuessr classifiers on the Hub

**neural-model** · by community (various) · small to base-sized classifiers (ConvNeXt V2, ViT, SigLIP-class) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: varies per repository (check each card) · released 2024 · active

- **What it does:** Country or region classifiers fine-tuned on street-view or GeoGuessr-style screenshots, for example prithivMLmods/GeoGuessr-55 and several ConvNeXt V2 and ViT fine-tunes.
- **Good at:** Fast, tiny country-level guesses that can be fine-tuned further on a small GPU.
- **Weak at:** Country-level only, quality varies widely, training data provenance is often unstated.
- **Research note (no link, unverified):** Download counts are small (tens to low hundreds), so they read as hobby projects and course work rather than established tools.
- **Links:** [Hugging Face](https://huggingface.co/prithivMLmods/GeoGuessr-55)
- **Family** (as declared on Hugging Face): fine-tuned from [SigLIP 2 (as a pet-breed backbone or zero-shot classifier)](../long-tail-domains/pet-breed-and-animal-pose.md#siglip-2-as-a-pet-breed-backbone-or-zero-shot-classifier)
- **Popularity:** 5 Hugging Face likes · 172 recent downloads · licence on record: apache-2.0

### CosPlace

**neural-model** · by Gabriele Berton et al. (Politecnico di Torino) · ResNet-50 class backbone, 512-d descriptors params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022-03 · maintained

- **What it does:** A visual place recognition model that turns a photo into a 512-dimensional descriptor for nearest-neighbour search over geotagged images; trained on a large street-view dataset in a way that scales to big areas.
- **Good at:** Cheap, fast global descriptors for large street-level indexes.
- **Weak at:** Older than EigenPlaces and MegaLoc and less robust to viewpoint change.
- **What people say:** Still the retrieval stage in the first Netryx tool, where users ask where to download the index shards. Little other discussion found.
- **Links:** [Repo](https://github.com/gmberton/CosPlace)
- **Discussion:** [1](https://github.com/sparkyniner/Netryx-OpenSource-Next-Gen-Street-Level-Geolocation/issues/4)
- **Popularity:** 405 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/gmberton/CosPlace/issues/52) · [2](https://github.com/gmberton/CosPlace/issues/42) · [3](https://github.com/gmberton/CosPlace/issues/32) · [4](https://github.com/gmberton/CosPlace/issues/18) · [5](https://github.com/gmberton/CosPlace/issues/54)

### EigenPlaces

**neural-model** · by Gabriele Berton et al. (Politecnico di Torino) · ResNet or ViT backbones, descriptors of a few hundred dims params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023-07 · maintained

- **What it does:** A place recognition model trained to be robust to viewpoint change by clustering training images by viewing direction.
- **Good at:** Matching photos taken from a different angle than the reference images.
- **Weak at:** Like other retrieval models, only as good as the geotagged index you search.
- **What people say:** Users report they could not reproduce the paper's ResNet-50 recall on the SF-XL test, with a noticeable gap to the published numbers. Others ask how to build a training set from car-mounted cameras rather than panoramas, and one reports that the MultiSimilarity loss stayed at zero.
- **Links:** [Repo](https://github.com/gmberton/EigenPlaces)
- **Discussion:** [1](https://github.com/gmberton/EigenPlaces/issues/3) · [2](https://github.com/gmberton/EigenPlaces/issues/4) · [3](https://github.com/gmberton/EigenPlaces/issues/14) · [4](https://github.com/gmberton/EigenPlaces/issues/8) · [5](https://github.com/gmberton/EigenPlaces/issues/15)
- **Popularity:** 169 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/gmberton/EigenPlaces/issues/6)

### EXIF GPS extraction (ExifLooter and ExifTool)

**classical-method** · by community / Phil Harvey (ExifTool) · needs about 0.1 GB of memory (estimate) · runs on cpu, phone · licence: ExifLooter Apache-2.0; ExifTool is Perl open source · released unknown · active

- **What it does:** The non-ML first step: read GPS and timestamp tags embedded in the image file. ExifLooter scans URLs or folders for geolocation metadata and can look coordinates up on OpenStreetMap.
- **Good at:** Instant, exact location when a photo still carries its original metadata.
- **Weak at:** Most social platforms strip metadata, so it often returns nothing.
- **What people say:** Users of exifLooter hit install and run problems, including 'command not found' after a go install and a 'package is not in GOROOT' error on Go 1.18. One user was also unsure what its 'not Vulnerable' output meant on 360-camera images.
- **Links:** [Repo](https://github.com/aydinnyunus/exifLooter)
- **Discussion:** [1](https://github.com/aydinnyunus/exifLooter/issues/5) · [2](https://github.com/aydinnyunus/exifLooter/issues/2) · [3](https://github.com/aydinnyunus/exifLooter/issues/3)
- **Popularity:** 503 GitHub stars · licence on record: Apache-2.0

### GeoCLIP

**neural-model** · by UCF Center for Research in Computer Vision (Vivanco Cepeda, Nayak, Shah) · CLIP ViT-L/14 image tower plus ~9M location encoder params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: MIT · released 2023-09 · maintained

- **What it does:** Contrastively aligns photos with GPS coordinates: a GPS encoder turns candidate locations into CLIP-style embeddings and the model ranks a gallery of coordinates for each image. Installs with `pip install geoclip` and returns top-k coordinates with probabilities.
- **Good at:** Quick, small, worldwide coordinate guesses from a single photo; the GPS location encoder is reusable on its own as a location feature for other models.
- **Weak at:** Coarse (city or region level) rather than street level; accuracy drops on indoor, close-up or generic scenes with no regional cues.
- **What people say:** Issues on the repo are mostly about reproducing benchmark splits and the loss function, which suggests people mainly use it as a research baseline. Community ports exist, including an ONNX build for transformers.js and a Core ML macOS app.
- **Links:** [Hugging Face](https://huggingface.co/MVRL/geoclip-location-encoder) · [Repo](https://github.com/VicenteVivan/geo-clip) · [Paper](https://arxiv.org/abs/2309.16020)
- **Discussion:** [1](https://github.com/VicenteVivan/geo-clip/issues/14) · [2](https://github.com/VicenteVivan/geo-clip/issues/22)
- **Popularity:** 423 GitHub stars · 91 recent downloads · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/VicenteVivan/geo-clip/issues/8) · [2](https://github.com/VicenteVivan/geo-clip/issues/9) · [3](https://github.com/VicenteVivan/geo-clip/issues/6)

### GeoCLIP ONNX (Xenova build)

**neural-model** · by community (Xenova / Hugging Face) · ~0.4B (CLIP ViT-L/14 based) params · needs about 4 GB of memory (estimate) · runs on browser, cpu · licence: MIT · released 2024-05 · maintained

- **What it does:** An ONNX conversion of GeoCLIP so it can run in the browser or Node through transformers.js, with no Python or server.
- **Good at:** Private, client-side geolocation demos where the photo never leaves the machine.
- **Weak at:** Large download for a browser (file set is about 3.3 GB across formats); slower than native PyTorch on a GPU.
- **Research note (no link, unverified):** Little discussion found beyond the model page; it is mainly used as a building block for web demos.
- **Links:** [Hugging Face](https://huggingface.co/Xenova/geoclip-large-patch14)
- **Popularity:** 6 Hugging Face likes · 915 recent downloads · licence on record: mit

### MegaLoc

**neural-model** · by Gabriele Berton, Carlo Masone (Politecnico di Torino) · DINOv2 ViT-B/14 backbone plus aggregator (~0.1B) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2025-02 · maintained

- **What it does:** A single image-retrieval model trained across six place-recognition datasets (indoor, outdoor, day, night, seasonal). It turns a photo into a compact descriptor you search against an index of geotagged images. Loads through torch.hub.
- **Good at:** Finding the right neighbourhood for a query photo when you hold a geotagged reference set; robust across conditions.
- **Weak at:** Needs your own reference index; train code and data were not released at first, and one user could not reproduce a published recall figure.
- **What people say:** Used as the retrieval stage in newer OSINT tools. Issues ask for training code, fine-tuning help and a Hugging Face release; one user could not reproduce the numbers on the Baidu Mall dataset.
- **Links:** [Repo](https://github.com/gmberton/MegaLoc)
- **Discussion:** [1](https://github.com/gmberton/MegaLoc/issues/13) · [2](https://github.com/gmberton/MegaLoc/issues/5)
- **Popularity:** 335 GitHub stars · licence on record: MIT

### Netryx Astra V2

**tool-app** · by community (sparkyniner) · MegaLoc (DINOv2 ViT-B/14) plus MASt3R matcher params · memory need unknown · runs on nvidia, apple, amd, cpu · licence: no licence file found on the repo (README calls it open source); depends on MASt3R, which is non-commercial · released 2026-03 · active

- **What it does:** A local-first street-level geolocator. It indexes street-view panoramas for an area you choose, retrieves candidates with MegaLoc, then confirms the match with MASt3R dense 3D matching and a spatial-consensus step, returning coordinates down to a few meters.
- **Good at:** Pinpointing exactly where a photo or video frame was shot inside a city you have indexed, with no cloud calls.
- **Weak at:** Only works where you have built an index; indexing is slow and can miss panoramas; the ambition ('sub-50 m, no landmarks needed') is a project claim, not independently confirmed; licence is unclear.
- **What people say:** Users report setup pain on Windows (model downloads, index generation, Triton compile) and an index with large missing swaths of panoramas for one European city. On the earlier release one user got it running on an AMD Strix Halo APU after installing nightly ROCm PyTorch.
- **Links:** [Repo](https://github.com/sparkyniner/Netryx-Astra-V2-Geolocation-Tool)
- **Discussion:** [1](https://github.com/sparkyniner/Netryx-Astra-V2-Geolocation-Tool/issues/20) · [2](https://github.com/sparkyniner/Netryx-Astra-V2-Geolocation-Tool/issues/8) · [3](https://github.com/sparkyniner/Netryx-OpenSource-Next-Gen-Street-Level-Geolocation/issues/1)
- **Popularity:** 1,124 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “It's an open-source geolocation system that takes a single image and finds the precise GPS coordinates by matching it against a database of street-view panoramas.” [source](https://github.com/sparkyniner/Netryx-Astra-V2-Geolocation-Tool)
- **Discussions that name it:** [1](https://github.com/sparkyniner/Netryx-Astra-V2-Geolocation-Tool/pull/10) · [2](https://github.com/sparkyniner/Netryx-Astra-V2-Geolocation-Tool/issues/6) · [3](https://github.com/sparkyniner/Netryx-Astra-V2-Geolocation-Tool/issues/14)

### PLONK (Around the World in 80 Timesteps)

**neural-model** · by Dufour, Picard, Kalogeiton, Landrieu (Ecole des Ponts / LIGM) · 36M (iNaturalist variant 9M) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024-12 · maintained

- **What it does:** A generative geolocator: it denoises random locations conditioned on image features, using diffusion or flow matching, to produce a probability density map over the globe rather than a single point. Checkpoints for OpenStreetView-5M, YFCC and iNaturalist are on the Hub and `pip install diff-plonk` loads them.
- **Good at:** Probabilistic answers (several plausible regions) and a sense of how localizable a photo is; small checkpoints (about 0.14 GB).
- **Weak at:** Still coarse; works from precomputed image embeddings so needs the matching image backbone installed; some requested variants (R3 diffusion and flow) lack released weights.
- **What people say:** A GitHub issue asks for the missing pretrained weights for the R3 diffusion and flow-matching variants, and another asks how to apply it to practical geolocation; there is little wider community chatter yet.
- **Links:** [Hugging Face](https://huggingface.co/nicolas-dufour/PLONK_OSV_5M) · [Repo](https://github.com/nicolas-dufour/plonk) · [Paper](https://arxiv.org/abs/2412.06781) · [Home](https://nicolas-dufour.github.io/plonk)
- **Discussion:** [1](https://github.com/nicolas-dufour/plonk/issues/4) · [2](https://github.com/nicolas-dufour/plonk/issues/7)
- **Popularity:** 307 GitHub stars · 18 Hugging Face likes · 1,144 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/nicolas-dufour/plonk/issues/1)

### SALAD

**neural-model** · by Sergio Izquierdo, Javier Civera (Universidad de Zaragoza) · DINOv2 backbone plus optimal-transport aggregator params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia · licence: GPL-3.0 · released 2023-11 · maintained

- **What it does:** A visual place recognition model that aggregates DINOv2 patch features using optimal transport to produce a global descriptor for retrieval.
- **Good at:** Strong retrieval descriptors from a foundation-model backbone.
- **Weak at:** GPL-3.0 licence is a barrier for closed products; needs a reference index.
- **What people say:** Users say they could not match the reported DINOv2+SALAD results when following the repo's training and evaluation pipeline. Others ask for smaller-descriptor pretrained models because the large 8192+256 version is slow on big datasets, and for a torch.hub release.
- **Links:** [Repo](https://github.com/serizba/salad)
- **Discussion:** [1](https://github.com/serizba/salad/issues/6) · [2](https://github.com/serizba/salad/issues/20) · [3](https://github.com/serizba/salad/issues/1) · [4](https://github.com/serizba/salad/issues/7)
- **Popularity:** 397 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/serizba/salad/issues/3) · [2](https://github.com/serizba/salad/issues/25)

### Netryx (original, CosPlace + ALIKED/DISK + LightGlue)

**tool-app** · by community (sparkyniner) · CosPlace ResNet-50 plus keypoint matchers params · memory need unknown · runs on nvidia, apple, amd, cpu · licence: MIT · released 2026 · superseded

- **What it does:** The first Netryx release: CosPlace retrieval followed by ALIKED/DISK keypoints and LightGlue matching, with fallbacks. The README itself now points to Astra V2.
- **Good at:** Same indexed street-level workflow as V2 with a lighter classical matching stack.
- **Weak at:** Nine-stage heuristic pipeline described as fragile by its own author; replaced by V2.
- **What people say:** Issues include a request for AMD GPU support, where the author says CPU fallback is 10 to 20 times slower, and a question about where to download the CosPlace index files.
- **Links:** [Repo](https://github.com/sparkyniner/Netryx-OpenSource-Next-Gen-Street-Level-Geolocation)
- **Discussion:** [1](https://github.com/sparkyniner/Netryx-OpenSource-Next-Gen-Street-Level-Geolocation/issues/1)
- **Popularity:** 110 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47462218)

### OSV-5M baseline

**neural-model** · by Astruc et al. (Ecole des Ponts / Imagine lab) · ~0.3B (CLIP-sized backbone, checkpoint 1.3 GB) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023-12 · stale

- **What it does:** The reference baseline released with the OpenStreetView-5M benchmark: a fine-tuned vision transformer that predicts a geographic cell and then refines to coordinates. Useful as the starting point for training on your own region.
- **Good at:** A clean, documented training and evaluation recipe over five million street-level images.
- **Weak at:** A baseline, not a polished product; the repository has seen few updates since 2024.
- **What people say:** Issues are people asking where the best weights and the quadtree files live, which hints at friction in reproducing the setup.
- **Links:** [Hugging Face](https://huggingface.co/osv5m/baseline) · [Repo](https://github.com/gastruc/osv5m)
- **Discussion:** [1](https://github.com/gastruc/osv5m/issues/2) · [2](https://github.com/gastruc/osv5m/issues/4)
- **Popularity:** 192 GitHub stars · 8 Hugging Face likes · 3,203 recent downloads · licence on record: mit

### StreetCLIP

**neural-model** · by Lukas Haas, Silas Alberti, Michal Skreta (Stanford, published as geolocal) · ~0.4B (CLIP ViT-L/14-336 fine-tune) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: CC-BY-NC-4.0 (non-commercial) · released 2023-01 · stale

- **What it does:** A CLIP model fine-tuned on street-view imagery so that zero-shot prompts like 'a photo from &lt;country>' or '&lt;city>' work as a geolocator. Used through the standard transformers zero-shot-image-classification pipeline; an ONNX build also exists.
- **Good at:** Zero-shot country and city classification from street-level photos with no extra training; easy to fine-tune for a single city.
- **Weak at:** Gives labels you must supply (a list of candidate places), not coordinates; non-commercial licence blocks product use; weights last updated in 2023.
- **What people say:** A hub discussion thread on licensing has a commenter saying it is a great project but wishing the licence were permissive. Another thread reports difficulty reproducing the paper's numbers. It still draws the most downloads of any open geolocation model.
- **Links:** [Hugging Face](https://huggingface.co/geolocal/StreetCLIP)
- **Discussion:** [1](https://huggingface.co/geolocal/StreetCLIP/discussions/6) · [2](https://huggingface.co/geolocal/StreetCLIP/discussions/4)
- **Popularity:** 114 Hugging Face likes · 9,076 recent downloads · licence on record: cc-by-nc-4.0

## Where to watch

- MVRL (Washington University) and the GeoCLIP authors
- Lukas Haas / Stanford (PIGEON, StreetCLIP)
- gmberton on GitHub (CosPlace, EigenPlaces, MegaLoc)
- OpenStreetView-5M and the Hugging Face geolocation tag
- Bellingcat and OSINT communities that test these tools
