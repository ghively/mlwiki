# Fast preview decoders

*Family: [Generation: image, 3D & animation](README.md) · 16 entries · maturity: mature · researched 2026-12-02*

Replaces a diffusion model's heavy VAE decoder with a tiny network so latents can be shown (or decoded) in milliseconds with little memory.

**Uses:** Live step-by-step previews in ComfyUI, sd.cpp, Krita; Cutting VAE decode time and VRAM at high resolution; Real-time or webcam-style pipelines; Low-memory runtimes on phones and iGPUs

## State of play

madebyollin's TAESD family set the pattern and still gets real use: about 2.4M parameters for SD1.x, with TAESDXL, TAESD3 and TAEF1 for newer latents, all MIT. Every new VAE now needs its own matching tiny decoder, which the community supplies quickly: TAEF2 for FLUX.2, TAEQI2.1 for Qwen-Image 2.1 and AcademiaSD's TAE-Krea-2 (1.23M, decoder-only). Black Forest Labs shipped its own FLUX.2 small decoder (~28M vs ~50M, about 1.4x faster and lighter) and fal released a 2.9M FLUX.2 tiny autoencoder. In the other direction, finetuned full-size VAEs fix texture problems (madebyollin's Qwen-Image 2.1 texture-fix VAE; Ostris's MiniMax-H3 decoder), and NVIDIA's PiD replaces decode-and-upscale with pixel diffusion. ComfyUI falls back to a Latent2RGB linear approximation when no tiny decoder is wired, and some tiny decoders (Krea 2) need a separate node.

## What's still missing

