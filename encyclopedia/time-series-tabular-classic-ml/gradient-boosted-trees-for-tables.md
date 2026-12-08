# Gradient-boosted trees for tables

*Family: [Time series, tabular & classic ML](README.md) · 23 entries · maturity: mature · researched 2026-12-02*

Builds an ensemble of small decision trees, each correcting the last, to predict labels or numbers from rows of mixed numeric and categorical columns.

**Uses:** Credit, churn and fraud scoring; Pricing and demand regression; Ranking and recommendation features; Competition-grade baselines; Edge scoring compiled to C or ONNX

## State of play

XGBoost, LightGBM and CatBoost remain the default for tabular prediction: they train in seconds to minutes on a CPU, handle missing values and categories, and compile to compact inference code. All three shipped releases in 2026 (XGBoost 3.4, LightGBM 4.7, CatBoost 1.2.10) and sit comfortably under 1 GB. The shift is that tabular foundation models and per-dataset neural nets (TabM, RealMLP) now match or beat tuned boosters on small and medium tables, while HN practitioners still say they have never seen transformers beat XGBoost or CatBoost on industrial datasets with millions of rows. Newer boosters focus on convenience: Perpetual drops hyperparameter tuning, YDF adds inspection tools, and EBMs trade a little accuracy for glass-box explanations. Deployment helpers (Treelite, lleaves, Hummingbird) turn trained trees into fast inference for CPU, GPU or microcontroller targets.

## What's still missing

