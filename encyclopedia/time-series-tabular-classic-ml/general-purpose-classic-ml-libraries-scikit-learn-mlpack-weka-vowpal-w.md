# General-purpose classic ML libraries (scikit-learn, mlpack, Weka, Vowpal Wabbit, LIBSVM/LIBLINEAR, Spark MLlib)

*Family: [Time series, tabular & classic ML](README.md) · 18 entries · maturity: mature · researched 2026-12-02*

Ready-made implementations of the standard non-deep learning algorithms (linear models, SVMs, trees, k-NN, clustering, pipelines) that train on a laptop CPU in seconds to minutes.

**Uses:** baseline classifiers and regressors on tabular data; text classification with hashed or sparse features; teaching and prototyping; large-scale linear models on millions of rows; embedding the model in a C++, Java or Rust application

## State of play

scikit-learn is the default Python choice and is still shipping regular releases (1.9.1 in September 2026); its API is copied by most other libraries. Specialist engines still win on one axis: LIBSVM and LIBLINEAR for classic SVMs and sparse linear models, Vowpal Wabbit for out-of-core online learning on huge sparse data, mlpack for C++ deployment, Spark MLlib when the data already lives in a cluster. The JVM and .NET world is thinner: Weka's GitHub trunk mirror is archived and Accord.NET has been archived since 2020, while Smile and Tribuo are the live Java options. Rust (linfa) and Julia (MLJ) are viable but much smaller. GPU or Intel-accelerated drop-ins (cuML, scikit-learn-intelex) exist for people who want sklearn speed without changing code. Nothing here needs more than a few GB of RAM unless the dataset itself is big.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [dlib](#dlib) | library | 0.5 GB | ≤16 GB | cpu, nvidia | BSL-1.0 | active |
| [LIBLINEAR](#liblinear) | library | 0.2 GB | ≤16 GB | cpu | BSD-3-Clause | maintained |
| [LIBSVM](#libsvm) | library | 0.2 GB | ≤16 GB | cpu | BSD-3-Clause | maintained |
| [linfa](#linfa) | library | 0.2 GB | ≤16 GB | cpu, browser | Apache-2.0 | active |
| [MLJ.jl](#mljjl) | library | 1 GB | ≤16 GB | cpu | MIT | active |
| [mlpack](#mlpack) | library | 0.5 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [scikit-learn](#scikit-learn) | library | 0.5 GB | ≤16 GB | cpu, nvidia | BSD-3-Clause | active |
| [scikit-learn-intelex (Extension for Scikit-learn)](#scikit-learn-intelex-extension-for-scikit-learn) | library | 1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [skops](#skops) | library | 0.2 GB | ≤16 GB | cpu | MIT | active |
| [Smile (Statistical Machine Intelligence and Learning Engine)](#smile-statistical-machine-intelligence-and-learning-engine) | library | 1 GB | ≤16 GB | cpu, nvidia | GPL-3.0 (see repo for any commercial terms) | active |
| [Spark MLlib](#spark-mllib) | library | 4 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [tidymodels, caret and mlr3 (R machine learning frameworks)](#tidymodels-caret-and-mlr3-r-machine-learning-frameworks) | library | 0.5 GB | ≤16 GB | cpu | MIT (tidymodels), LGPL-3.0 (mlr3); caret is GPL per CRAN (not verified here) | active |
| [Tribuo](#tribuo) | library | 1 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [Vowpal Wabbit](#vowpal-wabbit) | library | 0.5 GB | ≤16 GB | cpu | BSD-3-Clause | maintained |
| [Weka](#weka) | tool-app | 1 GB | ≤16 GB | cpu | GPL-3.0 | maintained |
| [Accord.NET Framework](#accordnet-framework) | library | 0.5 GB | ≤16 GB | cpu | LGPL-2.1 | superseded |
| [Shogun](#shogun) | library | 0.5 GB | ≤16 GB | cpu | BSD-3-Clause | stale |
| [ThunderSVM](#thundersvm) | library | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |

## Entries

### dlib

**library** · by community (Davis King) · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: BSL-1.0 · released 2014 · active

- **What it does:** A C++ toolkit with SVMs, structured prediction, optimisation, a small deep-learning module and a well-known Python face and shape-predictor binding.
- **Good at:** Permissively licensed C++ with solid numerical optimisers and few dependencies.
- **Weak at:** Not a broad data-science toolkit; less visible for general tabular work.
- **What people say:** Commenters rate dlib's face detection as the best of the open-source options they have used, and praise its facial landmark and pose estimation. One notes it does not offer gender or age prediction.
- **Links:** [Repo](https://github.com/davisking/dlib)
- **Discussion:** [1](https://news.ycombinator.com/item?id=9778492) · [2](https://news.ycombinator.com/item?id=8556638) · [3](https://news.ycombinator.com/item?id=8559649)
- **Popularity:** 14,484 GitHub stars · licence on record: BSL-1.0

### LIBLINEAR

**library** · by National Taiwan University (Chih-Jen Lin group) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2008 · maintained

- **What it does:** Large-scale linear classifiers (logistic regression, linear SVM) and linear regression for sparse, high-dimensional data such as text. Also underlies scikit-learn's liblinear solver.
- **Good at:** Very fast training of linear models on millions of sparse rows, for example bag-of-words text.
- **Weak at:** Linear only; no nonlinear kernels.
- **What people say:** Users choose LIBLINEAR for problems with many features and few training examples, and one used it for news classification in a masters project. Another commenter notes its linear SVM training scales roughly linearly with the number of examples. A GitHub user complains that pull requests are not acted upon.
- **Links:** [Repo](https://github.com/cjlin1/liblinear)
- **Discussion:** [1](https://news.ycombinator.com/item?id=7740674) · [2](https://news.ycombinator.com/item?id=9283022) · [3](https://news.ycombinator.com/item?id=6793998) · [4](https://github.com/cjlin1/liblinear/issues/8)
- **Popularity:** 1,051 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/cjlin1/liblinear/pull/28)

### LIBSVM

**library** · by National Taiwan University (Chih-Jen Lin group) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2000 · maintained

- **What it does:** The reference C++ implementation of kernel support vector machines for classification, regression and one-class problems, with bindings in many languages. scikit-learn's SVC wraps it.
- **Good at:** Small and medium datasets where a well-tuned RBF SVM is still competitive; stable and widely embedded.
- **Weak at:** Training time grows quickly beyond tens of thousands of rows for kernel models; no GPU.
- **What people say:** Commenters cite LIBSVM as a fast reference C++ library that others build on. A Windows user reports that its make.m fails under MinGW64 until the CFLAGS variable is renamed to COMPFLAGS.
- **Links:** [Repo](https://github.com/cjlin1/libsvm)
- **Discussion:** [1](https://news.ycombinator.com/item?id=9052018) · [2](https://github.com/cjlin1/libsvm/issues/55)
- **Popularity:** 4,718 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9992893) · [2](https://news.ycombinator.com/item?id=98901) · [3](https://github.com/cjlin1/libsvm/issues/78)

### linfa

**library** · by community (Rust-ML) · needs about 0.2 GB of memory (estimate) · runs on cpu, browser · licence: Apache-2.0 · released 2018 · active

- **What it does:** A scikit-learn-like toolkit in Rust with linear models, k-means, SVMs, trees, k-NN and more as separate crates.
- **Good at:** Dependency-light native binaries and WebAssembly builds.
- **Weak at:** Smaller algorithm list than Python tools; API still settling.
- **What people say:** Linfa shows up as one of several classic-algorithm sources in Rust ML stacks, such as PostgresML's rewrite and a data-science team that uses a couple of its algorithms. A commenter says the Rust ML ecosystem is uneven, with some tools best-in-class and others not.
- **Links:** [Repo](https://github.com/rust-ml/linfa)
- **Discussion:** [1](https://news.ycombinator.com/item?id=33270752) · [2](https://news.ycombinator.com/item?id=33186608) · [3](https://news.ycombinator.com/item?id=32209929)
- **Popularity:** 4,778 GitHub stars · licence on record: Apache-2.0

### MLJ.jl

**library** · by community (Alan Turing Institute / JuliaAI) · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2018 · active

- **What it does:** A Julia framework that gives one interface to many Julia and wrapped models with composable pipelines and tuning.
- **Good at:** Type-checked model composition and tuning in Julia.
- **Weak at:** Julia start-up latency and a smaller model zoo than scikit-learn.
- **What people say:** Commenters praise MLJ.jl's API as excellent and well thought out, and describe it as scikit-learn-like with broader interoperability through Tables.jl. Others note it gets little discussion in Julia forums compared with Flux.
- **Links:** [Repo](https://github.com/JuliaAI/MLJ.jl)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42425805) · [2](https://news.ycombinator.com/item?id=26118477) · [3](https://news.ycombinator.com/item?id=29905692)
- **Popularity:** 1,948 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=29905913)

### mlpack

**library** · by community (mlpack contributors) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2008 · active

- **What it does:** A header-only C++ machine learning library built on Armadillo with command-line programs and bindings for Python, Julia, R and Go, covering k-NN, k-means, random forests, linear models and more.
- **Good at:** Fast, low-overhead C++ deployments and embedded or server use where a Python runtime is unwelcome.
- **Weak at:** Smaller ecosystem and fewer tutorials than scikit-learn; long compile times for C++ users; its deep-learning module is minimal.
- **What people say:** The open-issue list is short and mostly housekeeping, with stale and keep-open labels, which reads as a small, steady maintainer team rather than a fast-moving project.
- **Links:** [Repo](https://github.com/mlpack/mlpack)
- **Discussion:** [1](https://github.com/mlpack/mlpack/issues/4245)
- **Popularity:** 5,734 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=8772464) · [2](https://news.ycombinator.com/item?id=9052018)

### scikit-learn

**library** · by community (scikit-learn consortium) · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-3-Clause · released 2010 · active

- **What it does:** The standard Python toolkit for classical machine learning: classifiers, regressors, clustering, preprocessing, model selection and pipelines behind one fit/predict API. Some estimators can run on GPU arrays through the array-API route.
- **Good at:** Fast, well-documented baselines on tabular data; consistent API; cross-validation and pipelines; the de facto interchange format other libraries imitate.
- **Weak at:** No native GPU training for most estimators, little support for streaming/online learning beyond partial_fit, not built for deep learning or very large out-of-core data.
- **What people say:** One commenter used scikit-learn to generate a decision tree model for a project. Another says many data scientists just import the library and leave the underlying math to its authors.
- **Links:** [Repo](https://github.com/scikit-learn/scikit-learn)
- **Discussion:** [1](https://news.ycombinator.com/item?id=9958028) · [2](https://news.ycombinator.com/item?id=9931736)
- **Popularity:** 68,451 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9997109) · [2](https://github.com/scikit-learn/scikit-learn/pull/8478) · [3](https://github.com/scikit-learn/scikit-learn/pull/522)

### scikit-learn-intelex (Extension for Scikit-learn)

**library** · by UXL Foundation (originally Intel) · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2018 · active

- **What it does:** Patches scikit-learn so supported estimators (k-means, SVM, random forest, PCA and others) call optimised oneDAL kernels, with optional GPU offload on supported hardware.
- **Good at:** Speeding up existing scikit-learn code on x86 CPUs without rewriting it.
- **Weak at:** Covers only a subset of estimators and is aimed mostly at Intel hardware; gains depend on algorithm and data size.
- **What people say:** Commenters describe it as a drop-in replacement for much of scikit-learn on Intel CPUs, and one says it works with a simple enabled message. Others note that patching is optional, since estimators can be imported directly, and that it needs only x86 SIMD instructions. One commenter argues that the ecosystem work behind CUDA and MKL is why such tools are not free to develop.
- **Links:** [Repo](https://github.com/uxlfoundation/scikit-learn-intelex)
- **Discussion:** [1](https://news.ycombinator.com/item?id=30475994) · [2](https://news.ycombinator.com/item?id=29199401) · [3](https://news.ycombinator.com/item?id=29068164) · [4](https://news.ycombinator.com/item?id=37797478)
- **Popularity:** 1,360 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41602708) · [2](https://news.ycombinator.com/item?id=29074217)

### skops

**library** · by community (scikit-learn ecosystem, Hugging Face) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2022 · active

- **What it does:** Helps share scikit-learn models on the Hugging Face Hub, with safer persistence than pickle and auto-generated model cards.
- **Good at:** Publishing and reviewing sklearn models with an audit of what is inside the file.
- **Weak at:** The Hub holds few popular sklearn models; most are tutorial uploads.
- **What people say:** Commenters present skops as a safer alternative to pickle or joblib for persisting scikit-learn models, since it lets you check what a model loads before trusting it. They also note it is still a work in progress.
- **Links:** [Repo](https://github.com/skops-dev/skops)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41257093) · [2](https://news.ycombinator.com/item?id=35552206)
- **Popularity:** 532 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/skops-dev/skops/pull/204) · [2](https://github.com/skops-dev/skops/pull/249)

### Smile (Statistical Machine Intelligence and Learning Engine)

**library** · by community (Haifeng Li) · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: GPL-3.0 (see repo for any commercial terms) · released 2014 · active

- **What it does:** A JVM library (Java, Scala, Kotlin) covering classification, regression, clustering, manifold learning, NLP and some deep learning with a shell and notebook interface.
- **Good at:** In-process learning inside JVM applications with a broad algorithm catalogue.
- **Weak at:** GPL licence is awkward for closed-source embedding; small community compared with Python tools.
- **Links:** [Repo](https://github.com/haifengl/smile)
- **Popularity:** 6,439 GitHub stars
- **Discussions that name it:** [1](https://github.com/haifengl/smile/pull/277) · [2](https://github.com/haifengl/smile/pull/524) · [3](https://github.com/haifengl/smile/pull/349)

### Spark MLlib

**library** · by Apache Software Foundation · needs about 4 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2014 · active

- **What it does:** The machine learning library of Apache Spark: distributed classification, regression, clustering, recommendation (ALS), FP-Growth and pipelines over DataFrames.
- **Good at:** Training on data already sitting in a Spark cluster or data lake; works in local mode on a single machine too.
- **Weak at:** Heavy JVM and cluster overhead for small data; algorithm list and tuning options trail scikit-learn.
- **What people say:** Commenters call Spark MLlib a solid choice for machine learning at scale, and one author says they were happy basing a book's ML examples on it. Another was surprised it was left out of a library comparison.
- **Links:** [Repo](https://github.com/apache/spark)
- **Discussion:** [1](https://news.ycombinator.com/item?id=8637222) · [2](https://news.ycombinator.com/item?id=8636411) · [3](https://news.ycombinator.com/item?id=9718679)
- **Popularity:** 44,711 GitHub stars · licence on record: Apache-2.0

### tidymodels, caret and mlr3 (R machine learning frameworks)

**library** · by community (Posit and the mlr-org team) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT (tidymodels), LGPL-3.0 (mlr3); caret is GPL per CRAN (not verified here) · released 2014 · active

- **What it does:** Unified interfaces in R over hundreds of learners with resampling and tuning; caret is the older generation, tidymodels the current tidyverse-style successor, mlr3 an object-oriented alternative.
- **Good at:** Consistent resampling, tuning and recipes for R users; large pool of statistical learners.
- **Weak at:** Slower than compiled Python libraries on big data; caret is in maintenance mode.
- **What people say:** One GitHub issue reports tidymodels crashing RStudio, and a cross-posted report says the same happens with caret. Another issue asks for clearer rules on which functions go in tidymodels_prefer() versus conflicted_prefer(), since preferences conflict with readr.
- **Links:** [Repo](https://github.com/tidymodels/tidymodels)
- **Discussion:** [1](https://github.com/tidymodels/tidymodels/issues/37) · [2](https://github.com/tidymodels/tidymodels/issues/72)
- **Popularity:** 826 GitHub stars

### Tribuo

**library** · by Oracle · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2020 · maintained

- **What it does:** A Java machine learning library with provenance tracking, a unified interface over its own models and wrappers for XGBoost, LibSVM and ONNX models.
- **Good at:** Reproducible, auditable training runs in Java services.
- **Weak at:** Small user base outside Oracle and Java shops.
- **What people say:** Users praise Tribuo's built-in model and data provenance tracking as a first-class feature, and one team says it is solid for the algorithms they implement. Commenters point to it as a Java ML option, and one reports the community moving toward it after Smile 3.x's GPL relicensing.
- **Links:** [Repo](https://github.com/oracle/tribuo)
- **Discussion:** [1](https://news.ycombinator.com/item?id=35064339) · [2](https://news.ycombinator.com/item?id=25534014) · [3](https://news.ycombinator.com/item?id=35400733) · [4](https://news.ycombinator.com/item?id=39965193)
- **Popularity:** 1,422 GitHub stars · licence on record: Apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Tribuo offers infrastructure for anomaly detection tasks.” [source](https://github.com/oracle/tribuo)

### Vowpal Wabbit

**library** · by Microsoft Research / community (originally Yahoo) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2007 · maintained

- **What it does:** A fast out-of-core online learner that uses the hashing trick, so memory stays fixed however many features there are; also implements contextual bandits, active learning and structured prediction as reductions.
- **Good at:** Streaming learning over billions of sparse examples on one machine; click-through and ranking style problems; contextual bandits (see the bandits category).
- **Weak at:** Idiosyncratic text-format input and command-line flags with a steep learning curve; limited to mostly linear and shallow models.
- **What people say:** One commenter calls Vowpal Wabbit the industry standard, noting it is easy to run with logistic loss. Others mention it as a streaming SGD option and as the basis of a variational Bayes LDA implementation.
- **Links:** [Repo](https://github.com/VowpalWabbit/vowpal_wabbit)
- **Discussion:** [1](https://news.ycombinator.com/item?id=9351940) · [2](https://news.ycombinator.com/item?id=9351927) · [3](https://news.ycombinator.com/item?id=9184790)
- **Popularity:** 8,750 GitHub stars

### Weka

**tool-app** · by University of Waikato · needs about 1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 1997 · maintained

- **What it does:** A Java workbench with a point-and-click Explorer, Experimenter and Knowledge Flow plus a Java API for classic classification, regression, clustering and association mining, extended through installable packages.
- **Good at:** Teaching and quick exploratory comparison of many algorithms without writing code; broad algorithm coverage including Apriori and FP-Growth.
- **Weak at:** Java-only memory model (whole datasets in RAM by default), dated interface, little GPU or deep learning support, slow to fit modern Python workflows.
- **What people say:** Commenters recommend Weka as a starting point for data mining, and one says that working in Java means you also abandon Weka. A GitHub user reports that on macOS the Weka 3.8.3 app icon bounces in the dock and vanishes, and that launching the jar with java -jar works.
- **Links:** [Repo](https://github.com/Waikato/weka-trunk) · [Home](https://ml.cms.waikato.ac.nz/weka/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=967382) · [2](https://news.ycombinator.com/item?id=954813) · [3](https://news.ycombinator.com/item?id=9341460) · [4](https://github.com/Waikato/weka-trunk/issues/1)
- **Popularity:** 133 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9350398)

### Accord.NET Framework

**library** · by community · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: LGPL-2.1 · released 2012 · superseded

- **What it does:** .NET machine learning, statistics and image processing library.
- **Good at:** Was the main full-featured ML library for C# and F#.
- **Weak at:** Repository archived since 2020; .NET users now look at ML.NET or call Python.
- **Research note (no link, unverified):** Appears in old tutorials; archived status is the main thing to know. (Based on repository state.).
- **Links:** [Repo](https://github.com/accord-net/framework)
- **Popularity:** 4,531 GitHub stars · licence on record: LGPL-2.1
- **How it works, from the project's page** (picked by a model, not rewritten): “The Accord.NET project provides machine learning, statistics, artificial intelligence, computer vision and image processing methods to .NET.” [source](https://github.com/accord-net/framework)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=16322698) · [2](https://news.ycombinator.com/item?id=20751460)

### Shogun

**library** · by community · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2011 · stale

- **What it does:** A long-running C++ machine learning toolbox with kernel methods, structured output learning and many language bindings.
- **Good at:** Historically broad kernel-method coverage and multi-language bindings.
- **Weak at:** No pushes since late 2023; hard to build and largely overtaken by scikit-learn and mlpack.
- **Research note (no link, unverified):** Mentioned mostly as a historical alternative today. (Based on repository activity, not a thread.).
- **Links:** [Repo](https://github.com/shogun-toolbox/shogun)
- **Popularity:** 3,083 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/shogun-toolbox/shogun/pull/5006) · [2](https://github.com/shogun-toolbox/shogun/pull/5010) · [3](https://github.com/shogun-toolbox/shogun/pull/3221) · [4](https://github.com/shogun-toolbox/shogun/pull/4206)

### ThunderSVM

**library** · by Xtra Computing group (NUS) · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2014 · stale

- **What it does:** GPU- and multicore-accelerated SVM training with a LIBSVM-compatible interface.
- **Good at:** Speeding up kernel SVMs on mid-size data when you have a CUDA GPU.
- **Weak at:** No pushes since early 2024; CUDA build issues are likely on current toolchains.
- **What people say:** Users ask how to install CUDA on Windows so ThunderSVM can use the GPU, and one reports a CUDA installer conflict with an existing NVIDIA Frameview SDK. Build questions cover AVX512 detection with MSVC, and one asks how to run ThunderSVM from PyCharm on Windows.
- **Links:** [Repo](https://github.com/Xtra-Computing/thundersvm)
- **Discussion:** [1](https://stackoverflow.com/questions/65925387) · [2](https://stackoverflow.com/questions/54695779) · [3](https://stackoverflow.com/questions/58386041)
- **Popularity:** 1,627 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=25325071) · [2](https://github.com/Xtra-Computing/thundersvm/issues/93) · [3](https://github.com/Xtra-Computing/thundersvm/issues/168) · [4](https://github.com/Xtra-Computing/thundersvm/issues/157) · [5](https://github.com/Xtra-Computing/thundersvm/issues/159)

## Where to watch

- scikit-learn releases and the array-API tracking issues
- UXL Foundation (oneDAL)
- mlpack blog
- Vowpal Wabbit GitHub
- r/MachineLearning
- r/datascience
- r/rstats
