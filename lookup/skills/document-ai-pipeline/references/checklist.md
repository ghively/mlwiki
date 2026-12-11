# Done-when checklist: document AI pipeline

## Scope and schema

- [ ] The document families are listed, and each family has its own test set.
- [ ] Every output field has a type, a required flag, its allowed values and a rule for an absent value.
- [ ] The acceptance rule states which records skip review and what happens to a failed record.
- [ ] 50 to 100 real documents are collected, including bad scans.

## Triage and reading

- [ ] Each page is checked for a text layer before any OCR runs.
- [ ] Orientation and skew were checked on the pages themselves, not only on averages.
- [ ] Routes are set by family and quality, and each transformation is recorded against the original file.
- [ ] OCR is scored separately from extraction, on a sample of lines.

## Layout, extraction and rules

- [ ] Tables keep the cell grid, with the row, column, span and bounding box of each cell.
- [ ] Every extracted value has a page and a box or text span. A missing value is written as null.
- [ ] Constrained decoding keeps the output inside the schema, and the values are still checked by rule.
- [ ] Format, arithmetic, consistency, lookup and duplicate rules are written per family, and each failure is kept in the record.

## Review and privacy

- [ ] Records go to review on a missing required field, a failed rule, a low confidence or a new family.
- [ ] The reviewer view shows the page crop, the source span and the rule that failed.
- [ ] Personal data is redacted before logs, indexes and reviewer views.
- [ ] A sample of the records that passed every check is reviewed each week.

## Evaluation

- [ ] The split is by vendor, template, scanner or batch, not by page.
- [ ] A rule-based or OCR-plus-pattern baseline was scored on the same set.
- [ ] Scores are reported per field, with missing and extra values counted separately, and per condition.
- [ ] The model file, schema version, rules version and pre-processing settings are recorded with each result.
- [ ] The report states what was not checked, including licences that were not confirmed on official pages.
