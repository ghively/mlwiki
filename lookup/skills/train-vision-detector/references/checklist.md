# Done-when checklist: train or fine-tune a vision model

## Task and data

- [ ] The task type, the class list with a definition for each class, and the background policy are written down.
- [ ] The labelling guide has a visual example of each class and rules for occluded, truncated and crowded objects.
- [ ] A double-labelled sample was measured for agreement, and the guide was fixed before relabelling.
- [ ] Machine-proposed labels carry a source field and were reviewed by a person; none reached the test set unreviewed.

## Split

- [ ] Frames were split by scene, camera, session or location, not at random.
- [ ] Near-duplicate images were removed before splitting, and no image appears in two splits.
- [ ] Class counts per split are written into the report, and every rare class appears in validation and test.
- [ ] A held-out set was captured under deployment conditions, and the test set was locked.

## Baselines

- [ ] A zero-shot baseline was scored on the validation set.
- [ ] Frozen-feature and, where the scene is fixed, classical baselines were scored; fine-tuning must beat them by more than the seed spread.

## Training

- [ ] The input size, normalisation and class order match across training, validation and export.
- [ ] Augmentations match the camera's variation, apply to training images only, and avoid flips where orientation carries the label; their effect is measured per class.
- [ ] At least two seeds were run for the final configuration, and the spread is reported.

## Evaluation

- [ ] Precision, recall and average precision are reported per class with the intersection-over-union threshold stated.
- [ ] The confidence threshold was chosen on validation, and the number is reported beside the results.
- [ ] Results are sliced by lighting, distance or size, camera and time of day.
- [ ] At least 50 false positives and 50 false negatives were read and tagged with a cause.

## Export and deployment

- [ ] The export was tested on the target runtime, and every operator is supported there.
- [ ] Quantisation used a calibration set from the training distribution, and the drop per class is reported.
- [ ] Latency, memory and power were measured on the real device at batch size one, or the gap is stated.
- [ ] Image storage was checked against privacy and licence terms before deployment.
