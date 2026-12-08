# Precomputed Earth embedding data products (TESSERA, Clay, AlphaEarth, OlmoEarth)

*Family: [Geospatial & earth observation](README.md) · 10 entries · maturity: moving-fast · researched 2026-12-02*

Ships ready-made per-pixel or per-tile feature vectors from satellite foundation models, so you can classify, cluster or search places with a small classifier instead of running the big model yourself.

**Uses:** Land-cover or crop mapping with a few labelled points and a random forest; Similarity search ('find places that look like this'); Change detection between years; Canopy-height or biomass regression from embeddings; Cheap local analysis without any GPU

## State of play

Since 2025 the shift is from sharing model weights to sharing finished embedding layers. Google's AlphaEarth Satellite Embedding dataset (64 numbers per 10 m pixel for each year, CC-BY 4.0) is the best known, but the model that makes it is closed. Cambridge's TESSERA offers 128-channel, 10 m, global yearly embeddings for 2017 to 2025 plus the MIT-licensed model, and GeoTessera streams them locally. Ai2's OlmoEarth and Clay release open weights and some embeddings, and ESA-linked Major TOM hosts many small embedding sets on the Hub. Open problems are licence clarity (the TESSERA data licence is flagged as inconsistent in an open issue), incompatible variants across products, and the very large size of global layers.

## What's still missing

