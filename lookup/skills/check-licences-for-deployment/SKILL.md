---
name: check-licences-for-deployment
description: Check every model, dataset, library and runtime in a stack for commercial, copyleft, non-commercial, gated and unknown licences before shipping. Use when someone plans to ship, sell, host or redistribute a product built on local models, asks whether a model is allowed for commercial use, or needs a licence inventory.
license: CC-BY-4.0
---

# Check licences for a deployment

The goal is a complete list of the licence obligations that apply to a product, component by component, with each
claim traced to the official licence text. One non-commercial or copyleft part can decide what the whole product may
do, so the check covers the full stack: weights, adapters, quantized copies, training data, evaluation data, libraries,
serving software and drivers. For choosing models that fit the machine, use [[skill:size-hardware-and-memory]]
and [[skill:choose-local-model]] first, then run this check on the shortlist.

This skill gives a first pass from the catalog. It is not a legal opinion. The licence text on the official page
decides, and a person who can give legal advice decides what the product may do.

## 1. Define the use in writing

Write down, before any lookup:

- **Who gets the software**: internal staff, paying customers, the public, or a single device sold to users.
- **How it is delivered**: a hosted API, an app that runs on the user's device, a container, or weights handed to a
  third party. Distribution of weights and hosting over a network trigger different clauses.
- **What is changed**: fine-tuned, distilled, pruned, quantized, merged with adapters, or used to generate training data
  for another model. Each change can carry the original terms forward.
- **What comes out**: the outputs, and whether they are sold, published or used to train other models.
- **Data that goes in**: whether personal or regulated data is processed. A licence says what you may do with a file;
  it does not make personal data processing lawful.

## 2. Inventory every component

Make one row per component. Include the things people forget:

1. **Model weights**: each file that ships, including any quantized derivative from a third party.
2. **Adapters and merges**: LoRA or other adapter files, and any merged checkpoint.
3. **Base model lineage**: a fine-tune normally inherits the base licence and may add its own terms. Call
   `model_lineage(` on each model to find its base and any sibling variants.
4. **Training and evaluation data**: every dataset used to fine-tune, calibrate a quantizer or test the output.
5. **Tokenizers, templates and prompt sets** taken from other projects.
6. **Libraries and runtimes**: the inference engine, the server, the web front end and their direct dependencies.
   Transitive dependencies matter when they are copyleft.
7. **Hardware-side software**: drivers, firmware, SDKs and compiler toolchains. Some carry proprietary end-user terms.
8. **Optional add-ons**: voice, image or video helpers, plugins and sample assets.

## 3. Look each component up in the catalog

1. Call `check_licences(` with up to 30 names per call. It sorts each entry into a licence kind and reports
   `check_before_shipping`, the entries that need a closer look.
2. Read `not_found` in the response. A name that is missing from the catalog is not cleared; check its official page
   directly.
3. Use `what_each_kind_means` as the plain-words definition of each kind. The kinds are: permissive, copyleft,
   non-commercial, custom or gated, not applicable, and unknown.
4. For a model that has no licence recorded, or that the catalog records only as an unknown kind, treat it as unknown
   until the official page says otherwise. Without a licence, the owner keeps all rights.
5. `model_lineage(` reads lineage from Hugging Face model cards, so it only covers entries with a Hugging Face link.
   An empty result is not proof that a model has no base model; check the model card for the base.
6. For add-on families, search the catalog by category first, for example
   [[category:Model provenance, licence and supply-chain checks]] for the tools that check licences and supply chains
   automatically, and [[category:Dataset discovery and open-data repositories (Kaggle Datasets, OpenML, Zenodo, Google Dataset Search)]]
   for the places datasets come from.

## 4. Read what each kind means for shipping

- **Permissive**: use, change and ship commercially, keeping the notice. Check the model card for extra terms on the
  weights, because the code licence and the weight licence can differ.
- **Copyleft**: shipping, or linking GPL-family code to it, can require releasing your own source under the same terms.
  An AGPL component also covers software used over a network, so a hosted service can trigger it. Calling a copyleft
  program as a separate process is usually different from linking it, but confirm on the licence text.
- **Non-commercial**: research and personal use only unless the owner grants another licence. Several entries in the
  vision and 3D families carry this kind. For example, [[entry:DUSt3R]] is recorded as non-commercial, and its licence
  file has to be read to confirm the terms.
- **Custom or gated**: the owner's own terms, often an acceptable-use policy, a user cap or a sign-up step. Gated
  access may be granted to one account, and the account holder's terms may limit redistribution. The Llama-family
  prompt-injection classifier is one example: [[entry:Llama Prompt Guard 2 (86M)]].
