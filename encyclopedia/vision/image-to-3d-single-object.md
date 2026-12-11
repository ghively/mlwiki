# Image-to-3D (single object)

*Family: [Vision](README.md) · 24 entries · maturity: moving-fast · researched 2026-12-02*

Turns one photo of an object into a 3D mesh (sometimes with textures or PBR materials) that can be used in a game engine, a 3D printer or an AR viewer.

**Uses:** Game props and indie assets; 3D printing from a single picture; AR product views; Concept-art to blockout meshes

## State of play

Microsoft's TRELLIS family (v1 and the 4B TRELLIS.2, MIT) and Tencent's Hunyuan3D (2.0, 2mini, 2.1; licence excludes the EU, UK and South Korea) lead the open field, with TripoSR, TripoSG, Step1X-3D, Stable Fast 3D/SPAR3D and InstantMesh as older or lighter alternatives. The official TRELLIS.2 README asks for a 24 GB NVIDIA card, but the 2026 GGML ports (trellis.cpp, trellis2cpp, Pixal3D GGUFs) run it on 16 GB CUDA/Vulkan/ROCm cards, and an M-series Mac at under 6 GB peak at low resolution, so it now fits this catalogue; Hunyuan3D-2.1 needs about 10 GB for shape and 29 GB with texture, so only shape-only and low-VRAM modes qualify. TencentARC's Pixal3D (SIGGRAPH 2026, MIT) is the newest entrant. Meta's SAM 3D Objects (mask-prompted, gated) needs 32 GB and is out of scope. Quality opinions are mixed: some users find open models still behind commercial services such as Meshy and clean-up in Blender is expected; textures and topology are the weak points.

## What's still missing

