---
name: document-ai-pipeline
description: Turn PDFs and scanned pages into structured data on the asker's own machine, covering text-layer triage, OCR, layout and table recovery, extraction to a JSON schema, rule-based validation and a human review queue. Use when someone asks how to read invoices, forms, contracts, reports or archive scans into a database, or how to extract tables and fields from documents reliably.
license: CC-BY-4.0
---

# Build a document AI pipeline

The goal is a pipeline that takes a PDF or scanned page and returns a record that matches a fixed schema, where every
value can be traced back to a place on the page, every failed check is visible, and a person sees the uncertain
cases before they reach a database. Most errors come from the steps around the model: a scan read at the wrong
orientation, a table whose columns shifted, a total that does not add up. Design those checks first. For a single
model choice, use [[skill:choose-local-model]]; for the wider design of several stages, use
[[skill:design-ml-pipeline]].

## 1. Describe the documents and the output

Before choosing tools, write down:

- **Source types.** Born-digital PDFs (they carry a text layer), scans (images of text), phone photos, and mixed
  bundles where one file holds several documents.
- **Document families.** Invoices, receipts, forms, contracts, reports with tables, scholarly papers, historical
  archives. Each family has its own layout and its own failure modes; treat them as separate test sets.
- **Output schema.** List every field with its type (text, number, date, money, enumeration), whether it is required,
  its allowed values, and what to write when the field is absent. Fix the schema before extraction, because a schema
  written after the results tends to fit whatever the model produced.
- **Acceptance rule.** What must be right before a record is saved without review, and what the business does with a
  record that fails.

Collect 50 to 100 real documents across the families, including the bad scans. A set of clean PDFs will not show how
the pipeline behaves on the input it will actually receive.

## 2. Triage each page before any model runs

1. Check each page for a text layer. A born-digital page with a clean text layer should use that text directly.
   Running OCR over it adds errors and cost.
2. For image-only pages, decide whether the scan needs orientation, deskew, dewarping or binarisation. Look at the
   pages, not the averages: a few badly rotated pages cause most of the failures in a batch.
3. Route pages by family and quality. A clean invoice and a faded carbon copy should not use the same path, and a
   router that sends everything to the heaviest model wastes memory and time. If the family is not known from the file,
   classify the page first with [[category:Document and page-type classification]].
4. Keep the original file and a record of every transformation applied. A later error can then be traced to the
   pre-processing step that caused it.

Pre-processing methods to look at, from the catalog:

- [[category:Document image pre-processing (orientation, deskew, dewarp, binarisation)]]

## 3. Read the text

Choose a reading method per route, and keep word boxes and confidences where the engine gives them:

- **Classic OCR on a CPU.** Engines in [[category:CPU-only OCR]] are small and easy to run in batch. Start with a
  classic engine as the baseline: [[entry:Tesseract]] is listed under Apache-2.0 with a footprint of 0.2 GB, and it
  is a common first step to measure everything else against.
- **Document vision-language models.** The entries in [[category:Document OCR and parsing (small VLMs)]] read a whole
  page and can return structure as text. They are usually larger than classic engines, so check fine numbers, tables
  and reading order on your own pages before choosing one.
- **Handwriting and marks.** Handwriting needs its own test set and a separate recogniser; see
  [[category:Handwriting recognition]]. Signatures, stamps and checkboxes are a detection task, see
  [[category:Marks, signatures, stamps and checkbox detection]].
- **Archives and papers.** Archive scans in old or non-Latin scripts need the models in
  [[category:Historical, archival and non-Latin-script OCR/HTR]]. Scholarly papers with reference lists are covered by
  [[category:Scholarly PDF and reference parsing]].

Score OCR separately from extraction. A character error rate on a sample of lines tells you whether the reading step
is good enough; field accuracy tells you whether the whole path is. Estimates of OCR quality that need no ground truth are in
[[category:OCR quality estimation and post-correction]].

## 4. Recover layout and tables

1. Detect regions (text blocks, titles, tables, figures) with [[category:Layout and table structure detection]], then
   set the reading order. Multi-column pages and sidebars break naive top-to-bottom order.
2. For tables, recover the cell grid, not only the text. Keep each cell's row and column index, its span across
   merged cells, and its bounding box. A table returned as one block of text loses the link between a value and its
   header.
3. Check the table against the page. Sum a column where a total exists, and check that the row count matches the
   visible rows. A table that passes the layout step but fails these sums needs review.
4. Keep the figures out of the text extraction. A chart read as text produces numbers without meaning; send charts to
   a chart-to-table step if they matter, see [[category:Chart and figure to data table]].

## 5. Extract to the schema

1. Use a schema-driven extractor. The catalog's [[category:Schema-driven structured information extraction]] and
   [[category:Receipt and invoice extraction to JSON]] entries include models trained for this task, for example
   [[entry:NuExtract 2.0 (2B, 4B, 8B)]], which is MIT for the 2B and 8B sizes and under a Qwen research licence for the 4B
   size, so check the size you use.
2. Constrain the output to the schema. Methods in [[category:Structured output, constrained decoding and samplers (Outlines, XGrammar, llama.cpp GBNF, antislop sampler, DRY/XTC)]]
   keep the output valid JSON and the right types; they do not make the values right.
3. Require a source for every value: the page number and the box or the text span it came from. A value with no
   source is a guess, and the pipeline should treat it as one.
4. Make absence explicit. Write null when a field is not on the page, and never let the extractor fill a required
   field from a similar field elsewhere in the document.
