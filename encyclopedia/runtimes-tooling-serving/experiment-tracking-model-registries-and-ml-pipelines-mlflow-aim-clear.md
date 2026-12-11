# Experiment tracking, model registries and ML pipelines (MLflow, Aim, ClearML, ZenML, Metaflow, Kedro)

*Family: [Runtimes, tooling & serving](README.md) · 16 entries · maturity: mature · researched 2026-12-10*

Records the parameters, metrics, code versions and output files of each training run, stores trained models in a registry, and in some tools chains the steps of a workflow into a repeatable pipeline.

**Uses:** Compare loss curves and settings across many local fine-tuning runs in one dashboard; Register a chosen checkpoint with a version and a stage label before handing it to a serving tool; Run a data preparation, training and evaluation chain as one pipeline that reruns only the changed steps; Log runs offline on a laptop and sync them to a self-hosted server later; Keep a record of which dataset version and code commit produced a given model file

## State of play

MLflow is the most widely deployed open-source option: it covers run tracking, a model registry and model packaging, and it runs as a plain Python package with a local file or SQLite store. ClearML and Aim cover the same tracking core with different emphases. ClearML adds pipelines, dataset management and remote execution, and its default server runs several services. Aim is a lighter self-hosted tracker built around fast search and comparison of large run sets. ZenML, Metaflow and Kedro are pipeline frameworks that sit next to a tracker: ZenML plugs into several trackers, including Trackio, and Kedro structures project code as a pipeline of nodes. General orchestrators such as Dagster and Prefect, and Kubeflow Pipelines on Kubernetes, are also used for ML pipelines, while TensorBoard, Trackio and Sacred remain simple options for small projects.

## What's still missing

