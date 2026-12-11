# Notebooks and reproducible report generation (Jupyter, Quarto, Papermill, nbconvert, Pandoc)

*Family: [Runtimes, tooling & serving](README.md) · 6 entries · maturity: mature · researched 2026-12-11*

Tools that combine code, its results, charts and prose in one document, then render that document as HTML, PDF, slides or other formats, or run the same document again with new parameters so the report can be regenerated on new data. The notebook is the usual unit of work, and the converters and runners turn it into a finished report or a batch job.

**Uses:** Exploring a dataset interactively in a notebook, then exporting the same code and charts as a static report; Running one notebook many times with different parameters, such as one report per region, and keeping each executed copy; Publishing an analysis as a website, article or slide deck from one source file that mixes code and Markdown; Converting notebooks to HTML, LaTeX, Markdown or other formats inside a build step or a scheduled job; Converting documents between Markdown, HTML, LaTeX and Word with one command, using templates and filters

## State of play

Notebook-based reporting is established practice. JupyterLab, nbconvert, Papermill and Jupyter Book are Python packages under open licences with releases in 2026, and Pandoc's release history starts in 2006. Quarto and Pandoc render to several output formats, and Jupyter Book has moved to a version 2 line whose official site says it is built on the MyST document engine. Each of these tools runs on an ordinary CPU and needs no neural model.

## What's still missing

The official pages read for this entry do not show how to make a notebook run reproducible on another machine. Results depend on the kernel and the installed libraries, and none of these tools pins that environment by itself. Pandoc's PDF output needs a LaTeX engine or another supported intermediate format to be installed separately. Papermill and nbconvert both depend on a running kernel, so long batch jobs need their own process handling.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Jupyter Book](#jupyter-book) | tool-app | 0.5 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [JupyterLab](#jupyterlab) | tool-app | 0.5 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [nbconvert](#nbconvert) | library | 50 MB | ≤16 GB | cpu | BSD-3-Clause | active |
| [Pandoc](#pandoc) | tool-app | 0.1 GB | ≤16 GB | cpu | GPL-2.0-or-later | active |
| [Papermill](#papermill) | library | 50 MB | ≤16 GB | cpu | BSD-3-Clause | maintained |
| [Quarto](#quarto) | tool-app | 0.5 GB | ≤16 GB | cpu | MIT | active |

## Entries

### Jupyter Book

**tool-app** · by Jupyter Book Project (copyright line in the licence text; Executable Books) · not applicable params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2019-02 · active

- **What it does:** Tool for building books, websites and articles from Jupyter notebooks and Markdown files. Its site describes the goal as computational narratives that are reusable, reproducible and interactive, with code execution and cross-referenced content.
- **Good at:** Turning many notebook and Markdown pages into one multi-page book or site from a single project folder.
- **Weak at:** The official site says version 2 is built on the MyST document engine and that the older version 1 documentation is no longer the latest, so older tutorials may describe a different build process.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/executablebooks/jupyter-book) · [Home](https://jupyterbook.org/)

### JupyterLab

**tool-app** · by Project Jupyter · not applicable params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2016-06 · active

- **What it does:** Web-based notebook authoring application and editing environment for notebooks, code and data. It is part of Project Jupyter and sits beside the classic Jupyter Notebook interface, and it is extensible through add-ons.
- **Good at:** Editing code, Markdown and rendered output together in one interface, with an extension system for adding tools to the same workspace.
- **Weak at:** Needs a Python environment and a browser to use. Extensions vary in how actively they are maintained. It produces notebooks rather than finished documents, so a separate step such as nbconvert or Quarto is needed for a report.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/jupyterlab/jupyterlab) · [Home](https://jupyterlab.readthedocs.io/en/stable/)

### nbconvert

**library** · by Project Jupyter (the licence text credits the IPython Development Team) · not applicable params · needs about 50 MB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2015-07 · active

- **What it does:** Python library and command line tool that converts Jupyter notebooks to other formats, such as HTML, LaTeX and Markdown, using templates. Its documentation also covers executing notebooks as part of a conversion.
- **Good at:** Converting notebooks in a build step, with customizable templates and optional execution during conversion.
- **Weak at:** Writing custom templates needs knowledge of its template system. It converts documents rather than managing parameters or building multi-page sites.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/jupyter/nbconvert) · [Home](https://nbconvert.readthedocs.io/en/latest/)

### Pandoc

**tool-app** · by Pandoc project (copyright line on pandoc.org) · not applicable params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: GPL-2.0-or-later · released 2006-08 · active

- **What it does:** Command line document converter that reads many markup formats and writes many output formats, including HTML, LaTeX, Word (docx) and Markdown flavours. Its site describes it as a universal document converter.
- **Good at:** Converting between document formats in one command, with templates, citation processing and Lua or other filters that transform the document in between.
- **Weak at:** PDF output needs a LaTeX engine or another supported intermediate format installed separately. It does not run notebooks, so code output must be produced by another tool first. The GPL licence can limit reuse in closed-source projects.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/jgm/pandoc) · [Home](https://pandoc.org/)
- **Popularity:** 47,161 GitHub stars · licence on record: GPL-2.0

### Papermill

**library** · by nteract (named in the project LICENSE file as copyright holder) · not applicable params · needs about 50 MB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2017-07 · maintained

- **What it does:** Python tool and library for parameterizing and executing Jupyter notebooks. One notebook can be run many times with different inputs, and each executed copy is saved.
- **Good at:** Running one notebook across many parameter sets, such as a batch of reports, from a command line or from Python code.
- **Weak at:** It executes notebooks rather than producing finished documents, so HTML or PDF output needs a separate conversion step. Its latest release is from February 2026, which is less recent than the other packages in this category.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/nteract/papermill) · [Home](https://papermill.readthedocs.io/en/latest/)

### Quarto

**tool-app** · by Posit Software, PBC (named as copyright holder in the PyPI licence text) · not applicable params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · active

- **What it does:** Open-source scientific and technical publishing system. It renders documents written in Markdown or Jupyter notebooks, runs the code in them, and writes HTML, PDF, Word, ePub, websites, books and slides from one source.
- **Good at:** One source project that mixes prose, code and output and renders to several formats, including websites and presentations, from the same files.
- **Weak at:** Its PyPI summary describes it as built on Pandoc, so conversion behaviour follows Pandoc. The official download table read starts at version 1.0.38 from August 2022, which is not a first-release date.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/quarto-dev/quarto-cli) · [Home](https://quarto.org/)

## Where to watch

- <https://jupyterlab.readthedocs.io/en/stable/getting_started/changelog.html>
- <https://quarto.org/docs/download/>
- <https://pandoc.org/releases.html>
- <https://nbconvert.readthedocs.io/en/latest/changelog.html>
- <https://papermill.readthedocs.io/en/latest/>
- <https://jupyterbook.org/>
