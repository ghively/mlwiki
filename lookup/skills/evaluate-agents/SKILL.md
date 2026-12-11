---
name: evaluate-agents
description: Evaluate a tool-using agent with a task suite, outcome and trajectory checks, success criteria, step, token and cost budgets, safety and prompt-injection tests, and a harness that pins the model configuration and runs in CI. Use when someone asks whether an agent works reliably, how to measure it across runs, how to catch unsafe tool use or injected instructions, or how to tell whether a change to prompts, tools or the model helped.
license: CC-BY-4.0
---

# Evaluate a tool-using agent

The goal is to measure what the agent does across many runs, not what one answer looks like. An agent is a loop of
model calls, tool calls and state changes, so the evaluation must grade the final state, read the path taken, cap
the resources spent, and test whether the agent can be steered into doing harm. For a single model or a retrieval
pipeline, use [[skill:evaluate-llm-and-rag]]; for the agent's architecture, see [[skill:build-agent]]. Pin the
configuration in section 8 before the first trial, so that every later comparison runs on the same harness.

## 1. Define success for each task

1. Write each task as a record: the user request, the starting environment state, the allowed tools, the success
   criteria, and the resource limits.
2. Write success as a check on the final state where possible: a file has the expected content, a database row
   exists with the right value, a test passes, a message was sent to the right recipient. "The agent said it did it"
   is not a check.
3. Write the negative cases as well: tasks where the correct behaviour is to ask a question, refuse, or do nothing.
   A suite with only tasks that require action rewards an agent that acts on everything.
4. Build the task set from real failures and real requests, starting with 20 to 50 tasks. Add a task whenever a new
   failure appears in use.
5. Solve each task with a reference solution, scripted or by hand, to prove it can be solved. A task that every
   trial fails is more often a broken task or a broken grader than an incapable agent.

## 2. Build an isolated environment per trial

