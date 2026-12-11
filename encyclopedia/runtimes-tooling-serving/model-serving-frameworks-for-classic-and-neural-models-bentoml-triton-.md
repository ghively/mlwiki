# Model serving frameworks for classic and neural models (BentoML, Triton Inference Server, Ray Serve, LitServe, KServe)

*Family: [Runtimes, tooling & serving](README.md) · 13 entries · maturity: mature · researched 2026-12-10*

Wraps a trained model in a network service with request handling, batching, versioning and a container or deployment path.

**Uses:** Exposing a scikit-learn or XGBoost model as an HTTP API inside a small container; Serving several local models behind one GPU server with dynamic batching; Scaling a Python inference pipeline across a few GPUs; Deploying models to a Kubernetes cluster with canary traffic splits; Wrapping a single image or speech model as a local demo API

## State of play

For classic models, the common picks are BentoML, the built-in server in MLflow and MLServer. For several models on one NVIDIA GPU server, Triton is the usual choice, while Ray Serve suits Python-native scaling over a cluster. LitServe and plain FastAPI apps cover single-model services with little overhead. KServe is the Kubernetes-level option. Some older servers are archived or stale: TorchServe is archived, and MLServer has had no PyPI release since late 2025. Cog packages a model as a container for demos, and Gradio serves quick browser demos. Large language model text serving is handled by dedicated inference engines and sits outside this category.

## What's still missing

