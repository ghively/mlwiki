# Logic programming and Datalog (SWI-Prolog, Scryer, clingo, Souffle, ProbLog)

*Family: [Time series, tabular & classic ML](README.md) · 9 entries · maturity: mature · researched 2026-12-02*

Rule-based engines that derive answers from facts and logical rules, by backtracking search (Prolog), bottom-up evaluation (Datalog), or answer-set solving (clingo).

**Uses:** rule engines and expert systems; static program analysis; configuration and puzzle solving; knowledge-graph reasoning; pairing with an LLM so a symbolic engine checks the logic

## State of play

SWI-Prolog is the default Prolog for most people, with a very large package set and an active Discourse forum (11.1.1 was announced recently). Scryer and Trealla are smaller, standards-focused newer Prologs written in Rust and C. For constraint-style problems solved declaratively, clingo (answer set programming) is the standard free tool, while Souffle compiles Datalog to parallel C++ and is the workhorse for program analysis. ProbLog adds probabilities to logic programs, and Scallop and Nemo are newer Datalog engines (neurosymbolic and Rust in-memory rule engine). Everything here runs on a CPU in well under 1 GB; the recent interest is in pairing small LLMs with these engines as a checker. An open problem is making grounding and optimisation predictable for newcomers.

## What's still missing