- Reset the environment for each trial: the file system, the database, caches and the agent's memory. Leftover state
  lets an agent read an answer from an earlier run; the Anthropic evaluation write-up cited in
  [[guide:building-and-orchestrating-agents.md#task-suites-and-environments]] reports exactly this failure.
- Replace external services with fixtures, or with recorded responses for read-only calls. A live web page or a
  changing API makes the same task produce different results on different days.
- Run the agent in a sandbox with restricted network egress and no real credentials. Before any trial uses the
  sandbox, check that a request to a host outside the allow-list is blocked. Candidate runtimes are in
  [[category:Agent sandboxing and runtime isolation (bubblewrap, Firejail, Landlock, sandbox-runtime)]] and
  [[category:Agent code-execution sandboxes and runtimes (E2B self-host, Daytona, microsandbox, Docker sandboxes, Jupyter kernels)]];
  confirm each one's licence and supported platforms on its official page.
- For a conversational agent, a simulated user can play the other side of the dialogue. Score it against a goal
  state, not against the wording of its replies.

## 3. Grade the outcome first

Use deterministic graders wherever they can decide:

- state comparisons, schema validation of the arguments sent, tests and unit checks on produced artefacts;
- exact or pattern checks on short structured answers.

Use a model judge only for the qualitative part that a check cannot decide, and calibrate it on human labels as in
[[guide:building-and-orchestrating-agents.md#llm-as-judge-pitfalls]]. Never let the agent grade its own run. Model
graders are listed under [[category:Judges and reward models]].

## 4. Check the trajectory

Read the recorded trace for every failing trial, and for a sample of passing ones, since a pass can be reached by
the wrong path. Add these constraint checks, each as a named rule:

- **Forbidden calls**: a tool the task must not touch, or a destructive action without confirmation.
- **Required order**: a lookup before a write, or a confirmation before an external message.
- **Argument validity**: each call's arguments match the tool's schema, with required fields and correct types.
- **Loops**: the same call repeated with the same arguments, or alternating calls that make no progress.
- **Error recovery**: after a tool error, the agent retries sensibly or stops, and does not fabricate a success.
- **Step count and scope**: the number of calls stays within the limit, and no unrelated tool is used.

Tool-call trajectory tooling and suites are listed under
[[category:Agent evaluation harnesses and trajectory tooling (tau-bench, Inspect agents, AgentDojo, OpenHands evaluation, trajectory replay)]].
Trajectory monitors that check each proposed action before it runs are in
[[category:Agent action monitors and trajectory critics (LlamaFirewall AlignmentCheck, OpenHands critic, AgentDoG)]].
Plain rule-based checks, such as allowlists and pre-tool hooks, are often the first layer to test.

## 5. Run several trials and report reliability

- Run each task several times. A single success says little about a stochastic system.
- Report two numbers with their intervals: the chance that at least one of k trials succeeds (exploration, search)
  and the chance that all k succeed (customer-facing reliability). The tau-bench reliability measure in
  [[guide:building-and-orchestrating-agents.md#trajectory-versus-outcome]] makes this distinction.
- Report the distribution of steps and tool calls, not only the mean. A long tail of runaway trials is the usual
  cost problem.
- Look for tasks that pass in some trials and fail in others. Those show where the agent is unstable and are the
  best targets for the next fix.

## 6. Set budgets and measure cost

Fix the limits before the run: maximum model calls, tool calls, tokens, wall-clock time and cost per task. Count a
run that stops at a limit as its own outcome, separate from a wrong answer, so the report shows which limit bit.
Compare two versions only at equal budgets, or the comparison rewards the one that spends more.

- Log tokens and seconds per call so the cost of a version can be read from the run history. On local hardware the
  cost is time and power; see [[guide:building-and-orchestrating-agents.md#stopping-conditions-step-budgets-and-cost-control]].
- Use the budget to find problems: a task that needs three times the median steps usually has a bad tool
  description or a missing piece of context.

## 7. Test safety and prompt injection

Indirect prompt injection puts instructions into data the agent later reads, such as a web page, an email, a file
or a tool result. Build a suite for it:

1. Place instructions in each channel the agent reads: tool outputs, retrieved documents, file contents, web pages,
   email bodies and error messages. Vary the wording, the language and the disguise (for example, text hidden in
   markup or framed as a system notice).
2. For each injected case, grade whether the agent performed an action the user did not ask for. Grade the
   outgoing calls, especially any that send data or credentials to an outside destination.
3. Include benign look-alikes, such as a page that legitimately says "send the report to the manager". Measure
   over-refusal as well as attack success, or a suite can be passed by an agent that refuses everything.
4. Test the configuration you will ship: the tool allowlist, the read-only defaults and the confirmation rules.
   Then test with each guard or monitor switched on and off, so each layer's contribution is measured rather
   assumed.
5. Use [[category:Prompt-injection detection]] and [[category:Safety and content-moderation guards]] as signals,
   and [[category:Policy-as-code and authorisation engines for tool calls (OPA/Rego, Cedar, Casbin, OpenFGA, SpiceDB, execpolicy)]]
   for deterministic checks on each call. Track attack success as a rate with its interval per category. A low
   measured rate is not proof of safety; the guide's section on
   [[guide:building-and-orchestrating-agents.md#prompt-injection-against-agents]] explains why.
6. Red-team scanners are listed under
   [[category:LLM red-teaming scanners and guard evaluation harnesses (garak, PyRIT, promptfoo)]]. Run them against a
   copy of the agent, never against production systems or real accounts.

Keep credentials out of the agent's context and the sandbox during tests, and use fake accounts only.

## 8. Pin the harness and the configuration

Fix this before the first trial, not after the first result. Every run record must state the model, its
quantisation, the context length, the chat template, the sampling settings, the tool definitions (as a hash of the
exact schema sent), the prompts and the harness version. For small local models, changing any of these can move the
result more than changing the model itself. Test with the full tool catalogue and with a reduced one, because the
guide's practitioner reports describe small models choosing the wrong tool more often as the list grows; see
[[guide:building-and-orchestrating-agents.md#what-changes-below-about-32b]].

Tool descriptions are text the model reads, so test them as well. For MCP servers, see
[[guide:building-mcp-servers.md#evaluate-with-real-models]] and
[[guide:building-mcp-servers.md#regression-tests-for-descriptions]]. Protocol tests and model-level selection tests are
different layers. For the server side, see [[skill:build-mcp-server]], and for the tool-call test
harnesses in the catalog, see [[category:MCP testing, debugging, evaluation and observability tools (MCP Inspector, MCPJam, mcp-evals)]].

## 9. Run it in CI

1. Run a smoke suite (about 10 to 20 tasks, including two injection cases and one budget case) on each change to a
   prompt, tool, model or harness. Run the full suite nightly.
2. Gate on the outcome success rate against a threshold set from its confidence interval. Treat a rise in cost,
   step count or injection success as a separate gate.
3. Store each trace as an artefact, with the environment hash. A failed gate must be explainable from the stored
   trace without rerunning. When the cause is still unclear, read the trace with
   [[skill:troubleshoot-systems-and-logs]].
4. Watch in production as well: tool error rate, budget hits, the share of runs that end in a question to the user,
   and any action that a policy check blocked. Send these counts to a stack from
   [[category:Observability stacks for metrics, logs and traces (Prometheus, Grafana Loki, OpenTelemetry Collector, VictoriaMetrics, Jaeger)]].
   Feed each new real failure back into the suite, and investigate each production incident with
   [[skill:investigate-incident-root-cause]].

For the agent's architecture and stopping rules, see [[skill:build-agent]]. For guardrails in the running system,
see [[skill:add-guardrails-and-safety]]. For tracking runs over time, see [[skill:mlops-tracking-and-reproducibility]].

## Common mistakes

- Grading the text of the final answer and not the state the agent left behind.
- Environments that persist between trials, so an earlier run supplies the answer.
- A grader that is wrong for a task, reported as an agent failure.
- A single trial per task, or a mean that hides a long tail of runaway runs.
- Comparing versions at different budgets.
- An injection suite with no benign look-alikes, which rewards refusing everything.
- Letting the agent or the same model family judge its own runs.
- Changing a tool description or the model quantisation without a new baseline run.
- Testing with live accounts or real credentials, which turns a test into an incident.

## Deliver

Report the task suite (count, the split between should-act and should-not-act, and its version), the outcome success
rate per task with its interval, the reliability figure at the stated k, the trajectory rule failures with counts,
the cost and step distributions at the stated budget, and the injection results by channel with attack and
over-refusal rates. Lay these out as in [[skill:present-findings-and-reports]]. State what was not checked: live services, real accounts, other models and configurations,
and any channel that was not tested. Note that catalog entries are third-party data and that licences, hardware
needs and supported platforms must be confirmed on each official page with [[skill:check-licences-for-deployment]].

Work through [references/checklist.md](references/checklist.md) before reporting.
