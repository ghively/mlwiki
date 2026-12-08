# Prose linting and style checking (Vale, proselint, write-good)

*Family: [Documents & text](README.md) · 10 entries · maturity: mature · researched 2026-12-02*

Scans written text against rules for style, clarity, banned terms and common errors and reports the offending spans, like a code linter for prose.

**Uses:** Enforce a documentation style guide in CI; Catch weasel words, passive voice, cliches and inconsiderate wording while drafting; Offline grammar checking in editors without sending text to a service; Terminology consistency across many authors

## State of play

This is overwhelmingly rule-based, not neural. Vale is the standard for documentation teams: it parses Markdown, AsciiDoc, reStructuredText and HTML, skips code, and loads style packages such as Microsoft, Google and Red Hat. proselint and write-good are older fixed-rule English linters (write-good is largely dormant), alex targets insensitive wording, and textlint is the JavaScript plugin framework. For grammar rather than style, LanguageTool (self-hosted Java, 25+ languages) and the newer Rust tool Harper (English only, very fast, runs in the browser via WebAssembly) are the offline options. Self-hosted LanguageTool has no AI rules; those are cloud-only. Practitioners value determinism and privacy, and complain about noisy CI comments, rigid rules and setup effort.

## What's still missing

No maintained open LLM-based style or grammar checker with rules you control; Hacker News commenters explicitly ask for one, especially for multilingual use. Harper covers English only, and LanguageTool's AI rules are cloud-only.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [alex](#alex) | classical-method | 50 MB | ≤16 GB | cpu, browser | MIT | maintained |
| [Harper](#harper) | classical-method | 0.3 GB | ≤16 GB | cpu, browser | Apache-2.0 | active |
| [LanguageTool (self-hosted)](#languagetool-self-hosted) | classical-method | 2 GB | ≤16 GB | cpu | LGPL-2.1 | active |
| [LTeX+](#ltex) | classical-method | 1 GB | ≤16 GB | cpu | MPL-2.0 | active |
| [proselint](#proselint) | classical-method | 0.1 GB | ≤16 GB | cpu | BSD-3-Clause | maintained |
| [textlint](#textlint) | classical-method | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [Vale](#vale) | classical-method | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [Vale style packages (Microsoft, Google, Red Hat and others)](#vale-style-packages-microsoft-google-red-hat-and-others) | classical-method | 0.1 GB | ≤16 GB | cpu | MIT (Microsoft and Google style repos) | active |
| [RedPen](#redpen) | classical-method | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | stale |
| [write-good](#write-good) | classical-method | 50 MB | ≤16 GB | cpu, browser | MIT | stale |

## Entries

### alex

**classical-method** · by community (Titus Wormer / unified collective) · needs about 50 MB of memory (estimate) · runs on cpu, browser · licence: MIT · released 2015-08 · maintained

- **What it does:** Flags insensitive, inconsiderate or unequal wording: gendered job titles, ableist language, condescending words, intolerant terms and profanity, using the retext-equality and retext-profanities rule sets.
- **Good at:** Inclusive-language checks in Markdown, MDX and HTML with simple config.
- **Weak at:** Assumes good intent so it can flag harmless uses; the FAQ says it is not very smart and human editing is still needed.
- **What people say:** A GitHub issue asks for internationalisation, since Alex currently supports only English and its retext-profanities and retext-equality rule sets could be extended to other Latin-script languages.
- **Links:** [Repo](https://github.com/get-alex/alex)
- **Discussion:** [1](https://github.com/get-alex/alex/issues/202)
- **Popularity:** 5,111 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/get-alex/alex/issues/212)

### Harper

**classical-method** · by Automattic and community · needs about 0.3 GB of memory (estimate) · runs on cpu, browser · licence: Apache-2.0 · released 2023-10 · active

- **What it does:** Offline English grammar and spell checker in Rust with a language server (harper-ls), editor plugins for VS Code, Neovim, Helix, Emacs, Zed and Obsidian, and a WebAssembly build (harper.js). It is rule-based, not an LLM.
- **Good at:** Millisecond checks, easy embedding, private by design; popular with developers for comments and Markdown.
- **Weak at:** English only; commenters report it missing obvious errors and Neovim LSP memory over 1 GB; the maintainers have been trimming a duplicated dictionary copy; no desktop app.
- **What people say:** Hacker News readers like that it is local and LLM-free and call it the closest Grammarly alternative they found, but several testers say it does not flag basic errors and a user reported a large Neovim memory footprint.
- **Links:** [Repo](https://github.com/Automattic/harper) · [Home](https://writewithharper.com)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44331362) · [2](https://github.com/Automattic/harper/discussions/2155) · [3](https://github.com/Automattic/harper/discussions)
- **Popularity:** 18,134 GitHub stars · licence on record: Apache-2.0

### LanguageTool (self-hosted)

**classical-method** · by LanguageTool community and company · needs about 2 GB of memory (estimate) · runs on cpu · licence: LGPL-2.1 · released 2013-08 · active

- **What it does:** Java grammar and style checker with rules for 25+ languages and an HTTP server you can run yourself. Optional n-gram data and a fastText language-ID model improve checks.
- **Good at:** Multilingual grammar checking that stays local; large community rule base.
- **Weak at:** Heavy compared to Harper (Harper's author cites gigabytes of RAM and a very large n-gram dataset); the AI-based rules exist only in the paid cloud service; false-positive reports are common per language.
- **What people say:** On Hacker News one commenter runs it in Docker as a Grammarly replacement while another says it really is not one; the issue tracker is dominated by per-language false positives.
- **Links:** [Repo](https://github.com/languagetool-org/languagetool) · [Home](https://dev.languagetool.org/http-server)
- **Discussion:** [1](https://github.com/languagetool-org/languagetool/issues) · [2](https://news.ycombinator.com/item?id=44331362)
- **Popularity:** 15,322 GitHub stars · licence on record: LGPL-2.1
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9715472) · [2](https://github.com/languagetool-org/languagetool/issues/8012) · [3](https://github.com/languagetool-org/languagetool/issues/6942)

### LTeX+

**classical-method** · by community · needs about 1 GB of memory (estimate) · runs on cpu · licence: MPL-2.0 · released 2024-08 · active

- **What it does:** Language server that checks LaTeX, Markdown, BibTeX, Typst and Org documents with an embedded LanguageTool, offline, with user dictionaries and quick fixes. Fork of the now-archived ltex-ls.
- **Good at:** Grammar checking inside LaTeX and Markdown editors with no Java install.
- **Weak at:** Inherits LanguageTool limits; checks only what LanguageTool rules cover.
- **What people say:** Recommended as part of the likely default local LaTeX setup in VS Code, alongside LaTeX Workshop, and one user calls it a real game changer and asks for Typst support.
- **Links:** [Repo](https://github.com/ltex-plus/ltex-ls-plus)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43894989) · [2](https://github.com/ltex-plus/ltex-ls-plus/issues/39)
- **Popularity:** 264 GitHub stars · licence on record: MPL-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “LT E X+ LS (LT E X+ Language Server) implements a language server according to the Language Server Protocol (LSP) and provides grammar and spelling errors in markup documents (L A T E X, Markdown, etc.).” [source](https://github.com/ltex-plus/ltex-ls-plus)
- **Discussions that name it:** [1](https://github.com/ltex-plus/ltex-ls-plus/issues/157) · [2](https://github.com/ltex-plus/ltex-ls-plus/issues/141) · [3](https://github.com/ltex-plus/ltex-ls-plus/issues/56) · [4](https://github.com/ltex-plus/ltex-ls-plus/pull/154)

### proselint

**classical-method** · by community (Amperser) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2015-01 · maintained

- **What it does:** Python linter for English prose with about 70 checks (cliches, hedging, weasel words, typography, spelling) drawn from writers such as Strunk and White, Orwell and Garner. JSON output carries spans and suggested replacements.
- **Good at:** Quick drop-in check with per-file configuration; packaged in distros and pre-commit.
- **Weak at:** English only; many editor plugins are archived; the issue tracker shows rework of config and check evaluation rather than new checks.
- **What people say:** A Hacker News commenter on the Vale thread noted proselint does not ignore code blocks, which Vale handles out of the box.
- **Links:** [Repo](https://github.com/amperser/proselint)
- **Discussion:** [1](https://github.com/amperser/proselint/issues) · [2](https://news.ycombinator.com/item?id=37371426)
- **Popularity:** 4,605 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “We devised a simple solution: proselint, a linter for English prose.” [source](https://github.com/amperser/proselint)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44435488) · [2](https://news.ycombinator.com/item?id=37372512)

### textlint

**classical-method** · by community (azu) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2014-12 · active

- **What it does:** Pluggable linter for natural language, modelled on ESLint. It ships no rules; you install npm rule packages (over 100 exist) and format plugins for Markdown, HTML, AsciiDoc, Org and more, with some auto-fix.
- **Good at:** Large rule ecosystem, strong Japanese and other non-English communities, fixable rules.
- **Weak at:** Needs Node 22.12 or newer and manual assembly of rules; the README does not list supported human languages.
- **What people say:** Called an invaluable natural-language linter alongside Vale and LanguageTool, and one user found it works really well for offline writing in emacs or vim with a LaTeX and Makefile workflow.
- **Links:** [Repo](https://github.com/textlint/textlint)
- **Discussion:** [1](https://news.ycombinator.com/item?id=33807080) · [2](https://news.ycombinator.com/item?id=11823492)
- **Popularity:** 3,222 GitHub stars · licence on record: MIT

### Vale

**classical-method** · by community (Joseph Kato) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2017-02 · active

- **What it does:** Markup-aware prose linter written in Go. You choose or write YAML rule styles; it ships no opinions itself. Works offline from a single binary and plugs into editors, CI and pre-commit.
- **Good at:** Documentation-as-code teams: terminology rules, custom vocabularies, per-element rules (headings, tables) and ignoring code spans.
- **Weak at:** Built-in rules cover little beyond spelling, so you must pick a style package; initial setup is heavy; mostly a one-maintainer project.
- **What people say:** A large Hacker News thread praises easy custom rules, CI use for multi-author docs and LSP support, but also calls setup a big lift, finds the docs hard to navigate, and warns that hundreds of automated style comments on a PR are demoralising.
- **Links:** [Repo](https://github.com/vale-cli/vale) · [Home](https://vale.sh)
- **Discussion:** [1](https://news.ycombinator.com/item?id=37371426) · [2](https://github.com/vale-cli/vale/issues)
- **Popularity:** 6,470 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/vale-cli/vale/issues/10) · [2](https://github.com/vale-cli/vale/issues/778)

### Vale style packages (Microsoft, Google, Red Hat and others)

**classical-method** · by community and vendors · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT (Microsoft and Google style repos) · released 2019 · active

- **What it does:** Ready-made rule sets that encode published style guides, installed with vale sync. They are the usual way to get a useful Vale setup.
- **Good at:** A working style check in one config line.
- **Weak at:** Rules reflect corporate documentation voice and can force awkward phrasing; readability rules are abstract.
- **What people say:** Hacker News commenters say many styles have too corporate rules and that readability-index suggestions are hard to act on; write-good also exists as a Vale style.
- **Links:** [Repo](https://github.com/vale-cli/packages)
- **Discussion:** [1](https://news.ycombinator.com/item?id=37371426)
- **Popularity:** 128 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=37372252) · [2](https://github.com/vale-cli/packages/issues/11)

### RedPen

**classical-method** · by community (redpen-cc) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2013-10 · stale

- **What it does:** Java proofreading tool for technical documents with configurable validators, used for style rules such as ASD-STE100 checks.
- **Good at:** Technical-writing validators outside the Vale ecosystem.
- **Weak at:** No commits since mid-2022.
- **What people say:** One Hacker News commenter prefers LanguageTool and RedPen for ASD-STE100 checking.
- **Links:** [Repo](https://github.com/redpen-cc/redpen)
- **Discussion:** [1](https://news.ycombinator.com/item?id=37371426)
- **Popularity:** 605 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/redpen-cc/redpen/pull/794) · [2](https://github.com/redpen-cc/redpen/pull/632) · [3](https://github.com/redpen-cc/redpen/pull/782) · [4](https://github.com/redpen-cc/redpen/pull/601) · [5](https://news.ycombinator.com/item?id=9659604)

### write-good

**classical-method** · by community (Brian Ford) · needs about 50 MB of memory (estimate) · runs on cpu, browser · licence: MIT · released 2014-04 · stale

- **What it does:** Naive npm linter for English prose that flags passive voice, weasel words, weakening adverbs, wordy phrases, cliches and repeated words. It does not check grammar.
- **Good at:** The simplest possible start; custom check lists allow other languages.
- **Weak at:** Heuristic and sometimes wrong by design; last real activity was early 2025.
- **What people say:** One Hacker News commenter names it a favourite; another points out Vale ships a write-good style, which is how many people now use it.
- **Links:** [Repo](https://github.com/btford/write-good)
- **Discussion:** [1](https://news.ycombinator.com/item?id=37371426)
- **Popularity:** 5,111 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/btford/write-good/pull/65) · [2](https://github.com/btford/write-good/issues/64)

## Where to watch

- vale.sh and github.com/vale-cli
- github.com/Automattic/harper
- github.com/languagetool-org/languagetool
- github.com/textlint/textlint
- Hacker News threads on prose linters
