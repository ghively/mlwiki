# Printable (watertight) 3D generation

*Family: [Generation: image, 3D & animation](README.md) · 14 entries · maturity: unsolved · researched 2026-12-02*

Produces or repairs 3D models that are closed, manifold meshes a slicer accepts without hand repair, either by generating them that way or by remeshing generator output.

**Uses:** 3D printing AI-generated models; Fixing holes and non-manifold edges; Game-ready low-poly with clean topology; Toy and miniature printing

## State of play

No open generator reliably outputs print-ready meshes. Practitioners report that TRELLIS.2 and Pixal3D use O-Voxel surfaces that are not manifold by design, with Pixal3D producing thin double shells and small leaks, so the standard workaround is a watertight remesher afterwards. Community ComfyUI workflows (PixelArtistry's Watertight Meshes with the WTiVo node and CuMesh) automate that step; classical libraries (Manifold, Trimesh, PyMeshLab, fTetWild, ManifoldPlus) and new Rust or Blender tools (Sutura, MeshPrep) do the repair. Hole-filling and shell-thickening tools are mature, but they either lose detail or need a fast NVIDIA GPU. Open problem: end-to-end generation with watertightness and wall thickness built in.

## What's still missing

No open model generates print-ready (manifold, enough wall thickness) meshes end to end; everything runs a generator then a separate remesher, and the best remeshers are CUDA-only. A small model trained to emit watertight SDFs with wall-thickness constraints is missing.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ADMesh](#admesh) | classical-method | 0.1 GB | ≤16 GB | cpu | GPL-2.0 | maintained |
| [CuMesh](#cumesh) | library | 4 GB | ≤16 GB | nvidia | MIT | active |
| [fTetWild and ManifoldPlus](#ftetwild-and-manifoldplus) | classical-method | 2 GB | ≤16 GB | cpu | MPL-2.0 (fTetWild); unspecified (ManifoldPlus) | maintained |
| [Manifold](#manifold) | library | 0.5 GB | ≤16 GB | cpu, browser | Apache-2.0 | active |
| [MeshPrep and Kido-Mesh-Watertight](#meshprep-and-kido-mesh-watertight) | tool-app | 2 GB | ≤16 GB | cpu, nvidia | unspecified (MeshPrep) / MIT (Kido) | maintained |
| [Open3D](#open3d) | library | 0.5 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [Pixal3D](#pixal3d) | neural-model | 10 GB | ≤16 GB | nvidia, apple | MIT | active |
| [PixelArtistry Watertight Meshes (ComfyUI workflows)](#pixelartistry-watertight-meshes-comfyui-workflows) | tool-app | 8 GB | ≤16 GB | nvidia | NOASSERTION (repo licence unspecified); node packs carry their own licences | active |
| [PyMeshFix](#pymeshfix) | library | 0.2 GB | ≤16 GB | cpu | GPL-3.0 | maintained |
| [PyMeshLab / MeshLab](#pymeshlab--meshlab) | library | 0.5 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [Sutura](#sutura) | tool-app | 0.1 GB | ≤16 GB | cpu | NOASSERTION (see repo) | active |
| [TRELLIS.2 (O-Voxel meshes) and trellis2.cpp](#trellis2-o-voxel-meshes-and-trellis2cpp) | neural-model | 16 GB | ≤16 GB | nvidia, apple, amd | MIT (code and weights); NVIDIA nvdiffrast/nvdiffrec dependencies carry their own terms | active |
| [Trimesh](#trimesh) | library | 0.2 GB | ≤16 GB | cpu | MIT | active |
| [WTiVo (Watertight Voxel) ComfyUI node](#wtivo-watertight-voxel-comfyui-node) | tool-app | 6 GB | ≤16 GB | nvidia | GPL-3.0 | active |

## Entries

### ADMesh

**classical-method** · by community · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: GPL-2.0 · released 1995 · maintained

- **What it does:** A command-line tool and C library that repairs STL files: joins nearby facets within a tolerance, fills holes, fixes normal directions and removes degenerate facets.
- **Good at:** Quick, deterministic STL repair before slicing, with a report of unconnected facets and bad normals.
- **Weak at:** Reads only STL; mends simple defects but not self-intersections or thin walls.
- **Research note (no link, unverified):** The ancestor of repair steps inside several slicers; still mentioned as a no-GPU first pass.
- **Links:** [Repo](https://github.com/admesh/admesh)
- **Popularity:** 259 GitHub stars · licence on record: GPL-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “ADMesh is a program for processing triangulated solid meshes.” [source](https://github.com/admesh/admesh)
- **Discussions that name it:** [1](https://github.com/admesh/admesh/issues/7) · [2](https://github.com/admesh/admesh/pull/50) · [3](https://github.com/admesh/admesh/pull/31) · [4](https://github.com/admesh/admesh/pull/49)

### CuMesh

**library** · by Jianfeng Xiang (TRELLIS author) · needs about 4 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2026 · active

- **What it does:** A CUDA/PyTorch mesh library for cleaning, decimation, hole filling, non-manifold edge repair, UDF remeshing and UV unwrapping; the geometry tool underneath TRELLIS.2.
- **Good at:** Fast GPU hole filling and repair of generator output.
- **Weak at:** Needs CUDA toolkit 12.4+; an ROCm/HIP user reported cudaMemcpy2D failures above about 1M rows.
- **What people say:** TRELLIS.2 users trace platform issues (HIP, new Blackwell architectures) to CuMesh and file fixes there.
- **Links:** [Repo](https://github.com/JeffreyXiang/CuMesh)
- **Discussion:** [1](https://github.com/microsoft/TRELLIS.2/issues/169)
- **Popularity:** 227 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “CuMesh is a GPU-accelerated library designed for high-performance 3D geometry processing directly within the PyTorch ecosystem.” “It provides efficient primitives for mesh cleaning, decimation, remeshing, and UV unwrapping.” “CUDA-Accelerated Mesh Operations: Fast topology queries, simplification, hole filling, and cleaning.” [source](https://github.com/JeffreyXiang/CuMesh)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47830057) · [2](https://github.com/JeffreyXiang/CuMesh/pull/36) · [3](https://github.com/JeffreyXiang/CuMesh/pull/17) · [4](https://github.com/JeffreyXiang/CuMesh/pull/5)

### fTetWild and ManifoldPlus

**classical-method** · by Yixin Hu / Jiahui Huang et al. · needs about 2 GB of memory (estimate) · runs on cpu · licence: MPL-2.0 (fTetWild); unspecified (ManifoldPlus) · released 2020 / 2020 · maintained

- **What it does:** Robust tetrahedral meshing that can turn messy meshes into clean closed surfaces (fTetWild, MPL-2.0) and a watertight manifold generator for triangle soups (ManifoldPlus).
- **Good at:** Turning very dirty input into guaranteed watertight output; fTetWild is bundled inside Sutura.
- **Weak at:** Alter geometry and can be slow on huge meshes; ManifoldPlus repo is unmaintained since 2023.
- **What people say:** Users praise it as an even better implementation of TetWild. Build problems come up often, including CMake and GMP errors and linker errors on Windows, a result that differs between the binary and library builds on Linux, and a missing binary after CMake. A pull request fixed building on Apple silicon.
- **Links:** [Repo](https://github.com/wildmeshing/fTetWild)
- **Discussion:** [1](https://github.com/wildmeshing/fTetWild/issues/26) · [2](https://github.com/wildmeshing/fTetWild/issues/12) · [3](https://github.com/wildmeshing/fTetWild/issues/33) · [4](https://github.com/wildmeshing/fTetWild/issues/10) · [5](https://github.com/wildmeshing/fTetWild/issues/65) · [6](https://github.com/wildmeshing/fTetWild/pull/86)
- **Popularity:** 617 GitHub stars · licence on record: MPL-2.0

### Manifold

**library** · by Emmett Lalish (community) · needs about 0.5 GB of memory (estimate) · runs on cpu, browser · licence: Apache-2.0 · released 2020 · active

- **What it does:** A geometry library for creating and operating on manifold triangle meshes with guaranteed topological robustness, in C++, Python (manifold3d) and WASM.
- **Good at:** Boolean operations that never leave non-manifold output; the engine behind several CAD tools.
- **Weak at:** It operates on meshes that are already manifold; it does not repair broken input.
- **What people say:** The one linked pull request adds Minkowski sum and difference operations, and its author says the naive method gives cleaner output mesh topology without needing surface simplification.
- **Links:** [Repo](https://github.com/elalish/manifold) · [Home](https://manifoldcad.org)
- **Discussion:** [1](https://github.com/elalish/manifold/pull/666)
- **Popularity:** 2,462 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Manifold is a geometry library dedicated to creating and operating on manifold triangle meshes.” [source](https://github.com/elalish/manifold)

### MeshPrep and Kido-Mesh-Watertight

**tool-app** · by DragonAceNL / sdujack2012 (community) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: unspecified (MeshPrep) / MIT (Kido) · released 2026 · maintained

- **What it does:** Small community tools: MeshPrep automatically fixes broken 3D models for printing and verifies the result; Kido-Mesh-Watertight is a Linux-native ComfyUI node that closes AI-3D triangle soups without a Windows-only dependency.
- **Good at:** Fill the Windows-only gap for ComfyUI watertight remeshing.
- **Weak at:** Single-developer projects with a handful of stars.
- **Research note (no link, unverified):** No outside discussion found; they exist because the other ComfyUI watertight nodes are Windows or CUDA-binary only.
- **Links:** [Repo](https://github.com/DragonAceNL/MeshPrep)
- **Popularity:** 1 GitHub stars

### Open3D

**library** · by Intel ISL / community · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2018 · active

- **What it does:** A C++ and Python library for 3D data: meshes, point clouds, registration, reconstruction and visualisation, with CPU wheels for Python 3.10-3.14.
- **Good at:** Scripted mesh clean-up, simplification and surface reconstruction in a pipeline when Trimesh or PyMeshLab are not enough; CPU-only wheel exists.
- **Weak at:** Not a dedicated manifold or print-repair tool; Python wheels can lag new Python versions.
- **Research note (no link, unverified):** Treated as the general-purpose 3D toolbox; people combine it with Trimesh and PyMeshLab rather than choosing one.
- **Links:** [Repo](https://github.com/isl-org/Open3D)
- **Popularity:** 14,278 GitHub stars

### Pixal3D

**neural-model** · by Tencent ARC · about 1.3B per DiT (several variants, 46 GB of checkpoints in total) params · needs about 10 GB of memory (estimate) · runs on nvidia, apple · licence: MIT · released 2026-04 · active

- **What it does:** Pixel-aligned image-to-3D that builds on the TRELLIS.2 pipeline with multi-view support, a low-VRAM mode (default resolution 1024) and a standard mode at 1536.
- **Good at:** Strong image alignment; low-VRAM mode loads models on demand; AstraForge states 10+ GB VRAM.
- **Weak at:** Thin double-shell surfaces with tiny holes; it is not watertight by default.
- **What people say:** An issue reports double parallel surfaces with small leaks; a commenter explained that O-Voxel surfaces are not manifold, tightening the shell by changing remesh_project will not make it printable, and they fused RGBD renders into a TSDF to keep only the outer surface at the cost of detail.
- **Links:** [Hugging Face](https://huggingface.co/TencentARC/Pixal3D) · [Repo](https://github.com/TencentARC/Pixal3D) · [Home](https://ldyang694.github.io/projects/pixal3d/)
- **Discussion:** [1](https://github.com/TencentARC/Pixal3D/issues/18)
- **Popularity:** 2,716 GitHub stars · 418 Hugging Face likes · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “Pixal3D generates high-fidelity 3D assets from a single image.” “Unlike previous methods that loosely inject image features via attention, Pixal3D explicitly lifts pixel features into 3D through back-projection, establishing direct pixel-to-3D correspondences.” [source](https://huggingface.co/TencentARC/Pixal3D)
- **When to use it, from the project's page** (picked by a model, not rewritten): “We provide a Gradio web demo for Pixal3D, which allows you to generate 3D meshes from images interactively.” [source](https://huggingface.co/TencentARC/Pixal3D)
- **Discussions that name it:** [1](https://github.com/TencentARC/Pixal3D/issues/7) · [2](https://github.com/TencentARC/Pixal3D/issues/16) · [3](https://news.ycombinator.com/item?id=49950247)

### PixelArtistry Watertight Meshes (ComfyUI workflows)

**tool-app** · by PixelArtistry (community) · n/a (workflows on TRELLIS.2 / Pixal3D with WTiVo and CuMesh) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: NOASSERTION (repo licence unspecified); node packs carry their own licences · released 2026-09 · active

- **What it does:** Free local ComfyUI workflows plus a Windows installer that turn one image into a watertight, print-ready 3D model (1536 or 2048 resolution) and into a game-ready low-poly asset with baked textures.
- **Good at:** A packaged recipe: 8 GB+ GPUs use 1536 resolution; 16 GB+ and 32 GB RAM are recommended for the 2K workflow.
- **Weak at:** Windows installer targeted at RTX 20-50 series; one user reports it does not work on the latest torch and CUDA with a 5090 and sees no reliable workaround.
- **What people say:** The first issue says it fails on current torch/CUDA with an RTX 5090 and that a downgrade is too time-consuming, pointing to the same CuMesh/sm120 problems seen in the TRELLIS community.
- **Links:** [Repo](https://github.com/pixelartistry/PixelArtistry-Watertight-Meshes)
- **Discussion:** [1](https://github.com/pixelartistry/PixelArtistry-Watertight-Meshes/issues/1)
- **Popularity:** 113 GitHub stars

### PyMeshFix

**library** · by PyVista (community) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2018 · maintained

- **What it does:** A Python wrapper around MeshFix to repair holes in surface meshes automatically.
- **Good at:** Fast hole filling and cleanup of triangle soups from scans or AI output.
- **Weak at:** GPL; may change fine detail near repaired areas.
- **What people say:** It is described as a useful mesh repair project, and practitioners note that some slicers only offer mesh repair on Windows. Reported problems include the wrapper requiring PyVista, an access violation on Windows, and missing Python 3.10 wheels, with NumPy 2 support added later.
- **Links:** [Repo](https://github.com/pyvista/pymeshfix)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42793695) · [2](https://github.com/pyvista/pymeshfix/issues/21) · [3](https://github.com/pyvista/pymeshfix/issues/16) · [4](https://github.com/pyvista/pymeshfix/issues/41) · [5](https://github.com/pyvista/pymeshfix/pull/42) · [6](https://github.com/pyvista/pymeshfix/pull/66)
- **Popularity:** 412 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/pyvista/pymeshfix/issues/8)

### PyMeshLab / MeshLab

**library** · by ISTI-CNR VCLab · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2005 (MeshLab) / 2020 (PyMeshLab) · active

- **What it does:** The long-running open mesh processing system and its Python bindings, with filters for hole closing, remeshing, decimation and manifold cleaning.
- **Good at:** A deep filter library for mesh cleanup before printing.
- **Weak at:** GPL; PyMeshLab updates have slowed (last pushed early 2026).
- **What people say:** Installing the Python bindings is the common pain point: DLL and Qt_5 symbol errors on Windows and Linux, no M1 wheel at the time, a core dump in texture parametrization on Arch, and absolute paths written into the OBJ mtllib line on Windows. MeshLab itself is described as open source and capable.
- **Links:** [Repo](https://github.com/cnr-isti-vclab/PyMeshLab)
- **Discussion:** [1](https://github.com/cnr-isti-vclab/PyMeshLab/issues/47) · [2](https://github.com/cnr-isti-vclab/PyMeshLab/issues/167) · [3](https://github.com/cnr-isti-vclab/PyMeshLab/issues/207) · [4](https://github.com/cnr-isti-vclab/PyMeshLab/issues/225) · [5](https://github.com/cnr-isti-vclab/PyMeshLab/issues/343) · [6](https://github.com/cnr-isti-vclab/PyMeshLab/issues/341)
- **Popularity:** 999 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “PyMeshLab is a Python library that interfaces to MeshLab, the popular open source application for editing and processing large 3D triangle meshes.” [source](https://github.com/cnr-isti-vclab/PyMeshLab)

### Sutura

**tool-app** · by Krateian (community) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: NOASSERTION (see repo) · released 2026-11 · active

- **What it does:** A Rust STL/3MF/OBJ repair tool (CLI, GUI, file-manager right-click and an OrcaSlicer plugin) with 19 ranked repair methods and bundled fTetWild, built because the usual one-click repairs (3D Builder, Bambu Studio's Netfabb-based Fix model) are Windows-only.
- **Good at:** Linux and macOS, small install (45-66 MB), repairs only what is broken and keeps the original file.
- **Weak at:** Brand-new; licence not clearly stated.
- **Research note (no link, unverified):** Its README explains the gap: common repair paths are Windows-only, which is the reason it exists.
- **Links:** [Repo](https://github.com/Krateian/Sutura)
- **Popularity:** 14 GitHub stars

### TRELLIS.2 (O-Voxel meshes) and trellis2.cpp

**neural-model** · by Microsoft / LocalAI · 4B params · needs about 16 GB of memory (estimate) · runs on nvidia, apple, amd · licence: MIT (code and weights); NVIDIA nvdiffrast/nvdiffrec dependencies carry their own terms · released 2025-12 · active

- **What it does:** Image-to-3D with an O-Voxel field-free structure producing PBR meshes at up to 1536 cubed; official guidance asks for 24 GB, but GGUF/ggml ports (trellis2.cpp, trellis.cpp) and community quantizations bring it to consumer GPUs and Vulkan. The 16 GB footprint is an estimate for the ggml/quantized ports; the official figure is 24 GB.
- **Good at:** The best-regarded open image-to-3D geometry for watertight-after-welding results on NVIDIA; the official HF Space output became fully watertight after welding UV seams in one user's test.
- **Weak at:** Not manifold by design per a commenter; non-CUDA ports show scattered holes (tens of thousands of boundary edges on one ROCm port); a Hacker News commenter called results from arbitrary photos worse than the showcase.
- **What people say:** An AMD ROCm tester found about 220K boundary edges on their port versus zero on the official Space after welding; a Hacker News commenter said TRELLIS 2 needs a 24 GB GPU and another called the HF demo output far below the showcase.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/TRELLIS.2-4B) · [Repo](https://github.com/microsoft/TRELLIS.2) · [Paper](https://arxiv.org/abs/2512.14692)
- **Discussion:** [1](https://github.com/microsoft/TRELLIS.2/issues/169) · [2](https://news.ycombinator.com/item?id=46295295) · [3](https://github.com/TencentARC/Pixal3D/issues/18)
- **Popularity:** 13,379 GitHub stars · 1,572 Hugging Face likes · 2,403,400 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/microsoft/TRELLIS.2/issues/4) · [2](https://github.com/microsoft/TRELLIS.2/issues/19) · [3](https://github.com/microsoft/TRELLIS.2/issues/22)

### Trimesh

**library** · by Michael Dawson-Haggerty · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2013 · active

- **What it does:** Python library for loading and analysing triangular meshes, including watertightness checks, hole filling, normal fixing and conversion between formats.
- **Good at:** The glue library of 3D generation pipelines; simple watertight tests and basic repair.
- **Weak at:** Repair is basic (fill small holes, fix winding); no heavy remeshing.
- **What people say:** Practitioners suggest that for some mesh tasks it is easier to generate the geometry in Python with trimesh than to rely on a language model. Users report that mesh.contains gave inaccurate results, which they suspected came from PyEmbree.
- **Links:** [Repo](https://github.com/mikedh/trimesh)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46802536) · [2](https://github.com/mikedh/trimesh/issues/242)
- **Popularity:** 3,736 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Trimesh is a pure Python 3.10+ library for loading and using triangular meshes with an emphasis on watertight surfaces.” “The goal of the library is to provide a full featured and well tested Trimesh object which allows for easy manipulation and analysis, in the style of the Polygon object in the Shapely library.” [source](https://github.com/mikedh/trimesh)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Calculate cross sections for a 2D outline, or slice a mesh for a 3D remainder mesh, i.e. slicing for 3D-printing.” “Calculate mass properties, including volume, center of mass, moment of inertia, principal components of inertia, etc.” [source](https://github.com/mikedh/trimesh)
- **Discussions that name it:** [1](https://github.com/mikedh/trimesh/issues/526)

### WTiVo (Watertight Voxel) ComfyUI node

**tool-app** · by Mstafa-awad (community) · needs about 6 GB of memory (estimate) · runs on nvidia · licence: GPL-3.0 · released 2026-09 · active

- **What it does:** A ComfyUI node that converts defective, non-manifold or open triangle meshes (such as raw TRELLIS output) into dense closed manifold meshes using sparse voxel fields, tetrahedral cuts and manifold contouring.
- **Good at:** Closing AI-generated meshes at 1536 or 2K resolution; prebuilt CUDA 12.8 binaries mean no compilers needed.
- **Weak at:** GPL-3.0; Windows/CUDA binaries; 16 GB or more VRAM recommended for high-detail 2K with 25 million proxy points.
- **What people say:** Users report that it fails on some setups: one RTX 3090 with torch 2.8 and CUDA 12.8 did not work, and another hit a subprocess crash with exit code 1 in the WTiVoNativeMeshToMesh node.
- **Links:** [Repo](https://github.com/Mstafa-awad/WTiVo-WatertightVoxel-ComfyuiNode)
- **Discussion:** [1](https://github.com/Mstafa-awad/WTiVo-WatertightVoxel-ComfyuiNode/issues/1) · [2](https://github.com/Mstafa-awad/WTiVo-WatertightVoxel-ComfyuiNode/issues/2)
- **Popularity:** 17 GitHub stars · licence on record: GPL-3.0

## Where to watch

- github.com/microsoft/TRELLIS.2 and TencentARC/Pixal3D issues (watertight and thin-shell threads)
- ComfyUI 3D post-processing nodes (WTiVo, CuMesh wrappers)
- r/3Dprinting and r/StableDiffusion
- github.com/elalish/manifold and mikedh/trimesh releases
- PrusaSlicer and OrcaSlicer repair plugins
- github.com/admesh/admesh and isl-org/Open3D (classical repair)
