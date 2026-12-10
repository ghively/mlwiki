# Browser-automation and web-research agents (browser-use, Stagehand, Skyvern, Crawl4AI, local deep-research)

*Family: [Agent frameworks, MCP & local AI apps](README.md) · 14 entries · maturity: moving-fast · researched 2026-12-10*

Lets a program or a language model drive a real web browser or read web pages, either to carry out a task on a site or to gather sources for a written research report.

**Uses:** Filling in forms and clicking through a web workflow from a plain-language instruction; Turning a messy web page into clean Markdown for a local model to read; Extracting structured fields from pages that have no API; Running a planner that searches, reads several pages and writes a cited summary; Testing a web app by letting an agent follow the same steps a user would

## State of play

Most of these tools drive a Chromium browser through Playwright or the Chrome DevTools Protocol and send the page to a language model that chooses the next action. Local use is practical when the model is served by a local runtime such as Ollama or llama.cpp, though many projects were built around hosted model APIs and their defaults still assume one. Deep-research style projects, which write a report from many searches, are common and usually pair a local model with a search backend such as SearXNG or DuckDuckGo. Activity is high: several projects shipped releases in the last months, and the interfaces change often. Reliability on real sites is the main trade-off, because bot defences, login walls and changing page layouts break scripted or model-driven steps. Scraping-only libraries such as Scrapling avoid the model entirely and are often the more dependable choice for fixed extraction jobs.

## What's still missing

