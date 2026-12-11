---
name: design-ml-pipeline
description: Design a pipeline, stack or team of models and tools for a job with several steps, from the whole catalog rather than one search. Use when someone asks how to combine models, build a system end to end, or what could help across a workflow such as documents to answers, video to captions, or sensors to alerts.
license: CC-BY-4.0
---

# Design an ML pipeline from the whole library

A search only finds what the asker already knew to ask for. A pipeline needs the map first, then parts for every
step, including the checking steps people forget. For a single job, use [[skill:choose-local-model]].

## 1. Write the job as steps

Turn the request into a numbered list of steps, from raw input to the output a person uses. Add the steps that
make it trustworthy:

- **Input handling**: file formats, splitting, cleaning, language detection.
- **The core steps**: the models or methods that do the work.
- **Checking steps**: validation of outputs, confidence thresholds, a guard against bad or hostile input, and a
  human review point where mistakes are costly.
- **Storage and serving**: where results live and how they are reached.
- **Evaluation**: how anyone will know it works (see [[skill:evaluate-llm-and-rag]] or [[skill:evaluate-classic-ml]]).

## 2. Map steps to categories

1. Call `category_map()` once and read all of it. Useful parts often sit under unexpected headings, and traditional
   non-neural tools count as much as models.
2. For each step, pick one to three categories from the map, and run `find_models(` with the step in plain words: a
   category name can hide what is inside.
3. `search_library(` per step also surfaces guide sections and other skills that cover part of the job.

Categories that recur in many pipelines:

- input: [[category:Layout and table structure detection]], [[category:Speech-to-text (offline transcription)]]
- retrieval: [[category:Text embeddings]], [[category:Rerankers]]
- checking: [[category:Prompt-injection detection]], [[category:Hallucination and grounding checks]]
- serving: [[category:Model serving frameworks for classic and neural models (BentoML, Triton Inference Server, Ray Serve, LitServe, KServe)]]

## 3. Choose parts

1. `category_entries(category_id)` for each chosen category; shortlist two per step.
2. `related_models(name)` for serious candidates: neighbours, the same maker's other parts, and lineage.
3. `fit_stack(jobs, memory_gb, runs_on)` with one plain-words job per step checks that one pick per step fits the
   machine together, or shows the memory needed to run them one at a time.
4. `check_licences(names)` across the whole stack. One non-commercial or copyleft part decides what the whole
   product may do.

## 4. Write the design

Give, for each step: the part chosen, one alternative, why, its memory and licence kind, and how the step's output
is checked. Then draw the flow as a short list or a text diagram, and state:

- which categories were used, and which were looked at and set aside;
- what was not checked or tested; nothing here has been measured until it runs on the asker's data;
- what the library does not cover, so the asker knows where to look elsewhere;
- the first experiment: the smallest end-to-end run that would show whether the design holds.

For agentic designs, read [[guide:building-and-orchestrating-agents.md#1-agent-patterns-from-a-single-call-to-autonomous-loops]];
for exposing the pipeline to other agents, see [[skill:build-mcp-server]].

Before handing the design over, tick off [references/checklist.md](references/checklist.md).

## Exhaustive reviews

Only if the asker explicitly asks for every option: read every page of `survey_library(`, give each category a
verdict of USE, MAYBE or NO, and call `check_coverage(` until it reports complete. That is slow and large.
