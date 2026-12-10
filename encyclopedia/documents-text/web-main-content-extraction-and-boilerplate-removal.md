# Web main-content extraction and boilerplate removal

*Family: [Documents & text](README.md) · 16 entries · maturity: moving-fast · researched 2026-12-02*

Takes raw HTML and returns just the main text or article, dropping navigation, ads, footers and other boilerplate, often as Markdown or JSON.

**Uses:** building web corpora and LLM training sets; RAG ingestion of web pages; read-it-later and web clippers; news and article scraping

## State of play

Heuristic extractors remain the workhorses: Trafilatura (Python, very active), Mozilla Readability.js (the Firefox Reader View engine), jusText, readability-lxml and newer arrivals like Defuddle (made for the Obsidian Web Clipper). In late 2025 and 2026 small language models entered the field: MinerU-HTML fine-tunes a sub-1B model (Qwen3 or Qwen3.5, Hunyuan) to label which HTML blocks are main content, and Jina's ReaderLM-v2 (1.5B) rewrites HTML to Markdown but under a non-commercial licence. The MinerU-HTML authors report their small model beating the heuristic extractors on their own benchmark, a claim worth testing on your own pages. Open problems are very large HTML pages (memory and speed), JavaScript-rendered pages, code blocks, tables and nested lists, and non-English or unusual sites.

## What's still missing

