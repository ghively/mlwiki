# Done-when checklist: evaluate an LLM app or RAG system

## Test set

- [ ] Question types, the gold standard for each, and the cost of each error are written down.
- [ ] The set has unanswerable, ambiguous and false-premise questions.
- [ ] Questions come from real traffic, and the strata counts were read from a profile of the question log.
- [ ] A frozen split and a development split exist, and the frozen split was used only for decisions.
- [ ] The set is versioned with its file hash, date and document snapshot.

## Retrieval

- [ ] Recall at k was checked first, with the value of k stated.
- [ ] Retrieval was compared with a lexical baseline on the same questions.
- [ ] Gold evidence was re-mapped after every chunker change.

## Generation and judging

- [ ] Each answer was scored on correctness, grounding, citation accuracy, abstention and relevance separately.
- [ ] Rules were used first, and grounding classifiers were checked on the team's own labels.
- [ ] The judge was calibrated on 100 to 200 human-labelled answers, with agreement and the confusion table reported.
- [ ] The judge model, its version and its sampling settings are pinned.

## Comparison and error analysis

- [ ] Comparisons use paired differences with a confidence interval over questions.
- [ ] Every slice is reported with its count.
- [ ] At least 30 development failures were given cause codes, and the largest bucket was fixed first.

## Regression and monitoring

- [ ] A smoke set runs on every prompt, model, chunker or index change, and the full set runs before release.
- [ ] Each run records the model, quantization, context, chunker, index, prompt and judge versions.
- [ ] Live answers are sampled for review, and the no-answer rate and latency are tracked.
- [ ] The frozen set is re-run after every corpus update.
