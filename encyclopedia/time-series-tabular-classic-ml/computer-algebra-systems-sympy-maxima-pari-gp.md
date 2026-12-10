# Computer algebra systems (SymPy, Maxima, PARI/GP)

*Family: [Time series, tabular & classic ML](README.md) · 10 entries · maturity: mature · researched 2026-12-02*

Software that manipulates mathematical expressions exactly, doing symbolic algebra, calculus, equation solving, number theory and polynomial work instead of floating-point approximation.

**Uses:** symbolic derivatives and integrals; solving equations and ODEs exactly; number theory and elliptic curve computation; polynomial and Groebner-basis work; code generation from formulas; a symbolic tool for an LLM agent

## State of play

SymPy is the default for Python users (pure Python, BSD), Maxima is the old Macsyma lineage with wxMaxima notebooks, PARI/GP is the fast number-theory specialist (PARI 2.19.1 was announced in November 2026) and SageMath bundles many of them behind one Python interface but needs a large install. SymEngine is a fast C++ core that SymPy and Sage can use. Specialist systems such as GAP (group theory), Singular (polynomials and algebraic geometry) and FriCAS (Axiom lineage) cover narrower areas. Mathics3 offers a Wolfram-language-like kernel with an MCP server for AI agents, and Symbolica is a high-performance Rust/Python library whose licence terms should be checked. All run on CPU in well under 16 GB; the open weakness is speed and capability gaps (for example PDE solving) in SymPy.

## What's still missing

