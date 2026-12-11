# Domain-specific CLIP encoders (species, fashion, medical, remote sensing, pathology)

*Family: [Vision](README.md) · 15 entries · maturity: moving-fast · researched 2026-12-10*

CLIP-style image-text encoders re-trained on a narrow domain so that search, zero-shot classification and clustering work on specialist content instead of web photos.

**Uses:** Zero-shot species identification from photos; Fashion product search and tagging; Remote-sensing image retrieval; Pathology slide patch retrieval and zero-shot grading; Radiology and biomedical image-text search; Clustering or de-duplicating a domain photo archive

## State of play

Most domains now have at least one open CLIP-style encoder: BioCLIP (tree-of-life, now at 2.5), FashionCLIP and Marqo's fashion CLIP/SigLIP, RemoteCLIP, GeoRSCLIP and SkyCLIP, Microsoft's BiomedCLIP, and pathology encoders such as PLIP and CONCH. They are small (hundreds of millions of parameters), run on CPU or a laptop GPU and are drop-in through open_clip or transformers. Pathology and medical ones are often gated or non-commercial, so the licence decides what you can ship. Domain CLIPs usually beat generic CLIP on in-domain retrieval but can be worse on out-of-domain queries, and there are known quirks such as image-embedding differences between wrappers.

## What's still missing