5. Handle multi-page records: a line item table that continues on the next page, or a header repeated on each page.

## 6. Validate with rules before trusting the model

Rules are cheap and catch errors a model cannot see. Write them per document family:

- **Format.** Dates in one calendar, money with a currency and a known decimal separator, identifiers with their check
  digits where the scheme has one.
- **Arithmetic.** Line items times quantity equal the line amount; line amounts plus tax equal the total. A mismatch
  sends the record to review, it is not silently corrected.
- **Consistency.** A date of issue is before the date of payment; a total matches the sum of the table; a name matches
  the one in the header.
- **Lookup.** The supplier or product code exists in the reference list. Unknown values go to review, not to the
  database.
- **Duplicates.** The same document in the batch or the archive, by content hash and by key fields.

Keep every rule and its result in the record. A reviewer who sees "total mismatch by a small amount" can often fix
the value in a second; a reviewer who sees a bare failure starts from zero. Run the checks over whole batches with a tool from
[[category:Dataframe and local analytics engines (pandas, Polars, DuckDB, Apache DataFusion, Ibis)]], and keep the rule set
as versioned code, using [[category:Dataset versioning and data validation (DVC, lakeFS, Great Expectations, Pandera)]]
where a schema check fits.

## 7. Route uncertain records to a person

- Send a record to review when a required field is missing, a rule fails, a confidence falls below a threshold set on
  a held-out set, or the document family is new.
- Show the reviewer the page crop beside the extracted value, the source span, and the rule that failed. Reviewers
  who check values against a text dump make the same mistakes as the model. Redact personal fields in the crop first, as section 9 describes.
- Sample some records that passed all checks each week. A pipeline that never reviews its passing records cannot
  show that the rules miss nothing.
- Store every correction with the original value and the reviewer's identity. Corrections are labelled data for the
  next round, and the rate of correction per family is the main monitoring signal. A labelling tool such as one in
  [[category:Data labelling, annotation and active-learning tools (Label Studio, CVAT, Whombat, Audino)]] can keep the
  queue and its history.

## 8. Evaluate on held-out documents

- **Profile first.** Before scoring, profile the extracted records with [[skill:explore-and-profile-data]] to find fields
  with unusual gaps, odd values or a sudden change within one batch.
- **Gold set.** Two people annotate a set of pages, and a third settles disagreements. Record the agreement rate,
  because a field where people disagree cannot be scored sharply.
- **Split by template or source.** Split by vendor, form template, scanner or batch, not by page. Pages from one
  invoice template in both train and test measure memory of the template, not extraction.
- **Baseline first.** Run a rule-based or OCR-plus-pattern baseline on the same set. Add a model only where the
  baseline fails, and report the gain per family.
- **Score per field.** Exact match after normalising spaces, case and currency symbols, reported per field, with
  missing and extra values counted separately. Score tables by cell, not by the whole table.
- **Error analysis by condition.** Group errors by scan quality, rotation, language, page count and family. The
  common cause is usually one condition, such as a faint second colour in a template.

Record the model file, the schema version, the rules version and the pre-processing settings with every result.
Without them the numbers cannot be reproduced when the pipeline changes. See [[skill:evaluate-llm-and-rag]] for
judging extracted answers that depend on context, and [[skill:evaluate-classic-ml]] for the rule and classifier side.

## 9. Protect personal data

Documents hold names, addresses, bank details and health information. Before logging, indexing or sending a
document to a reviewer, run detection and redaction over the text, see [[category:PII detection and scrubbing]].
Keep the original files under the retention rules of the owner, and check that the redaction step does not remove
the fields the schema needs. For personal data inside images, such as signatures, photos or handwritten names, use
[[category:Visual anonymisation and redaction]].

Document text is also untrusted input. A contract or web page can contain instructions aimed at the extractor. Keep
extraction separate from any tool that can act on the result, and apply the controls in [[skill:add-guardrails-and-safety]].

## Common mistakes

- Reading a born-digital PDF through OCR loses exact characters such as minus signs and decimal points. Use the text
  layer when it exists and is clean.
- Confusion between similar glyphs, such as zero and capital O or one and lowercase l, changes identifiers silently.
  Check identifiers with their own format rules.
- Ambiguous dates such as 03/04/12 need the document's locale; a schema field without a locale gives wrong days and
  months for some sources.
- A total that is correct in the table can be wrong in the header, and the reverse. Compare both.
- Multi-column pages and captions placed between columns produce text in the wrong order; the field values then
  come from the wrong neighbour.
- A missing field filled from a similar field elsewhere looks correct in a demo and fails in production.
- Scanned pages with a stamp over the total or a fold over a column need an image check, not only a text check.
- Batch scores that look stable can hide a new scanner or a new template that arrived in the last week. Track the
  scores by batch.
- Sending a whole page image to a model when a cropped region answers the question. The extra context costs memory and
  adds errors.

## Deliver

Give the asker:

- the pipeline stages in order, each with its method, one alternative, and the official link for any part named,
  since catalog text is third-party and the licence, size and supported languages must be confirmed on the official
  page;
- the schema outline, the validation rules by family, and the review routing rule;
- the evaluation plan: the gold set, the split, the baseline, and the per-field and per-condition scores to report;
- what was checked (catalog fields, the category coverage) and what was not (no document was run, no accuracy was
  measured, no licence was verified on an official page);
- what the library does not cover, such as hosted document services, legal retention requirements or the reviewer
  tool itself.

The report layout is in [[skill:present-findings-and-reports]]. Work through
[references/checklist.md](references/checklist.md) before reporting.
