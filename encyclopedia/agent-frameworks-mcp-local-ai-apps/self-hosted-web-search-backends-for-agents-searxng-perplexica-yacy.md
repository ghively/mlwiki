# Self-hosted web search backends for agents (SearXNG, Perplexica, YaCy)

*Family: [Agent frameworks, MCP & local AI apps](README.md) · 9 entries · maturity: mature · researched 2026-12-10*

Runs a metasearch or own-index search service on a user's machine so that an agent or chat front end can get search results without a commercial search API.

**Uses:** Giving a local chat model live web results without sending queries to a commercial search provider; Feeding a deep-research agent a search tool that the user controls; Searching a private or intranet index with a peer-to-peer or self-crawled engine; Exposing search to an agent through the Model Context Protocol

## State of play

SearXNG is the usual choice for a local search backend: it is a self-hosted metasearch engine that queries many public engines and returns JSON, and most agent projects, including Open WebUI, Vane and the local deep-research tools, accept a SearXNG URL. Several MCP servers wrap a SearXNG instance so an agent can call it as a tool. Vane, formerly Perplexica, is a self-hosted answering engine that uses SearXNG for retrieval and can use a local model through Ollama. YaCy and Marginalia and Stract are different: they run their own crawl and index rather than querying other engines. Whoogle proxies Google results but depends on scraping, which breaks when Google changes its pages. The practical trade-off is freshness and coverage versus effort: metasearch gives broad results with more moving parts, while a self-built index is narrower and needs storage and crawl time.

## What's still missing

