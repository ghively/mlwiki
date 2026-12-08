# Invisible image and video watermark detection (TrustMark, Video Seal, Stable Signature)

*Family: [Security & ops](README.md) · 8 entries · maturity: moving-fast · researched 2026-12-02*

Embeds an imperceptible bit-string in an image or video, or in a generator's outputs, and later detects and decodes it to show where the content came from.

**Uses:** Tagging your own generated images so you can recognise them later; Soft-binding a C2PA manifest so credentials can be recovered after metadata stripping; Checking whether a file carries a known watermark; Studying how fragile watermarks are against edits and attacks

## State of play

Open neural watermarkers now run on a laptop CPU or small GPU: Adobe's TrustMark (100-bit payload, ONNX runners in Rust, C++ and JavaScript, even a Raspberry Pi NPU build) and Meta's Video Seal family (Video Seal, PixelSeal, ChunkySeal) are MIT-licensed. Meta's earlier Stable Signature and Watermark Anything are research code with mixed licences, and classic frequency-domain tools like invisible-watermark are still widely installed because they are easy. Closed systems such as Google's SynthID are out of scope here. The big open problem is adversarial robustness: Meta itself published WmForger, a black-box method for forging or removing watermarks, and users report that heavy edits, screenshots, crops and re-encoding can defeat decoding. Detection is key-bound, so you can only read watermarks you have the model for.

## What's still missing