Little consolidated guidance exists for a single-machine setup; most documentation assumes Kubernetes or a cloud. Licence traps: Seldon Core is under the Business Source License 1.1, and Triton's enterprise support is sold separately. TorchServe no longer has active fixes. Batching and GPU-sharing settings are hard to tune without a load test.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [BentoML](#bentoml) | library | ? | ? | cpu, nvidia | Apache-2.0 | active |
| [Cog](#cog) | tool-app | ? | ? | cpu, nvidia | Apache-2.0 | active |
| [FastAPI](#fastapi) | library | ? | ? | cpu, nvidia, apple | MIT | active |
| [Gradio](#gradio) | tool-app | ? | ? | cpu, nvidia, apple | Apache-2.0 | active |
| [KServe](#kserve) | tool-app | ? | ? | cpu, nvidia | Apache-2.0 | active |
| [LitServe](#litserve) | library | ? | ? | cpu, nvidia | Apache-2.0 | active |
| [MLflow model serving (mlflow models serve)](#mlflow-model-serving-mlflow-models-serve) | tool-app | ? | ? | cpu, nvidia, apple | Apache-2.0 | active |
| [NVIDIA Triton Inference Server](#nvidia-triton-inference-server) | tool-app | ? | ? | cpu, nvidia | BSD-3-Clause | active |
| [Ray Serve](#ray-serve) | library | ? | ? | cpu, nvidia | Apache-2.0 | active |
| [Seldon Core](#seldon-core) | tool-app | ? | ? | cpu, nvidia | Business Source License 1.1 (source-available) | maintained |
| [TensorFlow Serving](#tensorflow-serving) | tool-app | ? | ? | cpu, nvidia | Apache-2.0 | maintained |
| [MLServer](#mlserver) | library | ? | ? | cpu, nvidia | Apache-2.0 | stale |
| [TorchServe](#torchserve) | tool-app | ? | ? | cpu, nvidia | Apache-2.0 | stale |

## Entries

### BentoML

**library** · by BentoML · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 · released 2019-01 · active

- **What it does:** Python framework that wraps a model and its pre- and post-processing into an HTTP service, then packages it as a container or deployable bundle.
- **Good at:** Short path from a classic model or Python function to an HTTP endpoint; request batching; container packaging; works with scikit-learn, PyTorch and others.
- **Weak at:** Built bundles can be large; the commercial cloud offering is separate and not needed for local use.
- **What people say:** Users ask how BentoML compares with KServe and Seldon for model serving. Other questions report a ModuleNotFoundError when running a BentoML project from a terminal, pip install failures on Windows where an installed module is reported missing, and a 'RunnerMethod' object is not callable error when calling a runner from a service.
- **Links:** [Repo](https://github.com/bentoml/bentoml) · [Home](https://pypi.org/project/bentoml/)
- **Discussion:** [1](https://stackoverflow.com/questions/74232893) · [2](https://stackoverflow.com/questions/74180540) · [3](https://stackoverflow.com/questions/62680281) · [4](https://stackoverflow.com/questions/74549909)

### Cog

**tool-app** · by Replicate · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 · released 2021-06 · active

- **What it does:** Packages a model and a Python predictor into a Docker container with a standard HTTP prediction API, so the same image runs locally or on a GPU host.
- **Good at:** Reproducible containers; local prediction test with one command; simple predictor class per model.
- **Weak at:** Needs Docker; the predictor interface has changed between releases, so check the version in use.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/replicate/cog) · [Home](https://pypi.org/project/cog/)

### FastAPI

**library** · by FastAPI project · memory need unknown · runs on cpu, nvidia, apple · licence: MIT · released 2018-12 · active

- **What it does:** Python web framework for typed HTTP APIs; a small FastAPI app is the usual base for hand-written model endpoints.
- **Good at:** Automatic request validation and interactive API docs; async handling; widely known.
- **Weak at:** Not a model server: no batching, model loading or GPU scheduling, so those must be built by hand.
- **What people say:** Users ask why uvicorn reports 'Could not import module' for their app file, why POST requests with a plain parameter return 422 errors, how to return an image response, and why a synchronous endpoint that sleeps blocks other requests from parallel browser tabs.
- **Links:** [Repo](https://github.com/fastapi/fastapi) · [Home](https://fastapi.tiangolo.com/)
- **Discussion:** [1](https://stackoverflow.com/questions/60819376) · [2](https://stackoverflow.com/questions/59929028) · [3](https://stackoverflow.com/questions/55873174) · [4](https://stackoverflow.com/questions/71516140)

### Gradio

**tool-app** · by Hugging Face · memory need unknown · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2019-02 · active

- **What it does:** Python library that wraps a model function in a web interface and an API endpoint, for demos and internal tools.
- **Good at:** Fastest route to a browser demo with an automatic API; runs in notebooks; built on FastAPI.
- **Weak at:** UI-first; not designed for high-throughput production serving; custom front ends need more work.
- **What people say:** One question asks how to build a fuller login system with access and refresh tokens on Gradio, since its built-in authentication is limited.
- **Links:** [Repo](https://github.com/gradio-app/gradio) · [Home](https://www.gradio.app/docs)
- **Discussion:** [1](https://stackoverflow.com/questions/77082602)

### KServe

**tool-app** · by KServe project · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 · released 2021-09 · active

- **What it does:** Kubernetes custom-resource platform that deploys models behind an InferenceService with autoscaling, traffic splitting for canary rollouts and pluggable serving runtimes.
- **Good at:** Common standard for model deployment on Kubernetes; canary and traffic-split control; many runtimes.
- **Weak at:** Needs a Kubernetes cluster; not a fit for a single workstation; many components to operate.
- **What people say:** One commenter says KServe is broader than LLM-only serving, and that llm-d, an LLM-focused alternative, suits only very large setups. Another would rather have a system manage models centrally, with KServe or something else.
- **Links:** [Home](https://kserve.github.io/website/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44042496) · [2](https://news.ycombinator.com/item?id=47936045)

### LitServe

**library** · by Lightning AI · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-02 · active

- **What it does:** Lightweight Python server in which each model is one class with setup and prediction steps, providing batching, streaming and multi-worker GPU handling.
- **Good at:** Small code footprint; batching and streaming; suits both classic and neural models.
- **Weak at:** Smaller ecosystem than Triton or Ray Serve; many 0.x releases, so the interface is still moving.
- **What people say:** Commenters point to a tutorial showing how to deploy Llama models with it, including on Apple GPUs.
- **Discussion:** [1](https://news.ycombinator.com/item?id=41657116) · [2](https://news.ycombinator.com/item?id=41657105)

### MLflow model serving (mlflow models serve)

**tool-app** · by MLflow project · memory need unknown · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2018-06 · active

- **What it does:** Command that serves a logged or registered MLflow model as a local REST server with an /invocations endpoint, built on FastAPI.
- **Good at:** Serves any MLflow model flavour from the same artifact used for tracking; quick local test of a model.
- **Weak at:** The local server is meant for development; production use usually needs a container or another host; environment handling matters.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://mlflow.org/docs/latest/ml/deployment/deploy-model-locally/)

### NVIDIA Triton Inference Server

**tool-app** · by NVIDIA · memory need unknown · runs on cpu, nvidia · licence: BSD-3-Clause · released 2020-09 · active

- **What it does:** Model server that loads models from several frameworks (TensorRT, PyTorch, ONNX, OpenVINO, Python, RAPIDS FIL) and serves them over HTTP and gRPC with batching and concurrent model instances.
- **Good at:** Multi-model, multi-framework serving on one box; dynamic batching; strong on NVIDIA GPUs; mature in production settings.
- **Weak at:** Configuration is heavy for one small model; best value is on NVIDIA hardware; production support is sold separately through NVIDIA AI Enterprise.
- **What people say:** One commenter says deploying a model to it was tough, with documentation and config files taking hours, and built a CLI to automate the glue code. Another wrote a guide to scaling it on Kubernetes with GPU metrics, saying complete tutorials were hard to find. A third sees it as a possible production option, especially for its C++ API.
- **Links:** [Home](https://docs.nvidia.com/deeplearning/triton-inference-server/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40871899) · [2](https://news.ycombinator.com/item?id=46181152) · [3](https://news.ycombinator.com/item?id=39782940)

### Ray Serve

**library** · by Anyscale (Ray project) · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 · released 2017-06 · active

- **What it does:** Serving library built on the Ray distributed runtime for online inference, with autoscaling, model composition and request batching across machines.
- **Good at:** Scales a Python inference app over several GPUs or machines; composes multiple models into one service; supports response streaming.
- **Weak at:** Needs the Ray runtime and cluster concepts; heavier than a single-process server for one small model.
- **What people say:** One commenter describes running many models in parallel on Ray in production on KubeRay, using custom resource isolation so batch work does not starve inference replicas. Another suggests running vLLM on top of it with KubeRay.
- **Links:** [Home](https://ray.io)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47153228) · [2](https://news.ycombinator.com/item?id=48101330)

### Seldon Core

**tool-app** · by Seldon · memory need unknown · runs on cpu, nvidia · licence: Business Source License 1.1 (source-available) · released 2018-12 · maintained

- **What it does:** Kubernetes platform for deploying models and inference graphs, with a Python wrapper that exposes a model as a microservice.
- **Good at:** Inference graphs of several steps; Kubernetes-native deployment; integrates with the Open Inference Protocol.
- **Weak at:** Kubernetes required; the Business Source License limits some commercial uses without a licence; not a fit for one workstation.
- **What people say:** One commenter notes that Seldon Core's license changed from Apache 2.0 to a Business Source License.
- **Links:** [Home](https://docs.seldon.ai)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39089970)

### TensorFlow Serving

**tool-app** · by TensorFlow project · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 · released 2017-08 · maintained

- **What it does:** Model server for TensorFlow SavedModel models with gRPC and REST APIs and model version management.
- **Good at:** Mature for TensorFlow; versioned models can be swapped without restarting; gRPC and REST interfaces.
- **Weak at:** Mainly for TensorFlow models; other frameworks need conversion; container-first in practice.
- **What people say:** Commenters are split. One praises TensorFlow Serving as nice because it is tightly integrated with TensorFlow, but warns that this couples the serving stack to TensorFlow. Another calls it hard to control and reports heavy tuning needed to match PyTorch serving performance.
- **Links:** [Home](https://www.tensorflow.org/tfx/guide/serving)
- **Discussion:** [1](https://news.ycombinator.com/item?id=34400771) · [2](https://news.ycombinator.com/item?id=33291290) · [3](https://news.ycombinator.com/item?id=41704546)

### MLServer

**library** · by Seldon · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 · released 2020-12 · stale

- **What it does:** Inference server for scikit-learn, XGBoost, LightGBM and custom Python models that speaks the Open Inference Protocol over REST and gRPC.
- **Good at:** Classic-ML focus; Open Inference Protocol; used as a backend by KServe and MLflow.
- **Weak at:** Latest PyPI release is from December 2025; reports of corporate changes at its maintainer in 2026 come only from secondary sites and were not confirmed, so check upstream before relying on it.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://docs.seldon.ai/mlserver)

### TorchServe

**tool-app** · by PyTorch · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 · released 2020-04 · stale

- **What it does:** Model server for PyTorch models with REST and gRPC endpoints, model archive packaging and multi-worker handling.
- **Good at:** Familiar to PyTorch teams; packages TorchScript and eager models as archives.
- **Weak at:** Repository archived in August 2025 and the docs carry a limited-maintenance notice; last PyPI release is from September 2024; avoid for new deployments.
- **What people say:** One commenter reports that TorchServe was the older, JVM-based option and that a Triton-based setup was nicer. Others list it among practical serving choices for multiple adapters on one LLM backbone, and one team says it uses TorchServe in production to serve embedding models.
- **Links:** [Home](https://docs.pytorch.org/serve/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43406645) · [2](https://news.ycombinator.com/item?id=41741118) · [3](https://news.ycombinator.com/item?id=37133794)

## Where to watch

- <https://kserve.github.io/website/docs/intro>
- <https://docs.nvidia.com/deeplearning/triton-inference-server/>
- <https://lightning.ai/docs/litserve>
- <https://docs.pytorch.org/serve/>
- <https://www.tensorflow.org/tfx/guide/serving>
- <https://mlflow.org/docs/latest/ml/deployment/deploy-model-locally/>
- <https://pypi.org/project/bentoml/>