Upstream engines rate-limit or block self-hosted instances, so SearXNG results can be patchy without careful engine selection. Own-index projects (YaCy, Marginalia, Stract) need substantial disk and crawl time before they are useful for general queries. Licence traps: SearXNG, Marginalia and Stract are AGPL-3.0, so a modified instance offered to other users over a network must publish its source; YaCy is GPL-2.0-or-later. A public instance can see queries, so anonymity needs a private self-hosted deployment.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Farfalle](#farfalle) | tool-app | ? | ? | cpu, nvidia, apple | Apache-2.0 (per third-party review; LICENSE file not checked) | maintained |
| [Marginalia Search](#marginalia-search) | tool-app | ? | ? | cpu | AGPL-3.0 | maintained |
| [mcp-searxng](#mcp-searxng) | tool-app | ? | ? | cpu | MIT | maintained |
| [SearXNG](#searxng) | tool-app | ? | ? | cpu | AGPL-3.0 | active |
| [searxng-mcp (PyPI)](#searxng-mcp-pypi) | tool-app | ? | ? | cpu | MIT | maintained |
| [Stract](#stract) | tool-app | ? | ? | cpu | AGPL-3.0 | maintained |
| [Vane (formerly Perplexica)](#vane-formerly-perplexica) | tool-app | ? | ? | cpu, nvidia, apple | MIT | active |
| [Whoogle Search](#whoogle-search) | tool-app | ? | ? | cpu | MIT | maintained |
| [YaCy](#yacy) | tool-app | ? | ? | cpu | GPL-2.0-or-later | maintained |

## Entries

### Farfalle

**tool-app** · by rashadphz · memory need unknown · runs on cpu, nvidia, apple · licence: Apache-2.0 (per third-party review; LICENSE file not checked) · released unknown · maintained

- **What it does:** A self-hosted Perplexity-style search app that gathers results and writes an answer, able to use a local model through Ollama and SearXNG.
- **Good at:** Fully local combination is possible with SearXNG and Ollama.
- **Weak at:** Some search providers in its default setup are cloud services; the local path needs deliberate configuration.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/rashadphz/farfalle) · [Home](https://medevel.com/farfalle/)

### Marginalia Search

**tool-app** · by Marginalia Search · memory need unknown · runs on cpu · licence: AGPL-3.0 · released unknown · maintained

- **What it does:** An independent search engine focused on the non-commercial web, with its own crawler and index, and a self-hostable build.
- **Good at:** Useful for finding small independent sites that general engines rank low; the code is open.
- **Weak at:** Full-scale indexing is heavy in storage and memory; a self-hosted instance covers a narrower slice of the web than a metasearch front end.
- **What people say:** One commenter says Marginalia's desktop results have slipped over recent years, after the site was great on desktop but unusable on mobile earlier. Another says recent optimisation work has made ranking the main CPU bottleneck.
- **Links:** [Repo](https://github.com/MarginaliaSearch/MarginaliaSearch) · [Home](https://marginalia.nu)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49865215) · [2](https://news.ycombinator.com/item?id=49234825)

### mcp-searxng

**tool-app** · by ihor-sokoliuk · memory need unknown · runs on cpu · licence: MIT · released 2025-04 · maintained

- **What it does:** A Node.js Model Context Protocol server that exposes a SearXNG instance to an agent as a search tool with pagination and suggestions.
- **Good at:** Widely used general MCP wrapper; setup is a single environment variable pointing at the SearXNG URL.
- **Weak at:** Needs a running SearXNG instance; a public instance can log queries.
- **What people say:** One commenter uses mcp-searxng to add search to coding agents and reports few issues.
- **Links:** [Repo](https://github.com/ihor-sokoliuk/mcp-searxng) · [Home](https://registry.npmjs.org/mcp-searxng)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48781984)

### SearXNG

**tool-app** · by SearXNG project · memory need unknown · runs on cpu · licence: AGPL-3.0 · released unknown · active

- **What it does:** A self-hosted metasearch engine that queries many public search engines at once and returns results through a web page or a JSON API.
- **Good at:** The common backend that chat and agent tools call; can run in a small container without a GPU.
- **Weak at:** Results depend on upstream engines that may throttle or block the server; the AGPL-3.0 licence applies to modified network-served copies.
- **What people say:** Commenters like SearXNG as an ad-free, self-hosted metasearch layer, and one suggests it for less biased results. The main complaint is bot detection: one says it keeps running into search-engine blocks and that the good indexes resist self-hosted metasearch unless users pay for their APIs. Another uses it with Crawl4AI and a paid search API to ground local models.
- **Links:** [Repo](https://github.com/searxng/searxng) · [Home](https://docs.searxng.org/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50384376) · [2](https://news.ycombinator.com/item?id=50388027) · [3](https://news.ycombinator.com/item?id=50402839) · [4](https://news.ycombinator.com/item?id=50610776)

### searxng-mcp (PyPI)

**tool-app** · by Knuckles-Team · memory need unknown · runs on cpu · licence: MIT · released 2025-10 · maintained

- **What it does:** A Python Model Context Protocol server for agents that searches through SearXNG, with optional agent-to-agent server mode.
- **Good at:** Python-native alternative to the Node wrapper for Python agent stacks.
- **Weak at:** Needs a running SearXNG instance; the feature set varies by release.
- **What people say:** Commenters report that searxng-mcp works well with coding agents until upstream search providers rate-limit its queries, and one author moved to a self-contained alternative for that reason. Another reports the package does not declare one of its own dependencies, so it needs an extra install flag.
- **Links:** [Home](https://pypi.org/project/searxng-mcp/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48783394) · [2](https://news.ycombinator.com/item?id=48782223)

### Stract

**tool-app** · by StractOrg · memory need unknown · runs on cpu · licence: AGPL-3.0 · released unknown · maintained

- **What it does:** An open-source web search engine written in Rust, with its own crawler and index, that can be built and run locally.
- **Good at:** Independent index and a Rust codebase; a local build is possible for experiments.
- **Weak at:** The maintainers steer most users to the hosted service; running a full index locally needs significant resources; the licence was taken from third-party listings.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/StractOrg/stract) · [Home](https://stract.com)

### Vane (formerly Perplexica)

**tool-app** · by ItzCrazyKns · memory need unknown · runs on cpu, nvidia, apple · licence: MIT · released unknown · active

- **What it does:** A self-hosted AI answering engine that searches the web through SearXNG and writes a cited answer, using either a local model via Ollama or a hosted model.
- **Good at:** Perplexity-style answers on a local stack; the project was renamed from Perplexica.
- **Weak at:** Depends on a working SearXNG instance and on the chosen model; the rename means older guides may name it Perplexica.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/ItzCrazyKns/Vane) · [Home](https://korben.info/en/vane-perplexica-new-name.html)

### Whoogle Search

**tool-app** · by benbusby · memory need unknown · runs on cpu · licence: MIT · released 2020-05 · maintained

- **What it does:** A self-hosted proxy that returns Google results without ads or tracking by fetching and rewriting Google's pages.
- **Good at:** Simple to run as a container and gives Google-style results to a single user.
- **Weak at:** Depends on scraping Google, so it breaks whenever Google changes its markup or blocks the server; not a general API for agents.
- **What people say:** Commenters praise Whoogle as a fast, self-hosted, privacy-focused Google front end that returns Google-style results without the clutter. One reports it was affected by a recent breakage.
- **Links:** [Repo](https://github.com/benbusby/whoogle-search) · [Home](https://pypi.org/project/whoogle-search/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=33659401) · [2](https://news.ycombinator.com/item?id=33432732) · [3](https://news.ycombinator.com/item?id=32043557) · [4](https://news.ycombinator.com/item?id=45246372)

### YaCy

**tool-app** · by YaCy project · memory need unknown · runs on cpu · licence: GPL-2.0-or-later · released unknown · maintained

- **What it does:** A peer-to-peer search engine that crawls and indexes pages on the user's own machine and can join a shared network, with an intranet mode for local files and servers.
- **Good at:** Keeps its own index so queries do not go to a third-party engine; can index internal HTTP, FTP and SMB resources.
- **Weak at:** General-web coverage depends on crawl time and peers; the index needs substantial disk; the peer network is not a fixed service.
- **What people say:** A 2015 commenter doubts YaCy's peer-to-peer design will reach acceptable performance as it scales, pointing to open research problems in distributed information retrieval.
- **Links:** [Repo](https://github.com/yacy/yacy_search_server) · [Home](https://yacy.net/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=9732834)

## Where to watch

- <https://docs.searxng.org/>
- <https://github.com/searxng/searxng>
- <https://docs.openwebui.com/features/web-search>
- <https://yacy.net/>
- <https://marginalia.nu>
- <https://stract.com>
