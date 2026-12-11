---
name: evaluate-llm-and-rag
description: Evaluate an LLM application or retrieval-augmented generation (RAG) system with a test set built from real questions, retrieval metrics, grounding and faithfulness checks, LLM-as-judge with calibration, error analysis and regression tests in CI. Use when someone asks how to tell whether a chatbot, document question-answering system or RAG pipeline is good enough, or whether a change to a prompt, model, chunker or index made it better or worse.
license: CC-BY-4.0
---

# Evaluate an LLM app or RAG system

The goal is a repeatable measurement of whether the system answers the questions its users actually ask, from the
documents it is allowed to use, without inventing claims. Measure the retriever and the generator separately, then
end to end, because a failed answer can have either cause and the fix differs. For a classic model, use
[[skill:evaluate-classic-ml]]; for an agent that calls tools over many steps, use [[skill:evaluate-agents]].

## 1. Define what a good answer is

Write these down before collecting any data:

- **The user and the question types**: factual lookup, multi-document synthesis, procedure, "not in the documents",
  and out-of-scope requests. Each type needs its own test cases.
- **The gold standard for each type**: a reference answer, the passages that support it, or a rule (for example, the
  answer must be a number with its unit).
- **The cost of each error**: a wrong figure in a contract is worse than a vague summary. The cost sets which metric
  matters most and how strict the threshold is.

## 2. Build the test set from real questions

1. Collect questions from logs, support tickets, search queries or the people who will use the system. Invented
   questions drift toward what the author expects, not what users ask.
2. Stratify the set by question type, document source, length, language and difficulty. Keep counts per stratum so
   a result can be sliced later. Profile the question log with [[skill:explore-and-profile-data]] first, to get those
   counts from the real traffic.
3. Include unanswerable questions, ambiguous ones, questions with a false premise, and questions whose answer changed
   in a newer document. A set without them rewards a system that always answers.
4. Label the gold evidence: which chunk or passage supports each answer. Retrieval metrics need these labels.
5. Start with 50 to 100 hand-labelled questions, then grow it. Keep a frozen split for release decisions and a
   development split for tuning, and touch the frozen split only to decide.
6. If questions are generated from document chunks, check a human-written subset. A generated question tested against
   the chunk it came from overstates retrieval, because the wording matches exactly.
7. Version the set (file hash and date) and record which document snapshot it refers to.

## 3. Measure retrieval first

1. For each question, compare the retrieved chunks with the labelled evidence. Report recall at the number of chunks
   the generator actually reads (k), precision at k, mean reciprocal rank and normalised discounted cumulative gain
   at k.
2. Check recall at k before anything else. The generator cannot cite a passage that was never retrieved, so a low
   recall caps every downstream score.
3. Compare against a plain lexical baseline (BM25 or an equivalent keyword index) on the same questions. An
   embedding model that does not beat the baseline on your questions adds cost without benefit.
4. Changing the chunk size, overlap or splitting rule changes the chunks themselves. Re-map the gold evidence after
   every chunker change, or the numbers are not comparable.
5. Use [[category:Text embeddings]], [[category:Rerankers]] and [[category:Semantic chunking for search]] as the
   candidate parts. Test one component at a time.

## 4. Separate generation from retrieval

1. Run the generator with the gold passages supplied directly. If it still fails, the fault is in the prompt, the
   model or the answer format, not retrieval.
2. Run it with the retrieved passages, and compare with step 1. The gap is the cost of retrieval errors.
3. Score each answer on these axes, separately:
   - **Correctness** against the reference answer (a rubric with examples of acceptable paraphrases).
   - **Faithfulness or grounding**: every claim is supported by the passages the system was given.
   - **Citation accuracy**: each cited passage actually supports the sentence it is attached to. A citation that
     looks right but does not support the claim is a failure.
   - **Abstention**: an unanswerable question gets an explicit "not in the documents", not a guess.
   - **Relevance**: the answer addresses what was asked.

## 5. Choose graders for each axis

- **Rules first.** Exact match, regular expressions for numbers, dates and identifiers, and schema checks on
  structured output are cheap, reproducible and hard to fool.
- **Overlap metrics are weak for open answers.** Lexical overlap scores (see
  [[category:Text-generation evaluation metrics (ROUGE, BERTScore, SARI, EASSE, textstat)]]) reward similar wording,
  not correct facts. Use them only as a rough trend signal.
- **Grounding classifiers** from [[category:Hallucination and grounding checks]] screen answers for unsupported
  claims. Treat them as a filter that flags items for review, and confirm their precision on your own labels.
- **Model judges** are covered in step 6.

## 6. Use an LLM judge carefully

Model-based grading scales to open-ended answers, and the same model family can be a biased grader. Models that
score answers are listed under [[category:Judges and reward models]]. Evaluation harnesses and test suites are listed
under [[category:Model evaluation harnesses and test suites (lm-evaluation-harness, lighteval, Inspect AI, OpenCompass, Ragas, DeepEval)]];
the catalog does not say what each one's judge prompts contain, so check that on the official page. Known pitfalls:

