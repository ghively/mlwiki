# Mesh repair, remeshing and retopology

*Family: [Generation: image, 3D & animation](README.md) · 16 entries · maturity: mature · researched 2026-12-02*

Turns dirty, non-watertight or very dense triangle meshes into clean, manifold, lower-poly or quad-dominant meshes ready for printing, rigging or game engines.

**Uses:** Making AI-generated meshes watertight for 3D printing; Quad retopology of Hunyuan3D / TRELLIS output before rigging; Decimating scans to game-ready triangle budgets; Boolean and CAD operations that must not leave holes

## State of play

This is almost entirely classical geometry processing: field-aligned quad remeshers (Instant Meshes, QuadriFlow, QuadWild), watertight/tetrahedral repair (ManifoldPlus, fTetWild), and general libraries (Trimesh, PyMeshLab, Open3D, libigl, CGAL). Nearly all of it runs on a CPU with a few GB of RAM. The older quad remeshers have not had upstream commits for years, yet remain the default free answer, and the Blender add-on RetopoFlow is the actively maintained manual route. Dense, noisy meshes from image-to-3D models are the new stress test: people report that classical remeshers struggle with them, and the neural retopology models (MeshAnything, BPT) are covered in the part-aware meshes category rather than here. Install friction (Gurobi dependency, Qt/DLL mismatches, macOS file dialogs) is the most common complaint.

## What's still missing

