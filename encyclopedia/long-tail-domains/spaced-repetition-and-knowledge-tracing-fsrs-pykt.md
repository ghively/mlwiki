# Spaced repetition and knowledge tracing (FSRS, pyKT)

*Family: [Long-tail domains](README.md) · 11 entries · maturity: moving-fast · researched 2026-12-02*

Predicts how likely you are to remember an item (or master a skill) and schedules the next review, using small memory models fitted to review logs.

**Uses:** Flashcard scheduling in Anki and many other apps; Tutoring systems that estimate what a student knows; Fitting personal scheduler parameters from your own review history

## State of play

FSRS has become the open reference scheduler: it is a small model of memory (a few dozen weights per user, fitted on your review log) with implementations in Rust, Python, TypeScript, Go, Swift and many more, and Anki offers it as an opt-in replacement for the older SM-2 rule. The open-spaced-repetition organisation also publishes large anonymised Anki review-log datasets and a benchmark repo that compares schedulers; the awesome-fsrs list now names FSRS-6 as the common version and FSRS-7 appearing in newer releases. Knowledge tracing for education is a separate research community with PyTorch benchmark libraries (pyKT, EduKTM) that implement models such as DKT, AKT and SAKT. Older ideas that still have users or serve as baselines include Duolingo's half-life regression and the Bayesian Ebisu library.

## What's still missing

