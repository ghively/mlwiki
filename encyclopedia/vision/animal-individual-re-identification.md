# Animal individual re-identification

*Family: [Vision](README.md) · 8 entries · maturity: moving-fast · researched 2026-12-02*

Recognises which individual animal is in a photo (not just the species) by matching patterns such as stripes, spots, fins and fur against a database.

**Uses:** wildlife population monitoring and mark-recapture; camera-trap individual counts; livestock and pet identification; marine mammal and turtle photo-ID; poaching and trafficking investigations

## State of play

The field converged on feature-extractor backbones trained on many species at once. MegaDescriptor (Swin, plus DINOv2 and CLIP variants) from the WildlifeDatasets group and MiewID from Wild Me / Conservation X Labs are the two open general-purpose embeddings, both small enough for a laptop GPU. WildlifeDatasets and wildlife-tools collect over sixty public datasets and give training and matching baselines. Classical keypoint matchers such as HotSpotter remain in the Wildbook platform for patterned species. MegaDescriptor weights are CC-BY-NC, which blocks commercial use. Closed-set versus open-set and out-of-distribution species remain unsolved.

## What's still missing

No commercially usable (non-CC-BY-NC) general animal re-identification embedding that is clearly licensed; MiewID has no stated licence on its card. Open-set handling of new species and individuals without a database is weak.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [BioCLIP 2 / 2.5](#bioclip-2--25) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | MIT | active |
| [MegaDescriptor (T / S / B / L Swin family)](#megadescriptor-t--s--b--l-swin-family) | neural-model | 0.5 GB | ≤16 GB | nvidia, cpu | CC-BY-NC-4.0 (non-commercial) | maintained |
| [MegaDescriptor-DINOv2-518 and -CLIP-336](#megadescriptor-dinov2-518-and--clip-336) | neural-model | 2 GB | ≤16 GB | nvidia | CC-BY-NC-4.0 (non-commercial) | maintained |
| [MiewID (msv2 / msv3)](#miewid-msv2--msv3) | neural-model | 0.5 GB | ≤16 GB | nvidia, cpu | not stated on the model card (check Wild Me repository) | active |
| [Wildbook (WBIA) platform](#wildbook-wbia-platform) | tool-app | 8 GB | ≤16 GB | cpu, nvidia | Apache-2.0 (WBIA backend) | active |
| [wildlife-datasets](#wildlife-datasets) | library | ? | ? | cpu | AGPL-3.0 (commercial licence by contact); each dataset keeps its own licence | active |
| [wildlife-tools](#wildlife-tools) | library | 2 GB | ≤16 GB | nvidia, cpu | MIT | active |
| [HotSpotter](#hotspotter) | classical-method | 1 GB | ≤16 GB | cpu | Apache-2.0 | stale |

## Entries

### BioCLIP 2 / 2.5

**neural-model** · by Imageomics Institute · ViT-L/14 (BioCLIP 2); ViT-H/14 (2.5) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2025-05 · active

- **What it does:** Biology-trained CLIP model for species and taxonomy zero-shot classification; its embeddings are often used as a species step before individual matching (it is not an individual re-ID model).
- **Good at:** Species identification from images and as a feature backbone for ecology tasks.
- **Weak at:** Does not distinguish individuals out of the box.
- **What people say:** Users trying to reproduce the Tree of Life 10M dataset report that several download links are broken. Another asks how to speed up zero-shot scoring across about 6,000 categories when only the top match is needed.
- **Links:** [Hugging Face](https://huggingface.co/imageomics/bioclip-2) · [Repo](https://github.com/Imageomics/bioclip)
- **Family** (as declared on Hugging Face): superseded by [BioCLIP 2.5 Huge](../science-bio-medical/species-identification-photos-all-taxa.md#bioclip-25-huge); others here built on it: [BioCLIP 2 ONNX conversion with iNaturalist embeddings](../science-bio-medical/species-identification-photos-all-taxa.md#bioclip-2-onnx-conversion-with-inaturalist-embeddings)
- **Discussion:** [1](https://github.com/Imageomics/bioclip/issues/13) · [2](https://github.com/Imageomics/bioclip/issues/20)
- **Popularity:** 287 GitHub stars · 42 Hugging Face likes · 249,689 recent downloads · licence on record: mit
- **When to use it, from the project's page** (picked by a model, not rewritten): “It can also be used for few-shot classification with some images serving as the support set.” [source](https://huggingface.co/imageomics/bioclip-2)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Therefore, the predictions of BioCLIP 2 might be biased toward well-represented species.” [source](https://huggingface.co/imageomics/bioclip-2)

### MegaDescriptor (T / S / B / L Swin family)

**neural-model** · by BVRA / Brno University of Technology (WildlifeDatasets) · about 28M (T-224) to 229M (L-384) params · needs about 0.5 GB of memory (estimate) · runs on nvidia, cpu · licence: CC-BY-NC-4.0 (non-commercial) · released 2023-09 · maintained

- **What it does:** Swin-Transformer feature extractors pretrained on a union of animal re-identification datasets; returns an embedding for nearest-neighbour matching of individuals. Sizes from Tiny (224 px) to Large (384 px).
- **Good at:** Strong general baseline across many species without per-species training; very widely downloaded (hundreds of thousands of downloads for several sizes).
- **Weak at:** Non-commercial licence; needs fine-tuning for unseen species or unusual views; needs a database of known individuals.
- **What people say:** Users trying it on newts and salamanders found it good for some species and weaker for others and asked for training examples that actually run; authors point to the L-384 model for the paper results and answer questions quickly.
- **Links:** [Hugging Face](https://huggingface.co/BVRA/MegaDescriptor-L-384) · [Repo](https://github.com/WildlifeDatasets/wildlife-tools) · [Paper](https://openaccess.thecvf.com/content/WACV2024/html/Cermak_WildlifeDatasets_An_Open-Source_Toolkit_for_Animal_Re-Identification_WACV_2024_paper.html)
- **Discussion:** [1](https://github.com/WildlifeDatasets/wildlife-tools/issues/23) · [2](https://github.com/WildlifeDatasets/wildlife-tools/issues/29)
- **Popularity:** 83 GitHub stars · 19 Hugging Face likes · 706,598 recent downloads · licence on record: cc-by-nc-4.0

### MegaDescriptor-DINOv2-518 and -CLIP-336

**neural-model** · by BVRA / Brno University of Technology · 304M (DINOv2 ViT-L) params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: CC-BY-NC-4.0 (non-commercial) · released 2025-04 · maintained

- **What it does:** Newer MegaDescriptor variants built on DINOv2 (518 px) and CLIP (336 px) backbones, supervised on the same animal re-ID datasets.
- **Good at:** Higher-capacity embeddings for harder species; DINOv2 variant has over 150k downloads.
- **Weak at:** Heavier than Swin-T; same non-commercial licence.
- **Research note (no link, unverified):** Recent enough to have little independent comparison; downloads show wide use in AnimalCLEF-style competition work.
- **Links:** [Hugging Face](https://huggingface.co/BVRA/MegaDescriptor-DINOv2-518)
- **Popularity:** 1 Hugging Face likes · 161,402 recent downloads · licence on record: cc-by-nc-4.0

### MiewID (msv2 / msv3)

**neural-model** · by Wild Me / Conservation X Labs · 51M (EfficientNetV2-M backbone) params · needs about 0.5 GB of memory (estimate) · runs on nvidia, cpu · licence: not stated on the model card (check Wild Me repository) · released 2024-07 · active

- **What it does:** Multi-species wildlife re-identification feature extractor trained with contrastive learning on 64 species (fins, flukes, flanks, faces); input 440 x 440, used inside Wildbook.
- **Good at:** One model for many species, plus species retrieval by embedding; very high adoption (about 700k downloads for msv3).
- **Weak at:** Licence not declared on the card; best results inside the Wildbook workflow.
- **Research note (no link, unverified):** Used as the embedding model behind Wildbook matching; also ONNX and PyTorch re-exports appear from third parties.
- **Links:** [Hugging Face](https://huggingface.co/conservationxlabs/miewid-msv3) · [Repo](https://github.com/WildMeOrg/wbia-plugin-miew-id)
- **Popularity:** 27 GitHub stars · 8 Hugging Face likes · 738,456 recent downloads

### Wildbook (WBIA) platform

**tool-app** · by Wild Me · needs about 8 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 (WBIA backend) · released 2016 · active

- **What it does:** Open wildlife data-management platform whose image-analysis backend (WBIA) runs detection, species ID and individual ID with models such as MiewID and older matchers; used by conservation groups for photo-ID.
- **Good at:** Full workflow with databases, human review and many species pipelines.
- **Weak at:** Heavy to self-host; geared to organisations rather than hobbyists.
- **Research note (no link, unverified):** The reference deployment for researchers; individual-user discussion is limited.
- **Links:** [Repo](https://github.com/WildbookOrg/wildbook-ia)
- **Popularity:** 101 GitHub stars · licence on record: Apache-2.0

### wildlife-datasets

**library** · by WildlifeDatasets group · memory need unknown · runs on cpu · licence: AGPL-3.0 (commercial licence by contact); each dataset keeps its own licence · released 2023 · active

- **What it does:** Overview, downloader and unified-format loader for 63 public wildlife re-identification datasets and 3 meta-datasets, with label cleaning.
- **Good at:** The one place to find and load animal re-ID data across bears, cats, cattle, fish, frogs, lizards, primates, sea turtles and more.
- **Weak at:** AGPL code licence; dataset licences vary and must be checked one by one.
- **Research note (no link, unverified):** Issue activity is mostly contributors adding datasets and asking to cite original publications.
- **Links:** [Repo](https://github.com/WildlifeDatasets/wildlife-datasets)
- **Popularity:** 223 GitHub stars · licence on record: AGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Pipeline for wildlife re-identification including dataset zoo, training tools and trained models.” “The aim of the project is to provide a comprehensive overview of datasets for wildlife individual re-identification and an easy-to-use package for developers of machine learning methods.” “WildlifeDatasets are meant as a community effort to provide an easy access to wildlife re-identification datasets.” [source](https://github.com/WildlifeDatasets/wildlife-datasets)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Usage includes classifying new images in labelled databases and clustering individuals in unlabelled databases.” [source](https://github.com/WildlifeDatasets/wildlife-datasets)

### wildlife-tools

**library** · by WildlifeDatasets group · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2023 · active

- **What it does:** Open-source toolkit for animal re-identification: feature extraction, training losses (softmax, ArcFace, triplet), similarity matching and baseline inference notebooks for MegaDescriptor.
- **Good at:** Reproducible pipelines; maintainers respond in issues with concrete fixes.
- **Weak at:** Documentation lags code (a training example omitted database construction); results are sensitive to how database and query splits are built.
- **What people say:** A user could not reproduce paper results because the database split missed individuals; the authors showed the fix and said they used L-384, not T-224.
- **Links:** [Repo](https://github.com/WildlifeDatasets/wildlife-tools)
- **Discussion:** [1](https://github.com/WildlifeDatasets/wildlife-tools/issues/23)
- **Popularity:** 83 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “A toolkit for Animal Individual Identification that covers use cases such as training, feature extraction, similarity calculation, image retrieval, and classification.” “The wildlife-tools library offers a simple interface for various tasks in the wildlife re-identification domain.” [source](https://github.com/WildlifeDatasets/wildlife-tools)

### HotSpotter

**classical-method** · by Jonathan Crall (Wild Me) · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2013 · stale

- **What it does:** Keypoint-matching individual identifier using local features and spatial verification, aimed at patterned animals such as zebras and giraffes; part of the Wildbook toolchain.
- **Good at:** Works with no training data on strongly patterned species.
- **Weak at:** Struggles with pose change and weak patterns; last push 2023-10.
- **Research note (no link, unverified):** Historic default before deep embeddings; still cited as the classical baseline.
- **Links:** [Repo](https://github.com/Erotemic/hotspotter)
- **Popularity:** 19 GitHub stars · licence on record: Apache-2.0

## Where to watch

- WildlifeDatasets/wildlife-tools and wildlife-datasets on GitHub
- Wild Me / WildMeOrg and Conservation X Labs
- LifeCLEF AnimalCLEF competition pages
- Imageomics Institute on Hugging Face
- r/computervision and conservation tech communities (WILDLABS)
