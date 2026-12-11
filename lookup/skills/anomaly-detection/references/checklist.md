# Done-when checklist: detect anomalies

## Definition

- [ ] Each kind of anomaly is written down, with the action each alert triggers.
- [ ] The unit of detection is named, and how alerts are counted is stated.
- [ ] Known false-anomaly sources (seasonality, deployments, maintenance) are listed and handled.

## Data

- [ ] The split is by time, and the dates of each period are written down.
- [ ] Known incidents are kept out of the window used to learn normal.
- [ ] Each labelled incident has a start and an end, and how the labels were made is recorded.
- [ ] Online scoring uses trailing windows only.
- [ ] The input feed passed schema and range checks before scoring.

## Baseline and method

- [ ] A rolling or residual baseline was scored on the same windows.
- [ ] A more complex method is kept only if it does better than the baseline on those windows.
- [ ] Any pretrained or domain-specific method has its licence and input format confirmed on its own page.

## Threshold and alerts

- [ ] The threshold was set on the validation period, against the alert budget.
- [ ] Scores become alerts through a minimum duration or hysteresis.
- [ ] Each segment has its own baseline when its scale or seasonality differs.

## Evaluation and operation

- [ ] Results are counted at the event level, with the lead tolerance stated in advance.
- [ ] Detection rate, false alerts per day and detection delay are reported with the number of incidents.
- [ ] Accuracy is not the headline figure on a mostly normal stream.
- [ ] Every score and alert is logged with the model version, the threshold and the input window.
- [ ] A manual override exists, and the alert rate is watched after each change.