No open CAS matches commercial systems on hard symbolic integration and PDEs; SymPy remains the pragmatic choice for agent tool use but is slow on large problems.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [FriCAS](#fricas) | tool-app | 0.5 GB | ≤16 GB | cpu | BSD-3-Clause | maintained |
| [GAP](#gap) | tool-app | 0.5 GB | ≤16 GB | cpu | GPL-2.0-or-later | active |
| [Mathics3](#mathics3) | tool-app | 0.3 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [Maxima](#maxima) | tool-app | 0.2 GB | ≤16 GB | cpu, browser | GPL | active |
| [PARI/GP](#parigp) | library | 0.2 GB | ≤16 GB | cpu, browser, phone | GPL-2.0-or-later | active |
| [SageMath](#sagemath) | tool-app | 4 GB | ≤16 GB | cpu | GPL-2.0-or-later | active |
| [Singular](#singular) | tool-app | 0.5 GB | ≤16 GB | cpu | GPL (v2/v3) | active |
| [Symbolica](#symbolica) | library | 0.2 GB | ≤16 GB | cpu, browser | source-available with its own licence; the repo page does not state terms, see symbolica.io | active |
| [SymEngine](#symengine) | library | 0.1 GB | ≤16 GB | cpu, browser | MIT | active |
| [SymPy](#sympy) | library | 0.1 GB | ≤16 GB | cpu, browser | BSD-3-Clause | active |

## Entries

### FriCAS

**tool-app** · by community · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2007 · maintained

- **What it does:** A general-purpose computer algebra system forked from Axiom in 2007, with a typed algebra library in the Spad language and strong symbolic integration (Risch algorithm).
- **Good at:** Closed-form symbolic integration and a large, typed algebra library.
- **Weak at:** Unusual language and small community.
- **What people say:** One commenter, citing a symbolic integration test corpus, reports that FriCAS fails far more integrals than the systems it was compared with. Another mentions it as a good open example of a Common Lisp-based maths system, alongside Maxima.
- **Links:** [Repo](https://github.com/FriCAS/FriCAS)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48566449) · [2](https://news.ycombinator.com/item?id=49212594)
- **Popularity:** 400 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “FriCAS_ is a general purpose computer algebra system (CAS).” [source](https://github.com/FriCAS/FriCAS)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=6776712) · [2](https://github.com/fricas/fricas/issues/221)

### GAP

**tool-app** · by GAP Group · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: GPL-2.0-or-later · released unknown · active

- **What it does:** A computer algebra system for discrete mathematics with a focus on computational group theory, with a programming language and large data libraries of algebraic objects.
- **Good at:** Groups, representations, rings and combinatorial structures.
- **Weak at:** Specialised; not a general-purpose calculus system.
- **What people say:** One commenter who works with GAP reports running it as a CPU-heavy application on a laptop and hopes to drop the Windows build in favour of requiring bash. Another describes GAP as one of the prominent systems in its field, alongside PARI/GP for number theory.
- **Links:** [Repo](https://github.com/gap-system/gap)
- **Discussion:** [1](https://news.ycombinator.com/item?id=12067246) · [2](https://news.ycombinator.com/item?id=13333395)
- **Popularity:** 1,027 GitHub stars · licence on record: GPL-2.0

### Mathics3

**tool-app** · by community · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released unknown · active

- **What it does:** An open Mathematica-style kernel in Python that implements many Wolfram Language built-ins, with a command-line REPL and a Model Context Protocol server for AI agents.
- **Good at:** Running Wolfram-style notebooks and expressions without a Wolfram licence.
- **Weak at:** Compatibility with the full Wolfram Language is partial; completeness is not stated on the repo page.
- **What people say:** Commenters call it a rough but usable self-hosted Mathematica alternative, with a Django front-end. Another says that getting it running in browser notebooks such as Pyodide and marimo is still a little new and wobbly.
- **Links:** [Repo](https://github.com/Mathics3/mathics-core)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42853936) · [2](https://news.ycombinator.com/item?id=42909100)
- **Popularity:** 1,236 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=38990349)

### Maxima

**tool-app** · by community · needs about 0.2 GB of memory (estimate) · runs on cpu, browser · licence: GPL · released 1998 · active

- **What it does:** A computer algebra system descended from MIT's Macsyma: differentiation, integration, Taylor series, Laplace transforms, ODEs, linear systems, polynomials and 2D/3D plots, with wxMaxima notebook front-ends.
- **Good at:** Free general-purpose symbolic work with a long history and an interactive terminal and notebook interface.
- **Weak at:** Older Lisp-based design and syntax; less friendly to scripting from modern languages than SymPy.
- **Research note (no link, unverified):** Its home page notes it is the only public system from the original Macsyma effort that still has an active user community.
- **Links:** [Home](https://maxima.sourceforge.io/)

### PARI/GP

**library** · by PARI group (University of Bordeaux) · needs about 0.2 GB of memory (estimate) · runs on cpu, browser, phone · licence: GPL-2.0-or-later · released 2026-11 · active

- **What it does:** A fast system for number theory: factoring, algebraic number fields, elliptic curves, modular forms and L-functions. It is a C library plus the gp shell and a script compiler (gp2c). Version 2.19.1 was announced in November 2026.
- **Good at:** Fast number-theoretic computation, including in the browser and on Android.
- **Weak at:** Narrow focus; not a general calculus or algebra system.
- **Research note (no link, unverified):** The home page offers a browser build and an Android port.
- **Links:** [Home](https://pari.math.u-bordeaux.fr/)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9250166) · [2](https://news.ycombinator.com/item?id=6511211) · [3](https://news.ycombinator.com/item?id=5834805)

### SageMath

**tool-app** · by community (SageMath developers) · needs about 4 GB of memory (estimate) · runs on cpu · licence: GPL-2.0-or-later · released 2005 · active

- **What it does:** An open alternative to Magma, Maple, Mathematica and MATLAB that bundles many open maths packages (including PARI, GAP and Maxima) behind a Python interface.
- **Good at:** Number theory, algebra and combinatorics in one environment with a huge function library.
- **Weak at:** Large install; a source build wants at least 10 GB of free disk and compilers.
- **Research note (no link, unverified):** The README says a source build wants 10 GB of disk and around 5 GB of RAM on WSL.
- **Links:** [Repo](https://github.com/sagemath/sage)
- **Popularity:** 2,659 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=973108)

### Singular

**tool-app** · by Singular team · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: GPL (v2/v3) · released unknown · active

- **What it does:** A computer algebra system for polynomial computations, focused on commutative and non-commutative algebra, algebraic geometry and singularity theory.
- **Good at:** Algebraic geometry and polynomial ideal work.
- **Weak at:** Specialist syntax; narrow scope.
- **What people say:** One commenter says Singular is often under-credited when Sage uses it for Gröbner bases, and calls building a system like it hard work.
- **Links:** [Repo](https://github.com/Singular/Singular)
- **Discussion:** [1](https://news.ycombinator.com/item?id=26531466)
- **Popularity:** 334 GitHub stars
- **Discussions that name it:** [1](https://github.com/Singular/Singular/issues/1017)

### Symbolica

**library** · by Symbolica · needs about 0.2 GB of memory (estimate) · runs on cpu, browser · licence: source-available with its own licence; the repo page does not state terms, see symbolica.io · released unknown · active

- **What it does:** A high-performance computer algebra library for Python and Rust for large expressions, exact polynomial arithmetic, pattern matching and optimised numerical code generation.
- **Good at:** Very large symbolic expressions in physics-style computations.
- **Weak at:** The licence is not a plain open-source one as far as the repo page shows, so commercial use needs checking.
- **Research note (no link, unverified):** The README says it is used at CERN and several European research groups.
- **Links:** [Repo](https://github.com/symbolica-dev/symbolica)
- **Popularity:** 1,017 GitHub stars
- **Discussions that name it:** [1](https://github.com/symbolica-dev/symbolica/issues/21)

### SymEngine

**library** · by community · needs about 0.1 GB of memory (estimate) · runs on cpu, browser · licence: MIT · released unknown · active

- **What it does:** A standalone fast C++ symbolic manipulation library with C wrappers and Python, Ruby, Julia and Haskell bindings; the Python wrapper integrates with SymPy and Sage.
- **Good at:** Speeding up expression building, expansion and evaluation as a SymPy back-end.
- **Weak at:** Narrower function coverage than SymPy.
- **Research note (no link, unverified):** Mailing list and Gitter chat are the community channels.
- **Links:** [Repo](https://github.com/symengine/symengine)
- **Popularity:** 1,430 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “SymEngine is a standalone fast C++ symbolic manipulation library.” [source](https://github.com/symengine/symengine)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48435034) · [2](https://news.ycombinator.com/item?id=37438419)

### SymPy

**library** · by community · needs about 0.1 GB of memory (estimate) · runs on cpu, browser · licence: BSD-3-Clause · released 2007 · active

- **What it does:** A computer algebra system written in pure Python: symbolic algebra, series, calculus, equation solving, matrices, code generation and LaTeX output.
- **Good at:** Easy installation and integration in Python; the standard tool for LLM and notebook workflows that need exact maths.
- **Weak at:** Slower than compiled systems and weaker on some hard integrals, differential equations and PDEs.
- **What people say:** Discussions cover profiling and speeding up polynomial routines and requests for PDE support in pdsolve; the repo shows several thousand open issues.
- **Links:** [Repo](https://github.com/sympy/sympy) · [Home](https://docs.sympy.org)
- **Discussion:** [1](https://github.com/sympy/sympy/discussions) · [2](https://github.com/sympy/sympy/discussions/30502)
- **Popularity:** 15,161 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9843405) · [2](https://news.ycombinator.com/item?id=973108) · [3](https://news.ycombinator.com/item?id=9274606)

## Where to watch

- github.com/sympy/sympy discussions
- maxima.sourceforge.io
- pari.math.u-bordeaux.fr
- sagemath.org
- r/math