Knowledge tracing has no widely used, packaged open model for production tutoring; research libraries stop at benchmarking. The research did not find open models that combine FSRS-style scheduling with content understanding (what a card says).

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Anki](#anki) | tool-app | 0.5 GB | ≤16 GB | cpu, phone | AGPL-3.0-or-later (with some BSD-3 contributions) | active |
| [Ebisu](#ebisu) | classical-method | 10 MB | ≤16 GB | cpu, browser | Unlicense (public domain) | maintained |
| [EduKTM](#eduktm) | library | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [FSRS (Free Spaced Repetition Scheduler)](#fsrs-free-spaced-repetition-scheduler) | classical-method | 10 MB | ≤16 GB | cpu, phone, browser | algorithm is open; implementations are MIT or BSD-3-Clause | active |
| [fsrs-optimizer](#fsrs-optimizer) | library | 1 GB | ≤16 GB | cpu, nvidia | BSD-3-Clause | maintained |
| [fsrs-rs](#fsrs-rs) | library | 50 MB | ≤16 GB | cpu, browser, phone | BSD-3-Clause | active |
| [py-fsrs](#py-fsrs) | library | 50 MB | ≤16 GB | cpu | MIT | active |
| [pyKT](#pykt) | library | 4 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [srs-benchmark](#srs-benchmark) | library | 4 GB | ≤16 GB | cpu, nvidia | unknown | active |
| [ts-fsrs](#ts-fsrs) | library | 50 MB | ≤16 GB | cpu, browser, phone | MIT | active |
| [Half-life regression (HLR)](#half-life-regression-hlr) | classical-method | 0.1 GB | ≤16 GB | cpu | MIT | stale |

## Entries

### Anki

**tool-app** · by Ankitects (open-source community) · needs about 0.5 GB of memory (estimate) · runs on cpu, phone · licence: AGPL-3.0-or-later (with some BSD-3 contributions) · released 2006 · active

- **What it does:** The flashcard program most FSRS users run. FSRS is an opt-in scheduler, replacing the older SM-2 rule.
- **Good at:** Mature ecosystem of decks, add-ons and sync; free desktop and Android builds.
- **Weak at:** Setup of FSRS and optimisation takes some learning; some add-ons assume the older scheduler.
- **What people say:** Users describe Anki as a reminder system that keeps notes and facts fresh as memory decays, and say it helps with exam flashcards. It has clients for web, Android, Windows, Mac, Linux and iOS.
- **Links:** [Repo](https://github.com/ankitects/anki)
- **Discussion:** [1](https://news.ycombinator.com/item?id=9979013) · [2](https://news.ycombinator.com/item?id=9876567) · [3](https://news.ycombinator.com/item?id=9911618)
- **Popularity:** 33,197 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Anki is a spaced repetition program.” [source](https://github.com/ankitects/anki)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9978411) · [2](https://news.ycombinator.com/item?id=9977943)

### Ebisu

**classical-method** · by community (Ahmed Fasih) · 2 numbers per card (Beta prior) params · needs about 10 MB of memory (estimate) · runs on cpu, browser · licence: Unlicense (public domain) · released unknown · maintained

- **What it does:** Bayesian flashcard scheduler: each fact has a Beta prior on its recall probability that decays with time, and quiz results update it, including fuzzy results.
- **Good at:** Needs no training log; elegant for small apps; ports for JavaScript, Java, Dart and .NET.
- **Weak at:** Does not learn from a user's history the way FSRS does; the repo page shows no recent activity dates.
- **What people say:** Ebisu's Bayesian recall model is praised for handling fuzzy results, but one issue asks for graded answers such as Anki's 'how well did you know it' scale. The benchmark project reports that Ebisu v2 performs poorly in its comparisons.
- **Links:** [Repo](https://github.com/fasiha/ebisu)
- **Discussion:** [1](https://github.com/fasiha/ebisu/issues/23)
- **Popularity:** 338 GitHub stars · licence on record: Unlicense
- **When to use it, from the project's page** (picked by a model, not rewritten): “For instance, a student might have only five minutes to study today; an app using Ebisu can ensure that only the facts most in danger of being forgotten are reviewed.” “Ebisu also enables apps to provide an infinite stream of quizzes for students who are cramming.” [source](https://github.com/fasiha/ebisu)
- **Discussions that name it:** [1](https://github.com/fasiha/ebisu/issues/63)

### EduKTM

**library** · by bigdata-ustc (University of Science and Technology of China) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released unknown · maintained

- **What it does:** Model zoo of knowledge tracing models: KPT, EKPT, DKT, DKT+, DKVMN, GKT, AKT, LPKT and LBKT, each with an example.
- **Good at:** Small, readable reference implementations.
- **Weak at:** Still described as under development; fewer models than pyKT.
- **What people say:** Contributors have added DKT, DKVMN, AKT and GKT models through pull requests. Users have asked what the process_raw_pred function in DKT does, and one reported that the training module could not be found in the repository.
- **Links:** [Repo](https://github.com/bigdata-ustc/EduKTM)
- **Discussion:** [1](https://github.com/bigdata-ustc/EduKTM/pull/3) · [2](https://github.com/bigdata-ustc/EduKTM/pull/24) · [3](https://github.com/bigdata-ustc/EduKTM/pull/6) · [4](https://github.com/bigdata-ustc/EduKTM/pull/22) · [5](https://github.com/bigdata-ustc/EduKTM/issues/37)
- **Popularity:** 268 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/bigdata-ustc/EduKTM/issues/36)

### FSRS (Free Spaced Repetition Scheduler)

**classical-method** · by open-spaced-repetition (community, supported by MaiMemo) · 21 weights per user (FSRS-6) params · needs about 10 MB of memory (estimate) · runs on cpu, phone, browser · licence: algorithm is open; implementations are MIT or BSD-3-Clause · released 2022 · active

- **What it does:** A memory model that tracks difficulty, stability and retrievability per card and picks the next interval to hit a target retention. Parameters are optimised from your own review log.
- **Good at:** Personalised schedules with a retention dial instead of fixed interval multipliers.
- **Weak at:** Needs a decent amount of review history to fit; users still request better handling of manual due-date changes, hard and easy buttons and per-note retention.
- **What people say:** The fsrs4anki tracker's busiest open threads are about how 'Set due date' interacts with the scheduler, how difficulty is calculated, and intervals growing faster than some users expect.
- **Links:** [Repo](https://github.com/open-spaced-repetition/awesome-fsrs) · [Home](https://github.com/open-spaced-repetition)
- **Discussion:** [1](https://github.com/open-spaced-repetition/fsrs4anki/issues)
- **Popularity:** 791 GitHub stars · licence on record: CC0-1.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50662640) · [2](https://news.ycombinator.com/item?id=50667687) · [3](https://github.com/open-spaced-repetition/awesome-fsrs/issues/31)

### fsrs-optimizer

**library** · by open-spaced-repetition · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-3-Clause · released 2023-07 · maintained

- **What it does:** Python package that fits FSRS parameters from a review-log CSV (card id, time, rating and optional state and duration).
- **Good at:** The reference parameter-fitting tool shared by different FSRS implementations.
- **Weak at:** Depends on PyTorch; its own README points to a Rust-backed alternative for people who do not want to install torch.
- **What people say:** Learners praise FSRS as effective and light enough to run without a GPU, and one says Anki's FSRS mode is central to their language study. Issues report that the optimizer can produce exaggerated parameter ranges, filters out valid long-interval data, and can give Good a larger initial stability than Easy when Good has more data.
- **Links:** [Repo](https://github.com/open-spaced-repetition/fsrs-optimizer)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46865343) · [2](https://github.com/open-spaced-repetition/fsrs-optimizer/issues/5) · [3](https://github.com/open-spaced-repetition/fsrs-optimizer/issues/16) · [4](https://github.com/open-spaced-repetition/fsrs-optimizer/issues/11)
- **Popularity:** 113 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “The FSRS Optimizer is a Python library capable of utilizing personal spaced repetition review logs to refine the FSRS algorithm.” [source](https://github.com/open-spaced-repetition/fsrs-optimizer)
- **Discussions that name it:** [1](https://github.com/open-spaced-repetition/fsrs-optimizer/issues/13)

### fsrs-rs

**library** · by open-spaced-repetition · needs about 50 MB of memory (estimate) · runs on cpu, browser, phone · licence: BSD-3-Clause · released 2023 · active

- **What it does:** Rust implementation of FSRS with scheduler, optimizer (compute parameters from review logs), simulation and a cost optimizer. Supports FSRS-6 and FSRS-7. Python, Node and browser bindings exist.
- **Good at:** Fast on-device optimisation without PyTorch; the Rust engine that Anki's FSRS support points to.
- **Weak at:** Rust-only core; bindings are separate projects.
- **What people say:** The official Rust package is listed alongside the Python and TypeScript packages from the same project. A GitHub issue notes that review logs need preprocessing before memory states are computed, such as dropping same-day repeat reviews and reviews from filtered decks.
- **Links:** [Repo](https://github.com/open-spaced-repetition/fsrs-rs)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44021961) · [2](https://github.com/open-spaced-repetition/fsrs-rs/issues/63)
- **Popularity:** 472 GitHub stars · licence on record: BSD-3-Clause

### py-fsrs

**library** · by open-spaced-repetition · needs about 50 MB of memory (estimate) · runs on cpu · licence: MIT · released 2023 · active

- **What it does:** Official Python FSRS scheduler (pip install fsrs) with an optional optimizer extra to fit parameters and a desired retention from review logs.
- **Good at:** Embedding FSRS in scripts, bots and small apps; used by several tools in the awesome-fsrs list.
- **Weak at:** Optimizer extra pulls in heavier dependencies.
- **What people say:** Users describe the Python package as a simple FSRS implementation with no unusual dependencies, and it is suggested for adding spaced repetition to existing Python projects. An optional optimizer added by pull request fits scheduler parameters from review logs.
- **Links:** [Repo](https://github.com/open-spaced-repetition/py-fsrs) · [Home](https://pypi.org/project/fsrs)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50661512) · [2](https://news.ycombinator.com/item?id=42528045) · [3](https://github.com/open-spaced-repetition/py-fsrs/pull/82)
- **Popularity:** 543 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Py-FSRS is a python package that allows developers to easily create their own spaced repetition system using the Free Spaced Repetition Scheduler algorithm .” [source](https://github.com/open-spaced-repetition/py-fsrs)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44021961)

### pyKT

**library** · by pykt-team (academic) · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022 · maintained

- **What it does:** PyTorch benchmarking library for deep-learning knowledge tracing: DKT, DKVMN, SAKT, SAINT, AKT, simpleKT, DTransformer and more, with data preprocessing for several education datasets.
- **Good at:** Reproducible comparison of knowledge tracing models.
- **Weak at:** Install instructions pin Python 3.7.5; the README does not make clear which listed models are implemented; tuning results sit on Google Drive.
- **What people say:** Commenters point to Bayesian knowledge tracing as the simpler baseline in this field. One issue asks why preprocessing of the assistment2017 dataset adds concept labels when the raw release does not include them.
- **Links:** [Repo](https://github.com/pykt-team/pykt-toolkit)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44027560) · [2](https://github.com/pykt-team/pykt-toolkit/issues/124)
- **Popularity:** 466 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/pykt-team/pykt-toolkit/issues/147) · [2](https://github.com/pykt-team/pykt-toolkit/issues/144) · [3](https://github.com/pykt-team/pykt-toolkit/issues/190) · [4](https://github.com/pykt-team/pykt-toolkit/issues/131)

### srs-benchmark

**library** · by open-spaced-repetition · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: unknown · released 2024 · active

- **What it does:** Open benchmark harness that trains and compares spaced-repetition predictors (FSRS versions, HLR, Ebisu, DASH, ACT-R, GRU, LSTM, RWKV and others) on anonymised Anki review logs with time-based splits.
- **Good at:** Lets anyone submit a new scheduler and compare it fairly.
- **Weak at:** Heavy to run in full; data is Anki-user specific.
- **What people say:** Users describe the benchmark as an open, actively researched comparison of schedulers, including FSRS, Ebisu and neural models. Discussion says FSRS still has room to improve, with requests to add gradient-boosted trees and a neural-network scheduler.
- **Links:** [Hugging Face](https://huggingface.co/open-spaced-repetition) · [Repo](https://github.com/open-spaced-repetition/srs-benchmark)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46862816) · [2](https://news.ycombinator.com/item?id=44022417) · [3](https://github.com/open-spaced-repetition/srs-benchmark/issues/28) · [4](https://github.com/open-spaced-repetition/srs-benchmark/issues/88)
- **Popularity:** 309 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44794040) · [2](https://news.ycombinator.com/item?id=42999421)

### ts-fsrs

**library** · by open-spaced-repetition · needs about 50 MB of memory (estimate) · runs on cpu, browser, phone · licence: MIT · released 2023-03 · active

- **What it does:** TypeScript FSRS scheduler (versions 3 to 7, default FSRS-7) plus a Rust-backed optimizer package for Node, browsers and Cloudflare Workers.
- **Good at:** Web and mobile flashcard apps; the most widely used scheduler among apps in awesome-fsrs.
- **Weak at:** Version 6 requires Node 24 or later.
- **What people say:** Users find the TypeScript package's API docs well organised, but say the exported types need short plain-language explanations. One reader had to browse several repositories to work out what the exports do.
- **Links:** [Repo](https://github.com/open-spaced-repetition/ts-fsrs)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42912200) · [2](https://news.ycombinator.com/item?id=42911918)
- **Popularity:** 899 GitHub stars · licence on record: MIT

### Half-life regression (HLR)

**classical-method** · by Duolingo · a small feature-weight vector params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2016 · stale

- **What it does:** Duolingo's model that estimates the half-life of an item in memory from practice history and word features; the repo has Python code and about 13 million learning traces.
- **Good at:** A reproducible, data-backed historical baseline.
- **Weak at:** Research release with very few commits; superseded in practice by FSRS-style models.
- **Research note (no link, unverified):** Kept as a comparison baseline in the open spaced-repetition benchmark.
- **Links:** [Repo](https://github.com/duolingo/halflife-regression)
- **Popularity:** 589 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/duolingo/halflife-regression/issues/8) · [2](https://github.com/duolingo/halflife-regression/issues/7)

## Where to watch

- open-spaced-repetition organisation (GitHub and Hugging Face)
- awesome-fsrs list
- r/Anki for FSRS settings discussions
- EDM (Educational Data Mining) conference papers on knowledge tracing
