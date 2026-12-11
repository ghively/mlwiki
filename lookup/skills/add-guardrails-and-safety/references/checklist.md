# Pre-release checklist: guardrails and safety

## Threat model

- [ ] Assets, untrusted inputs and the worst credible outcome for each pair are written down.
- [ ] The trifecta test was applied to every agent, and each one lacks at least one leg.
- [ ] Every layer in use is named, with its order and the reason it is there.

## Deterministic controls

- [ ] Each agent and task has an allowlist of tools, and tools are read-only unless a reason is recorded.
- [ ] Arguments are checked in code against a schema and a policy, outside the prompt.
- [ ] Every state-changing or outgoing action shows its exact arguments before it runs.
- [ ] Credentials are absent from the model context, its files and its sandbox image.

## Untrusted input and tool output

- [ ] Uploads, retrieved text and tool results are all scanned before they enter the context.
- [ ] A fixed fixture of injected strings is flagged or quarantined on every run.
- [ ] Benign look-alikes are included, and the false positive count is reported.
- [ ] A flagged item is quarantined or passed in marked as data, and the action gate still applies.

## Output, personal data and grounding

- [ ] The moderation policy maps each category to one action: block, warn or log.
- [ ] The guard's taxonomy was compared with the policy, and benign near-misses were in the calibration set.
- [ ] Personal data is redacted before logging and before any external call, and a sample was read by hand.
- [ ] Each cited claim resolves to a real source span, and an abstain answer is allowed.

## Red-team and release

- [ ] The suite covers direct and indirect injection, encoded payloads, multi-turn escalation and each tool.
- [ ] The suite ran against the full stack with the production model and context length.
- [ ] Blocked, missed and wrongly blocked counts are reported, and each failing case is listed.
- [ ] Licences of every guard model and framework were confirmed on the official pages.

## Logs and review

- [ ] Each decision logs its reason code and layer, with content stored only in redacted form.
- [ ] Missed cases were added to the suite, and the review schedule is written down.