A self-hosted registry with multi-user access control, approvals and lineage is harder to set up than a single-user tracker, and most servers need a database and object storage. Several popular tools have a free client but a server that is not open source: the self-hosted Weights and Biases server is proprietary and needs a licence key. Licences can differ between a project's SDK and its server, so read the LICENSE file of each server repository before deploying it. Sacred and Guild AI have seen little recent release activity.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ClearML](#clearml) | tool-app | ? | ? | cpu, apple, nvidia | Apache-2.0 | active |
| [Dagster](#dagster) | library | ? | ? | cpu, apple, nvidia | Apache-2.0 | active |
| [Kedro](#kedro) | library | ? | ? | cpu, apple, nvidia | Apache-2.0 | active |
| [Kubeflow Pipelines (single node via kind)](#kubeflow-pipelines-single-node-via-kind) | tool-app | ? | ? | cpu | unknown | active |
| [Metaflow](#metaflow) | library | ? | ? | cpu, apple, nvidia | Apache-2.0 | active |
| [MLflow](#mlflow) | tool-app | ? | ? | cpu, apple, nvidia | Apache-2.0 | active |
| [MLRun](#mlrun) | tool-app | ? | ? | cpu, apple, nvidia | Apache-2.0 | active |
| [Polyaxon](#polyaxon) | tool-app | ? | ? | cpu, nvidia | Apache-2.0 | active |
| [Prefect](#prefect) | library | ? | ? | cpu, apple, nvidia | Apache-2.0 | active |
| [TensorBoard](#tensorboard) | tool-app | ? | ? | cpu, apple, nvidia | Apache-2.0 | active |
| [Trackio](#trackio) | library | ? | ? | cpu, apple, nvidia | MIT | active |
| [Weights & Biases client (wandb)](#weights--biases-client-wandb) | library | ? | ? | cpu, apple, nvidia | MIT for the client; the self-hosted server is proprietary and needs a licence key | active |
| [ZenML](#zenml) | library | ? | ? | cpu, apple, nvidia | Apache-2.0 | active |
| [Aim](#aim) | tool-app | ? | ? | cpu, apple, nvidia | Apache-2.0 | stale |
| [Guild AI](#guild-ai) | tool-app | ? | ? | cpu, apple, nvidia | Apache-2.0 | stale |
| [Sacred](#sacred) | library | ? | ? | cpu, apple, nvidia | MIT | stale |

## Entries

### ClearML

**tool-app** · by ClearML (allegroai) · memory need unknown · runs on cpu, apple, nvidia · licence: Apache-2.0 · released 2020-12 · active

- **What it does:** Experiment manager whose server also handles pipelines, dataset versions and remote job execution.
- **Good at:** Broad coverage in one open-source stack, with a community edition that can be self-hosted.
- **Weak at:** The default server runs several services, including a database and a search index, so it is heavier than a single-file tracker.
- **What people say:** Users ask whether ClearML can run experiments against a server on the local machine, and how to see datasets in the web UI of a self-deployed server. One thread reports an import error from flask_restx inside a remote build environment.
- **Links:** [Repo](https://github.com/clearml/clearml) · [Home](https://clear.ml/docs)
- **Discussion:** [1](https://stackoverflow.com/questions/65509754) · [2](https://stackoverflow.com/questions/66640850) · [3](https://stackoverflow.com/questions/73337927)

### Dagster

**library** · by Dagster Labs · memory need unknown · runs on cpu, apple, nvidia · licence: Apache-2.0 · released 2018-06 · active

- **What it does:** Orchestrator that models pipelines as software-defined assets, with a local development UI.
- **Good at:** Asset lineage and a local UI for building and inspecting pipelines.
- **Weak at:** A general data orchestrator rather than an ML tracker; a separate tracker is still needed to compare experiments.
- **What people say:** Users ask how to run the same solids with many configurations, how to start schedules automatically instead of switching them on in the UI, and how to cache early pipeline steps across runs. One thread asks how to fan out a solid over each element of a list.
- **Links:** [Repo](https://github.com/dagster-io/dagster) · [Home](https://docs.dagster.io)
- **Discussion:** [1](https://stackoverflow.com/questions/61330816) · [2](https://stackoverflow.com/questions/68993825) · [3](https://stackoverflow.com/questions/59265886) · [4](https://stackoverflow.com/questions/66601150)

### Kedro

**library** · by Kedro project · memory need unknown · runs on cpu, apple, nvidia · licence: Apache-2.0 · released 2019-05 · active

- **What it does:** Framework for structuring data science code as a pipeline of nodes, with a data catalog that maps datasets to files.
- **Good at:** Project structure and reproducible pipelines that run on a laptop with plain files.
- **Weak at:** Not a tracking server; experiment comparison depends on plugins or a companion tool.
- **What people say:** One commenter, from a game studio's ML platform team, says Kedro is a core tool there, valued for standardizing ML pipeline development, easy plugin extension, sharing pipeline components across projects, and its data catalog.
- **Links:** [Repo](https://github.com/kedro-org/kedro) · [Home](https://docs.kedro.org)
- **Discussion:** [1](https://news.ycombinator.com/item?id=30042442)

### Kubeflow Pipelines (single node via kind)

**tool-app** · by Kubeflow project · memory need unknown · runs on cpu · licence: unknown · released unknown · active

- **What it does:** Pipeline system that runs ML workflow steps as containers on Kubernetes, with a web UI for run history.
- **Good at:** Container-based steps and a UI for run history.
- **Weak at:** Needs a Kubernetes cluster; the documented single-machine route is a kind cluster, which adds setup work and resource use.
- **What people say:** One commenter found Kubeflow Pipelines worse than plain Argo, citing poor documentation for its Python DSL and some operations that are hard to express. They say vanilla Argo with RBAC works well.
- **Links:** [Home](https://www.kubeflow.org/docs/started/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=27468154)

### Metaflow

**library** · by Netflix · memory need unknown · runs on cpu, apple, nvidia · licence: Apache-2.0 · released 2019-12 · active

- **What it does:** Python library for writing workflows as flows of steps, with versioned data artifacts that run on a laptop and can scale out to a cluster.
- **Good at:** Simple Python API, artifacts stored per run, and resuming from a failed step.
- **Weak at:** Scaling beyond one machine needs a deployment configured for a cluster; it is not a model registry on its own.
- **What people say:** One thread reports a pandas ModuleNotFoundError when reading a DataFrame artifact back from Metaflow. Other questions ask how to build nested branches and how Metaflow differs from Apache Airflow.
- **Links:** [Repo](https://github.com/Netflix/metaflow) · [Home](https://docs.metaflow.org)
- **Discussion:** [1](https://stackoverflow.com/questions/75953279) · [2](https://stackoverflow.com/questions/67333103) · [3](https://stackoverflow.com/questions/70569957)

### MLflow

**tool-app** · by Databricks (MLflow project) · memory need unknown · runs on cpu, apple, nvidia · licence: Apache-2.0 · released 2018-06 · active

- **What it does:** Logs runs, parameters and artifacts, keeps a model registry with versions, and starts a local web UI from the command line.
- **Good at:** Broad framework coverage, a local file or SQLite store, and a registry with model versions.
- **Weak at:** Pipeline orchestration and dataset versioning are left to other tools, and the default setup suits one user.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/mlflow/mlflow) · [Home](https://mlflow.org/docs/latest)

### MLRun

**tool-app** · by MLRun project · memory need unknown · runs on cpu, apple, nvidia · licence: Apache-2.0 · released 2019-08 · active

- **What it does:** Open-source MLOps framework that runs functions and pipelines and records their artifacts.
- **Good at:** Covers tracking, pipelines and feature handling in one package.
- **Weak at:** Its broad scope makes the first setup heavier than a single-purpose tracker.
- **What people say:** One thread reports that Poetry fails to install PyYAML in a project that pins mlrun 1.4.1, on macOS.
- **Links:** [Repo](https://github.com/mlrun/mlrun) · [Home](https://docs.mlrun.org)
- **Discussion:** [1](https://stackoverflow.com/questions/77828411)

### Polyaxon

**tool-app** · by Polyaxon · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 · released 2018-10 · active

- **What it does:** Platform for scheduling experiments, builds and pipelines on a Kubernetes cluster, with tracking of their results.
- **Good at:** Multi-user scheduling on a shared cluster.
- **Weak at:** Designed around Kubernetes, so a one-machine setup is heavy compared with a Python tracker.
- **What people say:** One commenter contrasts it with Pachyderm, describing Polyaxon as the tool that makes it easy to schedule parallel training runs on a Kubernetes cluster.
- **Links:** [Repo](https://github.com/polyaxon/polyaxon) · [Home](https://polyaxon.com)
- **Discussion:** [1](https://news.ycombinator.com/item?id=17277276)

### Prefect

**library** · by Prefect Technologies · memory need unknown · runs on cpu, apple, nvidia · licence: Apache-2.0 · released 2019-03 · active

- **What it does:** Python workflow orchestrator in which plain functions become tasks and flows, with a local server for run history.
- **Good at:** Adds retries and scheduling to a Python function with little code.
- **Weak at:** A general orchestrator rather than an ML tracker; experiment comparison is left to another tool.
- **What people say:** One commenter, who previously used Temporal and now uses Prefect, says both are similar for durable and traced runs, but Prefect seems tailored to AI use cases.
- **Links:** [Repo](https://github.com/PrefectHQ/prefect) · [Home](https://docs.prefect.io)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45252103)

### TensorBoard

**tool-app** · by Google (TensorFlow team) · memory need unknown · runs on cpu, apple, nvidia · licence: Apache-2.0 · released 2017-02 · active

- **What it does:** Local web dashboard that plots scalars, images, histograms and graphs from log files written by training code.
- **Good at:** Reads log files from disk, so a single machine needs no server.
- **Weak at:** Comparison across many runs is basic, and there is no model registry.
- **What people say:** Commenters find TensorBoard dated: one says it seems to be on life support and has been extending their own log reader with Claude. Another, the author of a competing tracker, says that past a few hundred experiments the limit is structure for managing many runs, not speed.
- **Links:** [Repo](https://github.com/tensorflow/tensorboard) · [Home](https://www.tensorflow.org/tensorboard)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50214501) · [2](https://news.ycombinator.com/item?id=47076503)

### Trackio

**library** · by Hugging Face · memory need unknown · runs on cpu, apple, nvidia · licence: MIT · released 2025-05 · active

- **What it does:** Local-first tracker that keeps runs in a SQLite file and shows them in a Gradio dashboard, with an API that mirrors wandb.init and wandb.log.
- **Good at:** Runs without an account; logs can sync to a Hugging Face Space or a self-hosted server.
- **Weak at:** Newer and smaller than MLflow, and described by its makers as a beta at launch.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/gradio-app/trackio) · [Home](https://huggingface.co/docs/trackio/index)

### Weights & Biases client (wandb)

**library** · by Weights & Biases · memory need unknown · runs on cpu, apple, nvidia · licence: MIT for the client; the self-hosted server is proprietary and needs a licence key · released 2017-03 · active

- **What it does:** Python client that logs runs to Weights & Biases; by default it sends them to the vendor's hosted service.
- **Good at:** Mature dashboards, sweeps and artifact tracking when used with the hosted service.
- **Weak at:** The server side is not open source, so a team that wants to host it must accept a licence key and the vendor's terms.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/wandb/wandb) · [Home](https://docs.wandb.ai)

### ZenML

**library** · by ZenML GmbH · memory need unknown · runs on cpu, apple, nvidia · licence: Apache-2.0 · released 2021-02 · active

- **What it does:** Pipeline framework that wraps Python steps and connects them to trackers, registries and orchestrators through a stack configuration.
- **Good at:** Swapping an experiment tracker or orchestrator without rewriting pipeline code; runs locally by default.
- **Weak at:** Needs learning its stack and artifact concepts before the setup feels simple.
- **What people say:** Users ask how to see a ZenML pipeline as an Airflow DAG, and one thread reports an empty Airflow UI after conversion. Others report MLflow integration trouble, including a 'Remote end closed connection' error when registering an MLflow experiment tracker.
- **Links:** [Repo](https://github.com/zenml-io/zenml) · [Home](https://docs.zenml.io)
- **Discussion:** [1](https://stackoverflow.com/questions/69959750) · [2](https://stackoverflow.com/questions/77622527)

### Aim

**tool-app** · by AimStack · memory need unknown · runs on cpu, apple, nvidia · licence: Apache-2.0 · released 2020-10 · stale

- **What it does:** Self-hosted tracker with a web UI for searching and comparing large numbers of runs and their metrics.
- **Good at:** Fast search and comparison over large sets of tracked runs.
- **Weak at:** Sources describe it mainly as a tracker, with no registry or pipeline features; the latest PyPI release in the index is from 2025-06.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/aimhubio/aim) · [Home](https://aimstack.io)

### Guild AI

**tool-app** · by Guild AI · memory need unknown · runs on cpu, apple, nvidia · licence: Apache-2.0 · released 2017-10 · stale

- **What it does:** Command-line toolkit that tracks runs of training scripts, compares them and runs hyperparameter searches.
- **Good at:** Works with existing scripts through a command wrapper.
- **Weak at:** The latest PyPI release is from 2023-02, so current maintenance is unclear.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://guild.ai)

### Sacred

**library** · by IDSIA · memory need unknown · runs on cpu, apple, nvidia · licence: MIT · released 2014-09 · stale

- **What it does:** Python library that records the configuration, metrics and artifacts of a run and stores them through pluggable observers.
- **Good at:** Simple decorator-based capture of configuration.
- **Weak at:** Little recent release activity; the latest PyPI release is from 2024-11.
- **What people say:** One commenter, replying to a discussion of paid tracking services, recommends Sacred as a helpful open-source tool for organizing experiments, mentioning the SacredBoard frontend.
- **Links:** [Repo](https://github.com/IDSIA/sacred) · [Home](https://pypi.org/project/sacred/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=16766811)

## Where to watch

- <https://mlflow.org/docs/latest>
- <https://pypi.org/project/mlflow/>
- <https://docs.zenml.io>
- <https://docs.metaflow.org>
- <https://docs.kedro.org>
- <https://clear.ml/docs>
- <https://aimstack.io>
- <https://huggingface.co/docs/trackio/index>