No generic tiny decoder: each new VAE (FLUX.2, Qwen 2.1, Krea 2, H3) needs its own; tooling does not auto-detect them; no tiny decoders yet for MOSS-Image beyond reusing the FLUX.2 small decoder.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [FLUX.2 small decoder](#flux2-small-decoder) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [FLUX.2 Tiny AutoEncoder](#flux2-tiny-autoencoder) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [KVAE-2D 3.0](#kvae-2d-30) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | active |
| [Latent2RGB (linear latent preview)](#latent2rgb-linear-latent-preview) | classical-method | <1 MB | ≤16 GB | cpu, nvidia, amd, apple, browser, phone, mcu | GPL-3.0 (part of ComfyUI) | maintained |
| [Ostris H3 Image VAE](#ostris-h3-image-vae) | neural-model | 3 GB | ≤16 GB | nvidia | MiniMax-H3 image community licence | active |
| [PiD (Pixel Diffusion Decoder)](#pid-pixel-diffusion-decoder) | neural-model | 8 GB | ≤16 GB | nvidia | NVSCLv1 non-commercial (per sd.cpp docs; check card) | active |
| [Steppe H3 to FLUX.2 latent translator](#steppe-h3-to-flux2-latent-translator) | neural-model | 1 GB | ≤16 GB |  | other | active |
| [TAE Krea 2](#tae-krea-2) | neural-model | 50 MB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [TAEF1](#taef1) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | maintained |
| [TAEF2](#taef2) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | active |
| [TAEQI2.1 (and Tinier)](#taeqi21-and-tinier) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | active |
| [TAESD](#taesd) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser | MIT | maintained |
| [TAESD3](#taesd3) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | maintained |
| [TAESDXL](#taesdxl) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser | MIT | maintained |
| [Texture-fix VAE for Qwen-Image 2.1](#texture-fix-vae-for-qwen-image-21) | neural-model | 2 GB | ≤16 GB | nvidia | Qwen Research License (non-commercial) | active |
| [VAE tiling and AutoencoderTiny (diffusers / sd.cpp)](#vae-tiling-and-autoencodertiny-diffusers--sdcpp) | library | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 / MIT | active |

## Entries

### FLUX.2 small decoder

**neural-model** · by Black Forest Labs · ~28M decoder params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** Official distilled decoder (about 28M vs ~50M) compatible with klein 4B/9B and dev; about 1.4x faster and uses about 1.4x less VRAM at decode.
- **Good at:** Near-identical output with lower decode cost; drop-in; MOSS-Image also uses it.
- **Weak at:** Decoder only; text rendering unaffected.
- **Research note (no link, unverified):** ~160k downloads: widely adopted.
- **Links:** [Hugging Face](https://huggingface.co/black-forest-labs/FLUX.2-small-decoder)
- **Popularity:** 194 Hugging Face likes · 166,631 recent downloads · licence on record: apache-2.0

### FLUX.2 Tiny AutoEncoder

**neural-model** · by fal · 2.92M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-11 · active

- **What it does:** Distilled stand-in for the FLUX.2-dev autoencoder; fal says up to 20x faster with 28x fewer parameters at a small quality loss.
- **Good at:** Real-time FLUX.2 decode; Apache.
- **Weak at:** Needs custom code, trust_remote_code.
- **Research note (no link, unverified):** ~64 likes; fine-tunes for klein 4B appear.
- **Links:** [Hugging Face](https://huggingface.co/fal/FLUX.2-Tiny-AutoEncoder)
- **Family** (as declared on Hugging Face): fine-tuned from [FLUX.2 \[dev\] (Q4_K_M GGUF)](../generation-image-3d-animation/text-to-image-general.md#flux2-dev-q4_k_m-gguf)
- **Popularity:** 64 Hugging Face likes · 206 recent downloads · licence on record: apache-2.0

### KVAE-2D 3.0

**neural-model** · by Kandinsky Lab · 85.6M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2026-11 · active

- **What it does:** Compact image VAE (8x down, 32 latent channels) trained for latent diffusion.
- **Good at:** Small, MIT VAE for new from-scratch models.
- **Weak at:** Trained on an undisclosed internal set; mixed generation gains.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/kandinskylab/KVAE-2D-3.0)
- **Popularity:** 15 Hugging Face likes · 232 recent downloads · licence on record: mit

### Latent2RGB (linear latent preview)

**classical-method** · by ComfyUI / community · n/a (a 3x4 matrix) params · needs about <1 MB of memory (estimate) · runs on cpu, nvidia, amd, apple, browser, phone, mcu · licence: GPL-3.0 (part of ComfyUI) · released 2023 · maintained

- **What it does:** A fixed linear projection from latent channels to RGB; instant and free but blurry, used when no tiny VAE is available.
- **Good at:** Zero cost.
- **Weak at:** Looks muddy.
- **What people say:** It is ComfyUI's default 'Auto' preview and the reason TAE-Krea-2 was made.
- **Links:** [Repo](https://github.com/Comfy-Org/ComfyUI)
- **Discussion:** [1](https://huggingface.co/AcademiaSD/TAE-Krea-2)
- **Popularity:** 149,701 GitHub stars · licence on record: GPL-3.0

### Ostris H3 Image VAE

**neural-model** · by ostris · 0.6B params · needs about 3 GB of memory (estimate) · runs on nvidia · licence: MiniMax-H3 image community licence · released 2026-11 · active

- **What it does:** Decoder fine-tune of MiniMax-H3-Image's VAE that smooths over-sharp details and improves small text and faces.
- **Good at:** Example of per-model decoder fixes.
- **Weak at:** Only helps the (33B) H3 family.
- **Research note (no link, unverified):** ~100 likes.
- **Links:** [Hugging Face](https://huggingface.co/ostris/ostris_h3_image_vae)
- **Family** (as declared on Hugging Face): fine-tuned from [MiniMax-H3-Image](../generation-image-3d-animation/text-to-image-general.md#minimax-h3-image)
- **Popularity:** 103 Hugging Face likes · 10,503 recent downloads · licence on record: other

### PiD (Pixel Diffusion Decoder)

**neural-model** · by NVIDIA · unknown params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: NVSCLv1 non-commercial (per sd.cpp docs; check card) · released 2026-07 · active

- **What it does:** Replaces VAE decode (and decode-then-upscale) with a pixel-space diffusion decoder conditioned on the latent and prompt; sd.cpp supports it as an edit-style pipeline with a Gemma-2-2B encoder.
- **Good at:** Sharper detail at decode time, 4x-style upscaling.
- **Weak at:** Not a preview tool; slower than a VAE and non-commercial.
- **Research note (no link, unverified):** ~420 likes on the Hub.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/PiD)
- **Family** (as declared on Hugging Face): fine-tuned from [Z-Image (base)](../generation-image-3d-animation/text-to-image-general.md#z-image-base)
- **Popularity:** 418 Hugging Face likes · 272 recent downloads

### Steppe H3 to FLUX.2 latent translator

**neural-model** · by TensorForger · 193M (1-step); 192M (base) params · needs about 1 GB of memory (estimate) · licence: other · released 2026-11 · active

- **What it does:** Translates a MiniMax-H3-Image VAE latent into the FLUX.2 VAE latent of the same image, so it can be decoded by a FLUX.2 decoder without a second sampling pass of the base model.
- **Good at:** Recovers fine detail such as small faces, text and textures that the MiniMax-H3 decoder smooths away. Runs in one step, works at any resolution and aspect ratio, and chains with the Steppe-Flux.2 upscaler.
- **Weak at:** Images only, with no H3 video latents. Other VAEs are not supported, and it is labelled experimental.
- **What people say:** The only report found is a write-up of the author's own Reddit release post, not independent user feedback. It describes the translator as an experimental way to generate with MiniMax H3 Image and decode through the FLUX.2 VAE, avoiding the native decoder's token-border seams and dirty fine detail. The author says it beats other H3 decoder fixes, which are blurrier or over-smoothed, and that it runs slightly slower than the native decode.
- **Links:** [Hugging Face](https://huggingface.co/TensorForger/Steppe-H3-to-Flux.2)
- **Family** (as declared on Hugging Face): adapter on [MiniMax-H3-Image](../generation-image-3d-animation/text-to-image-general.md#minimax-h3-image)
- **Discussion:** [1](https://agihunt.info/p/1a22ef65f01b91217ce77669cc1)
- **Popularity:** 11 Hugging Face likes · 2,170 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “Steppe is a family of small generative models that run directly on VAE latents.” [source](https://huggingface.co/TensorForger/Steppe-H3-to-Flux.2)

### TAE Krea 2

**neural-model** · by AcademiaSD · 1.23M params · needs about 50 MB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026 · active

- **What it does:** 2.5 MB decoder-only preview model for Krea 2; ComfyUI's built-in TAESD option does not load it, so KJNodes' Model Preview Override node is needed.
- **Good at:** Sharper Krea 2 previews than the default Latent2RGB.
- **Weak at:** Preview only, decoder only, Krea 2 only.
- **What people say:** The model card documents the extra-node workaround.
- **Links:** [Hugging Face](https://huggingface.co/AcademiaSD/TAE-Krea-2)
- **Discussion:** [1](https://huggingface.co/AcademiaSD/TAE-Krea-2)
- **Popularity:** 9 Hugging Face likes · licence on record: apache-2.0

### TAEF1

**neural-model** · by madebyollin · 2.46M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2024-12 · maintained

- **What it does:** Tiny decoder/encoder for FLUX.1's VAE latent, also used for previewing models that reuse FLUX.1's VAE.
- **Good at:** FLUX.1-family previews.
- **Weak at:** Slightly reduced quality.
- **Research note (no link, unverified):** ~10.7k monthly downloads; ComfyUI Impact Pack exposes a TAEF1 preview option.
- **Links:** [Hugging Face](https://huggingface.co/madebyollin/taef1)
- **Popularity:** 54 Hugging Face likes · 10,880 recent downloads · licence on record: mit

### TAEF2

**neural-model** · by madebyollin · ~2-3M (not on card) params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2026-01 · active

- **What it does:** Tiny autoencoder for the FLUX.2 VAE (32-channel latent), also used for klein; not yet integrated into Diffusers.
- **Good at:** Previews for FLUX.2 klein/dev and models that share the FLUX.2 VAE.
- **Weak at:** Needs wrapper code; Klein needs diffusers from GitHub.
- **Research note (no link, unverified):** ~35 likes soon after release.
- **Links:** [Hugging Face](https://huggingface.co/madebyollin/taef2)
- **Popularity:** 35 Hugging Face likes · licence on record: mit

### TAEQI2.1 (and Tinier)

**neural-model** · by madebyollin · ~few M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2026-10 · active

- **What it does:** Tiny autoencoder for Qwen-Image 2.1's 64-channel, 16x-compressed RGBA latent, plus a Tinier variant.
- **Good at:** Previews and RGBA latents for Qwen-Image 2.1.
- **Weak at:** Encoder only mimics the original; needs wrapper code.
- **Research note (no link, unverified):** ~26 likes soon after release.
- **Links:** [Hugging Face](https://huggingface.co/madebyollin/taeqi2_1)
- **Popularity:** 26 Hugging Face likes · licence on record: mit

### TAESD

**neural-model** · by madebyollin · 2.45M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser · licence: MIT · released 2023 · maintained

- **What it does:** Tiny AutoEncoder for Stable Diffusion 1.x/2.x with the same latent API as the real VAE; used for real-time previews and as a fast encoder/decoder.
- **Good at:** Millisecond previews, tiny memory, works inside diffusers (AutoencoderTiny), ComfyUI and sd.cpp.
- **Weak at:** Slightly reduced quality, not for SDXL (use TAESDXL), fp16 can be poor.
- **What people say:** Practitioners suggest hooking TAESD into the sampling loop to decode intermediate latents, which makes few-step generation (e.g. LCM LoRAs in ComfyUI) feel more responsive, and one real-time demo exposes it as a toggle. GitHub issues mostly ask for the training code and for versions covering newer VAEs (FLUX.2, Qwen, SANA). One user reports previews turning black with the Flux Kontext variant, which they traced to NaNs in the latent.
- **Links:** [Hugging Face](https://huggingface.co/madebyollin/taesd) · [Repo](https://github.com/madebyollin/taesd)
- **Discussion:** [1](https://news.ycombinator.com/item?id=38351275) · [2](https://news.ycombinator.com/item?id=39477290) · [3](https://github.com/madebyollin/taesd/issues/2) · [4](https://github.com/madebyollin/taesd/issues/11) · [5](https://github.com/madebyollin/taesd/issues/35) · [6](https://github.com/madebyollin/taesd/issues/32)
- **Popularity:** 1,009 GitHub stars · 74 Hugging Face likes · 28,082 recent downloads · licence on record: mit
- **When to use it, from the project's page** (picked by a model, not rewritten): “TAESD is useful for real-time previewing of the SD generation process.” [source](https://huggingface.co/madebyollin/taesd)
- **Discussions that name it:** [1](https://github.com/madebyollin/taesd/issues/30)

### TAESD3

**neural-model** · by madebyollin · ~2.4M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2024-06 · maintained

- **What it does:** Tiny 16-channel decoder for the SD3/SD3.5 latent.
- **Good at:** SD3 previews.
- **Weak at:** Few users since SD3.5 faded.
- **What people say:** The comments don't discuss TAESD3 specifically. One commenter suggests using the original TAESD to decode intermediate latents during generation to make interactive, few-step SD/SDXL setups feel lower-latency, and another shows a demo with a toggle for TAESD, but neither gives feedback on the SD3 variant.
- **Links:** [Hugging Face](https://huggingface.co/madebyollin/taesd3)
- **Discussion:** [1](https://news.ycombinator.com/item?id=38351275) · [2](https://news.ycombinator.com/item?id=39477290)
- **Popularity:** 40 Hugging Face likes · 880 recent downloads · licence on record: mit
- **When to use it, from the project's page** (picked by a model, not rewritten): “TAESD3 is useful for real-time previewing of the SD3 generation process.” [source](https://huggingface.co/madebyollin/taesd3)

### TAESDXL

**neural-model** · by madebyollin · ~2.4M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser · licence: MIT · released 2023 · maintained

- **What it does:** Tiny decoder for the SDXL VAE latent; OpenVINO and MLX ports exist.
- **Good at:** SDXL previews.
- **Weak at:** SDXL only.
- **What people say:** Commenters mention TAESD-style tiny decoders mainly as a way to improve perceived latency: one suggests hooking into the generation steps and decoding intermediate latents with TAESD alongside few-step LCM LoRAs on SD/SDXL in ComfyUI. Another builds a real-time SDXL Lightning demo with a switch for using TAESD, but the comments say little else about quality or experience.
- **Links:** [Hugging Face](https://huggingface.co/madebyollin/taesdxl)
- **Discussion:** [1](https://news.ycombinator.com/item?id=38351275) · [2](https://news.ycombinator.com/item?id=39477290)
- **Popularity:** 64 Hugging Face likes · 5,452 recent downloads · licence on record: mit
- **When to use it, from the project's page** (picked by a model, not rewritten): “TAESDXL is useful for real-time previewing of the SDXL generation process.” [source](https://huggingface.co/madebyollin/taesdxl)

### Texture-fix VAE for Qwen-Image 2.1

**neural-model** · by madebyollin · ~0.3B params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: Qwen Research License (non-commercial) · released 2026-10 · active

- **What it does:** Fine-tuned Qwen-Image 2.1 VAE that removes checkerboard artefacts and fp16 NaNs; there is a separate one for Qwen-Image 1 and Krea 2.
- **Good at:** Cleaner fine textures, fp16-safe.
- **Weak at:** Slightly lower reconstruction accuracy; non-commercial.
- **What people say:** ~267k downloads; answers the 'diamond grid pattern caused by VAE' complaints on the Qwen page.
- **Links:** [Hugging Face](https://huggingface.co/madebyollin/texture-fix-vae-for-qwen-image-2.1)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen-Image 2.1](../generation-image-3d-animation/text-to-image-general.md#qwen-image-21)
- **Discussion:** [1](https://huggingface.co/Qwen/Qwen-Image-2.1/discussions)
- **Popularity:** 242 Hugging Face likes · 270,018 recent downloads · licence on record: other

### VAE tiling and AutoencoderTiny (diffusers / sd.cpp)

**library** · by Hugging Face; leejet · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 / MIT · released 2023 · active

- **What it does:** Tiled decoding and the AutoencoderTiny class that loads TAESD-style models; --vae-tiling and --taesd in stable-diffusion.cpp.
- **Good at:** Fixes out-of-memory at decode on 8 GB cards.
- **Weak at:** Tile seams on some models.
- **What people say:** Maintainers answer large-allocation Vulkan errors with 'VAE tiling is the usual solution'.
- **Links:** [Repo](https://github.com/huggingface/diffusers)
- **Discussion:** [1](https://github.com/leejet/stable-diffusion.cpp/issues/761)
- **Popularity:** 35,002 GitHub stars · licence on record: Apache-2.0

## Where to watch

- madebyollin on the Hub and GitHub
- black-forest-labs small decoders
- fal tiny autoencoders
- KJNodes preview overrides
- stable-diffusion.cpp docs/taesd.md
