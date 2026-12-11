# Done-when checklist: explore and profile a dataset

## Load

- [ ] Source, owner, production time and covered period are written down.
- [ ] Every column has its declared type, and no column relies on type guessing.
- [ ] Row count matches the source or manifest; date range and units are confirmed.
- [ ] Columns that needed a cast, and the rows that failed it, are recorded.

## Profile

- [ ] Each column has its type conformance, null count and placeholder count checked.
- [ ] Ranges, extremes and distributions were read by a person, not only summarised.
- [ ] Cardinality, constant columns and duplicated or derived columns are reviewed.
- [ ] Every warning from the profiling report has a decision.

## Rules

- [ ] Each expectation is a test: ranges, allowed values, non-null, uniqueness, date order, freshness.
- [ ] The rules are in version control and run on every new batch.
- [ ] The rules were run against a deliberately broken copy and failed as expected.
- [ ] Each threshold has a stated reason.

## Keys and joins

- [ ] The primary key is unique.
- [ ] Row counts and key types were checked before and after each join.
- [ ] Unmatched keys on each side are listed and explained.

## Labels, drift and data kind

- [ ] Label distribution is compared by source, period and annotator.
- [ ] A sample of suspected label errors was relabelled by a person, and the rate is reported with its size.
- [ ] Both periods use identical column definitions; drift and null rates are compared by segment.
- [ ] Time, text or image specifics were checked where the data has them.

## Record

- [ ] Each issue has rows affected, impact, decision and the test that guards it.