No open, widely used model that reliably translates natural-language problems into correct Prolog or ASP programs was found; the logic engines themselves are mature.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [clingo](#clingo) | library | 0.2 GB | ≤16 GB | cpu | MIT | active |
| [Nemo](#nemo) | library | 0.5 GB | ≤16 GB | cpu, browser | Apache-2.0 OR MIT | active |
| [ProbLog](#problog) | library | 0.3 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [Scallop](#scallop) | library | 1 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [Scryer Prolog](#scryer-prolog) | library | 0.1 GB | ≤16 GB | cpu, browser | BSD-3-Clause | active |
| [Souffle](#souffle) | library | 0.5 GB | ≤16 GB | cpu | UPL-1.0 | active |
| [SWI-Prolog](#swi-prolog) | library | 0.1 GB | ≤16 GB | cpu, browser | BSD-2-Clause | active |
| [Tau Prolog](#tau-prolog) | library | 50 MB | ≤16 GB | browser, cpu | BSD-3-Clause | maintained |
| [Trealla Prolog](#trealla-prolog) | library | 50 MB | ≤16 GB | cpu, browser, mcu | MIT | maintained |

## Entries

### clingo

**library** · by Potassco · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · active

- **What it does:** A grounder and solver for answer set programming: you describe a combinatorial problem declaratively and it enumerates or optimises answer sets. Has Python bindings.
- **Good at:** Scheduling, configuration, planning and puzzle problems with a short declarative description.
- **Weak at:** Grounding can blow up memory on large instances; modelling style takes practice.
- **What people say:** The discussion board is small and focused on the Python API and add-on libraries (a Python-like rule notation, cloning the Control object).
- **Links:** [Repo](https://github.com/potassco/clingo)
- **Discussion:** [1](https://github.com/potassco/clingo/discussions)
- **Popularity:** 869 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=8611171)

### Nemo

**library** · by TU Dresden Knowledge-Based Systems group · needs about 0.5 GB of memory (estimate) · runs on cpu, browser · licence: Apache-2.0 OR MIT · released unknown · active

- **What it does:** A Rust Datalog-based rule engine for in-memory analytic data processing with stratified negation, aggregates and existential rules, reading CSV and RDF formats and SPARQL endpoints. Also a browser web app.
- **Good at:** Rule-based reasoning over RDF and tabular data with existential rules.
- **Weak at:** The project says it is in heavy development, so releases may be unstable.
- **Research note (no link, unverified):** The README warns it is still in heavy development.
- **Links:** [Repo](https://github.com/knowsys/nemo)
- **Popularity:** 319 GitHub stars · licence on record: Apache-2.0

### ProbLog

**library** · by KU Leuven DTAI · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2015 · maintained

- **What it does:** A Python probabilistic logic programming system: logic programs where facts carry probabilities, with marginal inference given evidence and learning from interpretations, via weighted model counting.
- **Good at:** Mixing rules with uncertainty in small to medium relational models.
- **Weak at:** Exact inference scales poorly with program size; the code base shows little recent activity.
- **What people say:** Users ask how to write a constraint that exactly one element of a list is true in ProbLog or Prolog. One thread asks why a path probability computed by ProbLog differs from a hand calculation on a small probabilistic graph.
- **Links:** [Repo](https://github.com/ML-KULeuven/problog)
- **Discussion:** [1](https://stackoverflow.com/questions/36012947) · [2](https://stackoverflow.com/questions/53598659)
- **Popularity:** 433 GitHub stars · licence on record: Apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “The engine tackles several tasks such as computing the marginals given evidence and learning from (partial) interpretations.” [source](https://github.com/ML-KULeuven/problog)
- **Discussions that name it:** [1](https://github.com/ML-KULeuven/problog/issues/65) · [2](https://github.com/ML-KULeuven/problog/issues/23) · [3](https://github.com/ML-KULeuven/problog/issues/78) · [4](https://github.com/ML-KULeuven/problog/issues/113)

### Scallop

**library** · by Scallop team · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023 · maintained

- **What it does:** A Datalog-based language for neurosymbolic programming: logical rules combined with probabilistic or differentiable facts, usable standalone or inside PyTorch training through scallopy.
- **Good at:** Training neural perception models together with logical rules, for example counting objects by category.
- **Weak at:** Building needs Rust nightly and the project is small (a few dozen commits shown on the repo page).
- **What people say:** One commenter places it in the Dyna lineage of weighted logic programming, but as a variant built for differentiable neurosymbolic learning and end-to-end training with neural networks, whereas Dyna is a more general framework.
- **Links:** [Repo](https://github.com/scallop-lang/scallop)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44930671)
- **Popularity:** 528 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Scallop is a language based on DataLog that supports differentiable logical and relational reasoning.” [source](https://github.com/scallop-lang/scallop)
- **Discussions that name it:** [1](https://github.com/scallop-lang/scallop/issues/38) · [2](https://github.com/scallop-lang/scallop/issues/8)

### Scryer Prolog

**library** · by community (Mark Thom and contributors) · needs about 0.1 GB of memory (estimate) · runs on cpu, browser · licence: BSD-3-Clause · released 2019 · active

- **What it does:** An ISO-conformance-focused Prolog written mostly in Rust. Includes attributed variables, dif/2, CLP(B), CLP(Z), tabling, DCGs and an HTTP, JSON and crypto library set; basic WebAssembly build.
- **Good at:** Clean standards-based semantics and modern libraries; easy to install as a single binary.
- **Weak at:** Younger and smaller ecosystem than SWI-Prolog, and a large open-issue backlog.
- **Research note (no link, unverified):** The README states the aim of being to ISO Prolog what GHC is to Haskell; project holds yearly community meetups.
- **Links:** [Repo](https://github.com/mthom/scryer-prolog)
- **Popularity:** 2,481 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49188322) · [2](https://github.com/mthom/scryer-prolog/pull/1880) · [3](https://github.com/mthom/scryer-prolog/pull/2465)

### Souffle

**library** · by Souffle community · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: UPL-1.0 · released unknown · active

- **What it does:** A Datalog variant for building program analyses. It translates Datalog into parallel C++ (or interprets it), with records, ADTs, aggregates, user functors, provenance and profiling tools.
- **Good at:** Large static analyses and graph-style recursive queries where speed matters; SQLite and CSV input and output.
- **Weak at:** The issue tracker shows rough edges around provenance and algebraic data types, and optimiser surprises such as magic-set transformations hurting some programs.
- **What people say:** Open issues cluster around provenance explanations, ADT and record handling, performance of query rewriting, and sporadic ARM crashes.
- **Links:** [Repo](https://github.com/souffle-lang/souffle)
- **Discussion:** [1](https://github.com/souffle-lang/souffle/issues)
- **Popularity:** 1,200 GitHub stars · licence on record: UPL-1.0
- **Discussions that name it:** [1](https://github.com/souffle-lang/souffle/pull/1133) · [2](https://github.com/souffle-lang/souffle/pull/1115) · [3](https://github.com/souffle-lang/souffle/pull/1440)

### SWI-Prolog

**library** · by community (Jan Wielemaker and contributors) · needs about 0.1 GB of memory (estimate) · runs on cpu, browser · licence: BSD-2-Clause · released 1987 · active

- **What it does:** The most widely used open Prolog, implemented in C and Prolog, with threads, modules, constraint libraries, a native GUI toolkit and a WebAssembly build. Also available online through SWISH.
- **Good at:** Breadth of libraries, documentation and community; easy to embed and to call from other languages.
- **Weak at:** Not the fastest Prolog, and some behaviours are SWI-specific rather than strictly ISO. Recent forum threads mention a performance regression in clpq/clpfd/freeze and ask how much tabling can be improved.
- **What people say:** The forum shows steady day-to-day use (Advent of Code, DCG grammars, web UIs) and active maintenance, with performance questions about constraint libraries and tabling.
- **Links:** [Repo](https://github.com/swi-prolog/swipl-devel)
- **Discussion:** [1](https://swi-prolog.discourse.group/) · [2](https://swi-prolog.discourse.group/t/performance-regression-related-to-clpq-clpfd-freeze/9951) · [3](https://swi-prolog.discourse.group/t/how-much-can-tabling-be-improved/9927)
- **Popularity:** 1,323 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9280640) · [2](https://news.ycombinator.com/item?id=9275314)

### Tau Prolog

**library** · by community · needs about 50 MB of memory (estimate) · runs on browser, cpu · licence: BSD-3-Clause · released unknown · maintained

- **What it does:** An ISO-following Prolog interpreter written entirely in JavaScript, running in the browser or in Node.js with asynchronous predicates and DOM access.
- **Good at:** Dropping logic rules into a web page without a server.
- **Weak at:** Slower than native Prologs and a smaller library set.
- **Research note (no link, unverified):** The repository has a few hundred stars and is used for browser-embedded logic.
- **Links:** [Repo](https://github.com/tau-prolog/tau-prolog)
- **Popularity:** 648 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “Tau Prolog is a client-side Prolog interpreter fully implemented in JavaScript, whose development has been directed by the ISO Prolog Standard.” [source](https://github.com/tau-prolog/tau-prolog)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45915610) · [2](https://news.ycombinator.com/item?id=43697017) · [3](https://news.ycombinator.com/item?id=42583237) · [4](https://github.com/tau-prolog/tau-prolog/issues/142) · [5](https://github.com/tau-prolog/tau-prolog/issues/326)

### Trealla Prolog

**library** · by community · needs about 50 MB of memory (estimate) · runs on cpu, browser, mcu · licence: MIT · released unknown · maintained

- **What it does:** A compact ISO Prolog interpreter in plain C that runs on Linux, macOS, Windows, BSDs and even some bare-metal boards, with WebAssembly support, SQLite, tabling and CLP(B)/CLP(Z).
- **Good at:** Very small footprint and easy embedding, including in browsers and small devices.
- **Weak at:** The maintainers describe it as feature-complete as planned, so new features are limited to bug fixes and increments.
- **Research note (no link, unverified):** Described by its own README as feature-complete.
- **Links:** [Repo](https://github.com/trealla-prolog/trealla)
- **Popularity:** 393 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40998667) · [2](https://news.ycombinator.com/item?id=40996001) · [3](https://github.com/trealla-prolog/trealla-prolog/issues/134) · [4](https://github.com/trealla-prolog/trealla-prolog/issues/1048)

## Where to watch

- swi-prolog.discourse.group
- github.com/potassco
- github.com/souffle-lang
- github.com/mthom/scryer-prolog
- r/prolog
