# Done-when checklist: mine patterns from text and records

## Question and unit

- [ ] The unit, the pattern wanted and the decision it feeds are written down.
- [ ] A sample of 50 units was read before any method was chosen, and its noise was noted.

## Cleaning

- [ ] Encoding and whitespace were fixed, and raw and cleaned text are kept side by side.
- [ ] Each language is handled by its own pipeline and tokeniser.
- [ ] Personal data was removed before results are shared, and the detector output was checked by hand.

## Patterns

- [ ] Keywords, entities, topics and clusters each have a stated method and fixed seed.
- [ ] Entities and duplicate pairs were checked on a labelled sample, with counts for precision and recall.
- [ ] Each topic or cluster was labelled from its top terms and example units, not from the label alone.
- [ ] The noise share from density clustering is reported as a count.
- [ ] Association rules were confirmed on a later period or a held-out part.

## Deduplication

- [ ] Exact duplicates were removed first, then near duplicates with blocking in place.
- [ ] Each removed unit is recorded with the identifier of the unit kept.
- [ ] The similarity threshold was set on a sample of pairs, not on the pairs reported as the result.

## Validation

- [ ] Each pattern type has a hand-labelled sample with agreement reported as counts.
- [ ] Each pattern was compared with a simple baseline, and the method adds something it lacks.
- [ ] Each pattern was found in both halves of a time or source split.
- [ ] Mined patterns that feed a later model were mined inside the training split only.

## Record

- [ ] Corpus version, cleaning rules, tokeniser, model versions, seeds and thresholds are recorded.
- [ ] Each output is stored with the parameters that produced it.
- [ ] Each association is described as a pattern, not as a cause.
