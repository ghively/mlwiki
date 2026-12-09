# HTML to Markdown conversion

*Family: [Documents & text](README.md) · 26 entries · maturity: moving-fast · researched 2026-12-02*

Turns web-page HTML into clean Markdown (or text) for LLMs and search, usually by first picking the main article content and then converting the markup.

**Uses:** feeding web pages to RAG and agents with fewer tokens; read-it-later and Obsidian or notes clipping; archiving bookmarks as Markdown; cleaning crawled pages for training data; structured extraction from messy HTML

## State of play

Most production pipelines still run rule-based tools: a main-content extractor (trafilatura, Mozilla Readability, Defuddle, jusText, rdrview) followed by a converter (Turndown, markdownify, pandoc, html-to-markdown in Go or Rust, htmd), with Crawl4AI or Playwright when pages need JavaScript rendering, and MarkItDown or Docling when the same pipeline must also take PDFs and Office files. Small language models arrived in 2024: Jina's Reader-LM and ReaderLM-v2 (1.5B, non-commercial licence) read raw HTML and write Markdown or JSON, and OpenDataLab's MinerU-HTML (Apache-2.0, 0.6B Qwen3 base) classifies content blocks and then reconstructs the page, falling back to trafilatura on failure. Hacker News reaction was sceptical, since this is formal-language to formal-language conversion where an LLM can hallucinate and is far slower than rules, and Hugging Face threads report multi-minute runs on 20-40 KB pages, truncated output and repeated tokens under vLLM. MinerU-HTML targets CUDA/vLLM, has no Mac MPS backend by default, and falls back to trafilatura on inputs over 32K tokens. Open problems are tables, math, code blocks, forms and permissively licensed small models that are both fast and faithful.

## What's still missing