No open, widely trusted watermark detector that holds up against a determined adversary or against heavy re-encoding; no neutral third-party detector service for many vendors' marks. Closed schemes such as SynthID are excluded. I did not find Reddit or Hacker News threads in this pass; community voice is from issue trackers.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [IMATAG Stable Signature BZH detector and VAE decoders](#imatag-stable-signature-bzh-detector-and-vae-decoders) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [invisible-watermark](#invisible-watermark) | classical-method | 0.1 GB | ≤16 GB | cpu | MIT | maintained |
| [TrustMark](#trustmark) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, browser, npu | MIT (code and model files) | active |
| [Video Seal (with PixelSeal and ChunkySeal)](#video-seal-with-pixelseal-and-chunkyseal) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | MIT | active |
| [WmForger](#wmforger) | neural-model | 4 GB | ≤16 GB | nvidia | MIT (repository root licence; the subfolder does not restate it) | maintained |
| [Stable Signature](#stable-signature) | neural-model | 8 GB | ≤16 GB | nvidia | CC-BY-NC (most code); MIT for the ldm and taming folders | stale |
| [Tree-Ring Watermarks](#tree-ring-watermarks) | neural-model | 8 GB | ≤16 GB | nvidia | MIT | stale |
| [Watermark Anything (WAM)](#watermark-anything-wam) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | MIT (SA-1B model and code); CC-BY-NC (COCO paper weights) | stale |

## Entries

### IMATAG Stable Signature BZH detector and VAE decoders

**neural-model** · by IMATAG · ResNet-18 backbone for the detector params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released unknown · maintained

- **What it does:** A ResNet-18 classifier that checks whether an image carries the specific watermark from IMATAG's SDXL-turbo demo, plus watermarked SDXL VAE decoders at several strengths.
- **Good at:** A small, runnable example of the Stable Signature idea on a modern SDXL pipeline.
- **Weak at:** Detects only that one demo watermark; exact p-values and tougher robustness need IMATAG's own API; the card admits occasional false positives.
- **What people say:** Low download counts; treat it as a demonstrator. The card says other keys, payloads and attack robustness require contacting the company.
- **Links:** [Hugging Face](https://huggingface.co/imatag/stable-signature-bzh-detector-resnet18)
- **Discussion:** [1](https://huggingface.co/imatag/stable-signature-bzh-detector-resnet18)
- **Popularity:** 4 Hugging Face likes · 43 recent downloads · licence on record: mit

### invisible-watermark

**classical-method** · by community (ShieldMnt) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · maintained

- **What it does:** Python library and CLI for blind watermarking with DWT-DCT, DWT-DCT-SVD and an optional RivaGAN neural encoder.
- **Good at:** Fast on CPU, no GPU or model download for the classic modes; survives JPEG, noise and brightness changes.
- **Weak at:** Not robust to resizing, rotation or crops that change aspect ratio; poor on screenshots and flat backgrounds; decoding is not guaranteed even without attacks.
- **What people say:** The README itself calls it still experimental. It is widely installed because some Stable Diffusion tooling used it as its built-in mark, which many users then strip.
- **Links:** [Repo](https://github.com/ShieldMnt/invisible-watermark)
- **Discussion:** [1](https://github.com/ShieldMnt/invisible-watermark)
- **Popularity:** 1,993 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/ShieldMnt/invisible-watermark/issues/2) · [2](https://github.com/ShieldMnt/invisible-watermark/issues/16) · [3](https://github.com/ShieldMnt/invisible-watermark/issues/23) · [4](https://github.com/ShieldMnt/invisible-watermark/issues/37) · [5](https://github.com/ShieldMnt/invisible-watermark/pull/20)

### TrustMark

**neural-model** · by Adobe (Content Authenticity Initiative) · unknown params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, browser, npu · licence: MIT (code and model files) · released 2023-11 · active

- **What it does:** A watermark encoder/decoder/remover for arbitrary-resolution images with a 100-bit payload and selectable error correction; designed to pair with C2PA.
- **Good at:** Runs on CPU; ONNX variants for Rust, C++, JavaScript (decode only) and a Hailo-8L NPU build; permissive licence on weights.
- **Weak at:** Image-focused, not video; weights are fetched separately; fidelity and robustness trade off by variant; not hardened against a determined remover.
- **What people say:** Issues are mostly about build and packaging (Windows binaries, local model paths) and one report that the Rust decoder loses watermarks because of how it resizes images. The variant Q ONNX encoder and decoder are small files (about 17 MB and 47 MB), mirrored by community uploaders.
- **Links:** [Hugging Face](https://huggingface.co/jean-is/trustmark-onnx) · [Repo](https://github.com/adobe/trustmark) · [Paper](https://arxiv.org/abs/2311.18297)
- **Discussion:** [1](https://github.com/adobe/trustmark/issues) · [2](https://github.com/adobe/trustmark/issues/37) · [3](https://github.com/adobe/trustmark/issues/41)
- **Popularity:** 194 GitHub stars · licence on record: mit
- **Discussions that name it:** [1](https://github.com/adobe/trustmark/issues/17) · [2](https://github.com/adobe/trustmark/pull/19) · [3](https://github.com/adobe/trustmark/pull/28)

### Video Seal (with PixelSeal and ChunkySeal)

**neural-model** · by Meta FAIR · unknown params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2024-12 · active

- **What it does:** Open image and video watermarking with 96/256/1024-bit capacities; extends an image watermarker to video by propagating the mark across frames instead of marking every frame.
- **Good at:** Video-aware design that survives common codecs; permissive licence; streaming script for longer clips; sibling models for higher capacity.
- **Weak at:** Strength setting trades visibility for robustness; the default script loads a whole video into memory; the pip package has had config-loading problems.
- **What people say:** Open issues ask for an official ONNX export, a video-optimised model, Hugging Face releases and help retraining. One user reports visible low-frequency blobs on smooth dark regions at high resolution, and another that extraction degrades after video processing. The 4 GB footprint is my estimate, not a stated figure.
- **Links:** [Hugging Face](https://huggingface.co/facebook/video_seal) · [Repo](https://github.com/facebookresearch/videoseal) · [Paper](https://arxiv.org/abs/2412.09492)
- **Discussion:** [1](https://github.com/facebookresearch/videoseal/issues) · [2](https://github.com/facebookresearch/videoseal/issues/94) · [3](https://github.com/facebookresearch/videoseal/issues/84) · [4](https://github.com/facebookresearch/videoseal/issues/22)
- **Popularity:** 830 GitHub stars · 3 Hugging Face likes · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42413986) · [2](https://github.com/facebookresearch/videoseal/issues/38) · [3](https://github.com/facebookresearch/videoseal/issues/66) · [4](https://github.com/facebookresearch/videoseal/issues/40) · [5](https://github.com/facebookresearch/videoseal/issues/33)

### WmForger

**neural-model** · by Meta FAIR · ConvNeXt-based preference model, size unknown params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: MIT (repository root licence; the subfolder does not restate it) · released 2025-10 · maintained

- **What it does:** A black-box, one-shot method that uses an image preference model to forge or remove watermarks without knowing the watermarker.
- **Good at:** Red-teaming: shows how far a watermark can be attacked without access to its internals.
- **Weak at:** It is an attack tool; the README is unclear whether it removes or extracts marks.
- **What people say:** Users ask for clarification on the reported accuracies and on what the preference model's score means. It is the main reason to treat watermark detection as weak evidence.
- **Links:** [Repo](https://github.com/facebookresearch/videoseal/tree/main/wmforger)
- **Discussion:** [1](https://github.com/facebookresearch/videoseal/issues/63) · [2](https://github.com/facebookresearch/videoseal/issues/68)
- **Popularity:** 830 GitHub stars · licence on record: MIT

### Stable Signature

**neural-model** · by Meta FAIR · needs about 8 GB of memory (estimate) · runs on nvidia · licence: CC-BY-NC (most code); MIT for the ldm and taming folders · released 2023 · stale

- **What it does:** Fine-tunes a latent diffusion model's VAE decoder so every image it generates carries a fixed invisible watermark that a separate extractor reads back.
- **Good at:** Watermark is baked into the generator, so it adds no step after generation; statistical test for 'is this watermarked'.
- **Weak at:** Non-commercial licence; pinned to old PyTorch and Stable Diffusion versions; Diffusers integration marked work-in-progress; a more robust extractor costs image quality.
- **What people say:** The most-discussed issue is that messages do not decode correctly with the provided weights; many others ask how to fine-tune a decoder from Diffusers. The 8 GB footprint is my estimate for Stable Diffusion-class generation.
- **Links:** [Repo](https://github.com/facebookresearch/stable_signature)
- **Discussion:** [1](https://github.com/facebookresearch/stable_signature/issues) · [2](https://github.com/facebookresearch/stable_signature/issues/29)
- **Popularity:** 530 GitHub stars
- **Discussions that name it:** [1](https://github.com/facebookresearch/stable_signature/issues/15) · [2](https://github.com/facebookresearch/stable_signature/issues/5) · [3](https://github.com/facebookresearch/stable_signature/issues/27) · [4](https://github.com/facebookresearch/stable_signature/issues/36)

### Tree-Ring Watermarks

**neural-model** · by University of Maryland (Wen et al.) · needs about 8 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2023-05 · stale

- **What it does:** Hides a key pattern in the Fourier space of the initial noise of a diffusion model, then detects it by inverting the image back to noise.
- **Good at:** No change to the diffusion pipeline and no fine-tuning; a different design from decoder-based marks.
- **Weak at:** Needs DDIM inversion, which breaks on newer diffusers versions; only works for images you generated yourself with the key.
- **What people say:** The README warns that newer diffusers may not work with the inversion code. No community threads read in this pass.
- **Links:** [Repo](https://github.com/YuxinWenRick/tree-ring-watermark) · [Paper](https://arxiv.org/abs/2305.20030)
- **Discussion:** [1](https://github.com/YuxinWenRick/tree-ring-watermark)
- **Popularity:** 369 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/YuxinWenRick/tree-ring-watermark/issues/19) · [2](https://github.com/YuxinWenRick/tree-ring-watermark/issues/27) · [3](https://github.com/YuxinWenRick/tree-ring-watermark/issues/22) · [4](https://github.com/YuxinWenRick/tree-ring-watermark/issues/39) · [5](https://github.com/YuxinWenRick/tree-ring-watermark/issues/37)

### Watermark Anything (WAM)

**neural-model** · by Meta FAIR · unknown params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT (SA-1B model and code); CC-BY-NC (COCO paper weights) · released 2024-11 · stale

- **What it does:** Embeds one or several localized 32-bit messages and segments which parts of an image are watermarked, so mixed or partly edited images can be read.
- **Good at:** Spliced or composited images where only some regions carry a mark; falls back to CPU if no GPU.
- **Weak at:** Archived by Meta in August 2026, so no further fixes; the paper weights are non-commercial; needs the GitHub repo for helper code.
- **What people say:** No community threads read in this pass; the model card has no limitations section and the repo is now read-only, so expect to fork it if you depend on it.
- **Links:** [Hugging Face](https://huggingface.co/facebook/watermark-anything) · [Repo](https://github.com/facebookresearch/watermark-anything) · [Paper](https://arxiv.org/abs/2411.07231)
- **Discussion:** [1](https://github.com/facebookresearch/watermark-anything)
- **Popularity:** 1,133 GitHub stars · 19 Hugging Face likes · licence on record: mit
- **Discussions that name it:** [1](https://github.com/facebookresearch/watermark-anything/issues/4) · [2](https://github.com/facebookresearch/watermark-anything/issues/15)

## Where to watch

- github.com/adobe/trustmark
- github.com/facebookresearch/videoseal
- huggingface.co/imatag
- huggingface.co/briaai (TrustMark weights)
- arXiv cs.CR and cs.CV: watermark removal and forging attacks