No fine-tuned open CLIP for several domains (food, art, industrial parts, retail packaging). Pathology and medical encoders are gated or non-commercial.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [BioCLIP / BioCLIP 2 / BioCLIP 2.5](#bioclip--bioclip-2--bioclip-25) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple, phone | MIT on model cards (repo licence listed as non-standard; check) | active |
| [BiomedCLIP](#biomedclip) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [COLIPRI](#colipri) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia | MIT (model card limits use to research) | active |
| [CONCH / CONCH-Z](#conch--conch-z) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | CC-BY-NC-ND 4.0 style research licence, gated (accept on HF) | maintained |
| [FashionCLIP](#fashionclip) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple, browser | MIT | maintained |
| [GeoCLIP](#geoclip) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, browser | Check card | maintained |
| [GeoRSCLIP (RS5M)](#georsclip-rs5m) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia | MIT (RS5M repo) | maintained |
| [Marqo-FashionCLIP / Marqo-FashionSigLIP](#marqo-fashionclip--marqo-fashionsiglip) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [MedSigLIP-448](#medsiglip-448) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple | Health AI Developer Foundations terms (gated, accept on HF) | active |
| [pybioclip](#pybioclip) | library | 1 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [RemoteCLIP](#remoteclip) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [SkyCLIP (SkyScript)](#skyclip-skyscript) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [SpeciesNet (camera-trap classifier)](#speciesnet-camera-trap-classifier) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [UniMed-CLIP](#unimed-clip) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Check card | maintained |
| [PLIP](#plip) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | No licence stated in the repo | stale |

## Entries

### BioCLIP / BioCLIP 2 / BioCLIP 2.5

**neural-model** · by Imageomics Institute · ViT-B/16 (BioCLIP) to ViT-H/14 (2.5) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: MIT on model cards (repo licence listed as non-standard; check) · released 2023-06 · active

- **What it does:** CLIP-style encoders trained on the tree of life (iNaturalist-scale taxonomy), for zero-shot species and taxon classification and embedding search.
- **Good at:** Species-level and higher-taxon recognition with taxonomic text labels; TFLite ports exist for phones.
- **Weak at:** Inference slows when you score thousands of candidate labels; limited on non-biological images.
- **What people say:** A GitHub thread asks how to speed up inference over ~6000 categories; the maintainers point to the pybioclip package. BioCLIP 2 has about a quarter of a million downloads.
- **Links:** [Hugging Face](https://huggingface.co/imageomics/bioclip-2) · [Repo](https://github.com/Imageomics/bioclip)
- **Family** (as declared on Hugging Face): superseded by [BioCLIP 2.5 Huge](../science-bio-medical/species-identification-photos-all-taxa.md#bioclip-25-huge); others here built on it: [BioCLIP 2 ONNX conversion with iNaturalist embeddings](../science-bio-medical/species-identification-photos-all-taxa.md#bioclip-2-onnx-conversion-with-inaturalist-embeddings)
- **Discussion:** [1](https://github.com/Imageomics/bioclip/issues/20)
- **Popularity:** 287 GitHub stars · 42 Hugging Face likes · 249,689 recent downloads · licence on record: mit
- **When to use it, from the project's page** (picked by a model, not rewritten): “It can also be used for few-shot classification with some images serving as the support set.” [source](https://huggingface.co/imageomics/bioclip-2)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Therefore, the predictions of BioCLIP 2 might be biased toward well-represented species.” [source](https://huggingface.co/imageomics/bioclip-2)

### BiomedCLIP

**neural-model** · by Microsoft · ~190M (ViT-B/16 + PubMedBERT) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2023-03 · maintained

- **What it does:** CLIP trained on 15 million PubMed figure-caption pairs for biomedical retrieval and zero-shot classification.
- **Good at:** Broad biomedical retrieval; permissive licence.
- **Weak at:** Not a diagnostic tool; text encoder length limit (256 tokens).
- **Research note (no link, unverified):** About 130k downloads on HF.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224)
- **Popularity:** 434 Hugging Face likes · 133,405 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “BiomedCLIP is a biomedical vision-language foundation model that is pretrained on PMC-15M, a dataset of 15 million figure-caption pairs extracted from biomedical research articles in PubMed Central, using contrastive learning.” “It uses PubMedBERT as the text encoder and Vision Transformer as the image encoder, with domain-specific adaptations.” [source](https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It can perform various vision-language processing (VLP) tasks such as cross-modal retrieval, image classification, and visual question answering.” [source](https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224)

### COLIPRI

**neural-model** · by Microsoft Research · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT (model card limits use to research) · released 2026-01 · active

- **What it does:** A 3D vision and language encoder trained on chest CT scans and their radiology reports. It supports text-prompted classification and other chest CT downstream tasks.
- **Good at:** Joint encoding of chest CT volumes and report text for zero-shot style classification.
- **Weak at:** The card states it is for research only and not for clinical practice. Limited to chest CT.
- **What people say:** Users ask how to reproduce the CT-RATE retrieval results, and the maintainers describe the report-filtering steps for the validation split. A Hydra initialization conflict when the package runs inside other applications was fixed in a newer release. Users ask about report generation and probe weights, and the maintainers say neither will be released.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/colipri)
- **Discussion:** [1](https://huggingface.co/microsoft/colipri/discussions/6) · [2](https://huggingface.co/microsoft/colipri/discussions/5) · [3](https://huggingface.co/microsoft/colipri/discussions/4) · [4](https://huggingface.co/microsoft/colipri/discussions/8)

### CONCH / CONCH-Z

**neural-model** · by Mahmood Lab (Harvard / BWH) · ViT-B (~90M image tower) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-NC-ND 4.0 style research licence, gated (accept on HF) · released 2023-12 · maintained

- **What it does:** Vision-language pathology foundation model trained on over a million pathology image-caption pairs for zero-shot slide patch classification and retrieval.
- **Good at:** The reference open pathology CLIP; used as a text-aligned patch encoder.
- **Weak at:** Non-commercial gated licence; GitHub issues are about reproducing the paper's zero-shot results.
- **What people say:** Over 100k downloads; users report zero-shot results above or below the paper depending on prompts.
- **Links:** [Hugging Face](https://huggingface.co/MahmoodLab/CONCH) · [Repo](https://github.com/mahmoodlab/CONCH)
- **Discussion:** [1](https://github.com/mahmoodlab/CONCH/issues/5)
- **Popularity:** 543 GitHub stars · 287 Hugging Face likes · 127,664 recent downloads · licence on record: cc-by-nc-nd-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “We introduce CONtrastive learning from Captions for Histopathology (CONCH), a visual-language foundation model developed using diverse sources of histopathology images, biomedical text, and notably over 1.17 million image-caption pairs via task-agnostic pretraining.” “CONCH (CONtrastive learning from Captions for Histopathology) is a vision language foundation model for histopathology, pretrained on currently the largest histopathology-specific vision-language dataset of 1.17M image caption pairs.” [source](https://github.com/mahmoodlab/CONCH)

### FashionCLIP

**neural-model** · by Farfetch / Patrick John Chia et al. · ~150M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: MIT · released 2022-05 · maintained

- **What it does:** CLIP fine-tuned on fashion product images and descriptions for retrieval and zero-shot attribute classification.
- **Good at:** Fashion product search and tagging; ONNX and transformers.js ports exist.
- **Weak at:** Narrow domain; the repo wrapper and the HF model give slightly different embeddings.
- **What people say:** A GitHub issue documents an embedding discrepancy caused by an image-preprocessing step in the wrapper; the HF model is hugely downloaded (hundreds of thousands).
- **Links:** [Hugging Face](https://huggingface.co/patrickjohncyh/fashion-clip) · [Repo](https://github.com/patrickjohncyh/fashion-clip)
- **Discussion:** [1](https://github.com/patrickjohncyh/fashion-clip/issues/14)
- **Popularity:** 553 GitHub stars · 293 Hugging Face likes · 335,671 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “FashionCLIP is a CLIP-based model developed to produce general product representations for fashion concepts.” [source](https://huggingface.co/patrickjohncyh/fashion-clip)

### GeoCLIP

**neural-model** · by UCF (Vivanco Cepeda et al.); MVRL hosts weights · CLIP ViT-L/14 + location encoder params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: Check card · released 2023-09 · maintained

- **What it does:** Aligns photos with GPS coordinates, so it can guess a photo's location or score images against a place.
- **Good at:** Image geolocation without a database.
- **Weak at:** Coarse; privacy implications of geolocating photos.
- **Research note (no link, unverified):** Transformers.js and ONNX ports are on the Hub.
- **Links:** [Hugging Face](https://huggingface.co/Xenova/geoclip-large-patch14)
- **Popularity:** 6 Hugging Face likes · 915 recent downloads · licence on record: mit

### GeoRSCLIP (RS5M)

**neural-model** · by Zilun Zhang et al. · ViT-B/32 to ViT-H/14 params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT (RS5M repo) · released 2023-06 · maintained

- **What it does:** CLIP models trained on the 5-million-pair RS5M remote-sensing dataset.
- **Good at:** Remote-sensing retrieval and zero-shot classification at several sizes.
- **Weak at:** Weights hosted by multiple mirrors; check the one you use.
- **What people say:** Users report failing to reproduce the reported RSICD and RSITMD results, and fine-tuning on those sets falling short of the paper's performance. Others report an inference error when using LoRA weights and ask when the fine-tuned CLIP weights will be released.
- **Links:** [Hugging Face](https://huggingface.co/Zilun/GeoRSCLIP) · [Repo](https://github.com/om-ai-lab/RS5M)
- **Discussion:** [1](https://github.com/om-ai-lab/RS5M/issues/23) · [2](https://github.com/om-ai-lab/RS5M/issues/12) · [3](https://github.com/om-ai-lab/RS5M/issues/24) · [4](https://github.com/om-ai-lab/RS5M/issues/6) · [5](https://github.com/om-ai-lab/RS5M/issues/3)
- **Popularity:** 325 GitHub stars · 21 Hugging Face likes · licence on record: cc

### Marqo-FashionCLIP / Marqo-FashionSigLIP

**neural-model** · by Marqo · ~150M (CLIP) / ~200M (SigLIP) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-08 · maintained

- **What it does:** Fashion CLIP and SigLIP models trained with generalised contrastive learning on large product catalogues.
- **Good at:** Product search with multiple fields; an Apache licence.
- **Weak at:** Fashion only.
- **What people say:** A GitHub issue reports an error when loading the model from Hugging Face with trust_remote_code. Another reports that cosine-similarity scores look very low when the embeddings are used with Qdrant, and another asks what the training data was.
- **Links:** [Hugging Face](https://huggingface.co/Marqo/marqo-fashionCLIP) · [Repo](https://github.com/marqo-ai/marqo-FashionCLIP)
- **Discussion:** [1](https://github.com/marqo-ai/marqo-FashionCLIP/issues/6) · [2](https://github.com/marqo-ai/marqo-FashionCLIP/issues/4) · [3](https://github.com/marqo-ai/marqo-FashionCLIP/issues/5)
- **Popularity:** 152 GitHub stars · 40 Hugging Face likes · 46,463 recent downloads · licence on record: apache-2.0

### MedSigLIP-448

**neural-model** · by Google · ~0.9B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Health AI Developer Foundations terms (gated, accept on HF) · released 2025-07 · active

- **What it does:** SigLIP-based image/text encoder tuned for medical imagery (radiology, dermatology, pathology, ophthalmology).
- **Good at:** Zero-shot medical image classification and embeddings from a Google-maintained model.
- **Weak at:** Gated licence with usage restrictions.
- **Research note (no link, unverified):** Hundreds of likes; many derived fine-tunes appear on the Hub.
- **Links:** [Hugging Face](https://huggingface.co/google/medsiglip-448)
- **Popularity:** 262 Hugging Face likes · 20,449 recent downloads · licence on record: other

### pybioclip

**library** · by Imageomics Institute · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024-03 · active

- **What it does:** Python package and CLI that wraps the BioCLIP family for classification and embedding.
- **Good at:** Easy deployment of BioCLIP.
- **Weak at:** Thin wrapper only.
- **Research note (no link, unverified):** Recommended by the maintainers for inference-only use.
- **Links:** [Repo](https://github.com/Imageomics/pybioclip)
- **Popularity:** 68 GitHub stars · licence on record: MIT

### RemoteCLIP

**neural-model** · by ChenDelong1999 et al. · RN50 / ViT-B/32 / ViT-L/14 params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2023-07 · maintained

- **What it does:** CLIP continually pre-trained on remote-sensing image-text pairs (RS-specific captions).
- **Good at:** Zero-shot and retrieval on satellite and aerial scenes.
- **Weak at:** Low-resolution input; not for pixel-level tasks.
- **What people say:** GitHub questions concern zero-shot inference details and embedding normalisation.
- **Links:** [Hugging Face](https://huggingface.co/MVRL/remote-clip-vit-base-patch32) · [Repo](https://github.com/ChenDelong1999/RemoteCLIP)
- **Discussion:** [1](https://github.com/ChenDelong1999/RemoteCLIP/issues/22)
- **Popularity:** 609 GitHub stars · 1,802 recent downloads · licence on record: Apache-2.0

### SkyCLIP (SkyScript)

**neural-model** · by Wang et al. · ViT-B/32, ViT-L/14 params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023-12 · maintained

- **What it does:** CLIP models trained on SkyScript, a large dataset of satellite images paired with OpenStreetMap-derived captions; TorchGeo hosts weights.
- **Good at:** Fine-grained land-use and object semantics beyond generic RS CLIPs.
- **Weak at:** Mostly research use.
- **What people say:** A GitHub issue asks how to use the remote-sensing CLIP model for classification and what input prompt to use.
- **Links:** [Hugging Face](https://huggingface.co/torchgeo/vit_large_patch14_224_skyclip_50pct) · [Repo](https://github.com/wangzhecheng/SkyScript)
- **Discussion:** [1](https://github.com/wangzhecheng/SkyScript/issues/2)
- **Popularity:** 213 GitHub stars · 236 recent downloads · licence on record: mit

### SpeciesNet (camera-trap classifier)

**neural-model** · by Google · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-09 · active

- **What it does:** Not a CLIP model but the neighbouring wildlife tool: a detector plus a classifier trained on camera-trap images with geographic priors.
- **Good at:** Camera-trap filtering with country-aware species lists.
- **Weak at:** Memory use when running the classifier over many crops on a GPU.
- **What people say:** A GitHub issue describes running out of VRAM when the classifier runs on many pre-made crops.
- **Links:** [Repo](https://github.com/google/cameratrapai)
- **Discussion:** [1](https://github.com/google/cameratrapai/issues/17)
- **Popularity:** 595 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “This repository hosts code for running a cascade of two AI models: (1) an object detector that finds objects of interest in wildlife camera images, and (2) an image classifier that classifies those objects to the species level.” [source](https://github.com/google/cameratrapai)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47630392) · [2](https://news.ycombinator.com/item?id=47635829) · [3](https://news.ycombinator.com/item?id=43251218)

### UniMed-CLIP

**neural-model** · by MBZUAI (UzairK upload) · ViT-B/16, ViT-L/14 params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Check card · released 2024-12 · maintained

- **What it does:** Unified CLIP over many medical imaging modalities with open data.
- **Good at:** One encoder across X-ray, CT, MRI, pathology-style modalities.
- **Weak at:** Research release.
- **Research note (no link, unverified):** The GitHub tracker is the main public discussion.
- **Links:** [Hugging Face](https://huggingface.co/UzairK/unimed-clip-vit-b16)
- **Popularity:** 2 Hugging Face likes · licence on record: cc-by-nc-4.0

### PLIP

**neural-model** · by Stanford (James Zou lab) · ~150M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: No licence stated in the repo · released 2023-02 · stale

- **What it does:** Pathology language-image pretraining from Twitter pathology image-text pairs; retrieval and zero-shot on histology patches.
- **Good at:** Free and ungated pathology baseline.
- **Weak at:** Noisy training data; outclassed by CONCH on benchmarks.
- **Research note (no link, unverified):** About 32k downloads on HF.
- **Links:** [Hugging Face](https://huggingface.co/vinid/plip) · [Repo](https://github.com/PathologyFoundation/plip)
- **Popularity:** 383 GitHub stars · 61 Hugging Face likes · 31,169 recent downloads

## Where to watch

- huggingface.co/imageomics
- huggingface.co/MahmoodLab
- huggingface.co/Marqo
- github.com/mlfoundations/open_clip
- torchgeo model zoo
- r/MachineLearning