No open neural retopology model that reliably replaces Instant Meshes or QuadriFlow on dense AI-generated meshes; the neural artist-mesh models are small-face-count only (see the part-aware meshes category).

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [CGAL (Polygon Mesh Processing)](#cgal-polygon-mesh-processing) | library | 0.5 GB | ≤16 GB | cpu | GPL-3.0 or LGPL by package, commercial licence available | active |
| [fast-simplification / pyfqmr](#fast-simplification--pyfqmr) | library | 0.2 GB | ≤16 GB | cpu | MIT | maintained |
| [fTetWild (and TetWild)](#ftetwild-and-tetwild) | classical-method | 2 GB | ≤16 GB | cpu | MPL-2.0 | maintained |
| [libigl](#libigl) | library | 0.5 GB | ≤16 GB | cpu | MPL-2.0 core (per repo description); some optional modules GPL | active |
| [Manifold (manifold3d)](#manifold-manifold3d) | library | 0.5 GB | ≤16 GB | cpu, browser | Apache-2.0 | active |
| [meshoptimizer](#meshoptimizer) | library | 0.1 GB | ≤16 GB | cpu, browser | MIT | active |
| [Open3D (mesh tools)](#open3d-mesh-tools) | library | 0.5 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [PyMeshFix](#pymeshfix) | library | 0.2 GB | ≤16 GB | cpu | GPL-3.0 | maintained |
| [PyMeshLab / MeshLab](#pymeshlab--meshlab) | library | 0.5 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [RetopoFlow (Blender add-on)](#retopoflow-blender-add-on) | tool-app | 1 GB | ≤16 GB | cpu, nvidia, amd, apple | not stated by GitHub; check repo (distributed as a paid and free Blender add-on) | active |
| [Trimesh](#trimesh) | library | 0.2 GB | ≤16 GB | cpu | MIT | active |
| [Continuous Remeshing for Inverse Rendering](#continuous-remeshing-for-inverse-rendering) | classical-method | 2 GB | ≤16 GB | nvidia | MIT | stale |
| [Instant Meshes](#instant-meshes) | classical-method | 1 GB | ≤16 GB | cpu | BSD-style (GitHub lists NOASSERTION) | stale |
| [ManifoldPlus](#manifoldplus) | classical-method | 1 GB | ≤16 GB | cpu | not stated on GitHub | stale |
| [QuadriFlow](#quadriflow) | classical-method | 1 GB | ≤16 GB | cpu | custom text (GitHub lists NOASSERTION) | stale |
| [QuadWild (BiMDF)](#quadwild-bimdf) | classical-method | 2 GB | ≤16 GB | cpu | GPL-3.0 | stale |

## Entries

### CGAL (Polygon Mesh Processing)

**library** · by CGAL Project · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 or LGPL by package, commercial licence available · released 1996 (repo history from 2014) · active

- **What it does:** The standard C++ computational-geometry library; its Polygon Mesh Processing package does hole filling, self-intersection repair, isotropic remeshing and corefinement Booleans.
- **Good at:** Exact-arithmetic robustness; the reference implementation for many repair operations.
- **Weak at:** Heavy C++ templates and slow builds; copyleft licensing for many packages.
- **What people say:** Developers point to it as the proper geometric kernel for CAD and geometry work rather than raw floating point. Some ask for a CGAL-like library with a license that fits iOS App Store distribution, and Python bindings exist via SWIG, though one person doubts speed-critical geometry works well from Python.
- **Links:** [Repo](https://github.com/CGAL/cgal)
- **Discussion:** [1](https://news.ycombinator.com/item?id=9623707) · [2](https://news.ycombinator.com/item?id=8976885) · [3](https://news.ycombinator.com/item?id=8975534) · [4](https://news.ycombinator.com/item?id=9625041) · [5](https://news.ycombinator.com/item?id=9052018)
- **Popularity:** 6,150 GitHub stars

### fast-simplification / pyfqmr

**library** · by PyVista / community · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2021 · maintained

- **What it does:** Fast quadric-error mesh decimation in Python (fast-simplification, built on the Fast-Quadric-Mesh-Simplification algorithm; pyfqmr is a sibling binding).
- **Good at:** Reducing million-triangle AI meshes to game-ready counts in a second or two.
- **Weak at:** Triangle output only; no feature-aware or UV-preserving options.
- **What people say:** Users describe it as a quick Python mesh decimator, but reports cover holes appearing in flat surfaces during simplification, a return_collapses bug on larger meshes, and a binary incompatibility with NumPy 2.0.
- **Links:** [Repo](https://github.com/pyvista/fast-simplification) · [Home](https://pyvista.github.io/fast-simplification/)
- **Discussion:** [1](https://github.com/pyvista/fast-simplification/issues/39) · [2](https://github.com/pyvista/fast-simplification/issues/46) · [3](https://github.com/pyvista/fast-simplification/issues/38)
- **Popularity:** 213 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/pyvista/fast-simplification/pull/10)

### fTetWild (and TetWild)

**classical-method** · by Yixin Hu / NYU geometry lab · needs about 2 GB of memory (estimate) · runs on cpu · licence: MPL-2.0 · released 2019 · maintained

- **What it does:** Robust tetrahedral meshing that can turn messy meshes into clean closed surfaces by wrapping them in a tetrahedral volume and extracting the outside.
- **Good at:** Turning very dirty input into guaranteed watertight output; the last-resort fixer inside newer repair tools.
- **Weak at:** Alters geometry and can be slow on huge meshes; building it (GMP dependency, Windows) is a common stumbling block.
- **What people say:** Issues are mostly build trouble: a CMake/GMP error thread has 19 comments and a Windows compile thread is still open. Users still reach for it when nothing else produces a closed mesh.
- **Links:** [Repo](https://github.com/wildmeshing/fTetWild) · [Home](https://yixin-hu.github.io/ftetwild.pdf)
- **Discussion:** [1](https://github.com/wildmeshing/fTetWild/issues/12) · [2](https://github.com/wildmeshing/fTetWild/issues/33)
- **Popularity:** 617 GitHub stars · licence on record: MPL-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=34773208) · [2](https://github.com/wildmeshing/fTetWild/issues/10) · [3](https://github.com/wildmeshing/fTetWild/issues/65)

### libigl

**library** · by libigl contributors · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MPL-2.0 core (per repo description); some optional modules GPL · released 2014 · active

- **What it does:** A header-only C++ geometry-processing library (with Python bindings) covering remeshing, parameterisation, winding numbers, Booleans and mesh repair primitives.
- **Good at:** Building blocks for custom repair and remeshing code with solid, research-grade algorithms.
- **Weak at:** A library, not an app; needs programming; module licences differ.
- **What people say:** Praised for having a very large set of implemented geometry algorithms, with new papers often implemented in it soon after publication, and recommended as a generalist choice next to CGAL. One user uses it for parameterization alongside CGAL for mesh booleans.
- **Links:** [Repo](https://github.com/libigl/libigl) · [Home](http://libigl.github.io/libigl/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=20076774) · [2](https://news.ycombinator.com/item?id=34754756) · [3](https://news.ycombinator.com/item?id=20078514) · [4](https://news.ycombinator.com/item?id=14723645) · [5](https://news.ycombinator.com/item?id=34760599)
- **Popularity:** 5,135 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/libigl/libigl/pull/1805)

### Manifold (manifold3d)

**library** · by Emmett Lalish (community) · needs about 0.5 GB of memory (estimate) · runs on cpu, browser · licence: Apache-2.0 · released 2019 · active

- **What it does:** A geometry library for creating and combining manifold triangle meshes with guaranteed topological correctness, in C++, Python (manifold3d) and WASM. It is the Boolean engine behind several CAD tools.
- **Good at:** Boolean operations that never leave non-manifold output; fast; runs in the browser.
- **Weak at:** It needs input that is already manifold; it does not repair broken meshes.
- **What people say:** A pull request adds Minkowski sum and difference, arguing that the naive approach gives nicer output mesh topology without any need for surface simplification.
- **Links:** [Repo](https://github.com/elalish/manifold) · [Home](https://manifoldcad.org)
- **Discussion:** [1](https://github.com/elalish/manifold/pull/666)
- **Popularity:** 2,462 GitHub stars · licence on record: Apache-2.0

### meshoptimizer

**library** · by Arseny Kapoulkine · needs about 0.1 GB of memory (estimate) · runs on cpu, browser · licence: MIT · released 2016 · active

- **What it does:** A C++ library (with a WASM build) for simplifying meshes and optimising indices and vertex data for GPUs, used by glTF tools and game engines.
- **Good at:** Fast, attribute-aware simplification and compression.
- **Weak at:** Not a repairer and not a quad remesher.
- **What people say:** People call it a pillar library behind much of the game asset pipeline world, and Godot uses it to generate automatic level-of-detail meshes. A Bevy author notes that meshoptimizer covers meshlet grouping and simplification, while the cluster DAG is built in their own code.
- **Links:** [Repo](https://github.com/zeux/meshoptimizer) · [Home](https://meshoptimizer.org/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48617177) · [2](https://news.ycombinator.com/item?id=44589430) · [3](https://news.ycombinator.com/item?id=41460580)
- **Popularity:** 9,064 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44589436)

### Open3D (mesh tools)

**library** · by Intel Intelligent Systems Lab / community · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2016 · active

- **What it does:** A broad 3D-data library whose mesh module offers hole detection, non-manifold edge/vertex removal, quadric decimation, Poisson and ball-pivoting reconstruction and smoothing.
- **Good at:** One dependency covering point-cloud to mesh reconstruction, cleanup and decimation in Python.
- **Weak at:** Repair filters are less thorough than MeshLab; a heavy install for a small task.
- **Research note (no link, unverified):** Very widely installed (about 14,000 stars) and updated in November 2026; seen as the default for point-cloud work rather than a dedicated repair tool.
- **Links:** [Repo](https://github.com/isl-org/Open3D) · [Home](http://www.open3d.org)
- **Popularity:** 14,278 GitHub stars

### PyMeshFix

**library** · by PyVista (community) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2016 · maintained

- **What it does:** A Python wrapper around MeshFix that automatically fills holes and removes degenerate triangles in surface meshes.
- **Good at:** Fast one-line hole filling and cleanup of triangle soups from scans or AI output.
- **Weak at:** GPL licence; may disturb fine detail near repaired areas; does not remesh.
- **What people say:** Users welcome a Python mesh repair tool, but several report that the package pulls in pyvista and VTK, which makes the core MeshFix wrapper hard to use alone. Reported problems include an access violation on Windows during repair() and a missing Python 3.10 wheel.
- **Links:** [Repo](https://github.com/pyvista/pymeshfix)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42793695) · [2](https://github.com/pyvista/pymeshfix/issues/21) · [3](https://github.com/pyvista/pymeshfix/issues/16) · [4](https://github.com/pyvista/pymeshfix/issues/41) · [5](https://github.com/pyvista/pymeshfix/pull/42) · [6](https://github.com/pyvista/pymeshfix/issues/8)
- **Popularity:** 412 GitHub stars · licence on record: GPL-3.0

### PyMeshLab / MeshLab

**library** · by ISTI-CNR VCLab · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2005 (MeshLab) / 2020 (PyMeshLab) · active

- **What it does:** The long-running open mesh-processing system and its Python bindings, with filters for hole closing, remeshing, decimation, normal repair and manifold cleaning.
- **Good at:** A deep filter library for mesh cleanup before printing, scriptable from Python.
- **Weak at:** GPL; PyMeshLab installs are fragile on Windows DLLs, Apple-silicon and old Qt systems; releases have slowed.
- **What people say:** The most-commented PyMeshLab issues are install failures: a Windows DLL import error (34 comments), M1 installation (32) and a missing Qt 5.15 library on Linux.
- **Links:** [Repo](https://github.com/cnr-isti-vclab/PyMeshLab) · [Home](http://www.meshlab.net)
- **Discussion:** [1](https://github.com/cnr-isti-vclab/PyMeshLab/issues/47) · [2](https://github.com/cnr-isti-vclab/PyMeshLab/issues/167) · [3](https://github.com/cnr-isti-vclab/PyMeshLab/issues/225)
- **Popularity:** 999 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “PyMeshLab is a Python library that interfaces to MeshLab, the popular open source application for editing and processing large 3D triangle meshes.” [source](https://github.com/cnr-isti-vclab/PyMeshLab)
- **Discussions that name it:** [1](https://github.com/cnr-isti-vclab/PyMeshLab/issues/207) · [2](https://github.com/cnr-isti-vclab/PyMeshLab/issues/343)

### RetopoFlow (Blender add-on)

**tool-app** · by CG Cookie · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: not stated by GitHub; check repo (distributed as a paid and free Blender add-on) · released 2014 · active

- **What it does:** A Blender add-on of interactive retopology tools (polystrips, contours, patches, strokes) for building clean quad topology by hand on top of a dense mesh.
- **Good at:** Artist-controlled edge flow for characters; the maintained manual route.
- **Weak at:** Manual and time-consuming; older versions were slow on dense meshes.
- **What people say:** An old thread titled 'RetopoFlow 2.0 is unusably slow' reached 118 comments before it closed, but the project is still being pushed daily (about 3,400 stars).
- **Links:** [Repo](https://github.com/CGCookie/retopoflow)
- **Discussion:** [1](https://github.com/CGCookie/retopoflow/issues/448)
- **Popularity:** 3,381 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “RetopoFlow is a suite of fun, sketch-based retopology tools for Blender from Orange Turbine that generate geometry which snap to your high poly objects as you draw on the surface.” [source](https://github.com/CGCookie/retopoflow)
- **Discussions that name it:** [1](https://github.com/CGCookie/retopoflow/issues/753) · [2](https://github.com/CGCookie/retopoflow/issues/524) · [3](https://github.com/CGCookie/retopoflow/issues/1281)

### Trimesh

**library** · by Michael Dawson-Haggerty · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2013 · active

- **What it does:** Python library for loading and analysing triangle meshes, with watertightness checks, hole filling, winding/normal fixing and format conversion.
- **Good at:** The glue library of most 3D-generation repos; simple watertight tests and basic repair.
- **Weak at:** Repair is basic (small holes, winding); no heavy remeshing.
- **What people say:** One user suggests that generating meshes in Python and loading the vertices with trimesh is easier than other routes. A GitHub issue reports inaccurate results from Trimesh.contains, which the reporter suspects comes from PyEmbree.
- **Links:** [Repo](https://github.com/mikedh/trimesh) · [Home](https://trimesh.org)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46802536) · [2](https://github.com/mikedh/trimesh/issues/242)
- **Popularity:** 3,736 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Trimesh is a pure Python 3.10+ library for loading and using triangular meshes with an emphasis on watertight surfaces.” “The goal of the library is to provide a full featured and well tested Trimesh object which allows for easy manipulation and analysis, in the style of the Polygon object in the Shapely library.” [source](https://github.com/mikedh/trimesh)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Calculate mass properties, including volume, center of mass, moment of inertia, principal components of inertia, etc.” [source](https://github.com/mikedh/trimesh)
- **Discussions that name it:** [1](https://github.com/mikedh/trimesh/issues/526)

### Continuous Remeshing for Inverse Rendering

**classical-method** · by Profactor (Werner Palfinger) · needs about 2 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2022 · stale

- **What it does:** A differentiable remeshing step that keeps triangle quality high while a mesh is being optimised by an inverse renderer.
- **Good at:** Keeps meshes well-shaped during optimisation-based reconstruction; used inside some mesh-fitting research code.
- **Weak at:** A research tool for optimisation loops, not a standalone retopology tool; unmaintained since late 2022.
- **Research note (no link, unverified):** About 530 stars; mostly reused as a component.
- **Links:** [Repo](https://github.com/Profactor/continuous-remeshing)
- **Popularity:** 531 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/Profactor/continuous-remeshing/pull/8)

### Instant Meshes

**classical-method** · by Wenzel Jakob et al. · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-style (GitHub lists NOASSERTION) · released 2015 · stale

- **What it does:** Field-aligned quad remeshing with an interactive GUI; it computes a direction field and extracts clean quad-dominant topology.
- **Good at:** Dependable organic retopology with sketched guidance strokes; no GPU needed; very popular (about 6,300 stars).
- **Weak at:** No upstream commits since early 2022; open-file dialogs fail on recent macOS; needs reasonably clean input.
- **What people say:** A macOS Sequoia thread where the Open Mesh dialog does nothing has 29 comments and many me-too replies. A Hacker News thread on Hunyuan3D said remeshers struggle with dense AI meshes and that the commercial Quad Remesher damaged fidelity on Hunyuan3D v2 output.
- **Links:** [Repo](https://github.com/wjakob/instant-meshes)
- **Discussion:** [1](https://github.com/wjakob/instant-meshes/issues/163) · [2](https://news.ycombinator.com/item?id=43419237)
- **Popularity:** 6,326 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40746824) · [2](https://news.ycombinator.com/item?id=40734345) · [3](https://news.ycombinator.com/item?id=40734248) · [4](https://news.ycombinator.com/item?id=40667005) · [5](https://github.com/wjakob/instant-meshes/issues/7)

### ManifoldPlus

**classical-method** · by Jingwei Huang et al. (Stanford) · needs about 1 GB of memory (estimate) · runs on cpu · licence: not stated on GitHub · released 2020 · stale

- **What it does:** Generates a watertight manifold surface from a triangle soup (broken, self-intersecting or open meshes) using an adaptive octree, so it works on meshes other repairers choke on.
- **Good at:** Guaranteed-closed output from very dirty inputs such as ShapeNet-style meshes.
- **Weak at:** Changes fine geometry and can bloat triangle counts; no commits since 2023; no licence file.
- **What people say:** Issue threads ask how to simplify the complex output meshes and how to check the result with Trimesh, which suggests it is used as a pre-step in learning pipelines. Open issues about ShapeNet conversion have sat unanswered.
- **Links:** [Repo](https://github.com/hjwdzh/ManifoldPlus)
- **Discussion:** [1](https://github.com/hjwdzh/ManifoldPlus/issues/7) · [2](https://github.com/hjwdzh/ManifoldPlus/issues/6)
- **Popularity:** 748 GitHub stars
- **Discussions that name it:** [1](https://github.com/hjwdzh/ManifoldPlus/issues/15) · [2](https://github.com/hjwdzh/ManifoldPlus/issues/5) · [3](https://github.com/hjwdzh/ManifoldPlus/issues/4)

### QuadriFlow

**classical-method** · by Jingwei Huang et al. · needs about 1 GB of memory (estimate) · runs on cpu · licence: custom text (GitHub lists NOASSERTION) · released 2018 · stale

- **What it does:** A scalable quadrangulation method using minimum-cost network flow that guarantees a manifold, consistent quad mesh; it is the algorithm behind Blender's Quadriflow remesh.
- **Good at:** Robust quad meshes with an exact target face count.
- **Weak at:** Not updated since 2019; no semantic awareness or edge-flow control beyond curvature.
- **What people say:** Mostly used through Blender; the issue tracker is dominated by requests for releases and build help.
- **Links:** [Repo](https://github.com/hjwdzh/QuadriFlow) · [Home](http://stanford.edu/~jingweih/papers/quadriflow/)
- **Discussion:** [1](https://github.com/hjwdzh/QuadriFlow/issues/22)
- **Popularity:** 893 GitHub stars
- **Discussions that name it:** [1](https://github.com/hjwdzh/QuadriFlow/issues/26) · [2](https://github.com/hjwdzh/QuadriFlow/issues/37) · [3](https://github.com/hjwdzh/QuadriFlow/issues/42)

### QuadWild (BiMDF)

**classical-method** · by Nico Pietroni et al. · needs about 2 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2021 · stale

- **What it does:** Feature-line driven quad remeshing that respects sharp features and produces patch layouts, aimed at CAD-like and mechanical shapes where Instant Meshes blurs edges.
- **Good at:** Quad layouts that follow hard edges.
- **Weak at:** Build required a commercial Gurobi solver in the original; no commits since 2022.
- **What people say:** The first issue is a user unable to compile because of Gurobi, who then explored HiGHS and Cbc as open replacements; another asks for prebuilt binaries to drive adoption.
- **Links:** [Repo](https://github.com/nicopietroni/quadwild)
- **Discussion:** [1](https://github.com/nicopietroni/quadwild/issues/2) · [2](https://github.com/nicopietroni/quadwild/issues/1)
- **Popularity:** 441 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/nicopietroni/quadwild/issues/8) · [2](https://github.com/nicopietroni/quadwild/issues/17)

## Where to watch

- github.com/wildmeshing
- github.com/cnr-isti-vclab
- github.com/CGCookie
- r/blender and r/3Dprinting
- blenderartists.org retopology forum
- Hunyuan3D and TRELLIS issue trackers (dense-mesh repair complaints)
