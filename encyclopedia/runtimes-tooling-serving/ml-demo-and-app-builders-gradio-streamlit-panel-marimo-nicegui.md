# ML demo and app builders (Gradio, Streamlit, Panel, marimo, NiceGUI)

*Family: [Runtimes, tooling & serving](README.md) · 13 entries · maturity: mature · researched 2026-12-10*

Turns Python code into an interactive web page or app, so a model or a data analysis can be used from a browser without writing front-end code.

**Uses:** Wrap a local speech or image model in an upload-and-result web page for a small team; Build a dashboard of experiment results that refreshes from files on disk; Give a classifier a simple demo page that others on the network can open; Write a reactive analysis notebook that also runs as an app; Build a multi-page internal tool with forms, tables and charts in pure Python

## State of play

Python developers have several mature open-source options for putting a browser front end around a model. Gradio is aimed at ML demos: a function with typed inputs and outputs becomes a web page, backed by a large set of ready-made components. Streamlit reruns the script on each interaction and suits dashboards and data apps. Panel and Voila connect to the Jupyter and HoloViz ecosystems, and marimo turns the notebook itself into a reactive app stored as plain Python. NiceGUI, Dash, Reflex, Solara, Mesop and Taipy cover more application-like interfaces, and Chainlit is built for chat front ends around language models. By default most of these run the model inside the same Python process, so the web layer and the model compete for memory on one machine.

## What's still missing

