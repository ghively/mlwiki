# Done-when checklist: fine-tune a small language model

## Decision

- [ ] Prompting, worked examples, retrieval and a constrained output were tried first, and each result is recorded.
- [ ] The target is one sentence with one metric on real inputs.

## Baseline and data

- [ ] The base model was run with the prompt that would ship, on the validation and test sets, and its outputs were kept.
- [ ] The chat template and decoding settings were fixed before the baseline and reused after it.
- [ ] The data is one conversation per line, and it includes refusals and cases where no tool call fits.
- [ ] Loss is computed only on assistant turns, unless training on other turns is a deliberate choice.
- [ ] Every example fits the training length, so nothing is cut off.
- [ ] No duplicate or near-duplicate example crosses the train, validation and test splits.

## Training

- [ ] The learning rate was chosen on the validation metric, not on training loss.
- [ ] Early stopping uses the validation metric.
- [ ] The chosen setting was repeated with at least three seeds.
- [ ] Validation loss and the task metric were both tracked, to catch overfitting.

## Evaluation

- [ ] The baseline and the fine-tune were scored on the same test set, with the same template and settings.
- [ ] The test set was opened once, for the final report.
- [ ] Results are reported per slice, and the failure list was read.
- [ ] A general-behaviour check set was scored against the baseline.
- [ ] Tool calls were tested on the real schema, with negative cases, and argument types and required fields were checked.

## Export and record

- [ ] The adapter was kept separate until the final merge, and the merged weights were evaluated again.
- [ ] The exported and quantised file was evaluated, and its chat template matches the one used in training.
- [ ] The base model, the training data, the trainer and each component's licence were confirmed on official pages.
- [ ] The run record holds the base revision, method, rank, learning rate, batch size, sequence length, seed, template,
      data version, hardware and wall-clock time.