- **Not applicable**: a published method rather than a release. The licence is that of whichever implementation is used.
- **Unknown**: no licence recorded. Choose another component or ask the owner in writing.

## 5. Check the official source for every flagged item

For each component flagged in step 3, and for each one marked permissive but with a custom clause, open the official
licence file and the model or dataset card, then record:

- the exact licence name and version as written in the file;
- the clauses that apply to your use: commercial use, redistribution, network use, attribution, user limits, and
  whether outputs may train other models;
- the date you read it and the URL, so the record can be reproduced.

Where the official page says something different from the catalog, the official page wins, and note the difference.

## 6. Check the stack, not only the parts

Combinations create obligations that no single part states:

- A permissive model served through a copyleft server can still put the server's network clause on the service.
  Check the serving software in [[category:LLM inference engines and OpenAI-compatible local servers (llama.cpp, Ollama, vLLM, SGLang, MLX-LM, ExLlamaV3, mistral.rs)]]
  and [[category:Model serving frameworks for classic and neural models (BentoML, Triton Inference Server, Ray Serve, LitServe, KServe)]].
  Examples in the catalog include [[entry:TabbyAPI]] (AGPL-3.0) and [[entry:Seldon Core]] (Business Source License 1.1).
- An observability or tracing component may have a separate commercial directory, or a source-available licence that
  is not open source. See [[category:LLM application tracing and observability (Langfuse, Arize Phoenix, Opik)]] and
  the catalog entry [[entry:Arize Phoenix]], which is under the Elastic licence.
- Hardware SDKs can require a licence to be accepted before use. For example, [[entry:Axelera Metis and Voyager SDK]]
  lists an end-user licence that must be accepted.
- A desktop app that is free to use is not an open-source component. Check whether it may be bundled and redistributed.
  [[entry:LM Studio]] is listed as proprietary freeware.

## 7. Replace what blocks the product

If a component fails the check, find a replacement before the decision is made:

1. `find_models(` with the same job in plain words, `licence_contains` set to the licence wanted (for example a
   permissive licence name), and the memory and `runs_on` limits from the sizing step.
2. `fit_stack(` with `licence_kinds` set to `["permissive"]` to check that a whole replacement stack still fits the
   device together.
3. `compare_models(` on the two or three finalists, then the same licence check on each.
4. Where the job is a classic method, the method may need no model at all. Look in the category that matches the job
   before accepting a non-commercial model.

## 8. Record the decision

Keep one licence file per product, not in a chat log. For each component give: its name, its version or commit, the
licence kind, the official text that was read and when, the obligations it creates (notice, source offer, user limit,
no-training clause), and the decision. Store that file with the release, so a later change of licence can be seen and
reviewed. The reproducibility practice is in [[skill:mlops-tracking-and-reproducibility]].

Licences change between releases. Pin the version each record refers to, and repeat the check when a component is
updated.

## 9. Escalate what needs a person

Send these to the person who can give legal advice before shipping:

- any custom, gated or unknown component that the product depends on;
- any non-commercial component, or any copyleft component that the product links or serves over a network;
- any dataset with use limits, or any dataset whose terms are unclear about commercial training;
- any product that redistributes weights or fine-tunes derived from third-party weights.

## Common mistakes

- Treating "open weights" as "open source". Weights can be downloadable under terms that limit commercial use.
- Checking the base model and forgetting the fine-tune or the quantized copy, which may come from another uploader with its own terms.
- Using the catalog kind as the final answer. It is a first pass collected from third parties; read the licence file.
- Forgetting the data. A model trained on non-commercial data may carry restrictions that its own licence does not state.
- Forgetting the runtime and the server. A copyleft server can change the obligations of a permissive model it hosts.
- Assuming a gated model is free to redistribute. Access granted to one account is not a redistribution right.
- Assuming that a model's outputs carry no terms. Some licences restrict using outputs to train other models. Read the clause.
- Relying on an old check. A licence can change in a later release; repeat the check for every version shipped.

## Answer

Report a table with one row per component: its name, its kind, the official text read, the date, the obligations and
the decision (ship, replace, or escalate), in the layout of [[skill:present-findings-and-reports]]. Then list the
components that block commercial shipping, and the ones that need legal review.

Then say:

- what was checked (the catalog kinds from `check_licences(`, the official licence files for flagged items, the
  lineage of each model);
- what was not checked (the full licence text of unflagged items, the data sources behind training, any hardware SDK
  terms that were not opened, and any component missing from the catalog);
- that this is an engineering first pass and not legal advice, and who should review it;
- which records need repeating at the next release.

Work through [references/checklist.md](references/checklist.md) before reporting.