Small local models often struggle with long multi-step browser plans and with reading dense pages, so many workflows still need a larger model than the rest of a local stack. Anti-bot protection and CAPTCHAs are not solved locally. Licence traps: Skyvern's core is AGPL-3.0, so a modified network-served copy must publish its source; Firecrawl's core is AGPL-3.0 while its SDKs are MIT, and its self-hosted edition leaves out several hosted features. Several projects document hosted model providers first, so the local path needs checking for each tool.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [browser-use](#browser-use) | library | ? | ? | cpu, nvidia, apple | MIT | active |
| [Crawl4AI](#crawl4ai) | library | ? | ? | cpu, nvidia, apple | unknown | active |
| [Cua (cua SDK)](#cua-cua-sdk) | library | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [Firecrawl (self-hosted)](#firecrawl-self-hosted) | tool-app | ? | ? | cpu | AGPL-3.0 | maintained |
| [GPT Researcher](#gpt-researcher) | tool-app | ? | ? | cpu | MIT | maintained |
| [Local Deep Research](#local-deep-research) | tool-app | ? | ? | cpu, nvidia, apple | MIT | maintained |
| [Local Deep Researcher (ollama-deep-researcher)](#local-deep-researcher-ollama-deep-researcher) | tool-app | ? | ? | cpu, nvidia, apple | unknown | maintained |
| [Nanobrowser](#nanobrowser) | tool-app | ? | ? | cpu | Apache-2.0 | maintained |
| [Playwright](#playwright) | library | ? | ? | cpu, nvidia, apple | Apache-2.0 | active |
| [Scrapling](#scrapling) | library | ? | ? | cpu | BSD-3-Clause | active |
| [Skyvern](#skyvern) | tool-app | ? | ? | cpu, nvidia | AGPL-3.0 | maintained |
| [Stagehand](#stagehand) | library | ? | ? | cpu, nvidia, apple | MIT | maintained |
| [II-Researcher](#ii-researcher) | library | ? | ? | cpu | Apache-2.0 | stale |
| [LaVague](#lavague) | library | ? | ? | cpu, nvidia | Apache-2.0 | stale |

## Entries

### browser-use

**library** · by browser-use · memory need unknown · runs on cpu, nvidia, apple · licence: MIT · released 2024-11 · active

- **What it does:** A Python library that lets a language model control a Chromium browser through its DevTools protocol, reading the page state and choosing actions in a loop.
- **Good at:** Ties the browser to a model in a few lines of Python and works with local Chrome as well as cloud browsers.
- **Weak at:** Results depend on the chosen model; small local models need more guidance and fail more often on long tasks.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/browser-use/browser-use) · [Home](https://pypi.org/project/browser-use/)
- **Popularity:** 122,625 GitHub stars · licence on record: MIT

### Crawl4AI

**library** · by unclecode · memory need unknown · runs on cpu, nvidia, apple · licence: unknown · released 2024-09 · active

- **What it does:** An open-source crawler that renders pages in a headless browser and outputs clean Markdown or structured JSON for language-model pipelines.
- **Good at:** Turns many web pages into LLM-ready text in one run; cross-listed here because it is also a browser-driven research input.
- **Weak at:** Browser dependency makes it heavier than a plain HTML fetcher; licence could not be confirmed from the pages checked here.
- **What people say:** Commenters use Crawl4AI as a local first-pass scraper for self-hosted chat setups, often alongside SearXNG. One says getting the parts to work together took a lot of glue code, and another complains that Crawl4AI and Firecrawl do not pierce shadow DOM content.
- **Links:** [Repo](https://github.com/unclecode/crawl4ai) · [Home](https://docs.crawl4ai.com)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50402954) · [2](https://news.ycombinator.com/item?id=49244098) · [3](https://news.ycombinator.com/item?id=47874774) · [4](https://news.ycombinator.com/item?id=46887472)
- **Popularity:** 88,440 GitHub stars · licence on record: Apache-2.0

### Cua (cua SDK)

**library** · by trycua · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2026-04 · active

- **What it does:** SDK for running computer-use agents in sandboxes, with screenshots, command execution in the sandbox and an MCP endpoint served from the sandbox. Sandboxes can be local, direct or in your own cloud. The core is a Rust library with Python bindings.
- **Good at:** Giving a computer-use model a sandboxed environment with screenshots and shell commands.
- **Weak at:** Some sandbox options are cloud-hosted, so the fully local path depends on choosing the local sandbox. Requires Python 3.10 or newer.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/trycua/cua) · [Home](https://cua.ai)

### Firecrawl (self-hosted)

**tool-app** · by Firecrawl · memory need unknown · runs on cpu · licence: AGPL-3.0 · released unknown · maintained

- **What it does:** A web crawling and scraping service that can be run on one's own machine with Docker and returns page content as Markdown or JSON for agents.
- **Good at:** Gives agents a single endpoint for crawling a site and getting clean content; the SDKs are MIT-licensed.
- **Weak at:** The self-hosted edition omits several hosted features (for example some anti-bot service, screenshots and the agent and browser products), and the AGPL-3.0 core applies to modified network-served copies.
- **What people say:** Users report an import error (circular import) in the Python SDK, a self-hosted instance refusing to crawl an internal site with a 'Connection violated security rules' error, and an API key in .env not being picked up. Others ask whether Firecrawl can take screenshots instead of Playwright.
- **Links:** [Repo](https://github.com/firecrawl/firecrawl) · [Home](https://docs.firecrawl.dev)
- **Discussion:** [1](https://stackoverflow.com/questions/78804600) · [2](https://stackoverflow.com/questions/79743468) · [3](https://stackoverflow.com/questions/79843436) · [4](https://stackoverflow.com/questions/79797485)
- **Popularity:** 215,599 GitHub stars · licence on record: AGPL-3.0

### GPT Researcher

**tool-app** · by Assaf Elovic · memory need unknown · runs on cpu · licence: MIT · released 2024-04 · maintained

- **What it does:** An autonomous research agent that plans sub-questions, searches the web, reads sources and writes a cited report; it has a Python package and a web interface.
- **Good at:** Produces long cited reports from a single question; pluggable search and model settings.
- **Weak at:** Its default configuration assumes hosted model and search APIs; the PyPI listing shows no upload after 2024-10, so check the repository for current releases.
- **What people say:** Commenters like GPT Researcher for letting them choose sources, search engines and models, and for extending its prompts and agents. One says a local model connected to it gives reasonable results, and another found it trailed STORM in one comparison, while noting that configuration changes the outcome.
- **Links:** [Paper](https://pypi.org/project/gpt-researcher/) · [Home](https://docs.gptr.dev)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46900750) · [2](https://news.ycombinator.com/item?id=43758273) · [3](https://news.ycombinator.com/item?id=43266335) · [4](https://news.ycombinator.com/item?id=42621914)

### Local Deep Research

**tool-app** · by LearningCircuit · memory need unknown · runs on cpu, nvidia, apple · licence: MIT · released 2025-03 · maintained

- **What it does:** A Python research assistant that runs iterative searches and summarises results, aimed at running on local models through Ollama and a local SearXNG.
- **Good at:** Designed for a fully local stack and keeps sources with the report.
- **Weak at:** Output quality depends on the local model; setup needs both a model server and a search backend.
- **What people say:** One commenter reports that Local Deep Research was easy to run with a local Qwen3 30B model and a local SearXNG. Results improved after raising iterations and context, though a detailed report takes a while. The commenter concludes that the project design mattered more than the model.
- **Links:** [Repo](https://github.com/LearningCircuit/local-deep-research) · [Home](https://pypi.org/project/local-deep-research/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45799137)

### Local Deep Researcher (ollama-deep-researcher)

**tool-app** · by langchain-ai · memory need unknown · runs on cpu, nvidia, apple · licence: unknown · released unknown · maintained

- **What it does:** A LangGraph research assistant that loops between a local model and a web search tool, then writes a Markdown summary with the sources it used.
- **Good at:** Runs against a local model served by Ollama or LM Studio; default search is DuckDuckGo, which needs no key.
- **Weak at:** Licence and recent release activity were not confirmed from the material checked; the project is run through LangGraph Studio.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/langchain-ai/local-deep-researcher) · [Home](https://landscape.jimmysong.io/projects/local-deep-researcher/)

### Nanobrowser

**tool-app** · by Nanobrowser · memory need unknown · runs on cpu · licence: Apache-2.0 · released unknown · maintained

- **What it does:** A Chrome extension that runs several cooperating agents, a planner and a navigator, to carry out a task in the browser from a typed instruction.
- **Good at:** Runs inside the browser the user already uses and shows each step; the model is chosen by the user.
- **Weak at:** Quality depends on the configured model and on the site; not designed as a headless server.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/nanobrowser/nanobrowser) · [Home](https://chromewebstore.google.com/detail/imbddededgmcgfhfpcjmijokokekbkal)

### Playwright

**library** · by Microsoft · memory need unknown · runs on cpu, nvidia, apple · licence: Apache-2.0 · released unknown · active

- **What it does:** A browser automation library for Chromium, Firefox and WebKit that most browser agents use as their control layer.
- **Good at:** Reliable, scriptable control of real browsers across three engines; the substrate under many agent projects.
- **Weak at:** It is a control library, not an agent: planning and the language model must be added by the project using it.
- **What people say:** Commenters use Playwright for scraping and automation where sites offer no export API, and one built a ticket-grabbing tool on a Playwright-based layer. Another points to a Playwright MCP server as a way to let an agent drive a browser.
- **Links:** [Repo](https://github.com/microsoft/playwright) · [Home](https://playwright.dev)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47020267) · [2](https://news.ycombinator.com/item?id=46204231) · [3](https://news.ycombinator.com/item?id=44515766)

### Scrapling

**library** · by D4Vinci · memory need unknown · runs on cpu · licence: BSD-3-Clause · released 2024-10 · active

- **What it does:** A Python web scraping framework with adaptive element matching, fetchers for plain and browser-based requests, and a spider for crawling many pages.
- **Good at:** Fixed extraction jobs that do not need a model; re-finds elements after small page changes.
- **Weak at:** Not an autonomous agent; the user writes the extraction rules, and stealth features do not guarantee access to protected sites.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/D4Vinci/Scrapling) · [Home](https://scrapling.readthedocs.io/en/latest/)

### Skyvern

**tool-app** · by Skyvern-AI · memory need unknown · runs on cpu, nvidia · licence: AGPL-3.0 · released 2025-02 · maintained

- **What it does:** A self-hostable workflow automation tool that uses a language model and computer vision to fill in and submit web forms across sites.
- **Good at:** Packages browser workflows with a visual interface and a server, so non-developers can run them; supports Ollama through LiteLLM.
- **Weak at:** Heavy to run (server, database and browser); the AGPL-3.0 licence applies to modified network-served copies; anti-bot measures are kept in the paid cloud edition.
- **What people say:** A competitor calls Skyvern neat and says its planning is more robust than similar tools. Another commenter dismisses its cloud browser pitch as Selenium with buzzwords. The project's team says it keeps anti-bot and captcha code closed to avoid abuse.
- **Links:** [Repo](https://github.com/Skyvern-AI/skyvern) · [Home](https://pypi.org/project/skyvern/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39708645) · [2](https://news.ycombinator.com/item?id=41599675) · [3](https://news.ycombinator.com/item?id=41940286)

### Stagehand

**library** · by Browserbase · memory need unknown · runs on cpu, nvidia, apple · licence: MIT · released 2024-10 · maintained

- **What it does:** A TypeScript and Python SDK that mixes fixed Playwright code with natural-language actions, extraction and observation calls that a model resolves at run time.
- **Good at:** Lets a developer keep deterministic steps in code and use a model only where a page changes, which limits model calls.
- **Weak at:** Its natural-language calls need a configured language model; local-model setups are not covered in depth in the material checked here.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/browserbase/stagehand) · [Home](https://registry.npmjs.org/@browserbasehq/stagehand)

### II-Researcher

**library** · by Intelligent-Internet · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2025-05 · stale

- **What it does:** A Python framework for building search and research agents that plans queries, searches, and generates answers with citations.
- **Good at:** Open framework that mirrors the deep-research pattern in a small codebase.
- **Weak at:** The latest PyPI upload checked is from 2025-05; it depends on hosted model and search APIs in its documented setup.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/Intelligent-Internet/ii-researcher) · [Home](https://pypi.org/project/ii-researcher/)

### LaVague

**library** · by LaVague (Mithril Security) · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-03 · stale

- **What it does:** A Python framework that turns natural-language instructions into Selenium or Playwright code, using a world model and an action engine.
- **Good at:** Early example of generating browser code from text; useful to study the design.
- **Weak at:** The latest PyPI upload checked is from mid-2024, so it may lag current browsers and models.
- **What people say:** One commenter guesses LaVague is more accurate than selector-based tools because it uses computer vision, at higher resource cost. Another says that because LaVague passes the whole HTML DOM to the model, input token costs can be very high on real sites.
- **Links:** [Repo](https://github.com/lavague-ai/LaVague) · [Home](https://docs.lavague.ai/en/latest/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39711877) · [2](https://news.ycombinator.com/item?id=39708335)

## Where to watch

- <https://pypi.org/project/browser-use/>
- <https://registry.npmjs.org/@browserbasehq/stagehand>
- <https://pypi.org/project/skyvern/>
- <https://docs.crawl4ai.com>
- <https://scrapling.readthedocs.io/en/latest/>
- <https://docs.gptr.dev>
- <https://playwright.dev>