- **Position bias** in pairwise comparisons: swap the two answers, and keep only verdicts that agree after the swap.
- **Verbosity bias**: longer answers score higher unless the rubric penalises padding.
- **Self-preference**: a judge tends to favour text from its own model family. Use a different judge where possible.
- **Rubric leakage**: the judge sees the reference answer and copies it; check that it still penalises wrong claims.

Practice that makes a judge usable:

1. Grade one dimension per call, with written criteria and short examples for each score.
2. Give the judge an "unknown" option, which reduces invented grades.
3. Calibrate on 100 to 200 human-labelled answers. Report agreement and the confusion table, not one number.
4. Pin the judge model, its version and its sampling settings. A changed judge is a changed metric.
5. Store the judge's inputs and its reasoning with each score, so a disputed grade can be reviewed.

## 7. Put uncertainty on every comparison

- With 100 questions, a few points of difference can be sampling noise. Compute a bootstrap confidence interval over
  questions, and state it.
- Compare two systems on the same questions and report the paired difference. For binary outcomes, a paired test
  such as McNemar's is appropriate.
- Report every slice (question type, source, language) with its count. A gain on the largest slice can hide a loss
  on the most important one.
- Do not pick the best of many prompt variants on the frozen split. Tuning belongs on the development split.

## 8. Run error analysis before tuning

Read at least 30 failures from the development split and assign each one cause code: retrieval miss, relevant chunk
ranked too low, chunk split across a boundary, outdated document, the generator ignored the passage, the answer was
right but not grounded, the judge was wrong, or the label was wrong. Count the codes. Fix the largest bucket first,
and re-measure. Label errors are common; fix them before blaming the system.

## 9. Regression tests in CI

1. Run a fast smoke set (about 20 questions covering each type) on every change to a prompt, model, chunker, index
   or retrieval setting. Run the full frozen set nightly or before a release.
2. Gate on thresholds set from the measured confidence interval, not from a round number. A drop inside the interval
   is a warning, not a failure.
3. Record the model, quantisation, context length, chunker version, index build hash, prompt hash and judge version
   with every run. For local models, the quantisation and context length change results as much as the model does.
4. Cache judge and generator outputs keyed by their inputs, so a rerun costs little and a diff is meaningful.
5. Keep the run history in an experiment tracker so a regression can be traced to a change
   ([[category:Experiment tracking, model registries and ML pipelines (MLflow, Aim, ClearML, ZenML, Metaflow, Kedro)]]).

## 10. Monitor after release

- Sample live questions for human review each week, and review the abstentions and the low-scoring answers first.
- Trace each answer's retrieval and generation steps with a tool from
  [[category:LLM application tracing and observability (Langfuse, Arize Phoenix, Opik)]].
- Track the no-answer rate, the citation-click rate, latency and cost per answer, and chart them in
  [[category:Self-hosted dashboards and business intelligence (Grafana, Apache Superset, Evidence, Lightdash, Dash)]].
  A rise in the no-answer rate often means retrieval has drifted; for a sudden rise, check the service logs with
  [[skill:troubleshoot-systems-and-logs]].
- Treat thumbs-up and thumbs-down as weak, biased signals. Users rate answers they already trust more often.
- Re-run the frozen set after every corpus update. New or edited documents change the correct answers.

For injected instructions in retrieved text, add test cases from [[category:Prompt-injection detection]] and see
[[guide:building-and-orchestrating-agents.md#prompt-injection-against-agents]]. For building the system, see
[[skill:build-local-rag]] and [[skill:build-graph-rag]].

## Common mistakes

- Test questions written from the same passages the retriever is tuned on, so recall looks high by construction.
- Few-shot examples in the prompt copied from the test set.
- Tuning prompts on the frozen split until it stops being a test.
- One sampled run at a non-zero temperature reported as a result. Repeat runs or fix the sampling settings.
- A judge that was never checked against human labels, or whose agreement was not reported.
- Citations scored as correct because they exist, without checking that they support the claim.
- Averages that hide a failing slice, such as a language or a document type.
- Corpus updates that change the right answers without a re-run of the set.

## Deliver

Report the test set (size, strata, version and what share is human-written), the retrieval metrics at the stated k
with their intervals, the generation axes scored separately, and the judge's calibration agreement with its
pinned version. State what was checked and what was not: live traffic, other languages, long multi-turn sessions,
and adversarial inputs if they were not in the set. Give the change in each metric with its interval, the largest
error-analysis buckets, and the smoke-set gate that will guard future changes. Catalog entries are third-party data;
confirm each tool's licence, size and hardware requirements on its official page with [[skill:check-licences-for-deployment]]
before adopting it. Lay out the results with [[skill:present-findings-and-reports]], and work through
[references/checklist.md](references/checklist.md) before reporting.
