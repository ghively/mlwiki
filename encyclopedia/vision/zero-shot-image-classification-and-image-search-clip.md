# Zero-shot image classification and image search (CLIP)

*Family: [Vision](README.md) · 27 entries · maturity: mature · researched 2026-12-02*

Embed images and text into one space so you can classify with any label you type or search a photo library with a sentence.

**Uses:** Search photos by text (smart search in self-hosted libraries); Classify images into labels you define without training; Find near matches by image; Filter datasets and screen for content; First-stage retrieval before a VLM or reranker

## State of play

OpenAI's 2021 CLIP is still the most downloaded model here (over 16M a month for ViT-B/32) but is widely seen as outdated: Immich's own docs say the default CLIP model is fast but other models give better search, and SigLIP 2 (Google, Apache-2.0, 2025) is the practical upgrade at the same memory and speed. Multilingual search is handled by SigLIP 2, XLM-R-based CLIP variants and NLLB-CLIP; MetaCLIP 2 and Jina CLIP v2 are non-commercial. Apple's MobileCLIP2 is the fast on-device option but its weights are research-only. Meta's Perception Encoder (Apache-2.0) and Google's TIPSv2 (spatially aware, Apache-2.0, April 2026) are newer research-grade options, and Qwen3-VL-Embedding turns a small VLM into a multimodal embedder. Domain-specific CLIPs (BioCLIP 2, FashionSigLIP, MedSigLIP) beat generic ones on their data. Search stacks use FAISS, USearch or sqlite-vec for the index. Open problems: compositional queries, negation, counting, and re-indexing a library whenever you change model.

## What's still missing

