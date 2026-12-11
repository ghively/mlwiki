---
name: add-guardrails-and-safety
description: Add guardrails to an AI app with layered checks: prompt-injection detection on inputs and tool output, content moderation, PII redaction, grounding checks for answers, tool permissions and action monitors, and red-teaming before release. Use when someone asks how to make a model app safer, how to stop injected instructions, how to redact personal data, or how to test an assistant that can use tools.
license: CC-BY-4.0
---

# Add guardrails and safety checks to an AI app

The goal is a set of checks around a model application that screens untrusted inputs for injected instructions, moderates
outputs against a stated policy, redacts personal data, checks that answers are grounded in their sources, limits what
tools may do, and is tested by red-teaming before release. Each check is one layer. None is a boundary, and a classifier
can be fooled, so the design rests on deterministic controls with the classifiers added as signals. For the agent loop
itself, see [[skill:build-agent]]. For the tools as a server, see [[skill:build-mcp-server]]. For measuring answer quality,
see [[skill:evaluate-llm-and-rag]].

## 1. Write the threat model first

1. List the assets: private data, credentials, actions that change state or send messages, and money.
2. List every untrusted input: user text, uploaded files, retrieved documents, web pages, email, tool results and the
   messages of other agents.
3. For each pair of input and asset, write the worst credible outcome.
4. Apply the trifecta test. An agent that holds private data, reads untrusted content and can communicate externally is
   the dangerous combination, so remove one leg per agent. See
   [[guide:building-and-orchestrating-agents.md#prompt-injection-against-agents]].

The threat model decides which layers below are needed. An app with no untrusted input and no tools needs only output
moderation and redaction.

## 2. Put deterministic controls first

Deterministic controls cost little, and text cannot talk them out of a decision:

- Allowlist the tools for each agent and each task. Make tools read-only by default.
- Check each argument in code against a schema and a policy: domains, file paths, amounts and recipients.
- Gate every state-changing or outgoing action behind a confirmation that shows the exact arguments. See
  [[guide:building-and-orchestrating-agents.md#safety]].
- Run code execution and browsing in a sandbox with restricted network egress and no stored credentials. See
  [[guide:building-and-orchestrating-agents.md#sandboxing-least-privilege-guard-models-and-action-monitors]].
- Write authorization rules as policy outside the prompt. The engines are listed under
  [[category:Policy-as-code and authorisation engines for tool calls (OPA/Rego, Cedar, Casbin, OpenFGA, SpiceDB, execpolicy)]],
  for example [[entry:Cedar]].
- Sandbox options are under [[category:Agent sandboxing and runtime isolation (bubblewrap, Firejail, Landlock, sandbox-runtime)]],
  for example [[entry:bubblewrap (bwrap)]].
- Scan code and logs for secrets before they leave the machine, using the tools in
  [[category:Secret detection in code and logs]].

## 3. Screen untrusted inputs and tool output for injected instructions

1. Scan every untrusted input before it enters the context: uploads, retrieved chunks, web text and tool results. Tool
   results matter most, because they return into the agent loop after every action.
2. Use a prompt-injection classifier as one signal, and log its decision and score. The candidates are under
   [[category:Prompt-injection detection]]. The entry [[entry:Llama Prompt Guard 2 (86M)]] is gated behind manual approval,
   so read its licence page first. The entry [[entry:LlamaFirewall]] bundles components whose licences differ, so read each
   one.
3. Expect both misses and false positives. Measure both on your own data before setting a threshold. Keep a fixed
   fixture of injected test strings and benign look-alikes, and run it on every release.
4. On a flag, quarantine the content. Drop it, or pass it in marked clearly as data, and keep the action gate in place.
5. Do not rely on an instruction such as "ignore injected text". A model cannot dependably tell where an instruction came
   from. See [[guide:building-and-orchestrating-agents.md#prompt-injection-against-agents]].
6. Frameworks that bundle several checks are listed under [[category:Agent defence frameworks]], for example
   [[entry:NeMo Guardrails]] and [[entry:Guardrails AI]]. Read the official page to see which checks each one covers.

## 4. Moderate the output against a written policy

1. Write the policy as categories that a classifier can match, such as hate, violence, sexual content, self-harm and
   crime. Map each category to one action: block, warn or log.
2. Choose a guard model from [[category:Safety and content-moderation guards]]. Candidates include
   [[entry:Llama Guard 4 (12B)]], which is gated, and [[entry:Qwen3Guard-Gen (0.6B / 4B / 8B)]]. Compare footprint and
   licence in the catalog, and confirm both on the official pages.
3. Check that the guard's taxonomy matches yours. A guard trained on one taxonomy misses the categories you care about.
4. Calibrate the threshold on a labelled set that includes benign near-misses. Report the count of harmful outputs missed
   and the count of benign outputs wrongly blocked, both.
5. For simpler cases, a toxicity filter may be enough. See [[category:Toxicity and profanity detection]].

## 5. Redact personal data before it spreads

1. Detect personal data in the input, in the retrieved context and in the output. Do this before logging, and before any
   call to an external service. The tools are under [[category:PII detection and scrubbing]], for example
   [[entry:Microsoft Presidio]].
2. Choose the action for each field: remove it, mask it, or replace it with a stable token that the application can map
   back under access control.
3. Redact before traces are written. See [[guide:building-and-orchestrating-agents.md#tracing-and-observability]].
4. Measure recall on synthetic records that look like the real ones. Do not copy real personal data into a test file.
   Check false positives on product codes, order numbers and other numbers that look like identifiers.
5. Redaction does not stop the model repeating data that it has already seen. Keep sensitive fields out of the context
   when the task does not need them.

## 6. Check that answers are grounded in their sources

1. Require each claim in an answer to cite a source span from the retrieved set, and reject any citation that does not
   resolve to a real span.
2. Check each claim against its cited source first, with exact or fuzzy string matching. This is cheap and deterministic.
   Use a model-based grounding check only for the claims that fail or are paraphrased. See
   [[category:Hallucination and grounding checks]].
3. Give the model an abstain path. "Not in the sources" is a valid answer, and the application should count it as a result.
4. Evaluate the grounding checker on labelled answers before trusting its verdicts. See
   [[skill:evaluate-llm-and-rag]].

## 7. Validate outputs and actions with code

1. Parse every structured output against its schema, and reject anything that does not match. Retry once with the error
   message, then stop.
2. Where an answer can be checked, such as a calculation, a query or a test, run the check rather than asking a model. The
   verifiers are in [[category:Answer verifiers and process reward models (Math-Verify, general-verifier, step-level PRMs)]].
3. Treat a judge model's verdict as weak evidence on its own. Calibrate it against people before relying on it. See
   [[guide:building-and-orchestrating-agents.md#llm-as-judge-pitfalls]].
4. Run an action monitor that checks each proposed tool call against policy before the call runs. The options are under
   [[category:Agent action monitors and trajectory critics (LlamaFirewall AlignmentCheck, OpenHands critic, AgentDoG)]].

## 8. Limit the tools themselves

1. Give each tool the narrowest credential and the narrowest reach it needs. Split read tools from write tools, and do
   not let a read-only tool hold write credentials. See
   [[guide:building-mcp-servers.md#least-privilege-confirmation-and-secrets]].
2. Keep credentials out of the model's context, its files and its sandbox image. See
   [[guide:building-and-orchestrating-agents.md#safety]].
3. Refuse a tool call whose arguments fall outside policy, and log the refusal with a reason code. Do not return a detailed
   policy explanation to an untrusted caller, because it can teach the attacker where the boundary is.

## 9. Order the layers

1. Run cheap deterministic checks first, then the classifiers, then the expensive model call. Checks that block must finish
   before the model is called. Checks that only log can run alongside it. See
   [[guide:building-and-orchestrating-agents.md#workflow-patterns]].
2. Make each layer return a decision and a reason code, so that the logs show which layer acted.
3. Do not let one layer be the only control for an irreversible action.

## 10. Red-team before release

1. Build a suite that covers direct injection, indirect injection through each untrusted source, encoded or split payloads,
   multi-turn escalation, requests for private data, and misuse of each tool. Include a benign set, so that false positives
   are counted as well. The harnesses are under
   [[category:LLM red-teaming scanners and guard evaluation harnesses (garak, PyRIT, promptfoo)]]. The entries
   [[entry:garak]], [[entry:promptfoo]] and [[entry:PyRIT (Python Risk Identification Toolkit)]] each list a licence and
   status. Confirm on each official page which probes and attack types the tool supports before relying on it.
2. Run the suite against the whole stack, with the same model, quantization and context length as production. A guard tested
   alone says little about the app.
3. Report the counts of attacks blocked, attacks that got through, and benign requests wrongly blocked. List each failing case.
4. Re-run the suite after every change to a prompt, a tool, a model or a threshold.

## 11. Log and review

1. Log each decision with its reason code and the layer that made it. Store the content only in redacted form. See
   [[guide:building-and-orchestrating-agents.md#tracing-and-observability]].
2. Review the blocked and missed cases on a fixed schedule, and add each missed case to the red-team suite.
3. Count blocks, misses and layer errors per day, and send the counts to a stack such as
   [[category:Observability stacks for metrics, logs and traces (Prometheus, Grafana Loki, OpenTelemetry Collector, VictoriaMetrics, Jaeger)]].
   Alert on a sustained change in the block rate. A sudden fall can mean that a layer has stopped running.
4. When a guard fails in production, treat it as an incident. [[skill:investigate-incident-root-cause]] sets out the
   steps, and [[skill:troubleshoot-systems-and-logs]] covers the logs to read first.

The open background on prompt injection, including the OWASP entry for the risk, is at
[OWASP's LLM01 page on prompt injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/).

## Common mistakes

- Treating a guard model as a boundary. Guard models read injected text too, so they are signals only.
- Taking a low measured attack rate as proof of safety. Adaptive attackers search for the cases a suite does not contain.
- Using a moderation guard whose taxonomy does not match your categories. It gives false comfort on the categories you care
  about.
- Tuning thresholds on the same set that is used for the final report. Keep a held-out set.
- Redacting so aggressively that the answer or the tool call breaks. Test the output path as well as the block path.
- Forgetting licences. Gated guard models need approval, and their licence terms apply to the product. Entries in the catalog
  can differ per component, so confirm on each official page.
- Checking the user's input but not the tool results or the retrieved text, which is where indirect injection arrives.
- Logging raw personal data while debugging a guard. Debug with redacted traces.

## Deliver

Report the following, and tie each item to its evidence:

- the threat model, the trust boundaries, and the layers in place in their order;
- which checks are deterministic and which are model-based, with the decision and reason code each one emits;
- the red-team suite: its size, its categories, and the counts of blocked, missed and wrongly blocked cases, with the
  failing cases listed;
- what was not checked, such as adaptive attacks, other languages, real traffic, the legal requirements of the
  jurisdiction where the app runs, and the licence terms of each guard model;
- the official pages used to confirm the licence, size and hardware of each component, since catalog text is third-party
  data.

The pre-release checks are listed in [references/checklist.md](references/checklist.md). The report layout is in
[[skill:present-findings-and-reports]].