No independent, neutral benchmark across heuristic extractors and the new small-model extractors; the main published comparison is by one of the contenders. The scrapinghub article-extraction benchmark is archived.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Defuddle](#defuddle) | library | 50 MB | ≤16 GB | browser, cpu | MIT | active |
| [go-trafilatura and go-readability](#go-trafilatura-and-go-readability) | library | 50 MB | ≤16 GB | cpu | Apache-2.0 (go-trafilatura), MIT (go-readability) | maintained |
| [Goose3](#goose3) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [Jina Reader (open-source branch)](#jina-reader-open-source-branch) | tool-app | ? | ? | cpu | Apache-2.0 (code); the hosted r.jina.ai API is a cloud service with rate limits | active |
| [jusText](#justext) | library | 50 MB | ≤16 GB | cpu | BSD-2-Clause | maintained |
| [magic-html](#magic-html) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [MinerU-HTML](#mineru-html) | neural-model | 1.1 GB | ≤16 GB | nvidia, cpu | Apache-2.0 (code and the original model); v1.1 checkpoint licences are not shown on the Hub | active |
| [newspaper4k](#newspaper4k) | library | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [readability-lxml](#readability-lxml) | library | 50 MB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [Readability.js (Mozilla)](#readabilityjs-mozilla) | library | 50 MB | ≤16 GB | browser, cpu | Apache-2.0 | maintained |
| [ReaderLM-v2](#readerlm-v2) | neural-model | 1.1 GB | ≤16 GB | nvidia, cpu, apple | CC-BY-NC-4.0 (non-commercial) | maintained |
| [Resiliparse](#resiliparse) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Trafilatura](#trafilatura) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [BoilerPy3](#boilerpy3) | library | 50 MB | ≤16 GB | cpu | Apache-2.0 | stale |
| [Dragnet](#dragnet) | classical-method | 0.1 GB | ≤16 GB | cpu | MIT | stale |
| [reader-lm (0.5B, 1.5B)](#reader-lm-05b-15b) | neural-model | 0.5 GB | ≤16 GB | nvidia, cpu, apple | CC-BY-NC-4.0 (non-commercial) | superseded |

## Entries

### Defuddle

**library** · by Steph Ango (kepano) · needs about 50 MB of memory (estimate) · runs on browser, cpu · licence: MIT · released 2025-02 · active

- **What it does:** JavaScript library that extracts main content as cleaned HTML or Markdown, written for the Obsidian Web Clipper; more forgiving than Readability, with consistent footnote, math and code handling and schema.org metadata.
- **Good at:** Web clipping and Markdown output with fewer dropped elements; runs in browsers and Node.
- **Weak at:** Described by its author as a work in progress; issues report figures, captions and nested lists losing content, and failures on script-heavy single-page apps.
- **What people say:** Issue tracker has reports of main-content sections omitted and empty output on huge Angular pages; the author asks reporters for a URL and expected output.
- **Links:** [Repo](https://github.com/kepano/defuddle)
- **Discussion:** [1](https://github.com/kepano/defuddle/issues/283)
- **Popularity:** 10,262 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Defuddle extracts the main content from web pages.” “It cleans up web pages by removing clutter like comments, sidebars, headers, footers, and other non-essential elements, leaving only the primary content.” “Defuddle takes a URL or HTML, finds the main content, and returns cleaned HTML or Markdown.” [source](https://github.com/kepano/defuddle)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49309642) · [2](https://news.ycombinator.com/item?id=49456783) · [3](https://github.com/kepano/defuddle/issues/375)

### go-trafilatura and go-readability

**library** · by Markus Mobius; go-shiori · needs about 50 MB of memory (estimate) · runs on cpu · licence: Apache-2.0 (go-trafilatura), MIT (go-readability) · released 2021-04 · maintained

- **What it does:** Go ports of Trafilatura and Readability for single-binary deployments; the go-shiori go-readability repo is archived on GitHub.
- **Good at:** Fast static binaries with no Python.
- **Weak at:** go-readability is archived; ports lag the originals.
- **What people say:** The Go port's maintainer says its extraction is comparable to the Python version. Issues ask it to catch up with newer upstream trafilatura releases, report leftover HTML tags in extracted output, and note that the v2.0.0 tag was rejected by Go because its module path lacked the /v2 suffix.
- **Links:** [Repo](https://github.com/markusmobius/go-trafilatura)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44069666) · [2](https://github.com/markusmobius/go-trafilatura/issues/7) · [3](https://github.com/markusmobius/go-trafilatura/issues/6) · [4](https://github.com/markusmobius/go-trafilatura/issues/22)
- **Popularity:** 157 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/markusmobius/go-trafilatura/issues/1) · [2](https://github.com/markusmobius/go-trafilatura/issues/4)

### Goose3

**library** · by goose3 community · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2016-12 · maintained

- **What it does:** Python article extractor derived from the original Goose.
- **Good at:** Article text plus top image and metadata.
- **Weak at:** Ranks low in recent extraction comparisons.
- **What people say:** Users say goose3 works well for article extraction, and one found it succeeded more often than trafilatura and newspaper3k. Another uses it to scrape article information, and a feature request asks it to strip footnote markers such as \[1\] from Wikipedia articles.
- **Links:** [Repo](https://github.com/goose3/goose3)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40029033) · [2](https://news.ycombinator.com/item?id=37871943) · [3](https://github.com/goose3/goose3/issues/105)
- **Popularity:** 916 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/goose3/goose3/issues/48)

### Jina Reader (open-source branch)

**tool-app** · by Jina AI · memory need unknown · runs on cpu · licence: Apache-2.0 (code); the hosted r.jina.ai API is a cloud service with rate limits · released 2024-04 · active

- **What it does:** Service that converts a URL into LLM-friendly Markdown; the open repo is the stateless branch of the codebase behind r.jina.ai and can run locally with optional bucket caching.
- **Good at:** Quick URL-to-Markdown for agents, including search wrapper.
- **Weak at:** The convenient path is the hosted API, which is not local; the open branch strips the SaaS storage layer.
- **Research note (no link, unverified):** Very popular repository.
- **Links:** [Repo](https://github.com/jina-ai/reader)
- **Popularity:** 12,302 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47048097) · [2](https://news.ycombinator.com/item?id=45410473) · [3](https://news.ycombinator.com/item?id=45329347) · [4](https://news.ycombinator.com/item?id=45066472) · [5](https://github.com/jina-ai/reader/issues/1237)

### jusText

**library** · by Michal Belica (original by Jan Pomikalek) · needs about 50 MB of memory (estimate) · runs on cpu · licence: BSD-2-Clause · released 2013-02 · maintained

- **What it does:** Removes boilerplate (navigation, headers, footers) and keeps mainly text with full sentences; designed for building web corpora; ports exist for C++, Go, Java and JavaScript.
- **Good at:** Building linguistic corpora from web pages with sentence-level paragraph classification and language-specific stoplists.
- **Weak at:** Drops short or non-sentence content such as headings, lists and tables; in the MinerU-HTML authors' benchmark it ranks low for full-content extraction.
- **What people say:** One user found jusText gave the best out-of-the-box results when compared with readability and other boilerplate removers. A pull request sped it up with lru_cache and added Python 3.10 support.
- **Links:** [Repo](https://github.com/miso-belica/jusText) · [Home](http://nlp.fi.muni.cz/projects/justext/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40033917) · [2](https://github.com/miso-belica/jusText/pull/39)
- **Popularity:** 833 GitHub stars · licence on record: BSD-2-Clause
- **Discussions that name it:** [1](https://github.com/miso-belica/jusText/issues/2)

### magic-html

**library** · by OpenDataLab · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2024-04 · maintained

- **What it does:** Python main-content extractor for articles, forums and other page types, from the MinerU team and used in their earlier corpus work.
- **Good at:** Handles forum and QA-style pages as well as articles.
- **Weak at:** Less documented in English; superseded in the same team's work by MinerU-HTML.
- **What people say:** A user reported that GeneralExtractor raised an error on a WeChat article URL.
- **Links:** [Repo](https://github.com/opendatalab/magic-html)
- **Discussion:** [1](https://github.com/opendatalab/magic-html/issues/6)
- **Popularity:** 550 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/opendatalab/magic-html/issues/21) · [2](https://github.com/opendatalab/magic-html/issues/16) · [3](https://github.com/opendatalab/magic-html/issues/15) · [4](https://github.com/opendatalab/magic-html/issues/14)

### MinerU-HTML

**neural-model** · by OpenDataLab (Shanghai AI Lab) · 0.5B (Hunyuan) to 0.85B (Qwen3.5); earlier 0.75B Qwen3 release params · needs about 1.1 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 (code and the original model); v1.1 checkpoint licences are not shown on the Hub · released 2025-11 · active

- **What it does:** Small-language-model pipeline that simplifies HTML, asks a fine-tuned model to label which blocks are main content, then extracts it (with Trafilatura as fallback); v1.1 models use a compact output format and regex-constrained decoding so vLLM can run them.
- **Good at:** Content on messy pages where heuristics fail; good code, formula and table retention by the authors' account; also produced the AICC web corpus.
- **Weak at:** Needs a GPU for good speed; very large HTML inputs can crash small GPUs; occasionally mislabels sidebars or spam as main content; template-aware pipeline is not released.
- **What people say:** Issues include a user on 2x T4 whose runs crashed on huge HTML pages (maintainers asked for logs and noted their hosted demo uses a 24 GB card) and a CSDN report of noise leaking through that the maintainers say v1.1 resolves. The README benchmark is the authors' own.
- **Links:** [Hugging Face](https://huggingface.co/opendatalab/MinerU-HTML-v1.1-qwen3.5-0.8B-compact) · [Repo](https://github.com/opendatalab/MinerU-HTML)
- **Discussion:** [1](https://github.com/opendatalab/MinerU-HTML/issues/37) · [2](https://github.com/opendatalab/MinerU-HTML/issues/35)
- **Popularity:** 304 GitHub stars · 4 Hugging Face likes · 1,204 recent downloads · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “MinerU-HTML is an advanced HTML main content extraction tool based on Small Language Models (SLM).” [source](https://huggingface.co/opendatalab/MinerU-HTML-v1.1-qwen3.5-0.8B-compact)
- **Discussions that name it:** [1](https://github.com/opendatalab/MinerU-HTML/issues/10) · [2](https://github.com/opendatalab/MinerU-HTML/issues/18) · [3](https://github.com/opendatalab/MinerU-HTML/issues/12) · [4](https://github.com/opendatalab/MinerU-HTML/issues/7)

### newspaper4k

**library** · by Andrei Paraschiv (AndyTheFactory) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2023-10 · active

- **What it does:** Maintained fork of newspaper3k for news article crawling, extraction, and metadata parsing.
- **Good at:** News-site scraping workflows with built-in crawling and NLP helpers.
- **Weak at:** Extraction accuracy lags Trafilatura in public comparisons; news-focused.
- **What people say:** One user found newspaper4k more accurate than newspaper3k, especially for non-English languages, and another said trafilatura, newspaper4k and readability-based solutions work best out of the box for dropping ads and boilerplate. An issue asks whether the project is still maintained.
- **Links:** [Repo](https://github.com/AndyTheFactory/newspaper4k)
- **Discussion:** [1](https://news.ycombinator.com/item?id=37131934) · [2](https://news.ycombinator.com/item?id=40035347) · [3](https://github.com/AndyTheFactory/newspaper4k/issues/460)
- **Popularity:** 1,171 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/AndyTheFactory/newspaper4k/issues/546) · [2](https://github.com/AndyTheFactory/newspaper4k/issues/511)

### readability-lxml

**library** · by Yuri Baburov (buriy) · needs about 50 MB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2011-05 · maintained

- **What it does:** Python port of the original Readability algorithm using lxml, the long-time default Python article extractor.
- **Good at:** Simple article extraction with small dependencies.
- **Weak at:** Older heuristics; Trafilatura reports better averages in its own benchmarks.
- **What people say:** Used as the comparison baseline in Trafilatura's discussions.
- **Links:** [Repo](https://github.com/buriy/python-readability)
- **Discussion:** [1](https://github.com/adbar/trafilatura/issues/25)
- **Popularity:** 2,891 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41066881) · [2](https://news.ycombinator.com/item?id=23373005) · [3](https://news.ycombinator.com/item?id=23613476) · [4](https://github.com/buriy/python-readability/issues/43)

### Readability.js (Mozilla)

**library** · by Mozilla · needs about 50 MB of memory (estimate) · runs on browser, cpu · licence: Apache-2.0 · released 2015-02 · maintained

- **What it does:** Standalone JavaScript library behind Firefox Reader View that extracts an article's title, byline and main content from a DOM.
- **Good at:** Clean article extraction in the browser or Node; the reference implementation many other tools port.
- **Weak at:** Article-oriented; removes uncertain elements aggressively on non-article pages; Defuddle was written as a more forgiving alternative.
- **What people say:** Defuddle's README positions itself as a replacement that removes fewer uncertain elements; issues like adjacent tags merging text show the usual heuristic edge cases.
- **Links:** [Repo](https://github.com/mozilla/readability)
- **Discussion:** [1](https://github.com/mozilla/readability/issues/939)
- **Popularity:** 11,573 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=6760276) · [2](https://news.ycombinator.com/item?id=614976)

### ReaderLM-v2

**neural-model** · by Jina AI · 1.5B params · needs about 1.1 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: CC-BY-NC-4.0 (non-commercial) · released 2025-01 · maintained

- **What it does:** 1.5B model that converts raw HTML into Markdown or JSON directly, handling long pages; GGUF quantizations exist.
- **Good at:** Convert-and-structure in one pass, including JSON with a schema.
- **Weak at:** Slow on long HTML (minutes in one thread), occasional empty or endlessly repeating output with vLLM, and a non-commercial licence; ranks low in the MinerU-HTML authors' extraction benchmark.
- **What people say:** A thread reports several minutes for 20-40 KB HTML; vLLM gave a 5-10x speedup but some pages produced empty or repetitive output, and Jina said they were researching better decoding.
- **Links:** [Hugging Face](https://huggingface.co/jinaai/ReaderLM-v2)
- **Discussion:** [1](https://huggingface.co/jinaai/ReaderLM-v2/discussions/12)
- **Popularity:** 823 Hugging Face likes · 1,542 recent downloads · licence on record: cc-by-nc-4.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43864473)

### Resiliparse

**library** · by ChatNoir / Webis · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2021-06 · active

- **What it does:** Fast C++-backed Python toolkit for web archive processing that includes an HTML main-content extraction routine.
- **Good at:** Large-scale web-archive pipelines where throughput matters.
- **Weak at:** Extraction is a side feature of a broader toolkit.
- **What people say:** One benchmark of web text extraction tools picked the plain-text extractor from Resiliparse as its clear winner. A user found that calling its plain-text extraction in parallel ran far slower than sequential calls, and requests ask for Linux ARM wheels and typed stubs.
- **Links:** [Repo](https://github.com/chatnoir-eu/chatnoir-resiliparse)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44073557) · [2](https://github.com/chatnoir-eu/chatnoir-resiliparse/issues/23) · [3](https://github.com/chatnoir-eu/chatnoir-resiliparse/pull/34)
- **Popularity:** 155 GitHub stars · licence on record: Apache-2.0

### Trafilatura

**library** · by Adrien Barbaresi (adbar) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2019-04 · active

- **What it does:** Python package and CLI that discovers, downloads and extracts main text, comments and metadata from web pages, using a cascade of heuristics with fallback extractors.
- **Good at:** Balanced precision and recall on articles, metadata extraction, crawling helpers and output in text, XML, JSON or Markdown; widely used for corpora building.
- **Weak at:** Can over-include footers or miss list items and code blocks on some pages; heuristic, so unusual layouts fail.
- **What people say:** In an early issue the maintainer says it beats readability-lxml on average per his own and an external benchmark, while the user found it picked up footers more often and the fallback sometimes returned nothing. The issue tracker shows steady fixes for code blocks, lists and precision/recall settings.
- **Links:** [Repo](https://github.com/adbar/trafilatura) · [Home](https://trafilatura.readthedocs.io/)
- **Discussion:** [1](https://github.com/adbar/trafilatura/issues/25)
- **Popularity:** 7,281 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49311689) · [2](https://news.ycombinator.com/item?id=48808904) · [3](https://news.ycombinator.com/item?id=48808944)

### BoilerPy3

**library** · by jmriebold (port of Boilerpipe) · needs about 50 MB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2019-08 · stale

- **What it does:** Python port of the Java Boilerpipe boilerplate-removal algorithms with several extractor presets.
- **Good at:** Simple, fast block classification.
- **Weak at:** No release activity since 2024; weaker than newer extractors.
- **What people say:** One thread reports HTTP 403 Forbidden errors on some sites, because the extractor fetches pages with urllib and no custom headers, and asks how to set headers.
- **Links:** [Repo](https://github.com/jmriebold/BoilerPy3)
- **Discussion:** [1](https://stackoverflow.com/questions/63181379)
- **Popularity:** 96 GitHub stars
- **Discussions that name it:** [1](https://github.com/jmriebold/BoilerPy3/pull/8) · [2](https://github.com/jmriebold/BoilerPy3/issues/2) · [3](https://github.com/jmriebold/BoilerPy3/issues/4) · [4](https://github.com/jmriebold/BoilerPy3/pull/5)

### Dragnet

**classical-method** · by Dragnet team · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · stale

- **What it does:** Machine-learning (scikit-learn) block classifier for main-content extraction from a research line before neural methods.
- **Good at:** Trainable on your own labelled pages.
- **Weak at:** Dated Python dependencies and little recent activity.
- **What people say:** One question asks how to debug a failed import after following the setup steps for dragnet.
- **Links:** [Repo](https://github.com/dragnet-org/dragnet)
- **Discussion:** [1](https://stackoverflow.com/questions/42916582)
- **Popularity:** 1,275 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/dragnet-org/dragnet/issues/33) · [2](https://github.com/dragnet-org/dragnet/issues/60) · [3](https://github.com/dragnet-org/dragnet/pull/52)

### reader-lm (0.5B, 1.5B)

**neural-model** · by Jina AI · 0.5B, 1.5B params · needs about 0.5 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: CC-BY-NC-4.0 (non-commercial) · released 2024-09 · superseded

- **What it does:** First-generation HTML-to-Markdown small models from Jina, superseded by ReaderLM-v2.
- **Good at:** Small enough for laptops; many GGUF conversions exist.
- **Weak at:** Superseded; non-commercial licence.
- **Research note (no link, unverified):** Well liked on release (hundreds of Hub likes); newer extraction work compares against the successor instead.
- **Links:** [Hugging Face](https://huggingface.co/jinaai/reader-lm-1.5b)
- **Popularity:** 606 Hugging Face likes · 621 recent downloads · licence on record: cc-by-nc-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Jina Reader-LM is a series of models that convert HTML content to Markdown content, which is useful for content conversion tasks.” [source](https://huggingface.co/jinaai/reader-lm-1.5b)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Jina Reader-LM is a series of models that convert HTML content to Markdown content, which is useful for content conversion tasks.” [source](https://huggingface.co/jinaai/reader-lm-1.5b)

## Where to watch

- github.com/adbar/trafilatura
- github.com/opendatalab/MinerU-HTML and WebMainBench
- github.com/kepano/defuddle
- huggingface.co/jinaai
- r/LocalLLaMA and r/webscraping for RAG ingestion threads