No open model yet produces game-ready topology, clean UVs and reliable textures from one photo; SAM 3D Objects (32 GB, gated) and Hunyuan3D-2.1 full texture (29 GB) are too big; Step1X-3D, SF3D and InstantMesh memory needs were not verified here.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [COLMAP and Meshroom (photogrammetry)](#colmap-and-meshroom-photogrammetry) | classical-method | 4 GB | ≤16 GB | cpu, nvidia | BSD (COLMAP); MPL-2.0 (AliceVision/Meshroom - verify); OpenMVS is AGPL-3.0 | active |
| [Direct3D-S2](#direct3d-s2) | neural-model | 12 GB | ≤16 GB | nvidia | MIT | active |
| [Hunyuan3D 2.1 (shape + texture)](#hunyuan3d-21-shape--texture) | neural-model | 24 GB | 32 GB class | nvidia | Tencent Hunyuan community licence (check card) | active |
| [Hunyuan3D-2.0 / 2mv (multi-view)](#hunyuan3d-20--2mv-multi-view) | neural-model | 6 GB | ≤16 GB | nvidia, apple, cpu | Tencent Hunyuan Community License (not valid in the EU, UK and South Korea) | maintained |
| [Hunyuan3D-2.1](#hunyuan3d-21) | neural-model | 10 GB | ≤16 GB | nvidia | Tencent Hunyuan Community License (not valid in the EU, UK and South Korea) | maintained |
| [Hunyuan3D-2mini (0.6B shape)](#hunyuan3d-2mini-06b-shape) | neural-model | 6 GB | ≤16 GB | nvidia, apple, cpu | Tencent Hunyuan Community License (Hub tag "other"; not valid in the EU, UK and South Korea) | maintained |
| [Hunyuan3D-Part (P3-SAM + X-Part)](#hunyuan3d-part-p3-sam--x-part) | neural-model | 12 GB | ≤16 GB | nvidia | Not stated on the Hub card | maintained |
| [PartCrafter](#partcrafter) | neural-model | 8 GB | ≤16 GB | nvidia | MIT | maintained |
| [Pixal3D](#pixal3d) | neural-model | 13.2 GB | ≤16 GB | nvidia, amd, browser | MIT (with DINOv3 terms) | active |
| [Step1X-3D](#step1x-3d) | neural-model | 13 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [TRELLIS (v1, image-large)](#trellis-v1-image-large) | neural-model | 16 GB | ≤16 GB | nvidia | MIT | maintained |
| [trellis-mac](#trellis-mac) | tool-app | ? | ? | apple | MIT | maintained |
| [TRELLIS.2 (4B)](#trellis2-4b) | neural-model | 6 GB | ≤16 GB | nvidia, amd, apple, cpu | MIT (weights and code; dependencies such as nvdiffrast carry NVIDIA licences, RMBG-2.0 and DINOv3 their own terms) | active |
| [trellis.cpp](#trelliscpp) | tool-app | 6 GB | ≤16 GB | nvidia, amd, apple, cpu | MIT | active |
| [TripoSF](#triposf) | neural-model | 12 GB | ≤16 GB | nvidia | MIT | maintained |
| [TripoSG](#triposg) | neural-model | 8 GB | ≤16 GB | nvidia | MIT | maintained |
| [TripoSR](#triposr) | neural-model | 6 GB | ≤16 GB | nvidia, cpu, apple | MIT | maintained |
| [Hi3DGen / Stable3DGen (normal bridging)](#hi3dgen--stable3dgen-normal-bridging) | neural-model | ? | ? | nvidia | MIT | stale |
| [InstantMesh](#instantmesh) | neural-model | 3.9 GB | ≤16 GB | nvidia | Apache-2.0 | stale |
| [LGM and Wonder3D (earlier generation)](#lgm-and-wonder3d-earlier-generation) | neural-model | 2 GB | ≤16 GB | nvidia | MIT (LGM); MIT code but AGPL-3.0 on the Hub weights (Wonder3D) | superseded |
| [OpenLRM (mix-large-1.1)](#openlrm-mix-large-11) | neural-model | 3 GB | ≤16 GB | nvidia | CC-BY-NC-4.0 (non-commercial) | stale |
| [Stable Fast 3D (SF3D) and SPAR3D](#stable-fast-3d-sf3d-and-spar3d) | neural-model | 4.8 GB | ≤16 GB | nvidia, apple | Stability AI Community License (free under a revenue threshold); weights gated | stale |
| [Unique3D (multi-view diffuser)](#unique3d-multi-view-diffuser) | neural-model | 8 GB | ≤16 GB | nvidia | MIT (diffusers port) | stale |
| [Zero123++ (v1.2)](#zero123-v12) | neural-model | 6 GB | ≤16 GB | nvidia | Not stated on the Hub card (check repo) | stale |

## Entries

### COLMAP and Meshroom (photogrammetry)

**classical-method** · by COLMAP authors / AliceVision · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD (COLMAP); MPL-2.0 (AliceVision/Meshroom - verify); OpenMVS is AGPL-3.0 · released 2014-08 · active

- **What it does:** Structure-from-motion and multi-view stereo that rebuilds an object from dozens of overlapping photos with no learned prior; not single-image, but the standard non-neural way to get an accurate mesh.
- **Good at:** Faithful, measurable geometry and textures when you can take 30-100 photos; both active in December 2026; runs on CPU with optional GPU.
- **Weak at:** Needs many well-lit photos; fails on shiny, textureless or moving objects.
- **What people say:** A Hacker News commenter asked whether any learned model helps photogrammetry for a 48-photo statue set where classic tools struggled.
- **Links:** [Repo](https://github.com/colmap/colmap) · [Home](https://github.com/alicevision/Meshroom)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42786040)
- **Popularity:** 13,354 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=19689636) · [2](https://news.ycombinator.com/item?id=27615267)

### Direct3D-S2

**neural-model** · by wushuang98 / NJU-3DV · unknown params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2025-05 · active

- **What it does:** Sparse SDF volume diffusion for high-resolution mesh generation from one image; the Hub repo was updated November 2026.
- **Good at:** Fine geometry at high resolution with relatively low training cost; MIT.
- **Weak at:** Geometry only (no texture); the smallest practical VRAM is not stated on the card so the footprint is an estimate.
- **Research note (no link, unverified):** Several community demo Spaces.
- **Links:** [Hugging Face](https://huggingface.co/wushuang98/Direct3D-S2) · [Paper](https://arxiv.org/abs/2505.17412)
- **Popularity:** 81 Hugging Face likes · 1,627 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “We introduce Direct3D‑S2 , a scalable 3D generation framework based on sparse volumes that achieves superior output quality with dramatically reduced training costs.” [source](https://huggingface.co/wushuang98/Direct3D-S2)

### Hunyuan3D 2.1 (shape + texture)

**neural-model** · by Tencent · 3B-class DiT + paint model params · needs about 24 GB of memory (estimate) · runs on nvidia · licence: Tencent Hunyuan community licence (check card) · released 2025-06 · active

- **What it does:** Image to 3D mesh then PBR texturing; shape DiT fp16 is 7.4 GB (measured), the texture stage is what pushes memory up. Total is an estimate from reports, not measured.
- **Good at:** Textured game-ready meshes.
- **Weak at:** Texture stage is the heavy part; footprint figure is approximate.
- **What people say:** One thread asks when newer versions such as 2.5 or 3.0 will be open-sourced, and says the output quality of 2.1 is only average.
- **Links:** [Hugging Face](https://huggingface.co/tencent/Hunyuan3D-2.1)
- **Family** (as declared on Hugging Face): others here built on it: [Hunyuan3D-Part (P3-SAM and X-Part)](../generation-image-3d-animation/part-aware-and-artist-style-meshes.md#hunyuan3d-part-p3-sam-and-x-part)
- **Discussion:** [1](https://huggingface.co/tencent/Hunyuan3D-2.1/discussions/13)
- **Popularity:** 1,422 Hugging Face likes · 146,235 recent downloads · licence on record: other

### Hunyuan3D-2.0 / 2mv (multi-view)

**neural-model** · by Tencent · unknown (shape and texture models) params · needs about 6 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Tencent Hunyuan Community License (not valid in the EU, UK and South Korea) · released 2025-01 · maintained

- **What it does:** Two-stage diffusion pipeline (shape then texture) for image-to-3D; the 2mv variant accepts several views of the same object.
- **Good at:** Large community, ComfyUI nodes and a Turbo mode giving shapes in about a second on a 4090.
- **Weak at:** Texture stage needs about 16 GB; licence exclusions; Windows install issues.
- **What people say:** A Hacker News researcher who tried to replicate the project page examples found real-world results more modest than the showcase, and the Hunyuan3D-2.1 GitHub has a 30-comment thread asking Tencent to open 2.5.
- **Links:** [Hugging Face](https://huggingface.co/tencent/Hunyuan3D-2) · [Repo](https://github.com/Tencent-Hunyuan/Hunyuan3D-2)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42786040) · [2](https://news.ycombinator.com/item?id=43419237) · [3](https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1/issues/111)
- **Popularity:** 15,647 GitHub stars · 1,873 Hugging Face likes · 347,786 recent downloads · licence on record: other

### Hunyuan3D-2.1

**neural-model** · by Tencent · unknown (shape and texture models) params · needs about 10 GB of memory (estimate) · runs on nvidia · licence: Tencent Hunyuan Community License (not valid in the EU, UK and South Korea) · released 2025-06 · maintained

- **What it does:** Adds production-ready PBR material generation; about 10 GB for shape, 21 GB for texture and 29 GB for both, with a low-VRAM mode.
- **Good at:** Best open texture quality from multi-view diffusion; PBR maps.
- **Weak at:** Only the shape stage fits 16 GB comfortably; texture stage does not; repo last pushed October 2025 and users keep asking for the newer 2.5.
- **What people say:** A benchmark on AMD unified memory measured about 29 GiB peak (versus under 9 GiB for TRELLIS.2 at the same face count) and twice the run time; issue threads are dominated by Windows installation.
- **Links:** [Hugging Face](https://huggingface.co/tencent/Hunyuan3D-2.1) · [Repo](https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1)
- **Family** (as declared on Hugging Face): others here built on it: [Hunyuan3D-Part (P3-SAM and X-Part)](../generation-image-3d-animation/part-aware-and-artist-style-meshes.md#hunyuan3d-part-p3-sam-and-x-part)
- **Discussion:** [1](https://hawkymisc.github.io/blog/trellis2-vs-hunyuan3d-gfx1151.html) · [2](https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1/issues/12) · [3](https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1/issues/111)
- **Popularity:** 4,617 GitHub stars · 1,422 Hugging Face likes · 146,235 recent downloads · licence on record: other

### Hunyuan3D-2mini (0.6B shape)

**neural-model** · by Tencent · 0.6B (shape); separate texture model params · needs about 6 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Tencent Hunyuan Community License (Hub tag "other"; not valid in the EU, UK and South Korea) · released 2025-03 · maintained

- **What it does:** Smaller shape-generation model in the Hunyuan3D 2 line; about 6 GB for shape alone and about 16 GB with the texture model using --low_vram_mode.
- **Good at:** Lowest memory of the Hunyuan line; runs on Windows, Linux and macOS; Turbo variants give meshes in seconds.
- **Weak at:** Regional licence restrictions; texture stage is the heavy part.
- **What people say:** On Hacker News the licence exclusion of the EU, UK and South Korea drew immediate complaints, and questions about whether it runs on a single 4090.
- **Links:** [Hugging Face](https://huggingface.co/tencent/Hunyuan3D-2mini) · [Repo](https://github.com/Tencent-Hunyuan/Hunyuan3D-2)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42786040)
- **Popularity:** 15,647 GitHub stars · 161 Hugging Face likes · 76,594 recent downloads · licence on record: other

### Hunyuan3D-Part (P3-SAM + X-Part)

**neural-model** · by Tencent · unknown params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: Not stated on the Hub card · released 2025-09 · maintained

- **What it does:** Segments a 3D mesh into parts and generates part-level geometry; built on Hunyuan3D-2.1.
- **Good at:** Splitting a generated or scanned mesh into editable parts.
- **Weak at:** Card gives no licence; footprint estimated.
- **Research note (no link, unverified):** About 24 community Spaces exist.
- **Links:** [Hugging Face](https://huggingface.co/tencent/Hunyuan3D-Part) · [Paper](https://arxiv.org/abs/2509.06784)
- **Family** (as declared on Hugging Face): fine-tuned from [Hunyuan3D-2.1 (shape stage)](../generation-image-3d-animation/text-to-3d.md#hunyuan3d-21-shape-stage)
- **Popularity:** 203 Hugging Face likes · 5,867 recent downloads

### PartCrafter

**neural-model** · by wgsxm · 1.4B params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2025-06 · maintained

- **What it does:** Generates a 3D object as separate meshes for each part from one image.
- **Good at:** Part-separated meshes ready for editing.
- **Weak at:** Part quality varies on cluttered images.
- **Research note (no link, unverified):** Many community Spaces.
- **Links:** [Hugging Face](https://huggingface.co/wgsxm/PartCrafter) · [Paper](https://arxiv.org/abs/2506.05573)
- **Popularity:** 36 Hugging Face likes · 1,527 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “PartCrafter is a structured 3D generative model that jointly generates multiple parts and objects from a single RGB image in one shot.” [source](https://huggingface.co/wgsxm/PartCrafter)

### Pixal3D

**neural-model** · by Tencent ARC · unknown params · needs about 13.2 GB of memory (estimate) · runs on nvidia, amd, browser · licence: MIT (with DINOv3 terms) · released 2026-08 · active

- **What it does:** SIGGRAPH 2026 pixel-aligned 3D generation from images that builds on the TRELLIS.2 architecture, with a multiview, camera-aware backbone; GGUF q8_0 builds run in trellis.cpp and a pixal3d.cpp fork adds a WebGPU/WASM browser target.
- **Good at:** Newest permissive model in the TRELLIS line with ComfyUI nodes and GGML support within weeks.
- **Weak at:** Little independent testing yet; memory need not documented in what was read.
- **What people say:** Hub q8_0 GGUF repos already have over 100k downloads combined; ComfyUI and multi-view workflow repos appeared the same month.
- **Links:** [Hugging Face](https://huggingface.co/vegax87/Pixal3D) · [Repo](https://github.com/TencentARC/Pixal3D)
- **Discussion:** [1](https://github.com/raven38/pixal3d.cpp)
- **Popularity:** 2,716 GitHub stars · 1 Hugging Face likes · 37,396 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49950247)

### Step1X-3D

**neural-model** · by StepFun · unknown (separate geometry and texture models) params · needs about 13 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-05 · maintained

- **What it does:** Two-part geometry plus texture generation pipeline with controllable style; Apache-2.0 repo.
- **Good at:** Fully permissive licence for a textured pipeline.
- **Weak at:** Memory requirement and quality were not verified; small community compared with TRELLIS.
- **What people say:** Listed in licence guides as an Apache-2.0 option.
- **Links:** [Hugging Face](https://huggingface.co/stepfun-ai/Step1X-3D) · [Repo](https://github.com/stepfun-ai/Step1X-3D)
- **Discussion:** [1](https://vi3w.in/guides/best-open-source-3d-ai-2027)
- **Popularity:** 909 GitHub stars · 111 Hugging Face likes · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “For geometry generation, the hybrid VAE-DiT component produces watertight TSDF representations by employing perceiver-based latent encoding with sharp edge sampling for detail preservation.” “Notebly, the framework uniquely bridges 2D and 3D generation paradigms by supporting direct transfer of 2D control techniques~(e.g., LoRA) to 3D synthesis.” [source](https://huggingface.co/stepfun-ai/Step1X-3D)

### TRELLIS (v1, image-large)

**neural-model** · by Microsoft · about 1.2B params · needs about 16 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2024-12 · maintained

- **What it does:** CVPR 2025 structured 3D latents model producing meshes, radiance fields or Gaussians from an image; about 2.4M Hub downloads.
- **Good at:** The permissive default for a 16 GB card; Gaussian and mesh outputs; a normal-map variant improves geometry detail.
- **Weak at:** Texture detail and resolution lower than TRELLIS.2; Linux/NVIDIA only officially.
- **What people say:** A vi3w licence guide still calls it the safest permissive choice for 16 GB.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/TRELLIS-image-large) · [Repo](https://github.com/microsoft/TRELLIS)
- **Discussion:** [1](https://vi3w.in/guides/best-open-source-3d-ai-2027)
- **Popularity:** 14,445 GitHub stars · 714 Hugging Face likes · 2,415,072 recent downloads · licence on record: mit

### trellis-mac

**tool-app** · by shivampkumar (community) · n/a (PyTorch/MPS port of TRELLIS.2) params · memory need unknown · runs on apple · licence: MIT · released 2026-04 · maintained

- **What it does:** Runs TRELLIS.2 natively on Apple Silicon by replacing CUDA-only sparse convolution and attention kernels with pure-PyTorch versions.
- **Good at:** Opened Mac access to image-to-3D; the Show HN reached over 200 points.
- **Weak at:** Slow compared with CUDA; RAM need was a top question (an 8 GB Mac asking whether to buy 24 or 32 GB).
- **What people say:** Hacker News commenters praised the porting effort, noted MPS has long been possible but demos skip it for speed, and one user said TRELLIS quality is 'useless tier' compared with Meshy.
- **Links:** [Repo](https://github.com/shivampkumar/trellis-mac)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47828896)
- **Popularity:** 519 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Sparse 3D Convolution (backends/conv_none.py): Implements submanifold sparse convolution by building a spatial hash of active voxels, gathering neighbor features for each kernel position, applying weights via matrix multiplication, and scatter-adding results back.” [source](https://github.com/shivampkumar/trellis-mac)

### TRELLIS.2 (4B)

**neural-model** · by Microsoft · 4B (three flow transformers about 1.3B each) params · needs about 6 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: MIT (weights and code; dependencies such as nvdiffrast carry NVIDIA licences, RMBG-2.0 and DINOv3 their own terms) · released 2025-12 · active

- **What it does:** Native structured-latent image-to-3D model producing textured meshes with PBR material maps at up to 1024-cube resolution. Official code is CUDA-only and wants 24 GB; GGML ports and quantised weights bring it to 16 GB cards and Macs.
- **Good at:** Best open detail and PBR output of the permissively licensed models; measured as light as about 8.7 GiB peak on an AMD unified-memory system at a 40k-face budget; strong community (13k stars).
- **Weak at:** Official path needs a 24 GB+ NVIDIA GPU and fails on bf16 or Windows in places; dependency licences complicate commercial use; peak memory varies by input.
- **What people say:** GitHub issues are full of Windows install steps, CUDA 13/RTX 5090 problems and requests for non-CUDA backends; one asks whether nvdiffrast's NVIDIA licence blocks commercial use. A Japanese benchmark on an AMD Ryzen AI Max system found it faster and about three times lighter than Hunyuan3D-2.1 at 40k faces but one input failed at 1M faces. On Hacker News one user called TRELLIS 'in the useless tier' next to Meshy.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/TRELLIS.2-4B) · [Repo](https://github.com/microsoft/TRELLIS.2)
- **Discussion:** [1](https://github.com/microsoft/TRELLIS.2/issues/4) · [2](https://github.com/microsoft/TRELLIS.2/issues/22) · [3](https://github.com/microsoft/TRELLIS.2/issues/74) · [4](https://hawkymisc.github.io/blog/trellis2-vs-hunyuan3d-gfx1151.html) · [5](https://news.ycombinator.com/item?id=47828896)
- **Popularity:** 13,379 GitHub stars · 1,572 Hugging Face likes · 2,403,400 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49112047) · [2](https://news.ycombinator.com/item?id=47829945) · [3](https://news.ycombinator.com/item?id=47830057)

### trellis.cpp

**tool-app** · by pwilkin (community) · n/a (GGML port of TRELLIS.2-4B) params · needs about 6 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: MIT · released 2026-06 · active

- **What it does:** Standalone C++/GGML implementation of the full TRELLIS.2 pipeline (background removal to UV-textured GLB) with CUDA, Vulkan, ROCm and Metal back ends, a resident HTTP server, a 'Trellis Studio' desktop installer and quantised model sets; also a media backend for Lemonade.
- **Good at:** No Python or PyTorch at runtime; the 1024 cascade fits a 16 GB card via FlashAttention; res-512 on an Apple M5 peaked at 5.6 GB RSS in about nine minutes.
- **Weak at:** Full weight download is about 16.5 GB on disk; young project with fast-moving releases; some steps (background removal) are CUDA-only.
- **What people say:** 423 GitHub stars within months and a Hugging Face conversion repo with over 200k downloads; sibling ports (trellis2cpp by LocalAI, pixal3d.cpp) show others building on it.
- **Links:** [Hugging Face](https://huggingface.co/ilintar/trellis2-gguf) · [Repo](https://github.com/pwilkin/trellis.cpp)
- **Discussion:** [1](https://huggingface.co/LocalAI-io/TRELLIS.2-4B-GGUF)
- **Popularity:** 423 GitHub stars · 25 Hugging Face likes · 224,625 recent downloads · licence on record: other

### TripoSF

**neural-model** · by VAST-AI · unknown params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2025-03 · maintained

- **What it does:** Sparse-voxel representation VAE for very high-resolution 3D shapes; the Hub card lists it as image-to-3D reconstruction.
- **Good at:** High resolution geometry.
- **Weak at:** Card documents the VAE rather than a full image pipeline; footprint estimated.
- **What people say:** Commenters describe its VAE as a sparse-voxel, surface-only representation based on Flexicubes, which cuts memory enough to reconstruct shapes at very high resolution.
- **Links:** [Hugging Face](https://huggingface.co/VAST-AI/TripoSF) · [Paper](https://arxiv.org/abs/2503.21732)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43612877)
- **Popularity:** 56 Hugging Face likes · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “TripoSF leverages a novel SparseFlex representation that combines the accuracy of Flexicubes with an efficient sparse voxel structure, focusing computation on surface-adjacent regions.” [source](https://huggingface.co/VAST-AI/TripoSF)

### TripoSG

**neural-model** · by VAST AI Research · 1.4B params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2025-03 · maintained

- **What it does:** Rectified-flow shape generator that produces high-fidelity untextured meshes; needs roughly 8 GB or more.
- **Good at:** Permissive licence and clean geometry for the memory.
- **Weak at:** Shape only; no texture stage; development paused since April 2025.
- **What people say:** Licence guides list it as the permissive mid-range option behind TRELLIS.
- **Links:** [Hugging Face](https://huggingface.co/VAST-AI/TripoSG) · [Repo](https://github.com/VAST-AI-Research/TripoSG)
- **Discussion:** [1](https://vi3w.in/guides/best-open-source-3d-ai-2027)
- **Popularity:** 1,975 GitHub stars · 155 Hugging Face likes · 14,866 recent downloads · licence on record: mit

### TripoSR

**neural-model** · by Stability AI and VAST/Tripo · unknown (sub-2B feed-forward transformer) params · needs about 6 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: MIT · released 2024-02 · maintained

- **What it does:** Feed-forward transformer that reconstructs a vertex-coloured mesh from one image in well under a second on a good GPU.
- **Good at:** Very fast and light, MIT, simple to embed; many ports (ComfyUI, Blender add-ons).
- **Weak at:** Low-resolution geometry and vertex colours rather than real textures; torchmcubes build problems are a frequent complaint.
- **What people say:** The most commented issues are build errors for torchmcubes (#48, #3) and requests for higher texture resolution and real UV texturing (#22, #76).
- **Links:** [Hugging Face](https://huggingface.co/stabilityai/TripoSR) · [Repo](https://github.com/VAST-AI-Research/TripoSR) · [Home](https://stability.ai/news/triposr-3d-generation)
- **Discussion:** [1](https://github.com/VAST-AI-Research/TripoSR/issues/48) · [2](https://github.com/VAST-AI-Research/TripoSR/issues/22) · [3](https://news.ycombinator.com/item?id=39597578)
- **Popularity:** 7,555 GitHub stars · 702 Hugging Face likes · 368,131 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “TripoSR is a fast and feed-forward 3D generative model developed in collaboration between Stability AI and Tripo AI.” [source](https://huggingface.co/stabilityai/TripoSR)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The model should not be used to intentionally create or disseminate 3D models that people would foreseeably find disturbing, distressing, or offensive; or content that propagates historical or current stereotypes.” [source](https://huggingface.co/stabilityai/TripoSR)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47050674) · [2](https://news.ycombinator.com/item?id=47039045) · [3](https://news.ycombinator.com/item?id=42376484)

### Hi3DGen / Stable3DGen (normal bridging)

**neural-model** · by Stable-X · TRELLIS-sized params · memory need unknown · runs on nvidia · licence: MIT · released 2025-03 · stale

- **What it does:** Uses estimated normal maps as an intermediate to give TRELLIS-style generation sharper surface detail; a normal-conditioned TRELLIS checkpoint is on the Hub.
- **Good at:** Improved geometric detail on top of an MIT stack.
- **Weak at:** Work-in-progress repo; last pushed July 2025.
- **Research note (no link, unverified):** Modest adoption (about 20k Hub downloads of the normal checkpoint).
- **Links:** [Hugging Face](https://huggingface.co/Stable-X/trellis-normal-v0-1) · [Repo](https://github.com/Stable-X/Stable3DGen)
- **Popularity:** 1,294 GitHub stars · 15 Hugging Face likes · 19,535 recent downloads · licence on record: mit

### InstantMesh

**neural-model** · by Tencent ARC · unknown (multi-view diffusion plus reconstruction model) params · needs about 3.9 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-04 · stale

- **What it does:** Generates six views with a diffusion model then reconstructs a mesh with a large reconstruction model in about ten seconds.
- **Good at:** Permissive licence; widely integrated in 3D pipelines (over 500k downloads).
- **Weak at:** Slower and softer than newer TRELLIS/Hunyuan models; last pushed January 2025.
- **What people say:** Appears in licence guides alongside Step1X-3D as an Apache-2.0 option.
- **Links:** [Hugging Face](https://huggingface.co/TencentARC/InstantMesh) · [Repo](https://github.com/TencentARC/InstantMesh)
- **Discussion:** [1](https://vi3w.in/guides/best-open-source-3d-ai-2027)
- **Popularity:** 4,635 GitHub stars · 350 Hugging Face likes · 540,679 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “By synergizing the strengths of an off-the-shelf multiview diffusion model and a sparse-view reconstruction model based on the LRM architecture, InstantMesh is able to create diverse 3D assets within 10 seconds.” [source](https://huggingface.co/TencentARC/InstantMesh)

### LGM and Wonder3D (earlier generation)

**neural-model** · by ashawkey / xxlong0 · 0.4B (LGM) / about 1B (Wonder3D) params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: MIT (LGM); MIT code but AGPL-3.0 on the Hub weights (Wonder3D) · released 2023-10 · superseded

- **What it does:** Earlier multi-view or Gaussian-splat single-image methods (Large Multi-View Gaussian Model, Wonder3D cross-domain diffusion).
- **Good at:** Gaussian output (LGM) and normal+colour views (Wonder3D) for research.
- **Weak at:** Superseded by TRELLIS/Hunyuan; Wonder3D weight licence conflicts with its repo licence.
- **Research note (no link, unverified):** Mostly cited as baselines in 2025-26 papers.
- **Links:** [Hugging Face](https://huggingface.co/ashawkey/LGM) · [Repo](https://github.com/xxlong0/Wonder3D)
- **Popularity:** 5,461 GitHub stars · 167 Hugging Face likes · licence on record: mit

### OpenLRM (mix-large-1.1)

**neural-model** · by 3DTopia / zxhezexin · 452M params · needs about 3 GB of memory (estimate) · runs on nvidia · licence: CC-BY-NC-4.0 (non-commercial) · released 2024-03 · stale

- **What it does:** Open reimplementation of the Large Reconstruction Model, a feed-forward single-image-to-3D model.
- **Good at:** Small and fast.
- **Weak at:** Non-commercial licence; quality behind TRELLIS and Hunyuan3D.
- **Research note (no link, unverified):** Historic baseline.
- **Links:** [Hugging Face](https://huggingface.co/zxhezexin/openlrm-mix-large-1.1) · [Paper](https://arxiv.org/abs/2311.04400)
- **Popularity:** 6 Hugging Face likes · 108 recent downloads · licence on record: cc-by-nc-4.0

### Stable Fast 3D (SF3D) and SPAR3D

**neural-model** · by Stability AI · 1.0B (SF3D) / 2.0B (SPAR3D) params · needs about 4.8 GB of memory (estimate) · runs on nvidia, apple · licence: Stability AI Community License (free under a revenue threshold); weights gated · released 2024-07 · stale

- **What it does:** Fast feed-forward mesh generators: SF3D gives UV-unwrapped textured meshes with lighting separated out; SPAR3D adds a point-cloud stage for edit-before-mesh control.
- **Good at:** UV-unwrapped, textured output in seconds; SF3D has over 1,600 Hub likes.
- **Weak at:** Gated weights and revenue-capped licence; no commits since early 2025; VRAM need not confirmed here.
- **What people say:** Popular on the Hub but quieter than TRELLIS and Hunyuan3D since their releases.
- **Links:** [Hugging Face](https://huggingface.co/stabilityai/stable-fast-3d) · [Repo](https://github.com/Stability-AI/stable-fast-3d)
- **Discussion:** [1](https://vi3w.in/guides/best-open-source-3d-ai-2027)
- **Popularity:** 1,971 GitHub stars · 1,682 Hugging Face likes · 115,805 recent downloads · licence on record: other

### Unique3D (multi-view diffuser)

**neural-model** · by Tsinghua / AVAR · 860M (mv stage) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: MIT (diffusers port) · released 2024-05 · stale

- **What it does:** Image-to-3D pipeline that makes orthographic views, upscales them and reconstructs a textured mesh.
- **Good at:** Sharp textures from a single image.
- **Weak at:** Multi-stage pipeline with several models to load.
- **Research note (no link, unverified):** Low downloads for the diffusers port.
- **Links:** [Hugging Face](https://huggingface.co/Luffuly/unique3d-mvimage-diffuser) · [Paper](https://arxiv.org/abs/2405.20343)
- **Popularity:** 8 recent downloads · licence on record: mit

### Zero123++ (v1.2)

**neural-model** · by Sudo AI · 866M params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: Not stated on the Hub card (check repo) · released 2023-10 · stale

- **What it does:** Turns one image into six consistent views, which feed a reconstruction model such as InstantMesh.
- **Good at:** Consistent multi-view images from one photo; 1.4M downloads because InstantMesh depends on it.
- **Weak at:** Only a front stage; needs a reconstructor.
- **Research note (no link, unverified):** Widely used as a component in other 3D pipelines.
- **Links:** [Hugging Face](https://huggingface.co/sudo-ai/zero123plus-v1.2)
- **Popularity:** 27 Hugging Face likes · 11,643 recent downloads

## Where to watch

- microsoft/TRELLIS.2 and pwilkin/trellis.cpp releases
- Tencent-Hunyuan and TencentARC orgs on Hugging Face
- Hugging Face image-to-3d listing sorted by recent
- ComfyUI core 3D nodes
- Stability AI and VAST AI Research
- r/StableDiffusion and r/3Dprinting (not readable from this research tool)
