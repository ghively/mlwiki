---
name: fine-tune-small-llm
description: Fine-tune a small open language model with LoRA, QLoRA or full fine-tuning for one narrow behaviour. Use when someone asks whether to fine-tune, how to format training data, which hyperparameters matter, how to spot overfitting, how to evaluate before and after, or how to merge and export the result to GGUF.
license: CC-BY-4.0
---

# Fine-tune a small language model

The goal is a model that does one narrow job better on the asker's own inputs, with a held-out measurement that
shows the gain and a check that nothing else got worse. Fine-tuning changes behaviour far more reliably than it
adds facts, so start by ruling out cheaper fixes. For the data itself, use [[skill:build-and-curate-datasets]];
for shrinking the result afterwards, use [[skill:distill-and-compress]].

## 1. Decide whether to fine-tune at all

Fine-tune only when the job is a stable behaviour that prompting does not reach. Try these first, in order:

1. **A better prompt with worked examples.** Few-shot examples in the prompt cost tokens on every call but need no training.
2. **Retrieval for facts.** If the answer depends on documents that change, a fine-tune goes stale. Use [[skill:build-local-rag]].
3. **A classic or small specialist model.** A classifier, an extractor or a reranker is often smaller and easier to
   check than a generative model. See [[category:Text embeddings]] and [[category:Zero-shot and few-shot text classification]].
4. **A constrained output.** A grammar or a JSON schema fixes the format without training.

Fine-tune when the same format, tone, label set or tool-call envelope must hold across thousands of calls, or when a
small model must match a larger one on one task. A catalogue of small models already tuned for a single job may
make your own run unnecessary; check [[category:Task-distilled specialist small LMs (teacher-to-student single-task 270M-4B models)]]
and [[category:Tiny tool callers]] first.

## 2. Fix the goal and the baseline

1. Write the target as one sentence and one metric on real inputs. Split those inputs into a validation set for choosing settings and a test set that is
   used only for the final report (see [[skill:evaluate-llm-and-rag]] and section 7).
2. Run the base model with the prompt you would otherwise ship, on both sets, and keep every output. This
   is the baseline. A fine-tune that does not beat it on the metric is not a result.
3. Fix the decoding settings (temperature, maximum tokens, stop strings) and the chat template before the baseline,
   and reuse them afterwards. The agent guide notes that changing the template or quantisation can move results
   more than changing the model.

## 3. Choose the method

- **LoRA.** Freezes the base weights and trains small low-rank adapter matrices. Memory falls because gradients and
  optimiser state exist only for the adapters. Start here.
- **QLoRA.** The same adapters, trained on a base model stored at low bit width. Use it when the full-precision base
  does not fit the training machine. Expect slower steps and check the quantised base's quality before training.
- **Full fine-tuning.** Updates every weight, so gradients and optimiser state grow with the whole model. Reserve it for
  a large shift in behaviour on a small model, with enough data to avoid collapse. Memory tools for this case are in
  [[category:Distributed and memory-efficient training (DeepSpeed, FSDP, Accelerate, Liger Kernel, FlashAttention, bitsandbytes)]].

Estimate the memory of the finished model with `estimate_memory(` in inference mode at the bit width you will deploy,
and add the training overhead you measure on the actual machine. Use [[category:LLM fine-tuning and alignment frameworks (Unsloth, Axolotl, LLaMA-Factory, TRL, torchtune, PEFT, ms-swift)]]
for the trainer; the catalogue entries for [[entry:PEFT (Parameter-Efficient Fine-Tuning)]] and [[entry:TRL (Transformer Reinforcement Learning)]]
describe the libraries, and the official PEFT guide at https://huggingface.co/docs/peft/index covers the adapter options.
If several specialists share one base model, see [[category:LoRA adapter multiplexing (one small base model, many specialist adapters)]].

## 4. Format the data

1. Store each example as one structured conversation: a list of messages with `role` (system, user, assistant, tool)
   and `content`. Keep one example per line in a JSON Lines file, with an id and the source used for provenance.
2. Include the cases the model must refuse or leave alone: no tool call when none fits, an "unknown" answer when the
   input lacks the field, and the exact wording of a refusal if one is needed. A set with only positive examples
   teaches the model to act on everything.
3. Render the conversation with the model's own chat template, through the tokenizer's template function, rather than
   a hand-written prompt string. The official guide at https://huggingface.co/docs/transformers/chat_templating
   explains the mechanism. A template mismatch is one of the most common silent failures.
4. Compute the loss only on the assistant turns (and tool-call arguments), not on the system prompt or the user input,
   unless you deliberately train on them.
5. For tool calls, keep the tool schema identical to the one used at serving time, and include tool results as
   messages, so the model learns the full loop rather than only the first call.
6. Check the token length of every example against the training sequence length. Silent truncation removes the end of
   the answer, which teaches the model to stop early.
7. Check for duplicates and near-duplicates across the train, validation and test sets with a tool from
   [[category:Text corpus deduplication and quality filtering pipelines (datatrove, text-dedup, Data-Juicer)]]. Profile
   the label and length distributions with [[skill:explore-and-profile-data]]. Record the dataset version with
   [[category:Dataset versioning and data validation (DVC, lakeFS, Great Expectations, Pandera)]] or a hash manifest.

## 5. Set the hyperparameters that matter