Ready-made components cover common inputs and outputs well, but custom layouts, authentication and multi-user state need more code in most of these frameworks. Scripts that reload on each interaction need caching around long model loads. Most projects here use permissive licences, but licence terms differ by project, so check each one before deploying a hosted service.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Chainlit](#chainlit) | library | ? | ? | cpu, apple, nvidia | Apache-2.0 | active |
| [Dash](#dash) | library | ? | ? | cpu, apple, nvidia | MIT | active |
| [Gradio](#gradio) | library | ? | ? | cpu, apple, nvidia | Apache-2.0 | active |
| [marimo](#marimo) | tool-app | ? | ? | cpu, apple, nvidia | Apache-2.0 | active |
| [Mesop](#mesop) | library | ? | ? | cpu, apple, nvidia | Apache-2.0 | active |
| [NiceGUI](#nicegui) | library | ? | ? | cpu, apple, nvidia | MIT | active |
| [Panel](#panel) | library | ? | ? | cpu, apple, nvidia | BSD | active |
| [Reflex](#reflex) | library | ? | ? | cpu, apple, nvidia | Apache-2.0 | active |
| [Shiny for Python](#shiny-for-python) | library | ? | ? | cpu, apple, nvidia | MIT | active |
| [Solara](#solara) | library | ? | ? | cpu, apple, nvidia | MIT | active |
| [Streamlit](#streamlit) | library | ? | ? | cpu, apple, nvidia | Apache-2.0 | active |
| [Taipy](#taipy) | library | ? | ? | cpu, apple, nvidia | Apache-2.0 | maintained |
| [Voila](#voila) | tool-app | ? | ? | cpu, apple, nvidia | BSD | maintained |

## Entries

### Chainlit

**library** · by Chainlit · memory need unknown · runs on cpu, apple, nvidia · licence: Apache-2.0 · released 2023-03 · active

- **What it does:** Python framework for chat interfaces around language model and agent code, with streamed messages and visible steps.
- **Good at:** Quick chat front end for a local model endpoint, such as an OpenAI-compatible local server.
- **Weak at:** Built around chat; not a general dashboard tool.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/Chainlit/chainlit) · [Home](https://docs.chainlit.io)

### Dash

**library** · by Plotly · memory need unknown · runs on cpu, apple, nvidia · licence: MIT · released 2017-06 · active

- **What it does:** Builds analytical web apps around Plotly charts, with callbacks that connect inputs to outputs.
- **Good at:** A mature fit for interactive chart dashboards.
- **Weak at:** Callback wiring becomes complex in large apps.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/plotly/dash) · [Home](https://dash.plotly.com)

### Gradio

**library** · by Gradio team (Hugging Face) · memory need unknown · runs on cpu, apple, nvidia · licence: Apache-2.0 · released 2019-02 · active

- **What it does:** Turns a Python function into a web interface with typed inputs and outputs, with components for images, audio, video and chat.
- **Good at:** Fast ML demos from a single function, with a large set of prebuilt input and output components.
- **Weak at:** Custom layouts take more work than in lower-level frameworks, and the layout system has a learning curve.
- **What people say:** One question asks how to build a fuller login system with access and refresh tokens on Gradio, since its built-in authentication is limited.
- **Links:** [Repo](https://github.com/gradio-app/gradio) · [Home](https://www.gradio.app/docs)
- **Discussion:** [1](https://stackoverflow.com/questions/77082602)

### marimo

**tool-app** · by marimo team · memory need unknown · runs on cpu, apple, nvidia · licence: Apache-2.0 · released 2022-01 · active

- **What it does:** Reactive Python notebook that stores each notebook as a plain .py file and can also be served as an app.
- **Good at:** Cells rerun when the cells they depend on change, and the plain-file format works well with version control.
- **Weak at:** Its model differs from Jupyter, so existing notebooks need conversion to its format.
- **What people say:** Users ask how to make a self-contained marimo notebook that installs its dependencies with uv, and how to show a DataFrame index in cell output. One thread reports the kernel dying when a large Polars lazy join is collected, and another reports marimo using the global Python instead of a uv environment.
- **Links:** [Repo](https://github.com/marimo-team/marimo) · [Home](https://marimo.io)
- **Discussion:** [1](https://stackoverflow.com/questions/79584914) · [2](https://stackoverflow.com/questions/79714763) · [3](https://stackoverflow.com/questions/79712728) · [4](https://stackoverflow.com/questions/79670668)

### Mesop

**library** · by Google · memory need unknown · runs on cpu, apple, nvidia · licence: Apache-2.0 · released 2023-12 · active

- **What it does:** Python framework from Google for building UIs for internal tools and AI apps from a tree of Python components.
- **Good at:** A component model that keeps the whole UI in Python.
- **Weak at:** A smaller ecosystem and fewer examples than Streamlit or Gradio.
- **What people say:** Users report import and routing errors with Mesop samples: a 'path not registered' error for a page, and 'No module named mesop.labs' after a pip install. One thread asks how to package Mesop in a Nix flake.
- **Links:** [Repo](https://github.com/mesop-dev/mesop) · [Home](https://mesop-dev.github.io/mesop)
- **Discussion:** [1](https://stackoverflow.com/questions/78595983) · [2](https://stackoverflow.com/questions/78621547) · [3](https://stackoverflow.com/questions/78622201)

### NiceGUI

**library** · by Zauberzeug · memory need unknown · runs on cpu, apple, nvidia · licence: MIT · released 2021-05 · active

- **What it does:** Builds web user interfaces in Python with an event-driven model on top of FastAPI and a browser-side component library.
- **Good at:** Custom application layouts and real-time updates from Python code.
- **Weak at:** Less data-app tooling than Streamlit, and more wiring is needed for chart and table workflows.
- **What people say:** Users ask how to set theme colors and add a global stylesheet, and how to refresh page content after a file upload. One thread asks how to package NiceGUI for a Yocto Kirkstone build, where its FastAPI dependency needs recipes.
- **Links:** [Repo](https://github.com/zauberzeug/nicegui) · [Home](https://nicegui.io/documentation)
- **Discussion:** [1](https://stackoverflow.com/questions/75269412) · [2](https://stackoverflow.com/questions/77043716) · [3](https://stackoverflow.com/questions/75760488) · [4](https://stackoverflow.com/questions/78229001)

### Panel

**library** · by HoloViz · memory need unknown · runs on cpu, apple, nvidia · licence: BSD · released 2018-08 · active

- **What it does:** Builds dashboards and apps from Python objects and works both inside Jupyter notebooks and as standalone apps.
- **Good at:** Works with several plotting libraries and with Jupyter notebooks.
- **Weak at:** A smaller community than Streamlit or Gradio, and styling takes time to learn the component model.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/holoviz/panel) · [Home](https://panel.holoviz.org)

### Reflex

**library** · by Reflex (reflex-dev) · memory need unknown · runs on cpu, apple, nvidia · licence: Apache-2.0 · released 2023-06 · active

- **What it does:** Full-stack Python framework for web apps, with Python-defined components and state.
- **Good at:** Covers both front end and back end in Python for multi-page apps.
- **Weak at:** Heavier than single-file tools, and a multi-page app needs more project structure.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/reflex-dev/reflex) · [Home](https://reflex.dev/docs/getting-started/introduction)

### Shiny for Python

**library** · by Posit · memory need unknown · runs on cpu, apple, nvidia · licence: MIT · released 2022-07 · active

- **What it does:** Python port of the reactive model of R Shiny, for building data apps from reactive inputs and outputs.
- **Good at:** A reactive programming model familiar to R Shiny users.
- **Weak at:** Fewer third-party examples than Streamlit or Gradio.
- **What people say:** One commenter welcomed the 1.0 release and says Shiny's ease of use suits newcomers. Another notes it compiles to WebAssembly, so apps can be deployed standalone.
- **Links:** [Repo](https://github.com/posit-dev/py-shiny) · [Home](https://shiny.posit.co/py/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41045712) · [2](https://news.ycombinator.com/item?id=41109104)

### Solara

**library** · by Widgetti · memory need unknown · runs on cpu, apple, nvidia · licence: MIT · released 2022-04 · active

- **What it does:** Builds reactive web apps from Jupyter-style widgets, running in notebooks or as standalone apps.
- **Good at:** A path from a notebook to a standalone app with reactive state.
- **Weak at:** A smaller community than Streamlit or Gradio.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/widgetti/solara) · [Home](https://solara.dev)

### Streamlit

**library** · by Streamlit project · memory need unknown · runs on cpu, apple, nvidia · licence: Apache-2.0 · released 2018-03 · active

- **What it does:** Runs a Python script from top to bottom in the browser and reruns it when a widget changes, which suits dashboards and data apps.
- **Good at:** Charts, tables and forms with little code, and a large set of community components.
- **Weak at:** The rerun model makes long-running state and custom interactivity awkward, and heavy model loads need caching.
- **What people say:** Users ask how to run or debug a Streamlit app from an IDE, and how to launch it from inside a Python script rather than the command line. One thread reports a Streamlit Cloud error about an unsupported sqlite3 version when using chromadb.
- **Links:** [Repo](https://github.com/streamlit/streamlit) · [Home](https://docs.streamlit.io)
- **Discussion:** [1](https://stackoverflow.com/questions/60172282) · [2](https://stackoverflow.com/questions/62760929) · [3](https://stackoverflow.com/questions/76958817)

### Taipy

**library** · by Avaiga · memory need unknown · runs on cpu, apple, nvidia · licence: Apache-2.0 · released 2022-04 · maintained

- **What it does:** Python framework for data apps, with built-in concepts for scenarios and data pipelines for business analytics.
- **Good at:** Scenario and pipeline concepts are built into the app framework.
- **Weak at:** A heavier concept model than needed for a simple demo.
- **What people say:** One thread reports a 'Not a valid function' error with a Taipy GUI callback that loads an Excel file. Another asks how to connect a Taipy Core data node to SQLite.
- **Links:** [Repo](https://github.com/Avaiga/taipy) · [Home](https://docs.taipy.io)
- **Discussion:** [1](https://stackoverflow.com/questions/78745491) · [2](https://stackoverflow.com/questions/75648899)

### Voila

**tool-app** · by Project Jupyter (voila-dashboards) · memory need unknown · runs on cpu, apple, nvidia · licence: BSD · released 2018-08 · maintained

- **What it does:** Serves a Jupyter notebook as a standalone web app with its code hidden.
- **Good at:** Turns existing notebooks into dashboards without rewriting them.
- **Weak at:** Interactivity is limited to what Jupyter widgets provide.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/voila-dashboards/voila) · [Home](https://voila.readthedocs.io)

## Where to watch

- <https://www.gradio.app/docs>
- <https://docs.streamlit.io>
- <https://panel.holoviz.org>
- <https://marimo.io>
- <https://nicegui.io/documentation>
- <https://pypi.org/project/gradio/>
- <https://pypi.org/project/streamlit/>