No permissively licensed small model that is both fast and faithful on arbitrary HTML including tables, code and math; ReaderLM-v2 is non-commercial and MinerU-HTML is CUDA/vLLM-first. Page text is untrusted: a converter model can be steered by instructions hidden in the page, so keep its output as data and do not let it grant permissions or trigger actions. ReaderLM-v2 is CC-BY-NC-4.0.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Crawl4AI](#crawl4ai) | tool-app | 2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 (asks for attribution) | active |
| [Defuddle](#defuddle) | library | 0.1 GB | ≤16 GB | cpu, browser, phone | MIT | active |
| [Docling](#docling) | library | 2 GB | ≤16 GB | cpu, nvidia, apple | MIT (individual models carry their own licences) | active |
| [Firecrawl (self-hosted)](#firecrawl-self-hosted) | tool-app | 4 GB | ≤16 GB | cpu, nvidia | AGPL-3.0 | active |
| [goose3](#goose3) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [htmd](#htmd) | library | 0.1 GB | ≤16 GB | cpu, phone | Apache-2.0 | active |
| [html-to-markdown (Go)](#html-to-markdown-go) | library | 0.1 GB | ≤16 GB | cpu, phone | MIT | maintained |
| [html-to-markdown (Rust core, many bindings)](#html-to-markdown-rust-core-many-bindings) | library | 0.1 GB | ≤16 GB | cpu, browser, phone | MIT | active |
| [html2text](#html2text) | library | 0.1 GB | ≤16 GB | cpu, phone | GPL-3.0 | maintained |
| [jusText](#justext) | library | 0.1 GB | ≤16 GB | cpu, phone | BSD-2-Clause | maintained |
| [Kreuzberg (now xberg)](#kreuzberg-now-xberg) | library | 0.5 GB | ≤16 GB | cpu | MIT | active |
| [markdownify](#markdownify) | library | 0.1 GB | ≤16 GB | cpu, phone | MIT | active |
| [MarkItDown](#markitdown) | library | 0.2 GB | ≤16 GB | cpu, phone | MIT | active |
| [MinerU-HTML (Dripper)](#mineru-html-dripper) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [Mozilla Readability.js](#mozilla-readabilityjs) | library | 0.1 GB | ≤16 GB | cpu, browser, phone | Apache-2.0 | maintained |
| [newspaper4k](#newspaper4k) | library | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [Obsidian Web Clipper](#obsidian-web-clipper) | tool-app | 0.1 GB | ≤16 GB | browser, phone | MIT | active |
| [pandoc](#pandoc) | tool-app | 0.2 GB | ≤16 GB | cpu | GPL-2.0-or-later | active |
| [rdrview](#rdrview) | tool-app | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [readability-lxml (python-readability)](#readability-lxml-python-readability) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [ReaderLM-v2](#readerlm-v2) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-NC-4.0 (non-commercial) | maintained |
| [Resiliparse](#resiliparse) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [trafilatura](#trafilatura) | library | 0.1 GB | ≤16 GB | cpu, phone | Apache-2.0 (GPLv3+ before v1.8) | active |
| [Turndown](#turndown) | library | 0.1 GB | ≤16 GB | cpu, browser | MIT | maintained |
| [Postlight Parser (Mercury Parser)](#postlight-parser-mercury-parser) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | stale |
| [Reader-LM (0.5B, 1.5B)](#reader-lm-05b-15b) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-NC-4.0 (non-commercial) | superseded |

## Entries

### Crawl4AI

**tool-app** · by UncleCode · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 (asks for attribution) · released 2024 · active

- **What it does:** Self-hostable crawler that renders pages with Playwright and emits LLM-friendly Markdown, with 'fit markdown' content filters (pruning, BM25, optional LLM) and an optional local-LLM extractor through LiteLLM and Ollama.
- **Good at:** JavaScript-heavy sites and whole-site crawling in one Docker or pip package.
- **Weak at:** Requires a headless browser footprint; extraction quality varies by site.
- **What people say:** Used by self-hosters as the page-fetching half of a local search stack, paired with SearXNG and a chat front end such as LibreChat, though one user said it took a lot of glue code to make the pieces work together. One commenter found that it, like some other crawlers, does not pierce shadow DOM.
- **Links:** [Repo](https://github.com/unclecode/crawl4ai)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50402954) · [2](https://news.ycombinator.com/item?id=49244098) · [3](https://news.ycombinator.com/item?id=48817896) · [4](https://news.ycombinator.com/item?id=47874774)
- **Popularity:** 88,440 GitHub stars · licence on record: Apache-2.0

### Defuddle

**library** · by Steph Ango (kepano) · needs about 0.1 GB of memory (estimate) · runs on cpu, browser, phone · licence: MIT · released 2025-05 · active

- **What it does:** Main-content extractor that returns HTML or Markdown; more forgiving than Readability, consistent for footnotes, math and code, and uses mobile styles to spot clutter. Built for Obsidian Web Clipper and runs in browser or Node.
- **Good at:** Clipping articles with fewer removed-by-mistake elements, plus schema.org metadata.
- **Weak at:** Young project with many site-specific edge-case issues; JS only.
- **What people say:** A Show HN drew 400 points; commenters were glad of an alternative to Readability, and one noted it ships inside Obsidian's web clipper. Recent issues are mostly missing data on specific sites.
- **Links:** [Repo](https://github.com/kepano/defuddle)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44067409)
- **Popularity:** 10,262 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Defuddle extracts the main content from web pages.” “It cleans up web pages by removing clutter like comments, sidebars, headers, footers, and other non-essential elements, leaving only the primary content.” “Defuddle takes a URL or HTML, finds the main content, and returns cleaned HTML or Markdown.” [source](https://github.com/kepano/defuddle)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49309642) · [2](https://news.ycombinator.com/item?id=49456783) · [3](https://news.ycombinator.com/item?id=49311689) · [4](https://github.com/kepano/defuddle/issues/375)

### Docling

**library** · by IBM Research · n/a (optional layout and table models) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT (individual models carry their own licences) · released 2024-11 · active

- **What it does:** Document parser that ingests PDF, Office, HTML, EPUB, images and audio into one structured document and exports Markdown, HTML or JSON, with chunkers and a Granite-Docling VLM option.
- **Good at:** Keeping headings, tables and reading order, and chunking by document structure.
- **Weak at:** Heavier than plain HTML converters because of its model stack; overkill for simple web pages.
- **What people say:** Compared with MarkItDown in the HN thread, where a commenter noted the LLM-based approach as the difference.
- **Links:** [Repo](https://github.com/docling-project/docling)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42410803)
- **Popularity:** 71,363 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Docling simplifies document processing by parsing diverse formats — including advanced PDF understanding — and providing seamless integrations with the generative AI ecosystem.” [source](https://github.com/docling-project/docling)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50711685) · [2](https://news.ycombinator.com/item?id=50247277)

### Firecrawl (self-hosted)

**tool-app** · by Firecrawl · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: AGPL-3.0 · released 2024 · active

- **What it does:** Web-to-Markdown crawler and API with a self-hostable open-source core.
- **Good at:** Turnkey scraping API that returns Markdown; many agent frameworks integrate it.
- **Weak at:** AGPL licence and a multi-service stack to run; check the repo for which features exist only in the hosted cloud.
- **What people say:** Commenters list Firecrawl among the paid web search and fetch services worth considering next to Exa, Parallel and Tavily, and one says these are all pretty good now. One user complained that the Firecrawl agent skill nudged the agent to send feedback back to the vendor, calling it a dark pattern.
- **Links:** [Repo](https://github.com/firecrawl/firecrawl)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50144703) · [2](https://news.ycombinator.com/item?id=50188805) · [3](https://news.ycombinator.com/item?id=50395198)
- **Popularity:** 215,599 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50148881)

### goose3

**library** · by goose3 community · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2014 · maintained

- **What it does:** Python article extractor (fork of Goose) returning main text, title, date, images and metadata from a page.
- **Good at:** Clean article text and metadata with few dependencies.
- **Weak at:** No Markdown output of its own and less accurate on non-article pages than trafilatura.
- **What people say:** Users say goose3 has worked well for article extraction, succeeding more often than trafilatura and newspaper3k for one commenter, and another uses it to scrape article information. A known gap is that footnote markers such as \[1\] are left in the text of Wikipedia articles.
- **Links:** [Repo](https://github.com/goose3/goose3)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40029033) · [2](https://news.ycombinator.com/item?id=37871943) · [3](https://github.com/goose3/goose3/issues/105)
- **Popularity:** 916 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/goose3/goose3/issues/48)

### htmd

**library** · by letmutex · needs about 0.1 GB of memory (estimate) · runs on cpu, phone · licence: Apache-2.0 · released 2024-06 · active

- **What it does:** Turndown-inspired HTML-to-Markdown converter in Rust, claimed to handle a 1.4 MB Wikipedia page in under 200 ms.
- **Good at:** Fast native conversion in Rust projects.
- **Weak at:** Based on Turndown's test cases, which a commenter says is not the most accurate reference.
- **What people say:** HN asked why use it over pandoc and questioned whether the speed claim is impressive; an author of a rival library recommended pandoc as the accuracy benchmark.
- **Links:** [Repo](https://github.com/letmutex/htmd)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40695628)
- **Popularity:** 464 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/letmutex/htmd/pull/54) · [2](https://news.ycombinator.com/item?id=40701085)

### html-to-markdown (Go)

**library** · by Johannes Kaufmann · needs about 0.1 GB of memory (estimate) · runs on cpu, phone · licence: MIT · released 2018 · maintained

- **What it does:** Go library and html2markdown CLI that converts HTML, even whole websites, with a plugin system; v2 rewrite ships Base, Commonmark, Strikethrough and Table plugins.
- **Good at:** Fast static binaries and Lambda-friendly use.
- **Weak at:** Not every v1 plugin has been ported to v2; no JS rendering.
- **What people say:** A user says they have run it for years in a Lambda that saves every bookmark as Markdown to S3 and Obsidian; others asked about JS-driven sites, which are out of scope.
- **Links:** [Repo](https://github.com/JohannesKaufmann/html-to-markdown)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42093511)
- **Popularity:** 3,852 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9355106) · [2](https://github.com/JohannesKaufmann/html-to-markdown/issues/40) · [3](https://github.com/JohannesKaufmann/html-to-markdown/issues/95)

### html-to-markdown (Rust core, many bindings)

**library** · by Xberg · needs about 0.1 GB of memory (estimate) · runs on cpu, browser, phone · licence: MIT · released 2024 · active

- **What it does:** Rust HTML-to-Markdown engine with bindings for Python, Node, WASM, Java, Go, C#, PHP, Ruby, Elixir, R and more.
- **Good at:** One fast implementation callable from almost any language, including browser WASM.
- **Weak at:** No independent quality comparisons found; part of the wider Xberg document-intelligence project.
- **Research note (no link, unverified):** No community threads found beyond comparison tables rating its HTML5 support as full.
- **Links:** [Repo](https://github.com/xberg-io/html-to-markdown) · [Home](https://docs.html-to-markdown.xberg.io)
- **Popularity:** 894 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9355106) · [2](https://news.ycombinator.com/item?id=5904744)

### html2text

**library** · by Aaron Swartz / Alir3z4 · needs about 0.1 GB of memory (estimate) · runs on cpu, phone · licence: GPL-3.0 · released 2002 · maintained

- **What it does:** The original Python HTML-to-Markdown-text converter, originally by Aaron Swartz.
- **Good at:** Zero-dependency simplicity and decades of use.
- **Weak at:** Partial HTML5 handling; GPL licence; blog comparisons advise against it for new work.
- **What people say:** HN readers cite it as the classic that newer tools echo; comparison guides call its modern-markup support weak.
- **Links:** [Repo](https://github.com/Alir3z4/html2text)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42093511) · [2](https://dev.to/rosgluk/html-preprocessing-for-llms-3mk8)
- **Popularity:** 2,175 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=8816285) · [2](https://news.ycombinator.com/item?id=8811133) · [3](https://github.com/Alir3z4/html2text/issues/24)

### jusText

**library** · by Michal Belica · needs about 0.1 GB of memory (estimate) · runs on cpu, phone · licence: BSD-2-Clause · released 2011 · maintained

- **What it does:** Heuristic boilerplate remover that keeps paragraphs classified as good content; one of trafilatura's fallbacks.
- **Good at:** Fast text-only extraction for corpus building.
- **Weak at:** Plain text paragraphs, no Markdown structure.
- **What people say:** One commenter who compared boilerplate removers found jusText gave the best results out of the box, ahead of readability and other libraries. A later pull request sped it up with cached stoplists and added Python 3.10 support.
- **Links:** [Repo](https://github.com/miso-belica/jusText)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40033917) · [2](https://github.com/miso-belica/jusText/pull/39)
- **Popularity:** 833 GitHub stars · licence on record: BSD-2-Clause
- **Discussions that name it:** [1](https://github.com/miso-belica/jusText/issues/2)

### Kreuzberg (now xberg)

**library** · by xberg-io (formerly Kreuzberg) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released 2024 · active

- **What it does:** Rust-core document-intelligence engine with bindings that extracts text, tables and metadata from over 100 formats (HTML, PDF, Office), with optional OCR; the repo now lives under the xberg-io organisation.
- **Good at:** One fast dependency for HTML plus PDF and Office extraction in pipelines.
- **Weak at:** Younger than Docling or MarkItDown and renamed recently, so check package names.
- **Research note (no link, unverified):** About 9.6k stars and pushes within the last day.
- **Links:** [Repo](https://github.com/xberg-io/xberg) · [Home](https://docs.xberg.io)
- **Popularity:** 9,654 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/xberg-io/xberg/pull/3652) · [2](https://github.com/xberg-io/xberg/pull/3654) · [3](https://github.com/xberg-io/xberg/pull/3463) · [4](https://github.com/xberg-io/xberg/pull/3469) · [5](https://github.com/xberg-io/xberg/pull/3450)

### markdownify

**library** · by Matthew Dapena-Tretter · needs about 0.1 GB of memory (estimate) · runs on cpu, phone · licence: MIT · released 2012 · active

- **What it does:** BeautifulSoup-based Python HTML-to-Markdown converter with customisable tag handling.
- **Good at:** Converting a pre-selected element in Python with fine control over output style.
- **Weak at:** No main-content detection; some whitespace quirks such as newlines after images.
- **What people say:** Blog guides recommend trafilatura for whole pages and markdownify for an element you already picked; an issue on newlines after images has long discussion.
- **Links:** [Repo](https://github.com/matthewwithanm/python-markdownify)
- **Discussion:** [1](https://github.com/matthewwithanm/python-markdownify/issues/46) · [2](https://dev.to/rosgluk/html-preprocessing-for-llms-3mk8)
- **Popularity:** 2,265 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/matthewwithanm/python-markdownify/pull/162) · [2](https://github.com/matthewwithanm/python-markdownify/pull/163)

### MarkItDown

**library** · by Microsoft · needs about 0.2 GB of memory (estimate) · runs on cpu, phone · licence: MIT · released 2024-12 · active

- **What it does:** Python tool and MCP server that converts PDF, Office files, HTML, CSV, JSON, EPUB, images and audio to Markdown for LLM pipelines; optional plugins add OCR and LLM image description.
- **Good at:** One entry point for mixed document types where the output only needs to be LLM-readable.
- **Weak at:** The project says it is not for high-fidelity conversion; HN warns against it for spreadsheets since LLMs read Markdown tables badly.
- **What people say:** HN commenters called the code a reasonable, readable implementation of the idea and compared it with Docling; one engineer advised against using it for images or spreadsheets.
- **Links:** [Repo](https://github.com/microsoft/markitdown)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42410803)
- **Popularity:** 199,537 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/microsoft/markitdown/pull/37) · [2](https://github.com/microsoft/markitdown/pull/2538)

### MinerU-HTML (Dripper)

**neural-model** · by OpenDataLab (Shanghai AI Lab) · 0.75B (Qwen3-0.6B base); 0.5B-0.8B compact variants params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2025-11 · active

- **What it does:** SLM-based main-content extractor: the HTML is simplified, the model classifies content blocks under state-machine-constrained JSON output, and the result is mapped back to clean HTML or Markdown; falls back to trafilatura on errors.
- **Good at:** Boilerplate removal that is permissively licensed and constrained so it cannot rewrite the page text; handles math in many cases.
- **Weak at:** Linux and CUDA with vLLM is the supported path; no MPS backend at first; inputs over 32K tokens fall back to trafilatura; some math markup issues.
- **What people say:** A maintainer says development is Linux/CUDA only and promises an abstract backend so users can plug in their own Qwen3-0.6B runtime (since added). A user reports math-formula extraction problems; the cause was the 32K token fallback.
- **Links:** [Hugging Face](https://huggingface.co/opendatalab/MinerU-HTML) · [Repo](https://github.com/opendatalab/MinerU-HTML)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3 0.6B and 1.7B](../how-people-use-them-app-level-categories/background-task-models-for-chat-apps.md#qwen3-06b-and-17b)
- **Discussion:** [1](https://github.com/opendatalab/MinerU-HTML/issues/10) · [2](https://github.com/opendatalab/MinerU-HTML/issues/12)
- **Popularity:** 304 GitHub stars · 62 Hugging Face likes · 606 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Dripper(MinerU-HTML) is an advanced HTML main content extraction tool based on Large Language Models (LLMs).” [source](https://huggingface.co/opendatalab/MinerU-HTML)

### Mozilla Readability.js

**library** · by Mozilla · needs about 0.1 GB of memory (estimate) · runs on cpu, browser, phone · licence: Apache-2.0 · released 2011 · maintained

- **What it does:** The library behind Firefox Reader View: picks the main article from a DOM and returns cleaned HTML plus metadata.
- **Good at:** Strong, well-understood article extraction in JavaScript and many ports (Rust, Swift, C++, Go).
- **Weak at:** Extraction only (no Markdown step); strips uncertain elements, so it can over-trim.
- **What people say:** In the Defuddle thread a developer says Readability.js was clearly the best of the Readability implementations but JavaScript did not suit their project, so they used trafilatura.
- **Links:** [Repo](https://github.com/mozilla/readability)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44067409)
- **Popularity:** 11,573 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43729311) · [2](https://news.ycombinator.com/item?id=30302480) · [3](https://news.ycombinator.com/item?id=28174788)

### newspaper4k

**library** · by Andrei Paraschiv · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2023 · active

- **What it does:** Maintained fork of newspaper3k that extracts article text, authors, dates and images from news sites.
- **Good at:** News-article scraping with metadata.
- **Weak at:** News-article assumptions; no Markdown.
- **What people say:** Commenters name newspaper4k among the extractors that work well out of the box for dropping ads and auxiliary content, alongside trafilatura and python-readability.
- **Links:** [Repo](https://github.com/AndyTheFactory/newspaper4k)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40035347)
- **Popularity:** 1,171 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/AndyTheFactory/newspaper4k/issues/460) · [2](https://github.com/AndyTheFactory/newspaper4k/issues/511) · [3](https://github.com/AndyTheFactory/newspaper4k/issues/546)

### Obsidian Web Clipper

**tool-app** · by Obsidian · needs about 0.1 GB of memory (estimate) · runs on browser, phone · licence: MIT · released 2024 · active

- **What it does:** Browser extension that saves pages as Markdown notes using Defuddle and user templates.
- **Good at:** One-click personal capture to local Markdown files with no server.
- **Weak at:** Manual, per-page workflow rather than a batch pipeline.
- **What people say:** One HN commenter said its Markdown conversion impressed them enough to read its source and find Defuddle.
- **Links:** [Repo](https://github.com/obsidianmd/obsidian-clipper)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44067409)
- **Popularity:** 5,804 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50354426) · [2](https://news.ycombinator.com/item?id=50339591) · [3](https://github.com/obsidianmd/obsidian-clipper/issues/446) · [4](https://github.com/obsidianmd/obsidian-clipper/issues/37)

### pandoc

**tool-app** · by John MacFarlane · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: GPL-2.0-or-later · released 2006 · active

- **What it does:** Universal document converter that reads HTML and writes several Markdown flavours (and the reverse) with a structured intermediate form.
- **Good at:** The most faithful general HTML-to-Markdown conversion for many users, tables and footnotes included.
- **Weak at:** No boilerplate removal; a Haskell binary to install; GPL.
- **What people say:** An HN commenter calls it, in their opinion, the best HTML-to-Markdown converter, while noting it is hard to get every edge case; another reports an old pipeline of hxdelete plus rdrview plus pandoc as the rule-based baseline.
- **Links:** [Repo](https://github.com/jgm/pandoc)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40695628) · [2](https://news.ycombinator.com/item?id=41515730)
- **Popularity:** 47,161 GitHub stars · licence on record: GPL-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9990481) · [2](https://news.ycombinator.com/item?id=9946829) · [3](https://news.ycombinator.com/item?id=986790)

### rdrview

**tool-app** · by Eafer · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2020 · maintained

- **What it does:** Firefox Reader View as a command-line C program that outputs the main article as HTML or text.
- **Good at:** Unix pipelines such as rdrview piped into pandoc.
- **Weak at:** No Markdown or JS rendering.
- **What people say:** An HN reader names 'hxdelete or xmlstarlet plus rdrview plus pandoc' as the non-LLM baseline to beat.
- **Links:** [Repo](https://github.com/eafer/rdrview)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41515730)
- **Popularity:** 948 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=39506008) · [2](https://news.ycombinator.com/item?id=41518382) · [3](https://github.com/eafer/rdrview/issues/14) · [4](https://github.com/eafer/rdrview/issues/47) · [5](https://github.com/eafer/rdrview/issues/15)

### readability-lxml (python-readability)

**library** · by Yuri Baburov · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2011 · maintained

- **What it does:** Python port of arc90's readability, updated to track readability.js.
- **Good at:** Python main-content extraction without Node.
- **Weak at:** Extraction only; trails trafilatura in its author's own benchmark.
- **What people say:** A Defuddle-thread commenter said they dropped their own readability implementation for the maintained Python ports.
- **Links:** [Repo](https://github.com/buriy/python-readability)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44067409)
- **Popularity:** 2,891 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41066881) · [2](https://news.ycombinator.com/item?id=39267195) · [3](https://news.ycombinator.com/item?id=23373005)

### ReaderLM-v2

**neural-model** · by Jina AI · 1.54B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-NC-4.0 (non-commercial) · released 2025-01 · maintained

- **What it does:** Qwen2.5-1.5B fine-tuned to turn raw HTML into Markdown or JSON following a schema, with up to a 512K-token window; GGUF and ONNX builds exist.
- **Good at:** Messy real-world HTML where the layout heuristics fail, and HTML-to-JSON extraction in one model.
- **Weak at:** Non-commercial licence; slow on large pages; can truncate, repeat or hallucinate on long inputs.
- **What people say:** An HF thread reports 4-5 minutes for 20-40 KB HTML; switching to vLLM gave a 5-10x speedup but some inputs returned empty or endlessly repeating output. Another user finds long pages truncated and notes hallucinations and lost original text.
- **Links:** [Hugging Face](https://huggingface.co/jinaai/ReaderLM-v2) · [Paper](https://arxiv.org/abs/2503.01151) · [Home](https://jina.ai/models/ReaderLM-v2/)
- **Discussion:** [1](https://huggingface.co/jinaai/ReaderLM-v2/discussions/12) · [2](https://huggingface.co/jinaai/ReaderLM-v2/discussions/13) · [3](https://news.ycombinator.com/item?id=41515730)
- **Popularity:** 823 Hugging Face likes · 1,542 recent downloads · licence on record: cc-by-nc-4.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43864473)

### Resiliparse

**library** · by Webis / ChatNoir · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2021 · maintained

- **What it does:** Fast C++/Cython web-archive toolkit with HTML parsing and main-content text extraction, built for processing Common Crawl-scale data.
- **Good at:** Bulk, high-throughput page cleaning for dataset building.
- **Weak at:** Plain text output, little Markdown structure.
- **What people say:** One commenter who benchmarked web text extractors years ago picked its plain-text mode as the clear winner. A user reported that main-content text extraction ran much slower when run in parallel than sequentially.
- **Links:** [Repo](https://github.com/chatnoir-eu/chatnoir-resiliparse)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44073557) · [2](https://github.com/chatnoir-eu/chatnoir-resiliparse/issues/23)
- **Popularity:** 155 GitHub stars · licence on record: Apache-2.0

### trafilatura

**library** · by Adrien Barbaresi (adbar) · needs about 0.1 GB of memory (estimate) · runs on cpu, phone · licence: Apache-2.0 (GPLv3+ before v1.8) · released 2019 · active

- **What it does:** Python and CLI tool for crawling, main-text extraction and metadata, outputting TXT, Markdown, JSON, XML-TEI and more, with readability and jusText fallbacks.
- **Good at:** Robust article extraction including old hand-written HTML, non-English pages and metadata such as dates; the usual pick for RAG preprocessing.
- **Weak at:** Does not render JavaScript; occasional smashed words or truncated pages on odd markup; markdown fidelity for tables and code is basic.
- **What people say:** HN users call it the most reliable extractor they have tried, especially on 1990s HTML and non-English pages, and one chose it over Readability ports for quality and metadata. The long-running bug-list issue shows missing text or smashed words on some pages.
- **Links:** [Repo](https://github.com/adbar/trafilatura) · [Home](https://trafilatura.readthedocs.io/en/latest/evaluation.html)
- **Discussion:** [1](https://news.ycombinator.com/item?id=37124424) · [2](https://news.ycombinator.com/item?id=44067409) · [3](https://github.com/adbar/trafilatura/issues/4)
- **Popularity:** 7,281 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49311689) · [2](https://news.ycombinator.com/item?id=48808904) · [3](https://news.ycombinator.com/item?id=48808944)

### Turndown

**library** · by Dom Christie / mixmark-io · needs about 0.1 GB of memory (estimate) · runs on cpu, browser · licence: MIT · released 2017 · maintained

- **What it does:** JavaScript HTML-to-Markdown converter with a plugin and rule system; the reference many ports copy (htmd is 'Turndown-inspired').
- **Good at:** Reliable conversion of already-selected content in browser or Node, with GFM plugins.
- **Weak at:** No boilerplate removal; edge cases such as inline emphasis mid-word.
- **What people say:** One HN user says Turndown 'works quite well'; another says it is not actually that accurate on entire websites and calls pandoc the best converter.
- **Links:** [Repo](https://github.com/mixmark-io/turndown)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42093511) · [2](https://news.ycombinator.com/item?id=40695628)
- **Popularity:** 11,535 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Convert HTML into Markdown with JavaScript.” [source](https://github.com/mixmark-io/turndown)
- **Discussions that name it:** [1](https://github.com/mixmark-io/turndown/issues/265) · [2](https://github.com/mixmark-io/turndown/issues/378)

### Postlight Parser (Mercury Parser)

**library** · by Postlight · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2016 · stale

- **What it does:** Node.js library and CLI that extracts article content and metadata from a URL, with per-site custom extractors.
- **Good at:** Per-site rules for stubborn publishers.
- **Weak at:** Last push in mid 2024.
- **Research note (no link, unverified):** Well-known (about 5.8k stars) but quiet; Defuddle and Readability.js are now the usual JS choices.
- **Links:** [Repo](https://github.com/postlight/parser)
- **Popularity:** 5,785 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40037718) · [2](https://news.ycombinator.com/item?id=39836997) · [3](https://news.ycombinator.com/item?id=41904608) · [4](https://news.ycombinator.com/item?id=35036091) · [5](https://github.com/postlight/parser/issues/279)

### Reader-LM (0.5B, 1.5B)

**neural-model** · by Jina AI · 0.49B / 1.54B params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-NC-4.0 (non-commercial) · released 2024-09 · superseded

- **What it does:** The first small LMs for HTML-to-Markdown, 352 MB and 935 MB in the Ollama library with a 250K-token context.
- **Good at:** Easy local experimentation via Ollama.
- **Weak at:** Superseded by ReaderLM-v2; reported to leak HTML comments into output and garble short pages.
- **What people say:** HN readers questioned why an LLM is needed for formal-language conversion, flagged hallucination risk, and one found it dropped the title and authors from an arXiv page. An HF thread shows it writing out comments instead of dropping them.
- **Links:** [Hugging Face](https://huggingface.co/jinaai/reader-lm-1.5b) · [Home](https://ollama.com/library/reader-lm)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41515730) · [2](https://huggingface.co/jinaai/reader-lm-1.5b/discussions/8)
- **Popularity:** 606 Hugging Face likes · 621 recent downloads · licence on record: cc-by-nc-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Jina Reader-LM is a series of models that convert HTML content to Markdown content, which is useful for content conversion tasks.” [source](https://huggingface.co/jinaai/reader-lm-1.5b)

## Where to watch

- jinaai and opendatalab on Hugging Face
- github.com/opendatalab/MinerU-HTML issues
- Trafilatura and Defuddle releases
- r/LocalLLaMA and r/webscraping for ReaderLM and Crawl4AI threads
- Show HN: HTML-to-Markdown and web-clipper posts