Nothing missing as an open model. The open question is the crossover point against tabular foundation models, which depends on row count and on the licence of the foundation model. Small neural tabular nets are listed here only as the nearest competitors to boosters; a separate category for them may be warranted.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [CatBoost](#catboost) | library | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [cuML (random forest, FIL)](#cuml-random-forest-fil) | library | 4 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [Decision-tree and random-forest classics (CART, ExtraTrees)](#decision-tree-and-random-forest-classics-cart-extratrees) | classical-method | 0.1 GB | ≤16 GB | cpu, mcu, browser | n/a (method; open implementations) | active |
| [FT-Transformer / ResNet / MLP (rtdl_revisiting_models)](#ft-transformer--resnet--mlp-rtdl_revisiting_models) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [H2O-3 (GBM, DRF)](#h2o-3-gbm-drf) | library | 2 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [Hummingbird](#hummingbird) | library | 1 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [InterpretML Explainable Boosting Machine (EBM)](#interpretml-explainable-boosting-machine-ebm) | library | 0.3 GB | ≤16 GB | cpu | MIT | active |
| [LightGBM](#lightgbm) | library | 0.5 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [lleaves](#lleaves) | library | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [NGBoost](#ngboost) | library | 0.3 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [Perpetual](#perpetual) | library | 0.3 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [pytorch-frame](#pytorch-frame) | library | 2 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [pytorch_tabular](#pytorch_tabular) | library | 2 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [RealMLP and pytabkit](#realmlp-and-pytabkit) | library | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [scikit-learn HistGradientBoosting and random forests](#scikit-learn-histgradientboosting-and-random-forests) | library | 0.3 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [SHAP](#shap) | library | 0.3 GB | ≤16 GB | cpu | MIT | active |
| [TabM](#tabm) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [Treelite](#treelite) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [XGBoost](#xgboost) | library | 0.5 GB | ≤16 GB | cpu, nvidia, amd | Apache-2.0 | active |
| [YDF / Yggdrasil Decision Forests](#ydf--yggdrasil-decision-forests) | library | 0.3 GB | ≤16 GB | cpu, browser, mcu | Apache-2.0 | active |
| [m2cgen](#m2cgen) | library | 50 MB | ≤16 GB | cpu, mcu, browser | MIT | stale |
| [TabNet (dreamquark pytorch_tabnet)](#tabnet-dreamquark-pytorch_tabnet) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [ThunderGBM](#thundergbm) | library | 1 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | stale |

## Entries

### CatBoost

**library** · by Yandex · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2017-07 · active

- **What it does:** Boosting with ordered target statistics for categorical columns and symmetric (oblivious) trees that make inference fast and predictions stable.
- **Good at:** High-cardinality categorical data with little tuning; stable defaults; fast prediction.
- **Weak at:** Slower training than LightGBM on big numeric data; long-standing Apple Silicon and encoding friction in the issue tracker.
- **What people say:** In the 2017 launch thread readers praised reduced overfitting and categorical handling but questioned selective benchmarks and asked how to distribute training across machines. A well-trafficked GitHub issue on Apple Silicon support ran past 80 comments.
- **Links:** [Repo](https://github.com/catboost/catboost)
- **Discussion:** [1](https://news.ycombinator.com/item?id=14795673) · [2](https://github.com/catboost/catboost/issues/1526)
- **Popularity:** 9,234 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “CatBoost is a machine learning method based on gradient boosting over decision trees.” [source](https://github.com/catboost/catboost)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49874109) · [2](https://news.ycombinator.com/item?id=48749298)

### cuML (random forest, FIL)

**library** · by NVIDIA RAPIDS · needs about 4 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2018-10 · active

- **What it does:** GPU versions of scikit-learn algorithms, including random forests and a forest inference library that serves XGBoost and LightGBM models fast on GPU.
- **Good at:** Very high-throughput tree inference and large-table training on an NVIDIA card.
- **Weak at:** NVIDIA only; memory-bound on 16 GB cards for big tables.
- **Research note (no link, unverified):** No dedicated community thread read in this pass.
- **Links:** [Repo](https://github.com/rapidsai/cuml)
- **Popularity:** 5,332 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The cuml Python API follows the familiar scikit-learn fit-predict-transform pattern while keeping data and computation on the GPU.” [source](https://github.com/rapidsai/cuml)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45397458) · [2](https://news.ycombinator.com/item?id=43965121)

### Decision-tree and random-forest classics (CART, ExtraTrees)

**classical-method** · by community · needs about 0.1 GB of memory (estimate) · runs on cpu, mcu, browser · licence: n/a (method; open implementations) · released 1984 · active

- **What it does:** Single trees give readable rules; bagged forests average many trees for steadier predictions with little tuning.
- **Good at:** Instant, explainable baselines that work on tiny tables and microcontrollers.
- **Weak at:** Less accurate than boosting on most benchmarks.
- **What people say:** One HN commenter said "10-20 year old methods implemented properly. Amazing" about the first LightGBM release, a view that applies to the whole tree family.
- **Links:** [Repo](https://github.com/scikit-learn/scikit-learn)
- **Discussion:** [1](https://news.ycombinator.com/item?id=12722179)
- **Popularity:** 68,451 GitHub stars · licence on record: BSD-3-Clause

### FT-Transformer / ResNet / MLP (rtdl_revisiting_models)

**neural-model** · by Yandex Research · <1M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2021 · maintained

- **What it does:** Reference PyTorch implementations of the strong plain-MLP, ResNet and FT-Transformer baselines for tabular data; part of the RTDL collection that also links TabR, TabM, TabDDPM and NODE code.
- **Good at:** Strong per-dataset neural baselines that train on a small GPU or CPU.
- **Weak at:** Older rtdl package is deprecated; on many tables boosted trees still win and neural nets need tuning.
- **What people say:** One user said the FT-Transformer code helped boost performance on a tabular dataset. Others note the repo ships model code without a data pipeline, so they ask how to run it on their own tables and for a scikit-learn wrapper. Reported problems include a bug in piecewise_linear_encoding, a make_baseline return-type fix, and training failures on multiple GPUs.
- **Links:** [Repo](https://github.com/yandex-research/rtdl)
- **Discussion:** [1](https://github.com/yandex-research/rtdl/issues/58) · [2](https://github.com/yandex-research/rtdl/issues/64) · [3](https://github.com/yandex-research/rtdl/issues/4) · [4](https://github.com/yandex-research/rtdl/issues/54)
- **Popularity:** 1,168 GitHub stars · licence on record: Apache-2.0

### H2O-3 (GBM, DRF)

**library** · by H2O.ai · needs about 2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2014-03 · maintained

- **What it does:** A JVM machine-learning platform with distributed GBM, random forest, GLM and AutoML, accessed from Python or R.
- **Good at:** Out-of-core or cluster training and MOJO exports for Java scoring.
- **Weak at:** JVM overhead; less competitive on a single machine than LightGBM.
- **Research note (no link, unverified):** No dedicated community thread read in this pass.
- **Links:** [Repo](https://github.com/h2oai/h2o-3)
- **Popularity:** 7,534 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=10047189)

### Hummingbird

**library** · by Microsoft · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2020-03 · maintained

- **What it does:** Compiles trained scikit-learn, XGBoost and LightGBM models into tensor operations so they run on PyTorch, ONNX or TVM.
- **Good at:** Moving classical models onto GPUs or into neural runtimes.
- **Weak at:** Extra layer of conversion; can be slower than native on small CPUs.
- **Research note (no link, unverified):** No dedicated community thread read in this pass.
- **Links:** [Repo](https://github.com/microsoft/hummingbird)
- **Popularity:** 3,557 GitHub stars · licence on record: MIT

### InterpretML Explainable Boosting Machine (EBM)

**library** · by Microsoft Research · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: MIT · released 2019-05 · active

- **What it does:** A glass-box generalised additive model with pairwise interactions fitted by cyclic gradient boosting, so every feature's effect can be plotted exactly.
- **Good at:** Accuracy close to boosted trees with full explanations; good for regulated settings and debugging data.
- **Weak at:** Slower to train; less accurate than top boosters on interaction-heavy data.
- **Research note (no link, unverified):** No dedicated community thread read in this pass.
- **Links:** [Repo](https://github.com/interpretml/interpret)
- **Popularity:** 6,998 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/interpretml/interpret/issues/184) · [2](https://github.com/interpretml/interpret/issues/137) · [3](https://github.com/interpretml/interpret/pull/514)

### LightGBM

**library** · by Microsoft · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2016-08 · active

- **What it does:** Leaf-wise, histogram-based gradient boosting with gradient-based one-side sampling and exclusive feature bundling for speed and low memory.
- **Good at:** Very fast CPU training on large tables; lower memory than XGBoost; strong default in forecasting pipelines (MLForecast, skforecast).
- **Weak at:** Leaf-wise growth overfits small data unless constrained; GPU support is less polished.
- **What people say:** At launch HN commenters pointed out that its claimed lead over XGBoost partly came from XGBoost being depth-limited in the test, and that leaf-wise growth is intuitive. In a later CatBoost thread, an analyst said LightGBM won their review for predictive performance and CPU time, with small differences between boosters.
- **Links:** [Repo](https://github.com/microsoft/LightGBM)
- **Discussion:** [1](https://news.ycombinator.com/item?id=12722179) · [2](https://news.ycombinator.com/item?id=39601938)
- **Popularity:** 19,046 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “LightGBM is a gradient boosting framework that uses tree based learning algorithms.” [source](https://github.com/microsoft/LightGBM)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50521316) · [2](https://github.com/lightgbm-org/LightGBM/pull/3160) · [3](https://github.com/lightgbm-org/LightGBM/pull/4089)

### lleaves

**library** · by community · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2021-04 · active

- **What it does:** An LLVM-based compiler for LightGBM models that speeds up prediction several times over the stock runtime.
- **Good at:** Fast CPU serving of LightGBM with a one-line wrapper.
- **Weak at:** LightGBM only; compilation takes time.
- **Research note (no link, unverified):** No dedicated community thread read in this pass.
- **Links:** [Repo](https://github.com/siboehm/lleaves)
- **Popularity:** 488 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “A LLVM-based compiler for LightGBM decision trees.” [source](https://github.com/siboehm/lleaves)
- **Discussions that name it:** [1](https://github.com/siboehm/lleaves/issues/30) · [2](https://github.com/siboehm/lleaves/issues/28) · [3](https://github.com/siboehm/lleaves/issues/58)

### NGBoost

**library** · by Stanford ML Group · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2018-06 · maintained

- **What it does:** Natural-gradient boosting that predicts a full probability distribution for each row rather than a single value.
- **Good at:** Probabilistic regression with calibrated uncertainty from tree ensembles.
- **Weak at:** Slower than standard boosters; limited distribution families.
- **Research note (no link, unverified):** No dedicated community thread read in this pass.
- **Links:** [Repo](https://github.com/stanfordmlgroup/ngboost)
- **Popularity:** 1,915 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “It is built on top of Scikit-Learn, and is designed to be scalable and modular with respect to choice of proper scoring rule, distribution, and base learner.” [source](https://github.com/stanfordmlgroup/ngboost)
- **Discussions that name it:** [1](https://github.com/stanfordmlgroup/ngboost/pull/190) · [2](https://github.com/stanfordmlgroup/ngboost/pull/143)

### Perpetual

**library** · by perpetual-ml · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2024-05 · active

- **What it does:** A Rust gradient boosting machine that removes hyperparameter search by controlling model complexity with a single budget setting.
- **Good at:** Strong results without tuning; Python and Rust bindings.
- **Weak at:** Newer and less battle-tested than the big three.
- **What people say:** Introduced on HN as a self-generalising, hyperparameter-free booster; the thread drew only a few replies.
- **Links:** [Repo](https://github.com/perpetual-ml/perpetual)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40622770)
- **Popularity:** 720 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/perpetual-ml/perpetual/issues/66) · [2](https://github.com/perpetual-ml/perpetual/issues/84) · [3](https://github.com/perpetual-ml/perpetual/issues/85)

### pytorch-frame

**library** · by PyG team (Kumo) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023-08 · maintained

- **What it does:** A PyTorch library for deep learning on tables with modular encoders for numeric, categorical, text and image columns and ready models (FT-Transformer, TabNet, ExcelFormer).
- **Good at:** Mixed-modality tables with text columns; clean tensor abstractions.
- **Weak at:** Last release November 2025; neural models usually trail boosters on plain tables.
- **Research note (no link, unverified):** No dedicated community thread read in this pass.
- **Links:** [Repo](https://github.com/pyg-team/pytorch-frame)
- **Popularity:** 801 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/pyg-team/pytorch-frame/pull/26)

### pytorch_tabular

**library** · by community · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2020-12 · maintained

- **What it does:** A configurable framework that wraps TabNet, FT-Transformer, NODE, GANDALF and others behind a scikit-learn-like API with PyTorch Lightning.
- **Good at:** Trying several tabular deep nets quickly.
- **Weak at:** Config-heavy; the classic nets it ships rarely beat tuned boosters.
- **Research note (no link, unverified):** No dedicated community thread read in this pass.
- **Links:** [Repo](https://github.com/manujosephv/pytorch_tabular)
- **Popularity:** 1,697 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “It provides a high-level API and uses PyTorch Lightning to scale training on GPU or CPU, with automatic logging.” [source](https://github.com/manujosephv/pytorch_tabular)
- **Discussions that name it:** [1](https://github.com/pytorch-tabular/pytorch_tabular/issues/167) · [2](https://github.com/pytorch-tabular/pytorch_tabular/pull/387)

### RealMLP and pytabkit

**library** · by academic (Holzmueller, Grinsztajn, Steinwart) · per dataset params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-07 · maintained

- **What it does:** A tuned MLP with tricks for tabular data plus a library that bundles RealMLP, TabM and boosters with defaults and ensembling.
- **Good at:** Strong defaults without tuning; included in AutoGluon and TabArena comparisons.
- **Weak at:** Per-dataset training; fewer deployment paths than trees.
- **What people say:** No dedicated community thread read in this pass; the HN TabArena links show it among the benchmarked contenders.
- **Links:** [Repo](https://github.com/dholzmueller/pytabkit)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49872864)
- **Popularity:** 409 GitHub stars · licence on record: Apache-2.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Missing numerical values are currently *not* allowed and need to be imputed beforehand.” [source](https://github.com/dholzmueller/pytabkit)
- **Discussions that name it:** [1](https://github.com/dholzmueller/pytabkit/pull/16) · [2](https://github.com/dholzmueller/pytabkit/issues/17) · [3](https://github.com/dholzmueller/pytabkit/issues/26) · [4](https://github.com/dholzmueller/pytabkit/issues/8) · [5](https://github.com/dholzmueller/pytabkit/issues/18)

### scikit-learn HistGradientBoosting and random forests

**library** · by scikit-learn community · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2010-08 · active

- **What it does:** A LightGBM-style histogram booster with native missing values and categories inside scikit-learn, alongside RandomForest and ExtraTrees.
- **Good at:** No extra dependency; consistent API with pipelines, cross-validation and inspection tools; solid baseline.
- **Weak at:** Fewer knobs and no GPU; slower and less flexible than LightGBM or XGBoost on big data.
- **Research note (no link, unverified):** No discussion of the histogram boosters specifically was read in this pass.
- **Links:** [Repo](https://github.com/scikit-learn/scikit-learn)
- **Popularity:** 68,451 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/scikit-learn/scikit-learn/pull/12807)

### SHAP

**library** · by community (Scott Lundberg) · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: MIT · released 2016-11 · active

- **What it does:** Computes Shapley-value feature attributions, with a fast exact algorithm for tree ensembles.
- **Good at:** The standard way to explain a boosted-tree prediction.
- **Weak at:** Slow on big models for model-agnostic modes; explanations can mislead with correlated features.
- **Research note (no link, unverified):** No dedicated community thread read in this pass.
- **Links:** [Repo](https://github.com/slundberg/shap)
- **Popularity:** 25,910 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “SHAP (SHapley Additive exPlanations) is a game theoretic approach to explain the output of any machine learning model.” [source](https://github.com/slundberg/shap)
- **Discussions that name it:** [1](https://github.com/shap/shap/issues/295) · [2](https://github.com/shap/shap/pull/5059)

### TabM

**neural-model** · by Yandex Research · small (trained per dataset) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-10 · maintained

- **What it does:** A parameter-efficient ensemble of MLPs (ICLR 2025) trained per dataset, one of the best neural nets for tabular data.
- **Good at:** A neural alternative to boosters that is cheap enough to ensemble with them.
- **Weak at:** Training per dataset; fewer features than the boosters; modest ecosystem.
- **What people say:** An HN commenter pointed to a Block engineering blog that evaluates when foundation models do well against XGBoost and TabM.
- **Links:** [Repo](https://github.com/yandex-research/tabm)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49872864)
- **Popularity:** 1,152 GitHub stars · licence on record: Apache-2.0

### Treelite

**library** · by DMLC · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2017-06 · active

- **What it does:** A universal exchange format and compiler for tree ensembles from XGBoost, LightGBM and scikit-learn into fast C code or shared libraries.
- **Good at:** Low-latency, dependency-free tree inference in C.
- **Weak at:** Developer-oriented; limited to tree models.
- **Research note (no link, unverified):** No dedicated community thread read in this pass.
- **Links:** [Repo](https://github.com/dmlc/treelite)
- **Popularity:** 834 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=25996717) · [2](https://news.ycombinator.com/item?id=23600875)

### XGBoost

**library** · by DMLC community · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd · licence: Apache-2.0 · released 2014-02 · active

- **What it does:** Regularised gradient-boosted trees with histogram training, native missing-value handling and categorical support, distributed and GPU modes.
- **Good at:** Robust default on structured data; mature ecosystem; GPU training; model export to many runtimes.
- **Weak at:** Needs tuning for best results; categorical handling is less ergonomic than CatBoost; memory grows on huge tables.
- **What people say:** A 2026 benchmark blog claimed a tabular foundation model beat a tuned XGBoost on 14 of 14 sets, and HN replies objected to the tuning being done for accuracy rather than AUC and to the tiny datasets. Another commenter said they have never seen tabular transformers beat XGBoost or CatBoost on industrial data with tens of millions of rows.
- **Links:** [Repo](https://github.com/dmlc/xgboost)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49872864)
- **Popularity:** 29,053 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9434765) · [2](https://news.ycombinator.com/item?id=50737173) · [3](https://news.ycombinator.com/item?id=50721187) · [4](https://news.ycombinator.com/item?id=50717991) · [5](https://news.ycombinator.com/item?id=50716899)

### YDF / Yggdrasil Decision Forests

**library** · by Google · needs about 0.3 GB of memory (estimate) · runs on cpu, browser, mcu · licence: Apache-2.0 · released 2021-04 · active

- **What it does:** A C++ library (Python wrapper YDF, successor to TensorFlow Decision Forests) for random forests, gradient-boosted trees and CART with built-in evaluation, inspection and JavaScript or C++ serving.
- **Good at:** Fast inference engines, model introspection, and serving in browsers or embedded C++.
- **Weak at:** Smaller community than XGBoost; fewer tutorials.
- **Research note (no link, unverified):** No dedicated community thread read in this pass; the project releases frequently (pydf 0.17 in November 2026).
- **Links:** [Repo](https://github.com/google/yggdrasil-decision-forests)
- **Popularity:** 681 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/google/yggdrasil-decision-forests/issues/19)

### m2cgen

**library** · by community · needs about 50 MB of memory (estimate) · runs on cpu, mcu, browser · licence: MIT · released 2019-01 · stale

- **What it does:** Transpiles trained scikit-learn, XGBoost and LightGBM models into plain code in C, Java, Go, JavaScript and other languages with no dependencies.
- **Good at:** Putting a tree model on a microcontroller or into a web page with pure source code.
- **Weak at:** No releases since August 2024; large generated files for big ensembles.
- **What people say:** The Show HN launched it as a way to generate native code from scikit-learn, XGBoost and LightGBM models; no discussion was read beyond the post.
- **Links:** [Repo](https://github.com/BayesWitnesses/m2cgen)
- **Discussion:** [1](https://news.ycombinator.com/item?id=19149422)
- **Popularity:** 3,001 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47746074) · [2](https://news.ycombinator.com/item?id=19320339)

### TabNet (dreamquark pytorch_tabnet)

**neural-model** · by Google Cloud AI / dreamquark · small (trained per dataset) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2019 · stale

- **What it does:** An attention-based tabular network that selects features step by step for built-in interpretability.
- **Good at:** Historic interpretable deep tabular baseline.
- **Weak at:** No release since July 2023; later benchmarks favour boosters and newer nets.
- **Links:** [Repo](https://github.com/dreamquark-ai/tabnet)
- **Popularity:** 2,959 GitHub stars · licence on record: MIT

### ThunderGBM

**library** · by Xtra Computing (NUS) · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2016-11 · stale

- **What it does:** GPU-accelerated gradient boosting and random forests with a scikit-learn interface.
- **Good at:** Historic GPU baseline.
- **Weak at:** No pushes since March 2025; XGBoost and LightGBM now have strong GPU modes.
- **Links:** [Repo](https://github.com/Xtra-Computing/thundergbm)
- **Popularity:** 716 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “ThunderGBM exploits GPUs to achieve high efficiency.” [source](https://github.com/Xtra-Computing/thundergbm)
- **Discussions that name it:** [1](https://github.com/Xtra-Computing/thundergbm/issues/10) · [2](https://github.com/Xtra-Computing/thundergbm/issues/14) · [3](https://github.com/Xtra-Computing/thundergbm/issues/4) · [4](https://github.com/Xtra-Computing/thundergbm/issues/47) · [5](https://github.com/Xtra-Computing/thundergbm/issues/6)

## Where to watch

- dmlc/xgboost, microsoft/LightGBM, catboost/catboost release notes
- autogluon/tabarena (living tabular benchmark) and tabarena.ai
- yandex-research/tabm
- google/yggdrasil-decision-forests
- perpetual-ml/perpetual
- Kaggle tabular playground discussions