Open models that follow compositional or negated queries; a permissively licensed fast phone-class CLIP (MobileCLIP2 weights are research-only); multilingual 'worldwide' CLIPs with commercial licences beyond SigLIP 2.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AIMv2 LiT (large)](#aimv2-lit-large) | neural-model | 1 GB | ≤16 GB | nvidia, apple | Apple AMLR (research and evaluation only) | maintained |
| [Apple DFN CLIP (DFN2B ViT-L/14)](#apple-dfn-clip-dfn2b-vit-l14) | neural-model | 1 GB | ≤16 GB | nvidia, apple, cpu | Apple AMLR (research and evaluation only) | maintained |
| [BioCLIP 2 and 2.5](#bioclip-2-and-25) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu, apple | MIT | active |
| [clip-retrieval](#clip-retrieval) | library | 1 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [FAISS, USearch and sqlite-vec (vector index)](#faiss-usearch-and-sqlite-vec-vector-index) | library | 0.1 GB | ≤16 GB | cpu, nvidia, phone, browser | MIT (FAISS); Apache-2.0 (USearch, sqlite-vec) | active |
| [Immich smart search](#immich-smart-search) | tool-app | 2 GB | ≤16 GB | cpu, nvidia, amd, apple | AGPL-3.0 | active |
| [Jina CLIP v2 (and v1)](#jina-clip-v2-and-v1) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 (v1); CC-BY-NC-4.0 (v2) | maintained |
| [Jina Embeddings v4 (multimodal and visual documents)](#jina-embeddings-v4-multimodal-and-visual-documents) | neural-model | 7.5 GB | ≤16 GB | nvidia, apple | not shown in card metadata (Jina releases are typically non-commercial; check the card) | maintained |
| [LongCLIP (zer0int GmP fine-tune)](#longclip-zer0int-gmp-fine-tune) | neural-model | 1 GB | ≤16 GB | nvidia, apple, cpu | not stated on the HF card | maintained |
| [Marqo FashionSigLIP and FashionCLIP](#marqo-fashionsiglip-and-fashionclip) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 (FashionSigLIP); MIT (FashionCLIP) | maintained |
| [MedSigLIP-448](#medsiglip-448) | neural-model | 1.8 GB | ≤16 GB | nvidia, apple, cpu | Health AI Developer Foundations terms (HF tag: other; gated) | active |
| [MetaCLIP 2 (worldwide)](#metaclip-2-worldwide) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-NC-4.0 (non-commercial) | maintained |
| [MobileCLIP and MobileCLIP2](#mobileclip-and-mobileclip2) | neural-model | 0.2 GB | ≤16 GB | apple, phone, cpu, browser | Apple ML Research Model License (research purposes only) | active |
| [Nomic Embed Vision v1.5](#nomic-embed-vision-v15) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | maintained |
| [OpenCLIP and LAION CLIP checkpoints](#openclip-and-laion-clip-checkpoints) | library | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT (checkpoints on the Hub are mostly MIT; the library is MIT-style) | active |
| [Perception Encoder (PE-Core)](#perception-encoder-pe-core) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Perceptual hashing (pHash, dHash, aHash via imagehash)](#perceptual-hashing-phash-dhash-ahash-via-imagehash) | classical-method | 50 MB | ≤16 GB | cpu, phone, browser, mcu | BSD-2-Clause | active |
| [Qwen3-VL-Embedding (2B, 8B) and Reranker](#qwen3-vl-embedding-2b-8b-and-reranker) | neural-model | 2.5 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 | active |
| [SigLIP 2 (base, large, so400m, giant; NaFlex)](#siglip-2-base-large-so400m-giant-naflex) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser, npu | Apache-2.0 | active |
| [TIPSv2 (B/14, L/14, so400m/14, g/14)](#tipsv2-b14-l14-so400m14-g14) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [ALIGN (kakaobrain base)](#align-kakaobrain-base) | neural-model | 0.5 GB | ≤16 GB | nvidia, cpu | not stated on the HF card | superseded |
| [Chinese-CLIP](#chinese-clip) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | MIT (repository; check the card) | stale |
| [EVA-CLIP / EVA02-CLIP](#eva-clip--eva02-clip) | neural-model | 0.5 GB | ≤16 GB | nvidia, cpu | MIT | stale |
| [OpenAI CLIP (ViT-B/32, B/16, L/14)](#openai-clip-vit-b32-b16-l14) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser | MIT (original release) | superseded |
| [SigLIP (v1, so400m and base)](#siglip-v1-so400m-and-base) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | superseded |
| [TinyCLIP](#tinyclip) | neural-model | 0.1 GB | ≤16 GB | cpu, phone, browser | MIT | stale |
| [UForm3 (multilingual base, English small/large)](#uform3-multilingual-base-english-smalllarge) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | stale |

## Entries

### AIMv2 LiT (large)

**neural-model** · by Apple · 0.44B params · needs about 1 GB of memory (estimate) · runs on nvidia, apple · licence: Apple AMLR (research and evaluation only) · released 2024-11 · maintained

- **What it does:** AIMv2 vision encoder paired with a text tower using LiT training, giving a zero-shot image-text model.
- **Good at:** Zero-shot classification with a frozen autoregressive encoder.
- **Weak at:** Research-only licence; custom code.
- **Research note (no link, unverified):** About 130K downloads on the Hub.
- **Links:** [Hugging Face](https://huggingface.co/apple/aimv2-large-patch14-224-lit) · [Paper](https://arxiv.org/abs/2411.14402)
- **Popularity:** 9 Hugging Face likes · 3,472 recent downloads · licence on record: apple-amlr

### Apple DFN CLIP (DFN2B ViT-L/14)

**neural-model** · by Apple · 0.43B params · needs about 1 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apple AMLR (research and evaluation only) · released 2023-09 · maintained

- **What it does:** CLIP trained on data filtered by a learned Data Filtering Network rather than raw web crawl.
- **Good at:** Strong zero-shot accuracy at ViT-L size via open_clip.
- **Weak at:** Research-only licence.
- **Research note (no link, unverified):** About 1.1M Hub downloads; used in remote-sensing and search demos. No forum thread read in this pass.
- **Links:** [Hugging Face](https://huggingface.co/apple/DFN2B-CLIP-ViT-L-14) · [Paper](https://arxiv.org/abs/2309.17425)
- **Popularity:** 17 Hugging Face likes · 280,706 recent downloads · licence on record: apple-amlr

### BioCLIP 2 and 2.5

**neural-model** · by Imageomics Institute · ViT-L / ViT-H params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: MIT · released 2025-05 · active

- **What it does:** CLIP trained on the tree of life for zero-shot species classification and biological image retrieval.
- **Good at:** Species and taxonomy queries that general CLIPs miss.
- **Weak at:** Specialised to biology images.
- **What people say:** Users report the Tree of Life 10M dataset cannot be reproduced because several download links are broken. Others ask how to speed up inference when scoring about 6000 categories for the top match, and a fix to the logit scale in zero-shot evaluation has been proposed.
- **Links:** [Hugging Face](https://huggingface.co/imageomics/bioclip-2) · [Repo](https://github.com/Imageomics/bioclip)
- **Family** (as declared on Hugging Face): superseded by [BioCLIP 2.5 Huge](../science-bio-medical/species-identification-photos-all-taxa.md#bioclip-25-huge); others here built on it: [BioCLIP 2 ONNX conversion with iNaturalist embeddings](../science-bio-medical/species-identification-photos-all-taxa.md#bioclip-2-onnx-conversion-with-inaturalist-embeddings)
- **Discussion:** [1](https://github.com/Imageomics/bioclip/issues/13) · [2](https://github.com/Imageomics/bioclip/issues/20) · [3](https://github.com/Imageomics/bioclip/pull/39) · [4](https://github.com/Imageomics/bioclip/issues/28) · [5](https://github.com/Imageomics/bioclip/pull/16)
- **Popularity:** 287 GitHub stars · 42 Hugging Face likes · 249,689 recent downloads · licence on record: mit
- **When to use it, from the project's page** (picked by a model, not rewritten): “It can also be used for few-shot classification with some images serving as the support set.” [source](https://huggingface.co/imageomics/bioclip-2)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Therefore, the predictions of BioCLIP 2 might be biased toward well-represented species.” [source](https://huggingface.co/imageomics/bioclip-2)

### clip-retrieval

**library** · by rom1504 (LAION) · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2021-06 · maintained

- **What it does:** Compute CLIP embeddings at scale and serve a retrieval API and UI over a FAISS index.
- **Good at:** Large dataset search recipe (LAION).
- **Weak at:** Last push March 2026; heavy dependency set.
- **Research note (no link, unverified):** Used to build the LAION search demos.
- **Links:** [Repo](https://github.com/rom1504/clip-retrieval)
- **Popularity:** 2,802 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=34692907)

### FAISS, USearch and sqlite-vec (vector index)

**library** · by Meta; Unum; Alex Garcia · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, phone, browser · licence: MIT (FAISS); Apache-2.0 (USearch, sqlite-vec) · released 2017 · active

- **What it does:** The index layer under CLIP search: exact or approximate nearest neighbour over image embeddings, from a library to a SQLite extension.
- **Good at:** Millions of images on a laptop; sqlite-vec fits in one file.
- **Weak at:** You choose and re-build the index when you change the embedding model.
- **What people say:** A local semantic image search CLI posted on HN indexed 10 images in over 10 minutes on CPU, showing embedding cost not the index is the bottleneck.
- **Links:** [Repo](https://github.com/facebookresearch/faiss)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41554791)
- **Popularity:** 42,011 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40244277) · [2](https://news.ycombinator.com/item?id=44119387) · [3](https://news.ycombinator.com/item?id=41991726) · [4](https://news.ycombinator.com/item?id=40248216)

### Immich smart search

**tool-app** · by Immich · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: AGPL-3.0 · released 2022-02 · active

- **What it does:** Self-hosted photo manager whose machine-learning container runs a swappable CLIP/SigLIP model for natural-language search, with a curated list of CLIP and multilingual models on Hugging Face.
- **Good at:** The best real-world proof of CLIP search; documented model-choice guidance and memory tables.
- **Weak at:** Switching model needs a full re-index and can leave incompatible data behind.
- **What people say:** Immich's docs say the default is fast but better models exist, recommend NLLB models for single-language users and xlm or siglip2 for multilingual ones.
- **Links:** [Repo](https://github.com/immich-app/immich) · [Home](https://docs.immich.app/features/searching)
- **Discussion:** [1](https://docs.immich.app/features/searching)
- **Popularity:** 120,746 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=39090783) · [2](https://news.ycombinator.com/item?id=39095744)

### Jina CLIP v2 (and v1)

**neural-model** · by Jina AI · 0.22B (v1) / 0.87B (v2) params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 (v1); CC-BY-NC-4.0 (v2) · released 2024-10 · maintained

- **What it does:** Multilingual text-image embeddings with Matryoshka dimensions that also match text-only retrieval quality.
- **Good at:** One model for both text and image search in 89 languages (v2).
- **Weak at:** v2 is non-commercial.
- **What people say:** Named as the multimodal option next to jina-embeddings-v3 in a discussion of embedding models.
- **Links:** [Hugging Face](https://huggingface.co/jinaai/jina-clip-v2)
- **Family** (as declared on Hugging Face): quantized from [jinaai/xlm-roberta-flash-implementation](https://huggingface.co/jinaai/xlm-roberta-flash-implementation)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43966166)
- **Popularity:** 346 Hugging Face likes · 63,032 recent downloads · licence on record: cc-by-nc-4.0

### Jina Embeddings v4 (multimodal and visual documents)

**neural-model** · by Jina AI · 3.75B params · needs about 7.5 GB of memory (estimate) · runs on nvidia, apple · licence: not shown in card metadata (Jina releases are typically non-commercial; check the card) · released 2025-06 · maintained

- **What it does:** Single 3.75B embedder for text, images and page screenshots in one space, with multi-vector (late-interaction) output.
- **Good at:** Search over scanned documents and images with one model.
- **Weak at:** Large for pure image search; licence needs checking before commercial use.
- **What people say:** Users who tested embedding models report that Jina v3 and v4 performed well for them. One developer built a local file search tool that uses Jina Embeddings v4 to create the search vectors for documents, audio and video transcripts.
- **Links:** [Hugging Face](https://huggingface.co/jinaai/jina-embeddings-v4) · [Paper](https://arxiv.org/abs/2506.18902)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44713607) · [2](https://news.ycombinator.com/item?id=47764705)
- **Popularity:** 545 Hugging Face likes · 188,611 recent downloads
- **When to use it, from the project's page** (picked by a model, not rewritten): “The model is specially designed for complex document retrieval, including visually rich documents with charts, tables, and illustrations.” [source](https://huggingface.co/jinaai/jina-embeddings-v4)

### LongCLIP (zer0int GmP fine-tune)

**neural-model** · by community (zer0int, based on Long-CLIP) · 0.43B params · needs about 1 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: not stated on the HF card · released 2024 · maintained

- **What it does:** CLIP ViT-L/14 with text length extended past 77 tokens, plus a community fine-tune popular as a text encoder for image generators.
- **Good at:** Long captions and prompts; used in diffusion workflows.
- **Weak at:** Licence not stated; community fine-tune.
- **Research note (no link, unverified):** About 1.4M Hub downloads, driven by image-generation workflows. No forum thread read in this pass.
- **Links:** [Hugging Face](https://huggingface.co/zer0int/LongCLIP-GmP-ViT-L-14) · [Paper](https://arxiv.org/abs/2403.15378)
- **Family** (as declared on Hugging Face): fine-tuned from [BeichenZhang/LongCLIP-L](https://huggingface.co/BeichenZhang/LongCLIP-L)
- **Popularity:** 80 Hugging Face likes · 1,182 recent downloads

### Marqo FashionSigLIP and FashionCLIP

**neural-model** · by Marqo; Farfetch (patrickjohncyh) · 0.15B-0.2B params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 (FashionSigLIP); MIT (FashionCLIP) · released 2023-02 · maintained

- **What it does:** Fine-tuned CLIP-family models for product and fashion search.
- **Good at:** E-commerce retrieval; FashionSigLIP has about 440K and FashionCLIP about 340K monthly downloads.
- **Weak at:** Domain-specific.
- **What people say:** A FashionCLIP and SigLIP classification demo was shown on HN; no independent head-to-head against generic CLIPs was found.
- **Links:** [Hugging Face](https://huggingface.co/Marqo/marqo-fashionSigLIP)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41385671)
- **Popularity:** 103 Hugging Face likes · 438,135 recent downloads · licence on record: apache-2.0

### MedSigLIP-448

**neural-model** · by Google · 0.88B params · needs about 1.8 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Health AI Developer Foundations terms (HF tag: other; gated) · released 2025-07 · active

- **What it does:** SigLIP trained on radiology, dermatology, pathology, ophthalmology and chest X-ray data; used for medical zero-shot classification and retrieval.
- **Good at:** Zero-shot labels and retrieval on medical images where generic SigLIP is weak.
- **Weak at:** Gated, not a diagnostic device, special terms of use.
- **Research note (no link, unverified):** About 390K downloads and 260 likes on the Hub.
- **Links:** [Hugging Face](https://huggingface.co/google/medsiglip-448) · [Paper](https://arxiv.org/abs/2507.05201)
- **Popularity:** 262 Hugging Face likes · 20,449 recent downloads · licence on record: other

### MetaCLIP 2 (worldwide)

**neural-model** · by Meta · 0.59B-1.9B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-NC-4.0 (non-commercial) · released 2025-07 · maintained

- **What it does:** CLIP trained on worldwide multilingual web data with careful curation, available in B/16 up to giant.
- **Good at:** Multilingual retrieval quality.
- **Weak at:** Non-commercial licence blocks product use.
- **What people say:** Mentioned in the CLIP-ecosystem overviews; adoption limited by the licence.
- **Links:** [Hugging Face](https://huggingface.co/facebook/metaclip-2-worldwide-b16)
- **Discussion:** [1](https://ice-ice-bear.github.io/posts/2026-03-25-clip-ecosystem/)
- **Popularity:** 2 Hugging Face likes · 62,610 recent downloads · licence on record: cc-by-nc-4.0

### MobileCLIP and MobileCLIP2

**neural-model** · by Apple · 11M-125M image + text params · needs about 0.2 GB of memory (estimate) · runs on apple, phone, cpu, browser · licence: Apple ML Research Model License (research purposes only) · released 2024-04 · active

- **What it does:** Image-text models trained with multi-modal reinforced training to be fast on iPhone and used in on-device photo search apps (Queryable).
- **Good at:** Fast on-device zero-shot classification and search; MobileCLIP2-S0 and S2 have about 70K and 55K monthly downloads via timm.
- **Weak at:** Research-only weights block commercial use; apps that use it must check.
- **What people say:** A pair of Show HN iOS apps (Queryable and an on-device CLIP photo search) use MobileCLIP for offline natural-language photo search.
- **Links:** [Hugging Face](https://huggingface.co/timm/MobileCLIP2-S0-OpenCLIP) · [Repo](https://github.com/apple/ml-mobileclip) · [Paper](https://arxiv.org/abs/2508.20691)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42742107) · [2](https://news.ycombinator.com/item?id=45071268)
- **Popularity:** 1,692 GitHub stars · 3 Hugging Face likes · 73,813 recent downloads · licence on record: apple-amlr

### Nomic Embed Vision v1.5

**neural-model** · by Nomic AI · 93M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2024-06 · maintained

- **What it does:** Image encoder aligned to the nomic-embed-text space so text and images share one embedding space.
- **Good at:** Small, permissively licensed, GGUF available.
- **Weak at:** Older and less accurate than SigLIP 2 for pure image search.
- **What people say:** Said to be alignable with nomic-embed-text-1.5 for multimodal retrieval, with modern improvements, though it does not solve all of CLIP's problems.
- **Links:** [Hugging Face](https://huggingface.co/nomic-ai/nomic-embed-vision-v1.5)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44118975)
- **Popularity:** 230 Hugging Face likes · 102,148 recent downloads · licence on record: apache-2.0

### OpenCLIP and LAION CLIP checkpoints

**library** · by LAION / mlfoundations · 0.15B-1.0B params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT (checkpoints on the Hub are mostly MIT; the library is MIT-style) · released 2021-07 · active

- **What it does:** Open training and inference library with ViT-B/L/H CLIPs trained on LAION-2B plus many other models (SigLIP, MobileCLIP, PE) through one API.
- **Good at:** One API for most open CLIP-like models; the library has active daily commits.
- **Weak at:** Training data of LAION checkpoints is a legal grey area for some users.
- **Research note (no link, unverified):** Immich and most Python search tools load models through OpenCLIP or its timm bridge.
- **Links:** [Hugging Face](https://huggingface.co/laion/CLIP-ViT-L-14-laion2B-s32B-b82K) · [Repo](https://github.com/mlfoundations/open_clip)
- **Popularity:** 14,305 GitHub stars · 68 Hugging Face likes · 2,498,774 recent downloads · licence on record: mit

### Perception Encoder (PE-Core)

**neural-model** · by Meta · T/S/B/L/G sizes params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-04 · active

- **What it does:** Vision encoder family whose PE-Core CLIP models (T16 up to G14) are trained to be strong at zero-shot classification and retrieval, including video.
- **Good at:** Apache-2.0 alternative to SigLIP 2; tiny T and S sizes added in mid 2025; used as the backbone in RF-DETR's smallest sizes.
- **Weak at:** Smaller community and tooling than SigLIP and OpenCLIP.
- **What people say:** Described as a CLIP-style model over audio, video and text. Another user built fully local file search using the Perception Encoder for embeddings, with no LLM involved.
- **Links:** [Hugging Face](https://huggingface.co/facebook/PE-Core-B16-224) · [Repo](https://github.com/facebookresearch/perception_models)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48024985) · [2](https://news.ycombinator.com/item?id=43897493)
- **Popularity:** 2,419 GitHub stars · 17 Hugging Face likes · 37,765 recent downloads · licence on record: apache-2.0

### Perceptual hashing (pHash, dHash, aHash via imagehash)

**classical-method** · by classical (JohannesBuchner/imagehash) · needs about 50 MB of memory (estimate) · runs on cpu, phone, browser, mcu · licence: BSD-2-Clause · released 2013-03 · active

- **What it does:** Hash an image to a short bit string so near-duplicates and resized or re-compressed copies can be found by Hamming distance.
- **Good at:** Exact-ish duplicate finding with no model and no GPU; instant.
- **Weak at:** Not semantic: cannot find images that merely look alike by meaning.
- **Research note (no link, unverified):** The standard cheap baseline before a CLIP index; the imagehash repository was still being updated in November 2026.
- **Links:** [Repo](https://github.com/JohannesBuchner/imagehash)
- **Popularity:** 3,890 GitHub stars · licence on record: BSD-2-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=8518539)

### Qwen3-VL-Embedding (2B, 8B) and Reranker

**neural-model** · by Alibaba Qwen · 2B / 8B params · needs about 2.5 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** Multimodal embedding and reranking models built on Qwen3-VL that map text, images and documents into one space.
- **Good at:** Text-to-image, image-to-text and document retrieval with instruction-following queries; GGUF builds exist.
- **Weak at:** Slower and larger than CLIP-style encoders for plain photo search.
- **What people say:** Announced on HN as the next generation of multimodal retrieval; mostly used for document and screenshot search rather than raw photo libraries.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-VL-Embedding-2B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-VL-2B-Instruct](../documents-text/document-question-answering-legacy.md#qwen3-vl-2b-instruct)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46542376)
- **Popularity:** 487 Hugging Face likes · 317,866 recent downloads · licence on record: apache-2.0

### SigLIP 2 (base, large, so400m, giant; NaFlex)

**neural-model** · by Google · 0.09B-1.9B params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser, npu · licence: Apache-2.0 · released 2025-02 · active

- **What it does:** Multilingual vision-language encoder trained with sigmoid loss plus self-distillation and captioning objectives, with NaFlex variants that keep native aspect ratio.
- **Good at:** Best open general-purpose zero-shot classifier and retrieval encoder in a permissive licence; strong multilingual search; ONNX, MLX and Qualcomm builds.
- **Weak at:** The so400m and giant are heavy for phones; still weak at compositional and negated queries.
- **What people say:** Immich benchmarks list a ViT-B-32-SigLIP2-256 model at about the same memory and speed as the default OpenAI ViT-B/32 but with clearly better recall; Immich's docs say siglip2 and xlm models understand queries whatever language the UI uses.
- **Links:** [Hugging Face](https://huggingface.co/google/siglip2-base-patch16-224) · [Paper](https://arxiv.org/abs/2502.14786)
- **Family** (as declared on Hugging Face): others here built on it: [CalorieK](../long-tail-domains/meal-photo-calorie-estimation.md#caloriek), [Alphabet-Sign-Language-Detection](../long-tail-domains/sign-language-recognition-and-translation.md#alphabet-sign-language-detection), [Dog-Breed-120](../long-tail-domains/pet-breed-and-animal-pose.md#dog-breed-120), [Fire-Detection-Siglip2 and vit-fire-detection](../vision/fire-and-smoke-detection.md#fire-detection-siglip2-and-vit-fire-detection), [Food-101 classifiers (Swin, SigLIP2, MobileNet)](../long-tail-domains/meal-photo-calorie-estimation.md#food-101-classifiers-swin-siglip2-mobilenet), [Community GeoGuessr classifiers on the Hub](../geospatial-earth-observation/photo-geolocation-geoclip-streetclip.md#community-geoguessr-classifiers-on-the-hub)
- **Discussion:** [1](https://docs.immich.app/features/searching)
- **Popularity:** 163 Hugging Face likes · 1,273,962 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47711904)

### TIPSv2 (B/14, L/14, so400m/14, g/14)

**neural-model** · by Google DeepMind · 0.2B / 0.49B / 0.86B / 1.5B params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** Contrastive vision-language models trained for spatially rich image features aligned with text, with DPT heads for depth and zero-shot segmentation.
- **Good at:** Dense, localised text-aligned features, useful for zero-shot segmentation and not only whole-image classification.
- **Weak at:** Needs trust_remote_code; limited community adoption so far.
- **What people say:** A tester of the online demo found it weaker than DINOv3 on a low-contrast photo, where its segmentation cut off a helmet. A GitHub issue says its features look less detailed and noisier than DINO.
- **Links:** [Hugging Face](https://huggingface.co/google/tipsv2-b14) · [Repo](https://github.com/google-deepmind/tips)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47896073) · [2](https://github.com/google-deepmind/tips/issues/29) · [3](https://github.com/google-deepmind/tips/pull/9) · [4](https://github.com/google-deepmind/tips/issues/39)
- **Popularity:** 649 GitHub stars · 130 Hugging Face likes · 8,052 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “TIPSv2 (Text-Image Pre-training with Spatial awareness) is a family of contrastive vision-language models that produce spatially rich image features aligned with text embeddings.” [source](https://huggingface.co/google/tipsv2-b14)

### ALIGN (kakaobrain base)

**neural-model** · by Google / Kakao Brain · ~0.17B params · needs about 0.5 GB of memory (estimate) · runs on nvidia, cpu · licence: not stated on the HF card · released 2021-02 · superseded

- **What it does:** Early large-scale noisy-text image-text contrastive model.
- **Good at:** Historical baseline.
- **Weak at:** Superseded by SigLIP 2.
- **Research note (no link, unverified):** About 1.2M downloads; mostly legacy.
- **Links:** [Hugging Face](https://huggingface.co/kakaobrain/align-base) · [Paper](https://arxiv.org/abs/2102.05918)
- **Popularity:** 31 Hugging Face likes · 17,523 recent downloads
- **How it works, from the project's page** (picked by a model, not rewritten): “ALIGN features a dual-encoder architecture with EfficientNet as its vision encoder and BERT as its text encoder, and learns to align visual and text representations with contrastive learning.” [source](https://huggingface.co/kakaobrain/align-base)

### Chinese-CLIP

**neural-model** · by OFA-Sys (Alibaba DAMO) · 0.2B-0.4B params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT (repository; check the card) · released 2022-11 · stale

- **What it does:** CLIP trained on Chinese image-text pairs for Chinese-language zero-shot and retrieval.
- **Good at:** Chinese queries before multilingual SigLIP 2.
- **Weak at:** Largely replaced by SigLIP 2 and Immich's NLLB/XLM models.
- **Research note (no link, unverified):** About 220K monthly downloads.
- **Links:** [Hugging Face](https://huggingface.co/OFA-Sys/chinese-clip-vit-base-patch16)
- **Popularity:** 137 Hugging Face likes · 221,827 recent downloads

### EVA-CLIP / EVA02-CLIP

**neural-model** · by BAAI · 0.15B-5B params · needs about 0.5 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2023-04 · stale

- **What it does:** Masked-image-modelling pretrained CLIP with very strong 2023 retrieval results; the base size is small enough for local use.
- **Good at:** Higher-accuracy alternative to OpenAI CLIP in the 0.15-0.5B range.
- **Weak at:** Superseded by SigLIP 2 and PE-Core.
- **Research note (no link, unverified):** Occasionally recommended in older search-tool threads.
- **Links:** [Hugging Face](https://huggingface.co/timm/eva02_base_patch16_clip_224.merged2b_s8b_b131k)
- **Popularity:** 11,317 recent downloads · licence on record: mit

### OpenAI CLIP (ViT-B/32, B/16, L/14)

**neural-model** · by OpenAI · 0.15B-0.43B params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser · licence: MIT (original release) · released 2021-01 · superseded

- **What it does:** The original image-text contrastive model; ViT-B/32 is still the default in many search apps.
- **Good at:** Smallest memory of the OpenAI family, universal tooling and ports.
- **Weak at:** Surpassed on retrieval and zero-shot accuracy by SigLIP 2, EVA-CLIP and Perception Encoder; English only.
- **What people say:** Immich's docs describe its default (ViT-B-32 OpenAI) as fast but weaker than the alternatives, and its benchmark table lists SigLIP2 at similar size well ahead.
- **Links:** [Hugging Face](https://huggingface.co/openai/clip-vit-base-patch32) · [Paper](https://arxiv.org/abs/2103.00020)
- **Discussion:** [1](https://docs.immich.app/features/searching)
- **Popularity:** 1,054 Hugging Face likes · 16,423,506 recent downloads

### SigLIP (v1, so400m and base)

**neural-model** · by Google · 0.2B-0.88B params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2023-09 · superseded

- **What it does:** First sigmoid-loss CLIP replacement, still the vision tower for many VLMs.
- **Good at:** Strong zero-shot at moderate size; SigLIP so400m is the encoder behind PaliGemma and many Gemma/LFM models.
- **Weak at:** English-focused; replaced by SigLIP 2.
- **What people say:** Used by hobbyist photo-search tools; HN had a Show HN Pinterest clone built on SigLIP embeddings.
- **Links:** [Hugging Face](https://huggingface.co/google/siglip-so400m-patch14-384) · [Paper](https://arxiv.org/abs/2303.15343)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39392582)
- **Popularity:** 697 Hugging Face likes · 807,798 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “You can use the raw model for tasks like zero-shot image classification and image-text retrieval.” [source](https://huggingface.co/google/siglip-so400m-patch14-384)

### TinyCLIP

**neural-model** · by Microsoft / community (wkcn) · 8M-63M params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser · licence: MIT · released 2023-12 · stale

- **What it does:** Distilled CLIP models with affinity mimicking and weight inheritance from 8M to 63M image parameters.
- **Good at:** The smallest usable CLIP-style encoders.
- **Weak at:** Surpassed by MobileCLIP2 and SigLIP 2 small variants.
- **Research note (no link, unverified):** About 100K monthly downloads for the 8M model.
- **Links:** [Hugging Face](https://huggingface.co/wkcn/TinyCLIP-ViT-8M-16-Text-3M-YFCC15M)
- **Popularity:** 16 Hugging Face likes · 112,684 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “TinyCLIP is a novel cross-modal distillation method for large-scale language-image pre-trained models.” [source](https://huggingface.co/wkcn/TinyCLIP-ViT-8M-16-Text-3M-YFCC15M)

### UForm3 (multilingual base, English small/large)

**neural-model** · by Unum · small to large params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2024-04 · stale

- **What it does:** Compact image-text embedders designed to pair with Unum's USearch index.
- **Good at:** Small multilingual encoder with CPU-friendly ONNX.
- **Weak at:** Little maintenance since 2024.
- **Research note (no link, unverified):** No recent community thread found.
- **Links:** [Hugging Face](https://huggingface.co/unum-cloud/uform3-image-text-multilingual-base) · [Repo](https://github.com/unum-cloud/uform)
- **Popularity:** 1,261 GitHub stars · 16 Hugging Face likes · 7,012 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The uform3-image-text-multilingual-base UForm model is a tiny vision and multilingual language encoder, covering 21 languages, mapping them into a shared vector space.” [source](https://huggingface.co/unum-cloud/uform3-image-text-multilingual-base)

## Where to watch

- huggingface.co/models?pipeline_tag=zero-shot-image-classification&sort=trending
- Immich model list on Hugging Face (immich-app) and its benchmark tables
- github.com/mlfoundations/open_clip releases
- Google SigLIP / TIPS and Meta Perception Encoder repos
- Apple MobileCLIP repository
