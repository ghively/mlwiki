# Geostatistics and spatial interpolation (kriging: PyKrige, gstools)

*Family: [Geospatial & earth observation](README.md) · 16 entries · maturity: mature · researched 2026-12-02*

Estimates values at unsampled places from nearby measurements using variograms and kriging or other interpolants, with uncertainty and spatial simulation.

**Uses:** Mapping soil, rainfall or temperature from scattered stations; Fusing gauge and satellite rainfall (external drift kriging); Generating random fields and conditional simulations; Ore grade and groundwater estimation; Gridding survey data

## State of play

Kriging is a solved, classical method and runs on any laptop. In Python the main choices are PyKrige for quick ordinary and universal kriging, GSTools for variogram fitting, random fields and conditional simulation (Rust core, new multiple-point-statistics work), scikit-gstat for variograms, and Verde for general gridding. R has gstat and automap, Julia has GeoStats.jl, and gstlearn is a C++ library with Python and R bindings. Maintenance is the live issue: PyKrige has a review backlog and open bugs about large-data memory and overshooting in external-drift kriging. Neural options (graph kriging models, GP regression in GPyTorch) exist but mostly as research code.

## What's still missing

Core kriging is well served; what is missing is a maintained, scalable (local-neighbourhood or GPU) kriging in Python for millions of points and neural interpolators with packaging and maintained releases.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [automap (R)](#automap-r) | library | 1 GB | ≤16 GB | cpu | see CRAN | maintained |
| [GeoStats.jl](#geostatsjl) | library | 2 GB | ≤16 GB | cpu | MIT | active |
| [GeostatsPy](#geostatspy) | library | 1 GB | ≤16 GB | cpu | MIT | maintained |
| [GPyTorch](#gpytorch) | library | 2 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [gstat (R)](#gstat-r) | library | 1 GB | ≤16 GB | cpu | GPL-2.0 | active |
| [gstlearn](#gstlearn) | library | 2 GB | ≤16 GB | cpu | custom (GitHub lists it as other) | active |
| [GSTools](#gstools) | library | 1 GB | ≤16 GB | cpu | LGPL-3.0 | active |
| [GSTools-Core](#gstools-core) | library | 1 GB | ≤16 GB | cpu | LGPL-3.0 | maintained |
| [jizai (fast RBF)](#jizai-fast-rbf) | library | 1 GB | ≤16 GB | cpu | MIT | active |
| [pyinterpolate](#pyinterpolate) | library | 1 GB | ≤16 GB | cpu | custom (GitHub lists it as other) | active |
| [PyKrige](#pykrige) | library | 1 GB | ≤16 GB | cpu | BSD-3-Clause | maintained |
| [pyKriging (surrogate modelling)](#pykriging-surrogate-modelling) | library | 1 GB | ≤16 GB | cpu | MIT | maintained |
| [scikit-gstat](#scikit-gstat) | library | 1 GB | ≤16 GB | cpu | MIT | maintained |
| [SciPy RBFInterpolator](#scipy-rbfinterpolator) | library | 1 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [Verde](#verde) | library | 1 GB | ≤16 GB | cpu | BSD-3-Clause | maintained |
| [IGNNK and INCREASE (graph kriging)](#ignnk-and-increase-graph-kriging) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | IGNNK has no licence; INCREASE is Apache-2.0 | stale |

## Entries

### automap (R)

**library** · by Paul Hiemstra / J. Skoien · needs about 1 GB of memory (estimate) · runs on cpu · licence: see CRAN · released unknown · maintained

- **What it does:** R package that automates variogram fitting and kriging on top of gstat.
- **Good at:** One-line automatic interpolation.
- **Weak at:** Automation hides modelling choices.
- **Research note (no link, unverified):** GitHub copy is a read-only CRAN mirror.
- **Links:** [Repo](https://github.com/cran/automap)
- **Popularity:** 6 GitHub stars

### GeoStats.jl

**library** · by JuliaEarth · needs about 2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2015-04 · active

- **What it does:** Julia framework for geospatial data science: variograms, kriging, simulation, plus learning-based interpolators.
- **Good at:** Fast and extensible; very active.
- **Weak at:** Julia ecosystem and learning curve.
- **What people say:** Users bring real geostatistics problems to GeoStats.jl, such as kriging sparse global longitude and latitude data onto a grid, and asking for mining rotation conventions such as GSLIB's and Vulcan's. One Hacker News remark notes that the package's vocabulary differs from PostGIS or GeoPandas.
- **Links:** [Repo](https://github.com/JuliaEarth/GeoStats.jl)
- **Discussion:** [1](https://github.com/JuliaEarth/GeoStats.jl/issues/62) · [2](https://github.com/JuliaEarth/GeoStats.jl/issues/96) · [3](https://news.ycombinator.com/item?id=37844983)
- **Popularity:** 595 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/JuliaEarth/GeoStats.jl/issues/103)

### GeostatsPy

**library** · by Michael Pyrcz (GeostatsGuy) · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2018-06 · maintained

- **What it does:** Python package that began as a GSLIB reimplementation and wraps classic geostatistics (variograms, kriging, simulation) for teaching and mining/petroleum workflows.
- **Good at:** Excellent teaching material and Jupyter demos.
- **Weak at:** Aimed at education; not tuned for speed.
- **What people say:** GeostatsPy users mostly ask how to use it: how to build a variogram and what its parameters mean, and how to krige scattered (x, y) points instead of a regular grid. One user reported an AttributeError from several plotting functions, and another asked for axis arguments on the GSLIB plotting helpers.
- **Links:** [Repo](https://github.com/GeostatsGuy/GeostatsPy)
- **Discussion:** [1](https://github.com/GeostatsGuy/GeostatsPy/issues/27) · [2](https://github.com/GeostatsGuy/GeostatsPy/issues/39) · [3](https://github.com/GeostatsGuy/GeostatsPy/issues/37) · [4](https://github.com/GeostatsGuy/GeostatsPy/issues/29)
- **Popularity:** 591 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/GeostatsGuy/GeostatsPy/issues/10)

### GPyTorch

**library** · by Cornell and community · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2018 · active

- **What it does:** GPU-friendly Gaussian processes in PyTorch: the same mathematics as kriging with flexible kernels and scalable approximations.
- **Good at:** Large datasets and custom kernels on a GPU.
- **Weak at:** More machine-learning than geostatistics tooling; no variogram workflow.
- **What people say:** Users say GPyTorch is much faster than scikit-learn's Gaussian process code and that GPU support made large Gaussian process work feasible. One user found it easy to get high-performance regressors fitted, though designing the kernel takes more tinkering.
- **Links:** [Repo](https://github.com/cornellius-gp/gpytorch)
- **Discussion:** [1](https://news.ycombinator.com/item?id=30474522) · [2](https://news.ycombinator.com/item?id=36852950) · [3](https://news.ycombinator.com/item?id=27375178)
- **Popularity:** 3,945 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “GPyTorch is a Gaussian process library implemented using PyTorch.” [source](https://github.com/cornellius-gp/gpytorch)

### gstat (R)

**library** · by r-spatial · needs about 1 GB of memory (estimate) · runs on cpu · licence: GPL-2.0 · released 2015 · active

- **What it does:** Classic R package for spatial and spatio-temporal geostatistical modelling, prediction and simulation, long the reference implementation.
- **Good at:** Battle-tested kriging and variogram tools.
- **Weak at:** R-only; large datasets need neighbourhoods.
- **What people say:** A user reported a memory leak when calling gstat.cv in a loop: memory kept growing on each run and was not recovered even after deleting objects and calling gc(), until the machine ran out of memory.
- **Links:** [Repo](https://github.com/r-spatial/gstat)
- **Discussion:** [1](https://github.com/r-spatial/gstat/issues/82)
- **Popularity:** 219 GitHub stars · licence on record: GPL-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Spatial and spatio-temporal geostatistical modelling, prediction and simulation.” [source](https://github.com/r-spatial/gstat)
- **Discussions that name it:** [1](https://github.com/r-spatial/gstat/issues/39)

### gstlearn

**library** · by MINES Paris (Geostatistics group) · needs about 2 GB of memory (estimate) · runs on cpu · licence: custom (GitHub lists it as other) · released 2021-06 · active

- **What it does:** C++ geostatistics and machine-learning library with Python and R bindings, from the group behind RGeostats.
- **Good at:** Industrial-strength modelling including non-stationary and spatio-temporal cases.
- **Weak at:** Smaller community (about 47 stars); custom licence.
- **Research note (no link, unverified):** Pushed Dec 2026.
- **Links:** [Repo](https://github.com/gstlearn/gstlearn)
- **Popularity:** 47 GitHub stars
- **Discussions that name it:** [1](https://github.com/gstlearn/gstlearn/pull/970)

### GSTools

**library** · by GeoStat-Framework · needs about 1 GB of memory (estimate) · runs on cpu · licence: LGPL-3.0 · released 2018-01 · active

- **What it does:** Geostatistical toolbox: many covariance models, random field generation, simple/ordinary/universal/external-drift kriging, conditional simulation and variogram estimation and fitting.
- **Good at:** The most complete open Python geostatistics stack; parallel with OpenMP or a Rust backend; supports geographic coordinates.
- **Weak at:** Random field generation without an analytic spectrum can be biased (open issues on Matern and spherical models); pip parallel builds need a compiler and OpenMP.
- **What people say:** Open issues 425 and 426 report biased fields for models lacking an analytic ppf; recent changes made the Rust gstools-core the default and a multiple-point-statistics module is in development.
- **Links:** [Repo](https://github.com/GeoStat-Framework/GSTools) · [Home](https://geostat-framework.org)
- **Discussion:** [1](https://github.com/GeoStat-Framework/GSTools/issues/425) · [2](https://github.com/GeoStat-Framework/GSTools/issues/426) · [3](https://github.com/GeoStat-Framework/GSTools/pull/420)
- **Popularity:** 667 GitHub stars · licence on record: LGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The core of this library is the generation of spatial random fields.” [source](https://github.com/GeoStat-Framework/GSTools)
- **Discussions that name it:** [1](https://github.com/GeoStat-Framework/GSTools/pull/302) · [2](https://github.com/GeoStat-Framework/GSTools/pull/87)

### GSTools-Core

**library** · by GeoStat-Framework · needs about 1 GB of memory (estimate) · runs on cpu · licence: LGPL-3.0 · released 2021 · maintained

- **What it does:** Rust implementation of GSTools' core algorithms; installed alongside GSTools for parallel speed.
- **Good at:** Parallel by default without OpenMP setup.
- **Weak at:** Small project (~14 stars); only useful with GSTools.
- **What people say:** Users describe GSTools-Core as a Rust speed-up layer for GSTools, with work focused on parallelising variogram and kriging routines. A pull request adds a pyproject.toml so the package can be pip-installed locally and later distributed through PyPI and conda, and maintainers have asked what typical problem sizes users run.
- **Links:** [Repo](https://github.com/GeoStat-Framework/GSTools-Core)
- **Discussion:** [1](https://github.com/GeoStat-Framework/GSTools-Core/pull/15) · [2](https://github.com/GeoStat-Framework/GSTools-Core/issues/9) · [3](https://github.com/GeoStat-Framework/GSTools-Core/pull/7) · [4](https://github.com/GeoStat-Framework/GSTools-Core/pull/6)
- **Popularity:** 14 GitHub stars · licence on record: LGPL-3.0

### jizai (fast RBF)

**library** · by unageek · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2026 · active

- **What it does:** Fast and memory-efficient radial basis function interpolation library.
- **Good at:** Aimed at large point sets.
- **Weak at:** Small and new; no ecosystem.
- **Research note (no link, unverified):** ~196 stars.
- **Links:** [Repo](https://github.com/unageek/jizai)
- **Popularity:** 196 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/unageek/jizai/issues/108) · [2](https://github.com/unageek/jizai/issues/41) · [3](https://github.com/unageek/jizai/pull/137)

### pyinterpolate

**library** · by DataverseLabs · needs about 1 GB of memory (estimate) · runs on cpu · licence: custom (GitHub lists it as other) · released 2020 · active

- **What it does:** Python package for kriging, Poisson kriging (area-to-point, rate data) and variogram analysis.
- **Good at:** Handles aggregated rate data with Poisson kriging, rare elsewhere.
- **Weak at:** Small user base.
- **What people say:** A user hit a numpy TypeError when integer data reached the distance function, and another reported that the package did not work with GeoPandas until a dependency update fixed it. A pyOpenSci reviewer found its single-object input for location and value data unusual compared with the rest of the ecosystem.
- **Links:** [Repo](https://github.com/DataverseLabs/pyinterpolate)
- **Discussion:** [1](https://github.com/DataverseLabs/pyinterpolate/issues/306) · [2](https://github.com/DataverseLabs/pyinterpolate/pull/425) · [3](https://github.com/DataverseLabs/pyinterpolate/issues/499)
- **Popularity:** 176 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “The package provides access to spatial statistics tools (variogram analysis, Kriging, Poisson Kriging, Indicator Kriging, Inverse Distance Weighting).” “The core functionalities of Pyinterpolate are spatial interpolation and spatial prediction for point and block datasets.” [source](https://github.com/DataverseLabs/pyinterpolate)
- **Discussions that name it:** [1](https://github.com/DataverseLabs/pyinterpolate/pull/177) · [2](https://github.com/DataverseLabs/pyinterpolate/issues/175) · [3](https://github.com/DataverseLabs/pyinterpolate/issues/178)

### PyKrige

**library** · by GeoStat-Framework · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2014 · maintained

- **What it does:** Python kriging toolkit: 2D and 3D ordinary and universal kriging, regression kriging and classification kriging, built-in variogram models and a scikit-learn wrapper.
- **Good at:** Simple, fast to start, scikit-learn compatible with cross-validation tuning.
- **Weak at:** Dense algorithm that tries to build a full distance matrix, so very large datasets blow up memory; limited drift options.
- **What people say:** Open issue 310: with about 814,000 points it tried to allocate 2.41 TiB. Issue 306 reports severe overshooting in a rainfall external-drift kriging fusion. A contributor offered to help maintain it because six 2026 PRs had no review.
- **Links:** [Repo](https://github.com/GeoStat-Framework/PyKrige) · [Home](https://geostat-framework.readthedocs.io/projects/pykrige/en/stable/)
- **Discussion:** [1](https://github.com/GeoStat-Framework/PyKrige/issues/310) · [2](https://github.com/GeoStat-Framework/PyKrige/issues/306) · [3](https://github.com/GeoStat-Framework/PyKrige/issues/318)
- **Popularity:** 869 GitHub stars · licence on record: BSD-3-Clause
- **When to use it, from the project's page** (picked by a model, not rewritten): “The code supports 2D and 3D ordinary and universal kriging.” [source](https://github.com/GeoStat-Framework/PyKrige)
- **Discussions that name it:** [1](https://github.com/GeoStat-Framework/PyKrige/pull/23) · [2](https://github.com/GeoStat-Framework/PyKrige/pull/47) · [3](https://github.com/GeoStat-Framework/PyKrige/pull/153) · [4](https://github.com/GeoStat-Framework/PyKrige/pull/142) · [5](https://github.com/GeoStat-Framework/PyKrige/pull/125)

### pyKriging (surrogate modelling)

**library** · by capaulson · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2013 · maintained

- **What it does:** Kriging for engineering surrogate models and design of experiments rather than geography.
- **Good at:** Simple API for few-input regression with optimised sampling.
- **Weak at:** Not a geospatial tool; name can be confused with PyKrige.
- **What people say:** Users report that the 3D example crashed with a segmentation fault, that the package failed on Python 3 because of Python 2 syntax, and that a 1-D error estimate looked wrong. One user profiled the examples and found most of the time spent in the sampling-plan code.
- **Links:** [Repo](https://github.com/capaulson/pyKriging)
- **Discussion:** [1](https://github.com/capaulson/pyKriging/issues/19) · [2](https://github.com/capaulson/pyKriging/issues/11) · [3](https://github.com/capaulson/pyKriging/issues/29) · [4](https://github.com/capaulson/pyKriging/issues/10) · [5](https://github.com/capaulson/pyKriging/issues/17)
- **Popularity:** 390 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/capaulson/pyKriging/issues/7)

### scikit-gstat

**library** · by Mirko Maelicke · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2017-07 · maintained

- **What it does:** Variogram estimation and analysis in a scipy style: many estimators, models, directional variograms, and Kriging classes.
- **Good at:** Excellent for exploring and fitting variograms with plots.
- **Weak at:** Open bugs on stale cached results after directional parameter changes and on non-numeric/precomputed distances.
- **What people say:** Issue 217 notes that changing azimuth or tolerance leaves stale counts and a different fitted sill; issue 207 asks for Python 3.13 installs.
- **Links:** [Repo](https://github.com/mmaelicke/scikit-gstat) · [Home](https://mmaelicke.github.io/scikit-gstat/)
- **Discussion:** [1](https://github.com/mmaelicke/scikit-gstat/issues/217) · [2](https://github.com/mmaelicke/scikit-gstat/issues/207)
- **Popularity:** 254 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “SciKit-Gstat is a scipy-styled analysis module for geostatistics.” [source](https://github.com/mmaelicke/scikit-gstat)
- **Discussions that name it:** [1](https://github.com/mmaelicke/scikit-gstat/pull/84) · [2](https://github.com/mmaelicke/scikit-gstat/pull/114) · [3](https://github.com/mmaelicke/scikit-gstat/pull/87) · [4](https://github.com/mmaelicke/scikit-gstat/pull/43) · [5](https://github.com/mmaelicke/scikit-gstat/pull/160)

### SciPy RBFInterpolator

**library** · by SciPy · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2020 · active

- **What it does:** Radial-basis-function interpolation of scattered N-D data with smoothing and optional local neighbours.
- **Good at:** No extra dependency; handles large data with neighbour limits.
- **Weak at:** No uncertainty estimate or variogram.
- **Research note (no link, unverified):** Standard part of SciPy.
- **Links:** [Repo](https://github.com/scipy/scipy)
- **Popularity:** 15,280 GitHub stars · licence on record: BSD-3-Clause

### Verde

**library** · by Fatiando a Terra · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2018-04 · maintained

- **What it does:** Python gridding library in scikit-learn style: splines, trend removal, block reduction and chained interpolators with cross-validation.
- **Good at:** Well-engineered gridding of geophysical data with spatially aware cross-validation.
- **Weak at:** Not kriging; v2.0 is under development and main may differ from 1.x.
- **What people say:** Tracking issue 564 says v2 work lives on main and 1.x would get a branch; a recent PR replaces scikit-learn pieces with in-house linear algebra.
- **Links:** [Repo](https://github.com/fatiando/verde) · [Home](https://www.fatiando.org/verde)
- **Discussion:** [1](https://github.com/fatiando/verde/issues/564)
- **Popularity:** 678 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/fatiando/verde/pull/169) · [2](https://github.com/fatiando/verde/pull/192) · [3](https://github.com/fatiando/verde/pull/526) · [4](https://github.com/fatiando/verde/pull/181)

### IGNNK and INCREASE (graph kriging)

**neural-model** · by Kaimaoge / Zheng et al. · small GNN params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: IGNNK has no licence; INCREASE is Apache-2.0 · released 2020 · stale

- **What it does:** Inductive graph neural networks that predict values at unobserved sensor locations from nearby sensors' time series.
- **Good at:** Handles spatio-temporal sensor networks (traffic, air quality) without retraining on new nodes.
- **Weak at:** Research code from 2023 or earlier; no tuned packages.
- **Research note (no link, unverified):** IGNNK about 130 stars, last pushed June 2023; INCREASE last pushed April 2023.
- **Links:** [Repo](https://github.com/Kaimaoge/IGNNK)
- **Popularity:** 132 GitHub stars

## Where to watch

- github.com/GeoStat-Framework
- github.com/JuliaEarth
- r-spatial
- Fatiando a Terra
- r/gis
- r/rstats
- GIS Stack Exchange