- **Learning rate.** Sweep a small logarithmic grid, and keep the best value by the validation metric, not by training loss or the test set.
- **Adapter rank and targets.** Start with a low rank and adapt the attention and the feed-forward projections. Raising
  the rank adds capacity and memory; it does not fix a data problem.
- **Epochs.** Small datasets overfit within a few passes. Plan for early stopping on the validation metric.
- **Effective batch size.** Reach it with gradient accumulation when memory is tight, and keep it the same across runs
  you compare.
- **Warm-up and decay.** Use the trainer's standard schedule, and log the learning rate so the schedule can be checked.
- **Sequence length.** Match it to the longest real input. It drives memory more than most other settings.
- **Seeds.** Repeat the chosen configuration with at least three seeds before you trust a gain of similar size.

## 6. Watch for overfitting

- Validation loss rising while the held-out task metric stays flat or falls is the usual early warning. Track both.
- Verbatim recall of training answers, or a model that repeats the same phrasing for every input, means memorisation.
- Duplicates or near-duplicates between training and held-out data inflate the gain. Check before you read the result.
- A narrow fine-tune can damage general behaviour it was not meant to touch. Keep a small general-purpose check set
  (instructions the model should still follow) and compare it with the baseline.

## 7. Evaluate before and after

1. Score the baseline and the fine-tune on the same test set, with the same template and decoding settings. The test
   set takes no part in the choices made in section 5.
2. Report the metric per slice (input length, language, category, rare cases), not only the average.
3. Keep a list of failures. Read them; most fine-tuning problems show up in the failure list before they show up in the metric.
4. If a model judges the outputs, calibrate it against human labels on a sample first, and randomise the order when
   comparing two answers. The agent guide's LLM-as-judge section has the details; see
   [[guide:building-and-orchestrating-agents.md#llm-as-judge-pitfalls]]. Judge models are listed in
   [[category:Judges and reward models]].
5. For a tool-calling model, test on the real tool schema with negative cases, and check argument types and required
   fields, not only the tool name. [[guide:building-and-orchestrating-agents.md#chat-templates-and-tool-call-parsers]]
   explains why serving-layer mismatches look like model failures.
6. Use [[category:Model evaluation harnesses and test suites (lm-evaluation-harness, lighteval, Inspect AI, OpenCompass, Ragas, DeepEval)]]
   for standard tasks, and keep your own set for the job itself.

## 8. Merge, export and re-check

1. Keep the adapter separate while you iterate. Merging into the base is a one-way step for deployment.
2. When merging, use the precision you will deploy at, then run the evaluation again on the merged weights. Merging
   rounds the numbers, so a merged model is a new artefact to measure.
3. For llama.cpp-style runtimes, convert the merged weights to GGUF with the converter that matches the architecture,
   then quantise. The format and the quantisation types are listed under
   [[category:Model quantisation formats and toolkits (GGUF, AWQ, NNCF, AutoRound, AMD Quark, llm-compressor, SVDQuant, REAP expert pruning)]].
   The GGUF format page at https://huggingface.co/docs/hub/gguf describes the file layout.
4. Re-run the evaluation on the exported and quantised file that will be served, not only on the training checkpoint.
5. Check that the chat template stored with the export matches the one used in training. Serving tools such as
   [[category:LLM inference engines and OpenAI-compatible local servers (llama.cpp, Ollama, vLLM, SGLang, MLX-LM, ExLlamaV3, mistral.rs)]]
   read the template from the file or from a flag.
6. Confirm the licence of the base model, of the training data and of the trainer before the weights are shared.
   [[skill:check-licences-for-deployment]] covers the checks.

## 9. Record the run

Log, for every run: base model and revision, method, rank, learning rate, batch size, sequence length, seed, template,
data version and hash, hardware, wall-clock time and the evaluation numbers. Without these, a gain cannot be repeated. A tracking tool from
[[category:Experiment tracking, model registries and ML pipelines (MLflow, Aim, ClearML, ZenML, Metaflow, Kedro)]] can hold
these fields.
See [[skill:mlops-tracking-and-reproducibility]].

## Common mistakes

- Fine-tuning to add facts that change. The model states the old fact fluently and the update never arrives.
- Choosing the checkpoint or the learning rate on the test set, so the reported gain is optimistic.
- Training on examples that also appear in the validation or test set. Check with the tools in section 4.
- Quantising a model after fine-tuning without re-measuring. Rare cases are the first to slip.
- Comparing runs with different templates, decoding settings or sequence lengths.
- Assuming a licence from the base model name. Some frameworks' catalogue entries note that an add-on component
  carries a different licence; confirm the licence of each component on its official page.
- Using a model's own outputs as training labels without a check. Errors in the teacher become the student's habits.

## Deliver

Report the baseline and the fine-tuned score on the same test set, with the per-slice table and the failure list.
State what was checked (training curves, duplicate check, template check, a general-behaviour check) and what was not
(other seeds, other hardware, long-running production traffic). Give the method, the hyperparameters, the data version,
the export format and its quantisation, and the licence of each component. Link the official quickstart of the trainer
you used and the catalogue entry for the base model. Say that the catalogue text is third-party data, and that the
licence, the size and the supported hardware must be confirmed on the official page before deployment.

The report layout is in [[skill:present-findings-and-reports]]. Work through
[references/checklist.md](references/checklist.md) before reporting.