AlphaEarth's weights are not open, so only its precomputed layers can be used; TESSERA's data licence is inconsistent; no small open pipeline for refreshing global embeddings cheaply; OlmoEarth's precomputed global layer was not found as a direct download in the pages read.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [alphaearth (R package)](#alphaearth-r-package) | library | 1 GB | ≤16 GB | cpu | unspecified on GitHub | active |
| [alphaearth-embeddings (FAISS search UI)](#alphaearth-embeddings-faiss-search-ui) | tool-app | 2 GB | ≤16 GB | cpu, apple | unspecified on GitHub | early |
| [Clay v1.5 and Clay training-data embeddings](#clay-v15-and-clay-training-data-embeddings) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 (code and weights); released training-data embeddings ODC-BY | maintained |
| [Google Satellite Embedding V1 (AlphaEarth Foundations)](#google-satellite-embedding-v1-alphaearth-foundations) | library | ? | ? | cpu | CC-BY 4.0 (dataset only; model is not open) | active |
| [Major TOM Core-AlphaEarth-Embeddings](#major-tom-core-alphaearth-embeddings) | library | 1 GB | ≤16 GB | cpu | CC-BY-4.0 | maintained |
| [Major TOM embedding collections (SigLIP, DINOv2, SSL4EO, DeCUR, MMEarth, Clay, OlmoEarth, SatCLIP, UniverSat)](#major-tom-embedding-collections-siglip-dinov2-ssl4eo-decur-mmearth-clay-olmoearth-satclip-universat) | library | 1 GB | ≤16 GB | cpu | CC-BY-SA-4.0 | active |
| [OlmoEarth (embedding models)](#olmoearth-embedding-models) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | OlmoEarth Artifact License (custom, listed as other; read before commercial use) | active |
| [SatCLIP location embeddings](#satclip-location-embeddings) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [TESSERA embeddings via GeoTessera](#tessera-embeddings-via-geotessera) | library | 2 GB | ≤16 GB | cpu | Code MIT; data licence unclear (README says CC0, AWS Open Data entry says CC-BY-SA, per an open issue) | active |
| [TESSERA model code](#tessera-model-code) | neural-model | ? | ? | nvidia, cpu | MIT | active |

## Entries

### alphaearth (R package)

**library** · by spatial-tools · needs about 1 GB of memory (estimate) · runs on cpu · licence: unspecified on GitHub · released 2025 · active

- **What it does:** R package for searching and retrieving AlphaEarth Satellite Embedding data.
- **Good at:** Gets embedding layers into the R spatial stack.
- **Weak at:** Small project (~14 stars) with no clear licence file.
- **Research note (no link, unverified):** Pushed Nov 2026; appears in GitHub topic searches next to a handful of similar tools.
- **Links:** [Repo](https://github.com/spatial-tools/alphaearth)
- **Popularity:** 14 GitHub stars

### alphaearth-embeddings (FAISS search UI)

**tool-app** · by yagays · needs about 2 GB of memory (estimate) · runs on cpu, apple · licence: unspecified on GitHub · released 2026 · early

- **What it does:** FAISS kNN similarity search and a small web UI over AlphaEarth embeddings.
- **Good at:** Shows the 'find similar places' pattern on a laptop.
- **Weak at:** Tiny personal project (about 1 star), no licence.
- **Research note (no link, unverified):** No forum thread read.
- **Links:** [Repo](https://github.com/yagays/alphaearth-embeddings)
- **Popularity:** 1 GitHub stars

### Clay v1.5 and Clay training-data embeddings

**neural-model** · by Clay Foundation · 311M encoder params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 (code and weights); released training-data embeddings ODC-BY · released 2024 · maintained

- **What it does:** Open Earth foundation model whose docs link precomputed embeddings of its v0 training data on Source Cooperative.
- **Good at:** Fully open weights and a clear licence; embeddings for any location and date via the model.
- **Weak at:** The published precomputed embeddings come from v0 training data, not a fresh global run; open issues show shape errors in the wall-to-wall notebook and a proposal to fail loudly on bad checkpoints.
- **What people say:** Open threads report an EinopsError in the wall-to-wall example and training-config errors; a pull request notes wrong checkpoints silently give random-weight embeddings.
- **Links:** [Hugging Face](https://huggingface.co/made-with-clay/Clay) · [Repo](https://github.com/Clay-foundation/model) · [Home](https://clay-foundation.github.io/model/)
- **Discussion:** [1](https://github.com/Clay-foundation/model/issues/375) · [2](https://github.com/Clay-foundation/model/pull/386)
- **Popularity:** 640 GitHub stars · 62 Hugging Face likes · 272 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/Clay-foundation/model/pull/166) · [2](https://github.com/Clay-foundation/model/issues/277)

### Google Satellite Embedding V1 (AlphaEarth Foundations)

**library** · by Google and Google DeepMind · n/a (dataset; model weights not released) params · memory need unknown · runs on cpu · licence: CC-BY 4.0 (dataset only; model is not open) · released 2025-07 · active

- **What it does:** Annual global 10 m layers of 64-dimensional unit-length embedding vectors for 2017 to 2024 (v1.1 regenerated 2017), built from optical, radar, LiDAR and other sources.
- **Good at:** Excellent for few-shot mapping and similarity search; free to use and download from a Cloud Storage bucket as well as Earth Engine.
- **Weak at:** You cannot re-run or fine-tune the model; the bucket is set to provider-pays billing as noted on the page; bands only make sense used together.
- **What people say:** Community tools appeared quickly: an R package (alphaearth), a FAISS similarity-search UI, cosine-similarity heatmaps (VectorScope), and many small mapping projects on GitHub.
- **Links:** [Home](https://developers.google.com/earth-engine/datasets/catalog/GOOGLE_SATELLITE_EMBEDDING_V1_ANNUAL)
- **Discussion:** [1](https://github.com/spatial-tools/alphaearth) · [2](https://github.com/yagays/alphaearth-embeddings)

### Major TOM Core-AlphaEarth-Embeddings

**library** · by Major TOM (ESA Phi-lab and partners) · n/a (dataset, 64-d) params · needs about 1 GB of memory (estimate) · runs on cpu · licence: CC-BY-4.0 · released 2025-07 · maintained

- **What it does:** Prototype subset of AlphaEarth embeddings re-gridded into Major TOM cells (about 10.7 km tiles, 62.5k rows, years about 2018 to 2023) as a Parquet dataset on the Hub.
- **Good at:** Tiny and easy to load with pandas or datasets for experiments and retrieval demos.
- **Weak at:** A prototype sample, not wall-to-wall; card text is thin.
- **Research note (no link, unverified):** Hub shows around 600 downloads; three community discussions exist but were not read.
- **Links:** [Hugging Face](https://huggingface.co/datasets/Major-TOM/Core-AlphaEarth-Embeddings)

### Major TOM embedding collections (SigLIP, DINOv2, SSL4EO, DeCUR, MMEarth, Clay, OlmoEarth, SatCLIP, UniverSat)

**library** · by Major TOM (ESA Phi-lab and partners) · n/a (datasets) params · needs about 1 GB of memory (estimate) · runs on cpu · licence: CC-BY-SA-4.0 · released 2024-11 · active

- **What it does:** A family of Hub datasets of precomputed embeddings over the Major TOM Sentinel-1/2 grid from many backbones, including a 249k-patch Sentinel-2 subset embedded with Clay v1.5, OlmoEarth-Base and SatCLIP (the OlmoEarth one is a single 824 MB Parquet file).
- **Good at:** Lets you compare embedding models on the same patches without any GPU.
- **Weak at:** Patch-level (not pixel) embeddings; share-alike licence; coverage is the sampled grid, not the full planet.
- **Research note (no link, unverified):** Download counts are small (tens to under a thousand) but the set grows steadily, with new entries as late as 2026.
- **Links:** [Hugging Face](https://huggingface.co/datasets/Major-TOM/Core-S2L2A-249k-OlmoEarth-Base)

### OlmoEarth (embedding models)

**neural-model** · by Allen Institute for AI (Ai2) · Nano 1.4M, Tiny 6.2M to 12.5M, Small 35.6M, Base 89M to 114M, Large 308M (encoder) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: OlmoEarth Artifact License (custom, listed as other; read before commercial use) · released 2025-10 · active

- **What it does:** Multi-modal Sentinel-1/2 and Landsat foundation models; the Base model and a 128-d student generate OlmoEarth's global annual embeddings, and tutorials show how to compute your own.
- **Good at:** Nano and Tiny are small enough for CPU; versioned releases v1 to v1.3; open code and tutorials.
- **Weak at:** The precomputed global layer's download path was not found on the pages read; custom licence, not a plain OSI one.
- **What people say:** The repo is busy, with open threads on replication cost (a user with four GPUs asking how to reproduce pretraining) and fixes for evaluation masking.
- **Links:** [Hugging Face](https://huggingface.co/allenai/OlmoEarth-v1_3-Base) · [Repo](https://github.com/allenai/olmoearth_pretrain)
- **Discussion:** [1](https://github.com/allenai/olmoearth_pretrain/issues/634) · [2](https://github.com/allenai/olmoearth_pretrain/pull/643)
- **Popularity:** 372 GitHub stars · 19 Hugging Face likes · 4,474 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “OlmoEarth-v1_3-Base is a ViT-Base (128M parameters) foundation model for remote sensing tasks over Sentinel-1, Sentinel-2, and Landsat images or image time series.” [source](https://huggingface.co/allenai/OlmoEarth-v1_3-Base)
- **Discussions that name it:** [1](https://github.com/allenai/olmoearth_pretrain/pull/150) · [2](https://github.com/allenai/olmoearth_pretrain/pull/139) · [3](https://github.com/allenai/olmoearth_pretrain/pull/467) · [4](https://github.com/allenai/olmoearth_pretrain/pull/556)

### SatCLIP location embeddings

**neural-model** · by Microsoft Research · location encoders (small) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2023-12 · maintained

- **What it does:** Pretrained location encoders that map latitude and longitude to a global embedding vector learned from Sentinel-2 imagery.
- **Good at:** Fast place-descriptor features for species, climate or socio-economic models with no imagery needed at inference.
- **Weak at:** Coarse, location-only features; no time dimension.
- **What people say:** Users report the repo was hard to run from source, with an ImportError for torchgeo's NonGeoDataset and a README config path problem, and one asks for pip-installable packaging. A user testing the released checkpoint on elevation found R2 close to the paper but a much higher MSE.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/SatCLIP-ViT16-L40) · [Repo](https://github.com/microsoft/satclip)
- **Discussion:** [1](https://github.com/microsoft/satclip/issues/25) · [2](https://github.com/microsoft/satclip/pull/19) · [3](https://github.com/microsoft/satclip/issues/10) · [4](https://github.com/microsoft/satclip/issues/29) · [5](https://github.com/microsoft/satclip/pull/18)
- **Popularity:** 383 GitHub stars · 4 Hugging Face likes · licence on record: mit
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Fine-grained geographic problems (i.e. problems constrained to small geographic areas or including many close locations) are out of scope for SatCLIP.” [source](https://huggingface.co/microsoft/SatCLIP-ViT16-L40)

### TESSERA embeddings via GeoTessera

**library** · by University of Cambridge (ucam-eo) · n/a (data product and client) params · needs about 2 GB of memory (estimate) · runs on cpu · licence: Code MIT; data licence unclear (README says CC0, AWS Open Data entry says CC-BY-SA, per an open issue) · released 2025 · active

- **What it does:** Global 10 m, 128-channel yearly embeddings made from Sentinel-1 and Sentinel-2 time series; the GeoTessera Python library and CLI stream regions from Zarr into float32 GeoTIFFs.
- **Good at:** Wall-to-wall coverage 2017 to 2025 on the v1.1 dataset; no GPU or model download required; processes large regions in strips so RAM stays low.
- **Weak at:** Per-product variants do not interoperate; v2 production is slow with no turnaround promise; global layers are huge; licence text is inconsistent.
- **What people say:** Open issue 470 asks which licence applies because the README and AWS entry disagree; many 'v2 pre-request' issues show users queuing regional requests; one contributor offered a 99 GB Croatia 2024 candidate.
- **Links:** [Repo](https://github.com/ucam-eo/geotessera)
- **Discussion:** [1](https://github.com/ucam-eo/geotessera/issues/470) · [2](https://github.com/ucam-eo/geotessera/issues/459) · [3](https://github.com/ucam-eo/geotessera/issues)
- **Popularity:** 370 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/ucam-eo/geotessera/issues/424)

### TESSERA model code

**neural-model** · by University of Cambridge (ucam-eo) · not stated params · memory need unknown · runs on nvidia, cpu · licence: MIT · released 2025-04 · active

- **What it does:** Foundation model for satellite time series (CVPR 2026) used for land classification and canopy-height prediction; generates the TESSERA embeddings.
- **Good at:** Compact per-pixel temporal representation; open code under MIT.
- **Weak at:** Running it yourself means building your own Sentinel time-series stack; the project mainly serves the precomputed layers.
- **Research note (no link, unverified):** About 830 stars, pushed Nov 2026. No forum thread read.
- **Links:** [Repo](https://github.com/ucam-eo/tessera)
- **Popularity:** 834 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45378823) · [2](https://github.com/ucam-eo/tessera/issues/24) · [3](https://github.com/ucam-eo/tessera/issues/17)

## Where to watch

- huggingface.co/Major-TOM
- github.com/ucam-eo
- allenai/olmoearth_pretrain
- Clay-foundation/model
- source.coop
- r/gis
- r/remotesensing
