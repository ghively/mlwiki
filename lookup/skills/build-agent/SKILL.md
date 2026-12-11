---
name: build-agent
description: Build a tool-using agent with a small local model: choose the pattern (single call, workflow, loop or team), design the tools, manage memory and context, set stopping rules, and decide between a framework and a hand-written loop. Use when someone asks how to make a model call tools over several steps, which agent pattern fits a task, or whether to adopt an agent framework.
license: CC-BY-4.0
---

# Build a tool-using agent with a small local model

The goal is the simplest system that completes the task reliably on the user's own machine: a model that chooses tool
calls, a code loop that runs them under hard limits, and a test that shows the loop works before anything is added. An
agent is the last rung of the design, not the first. If the steps are known in advance, build a workflow instead. For one
model call that returns a schema, see [[skill:build-ai-backend-api]]. For choosing one model, see
[[skill:choose-local-model]]. For a set of parts across many steps, see [[skill:design-ml-pipeline]].

## 1. Define the task and its success test

1. Write the task as one sentence, with an example input and an output that a checker can verify: a file changed, a row
   written, an answer that matches a cited source.
2. List the tools the task may need and mark each action that cannot be undone.
3. Collect 20 to 50 tasks drawn from real requests. Include cases where the agent should act and cases where it should
   refuse, ask or stop. A set with only the first kind produces an agent that acts on everything. See
   [[guide:building-and-orchestrating-agents.md#task-suites-and-environments]].
4. For each task, decide which check is deterministic: a test, a schema, or a comparison of the final state. Grade the
   outcome first, and read the transcript only to diagnose failures. See
   [[guide:building-and-orchestrating-agents.md#trajectory-versus-outcome]].

## 2. Pick the simplest pattern that passes

Climb the ladder and stop at the first rung that passes the task suite:

1. One prompt, with retrieval and examples if needed.
2. A fixed chain of calls with code checks between steps.
3. A router that sends the input to a specialised prompt or model.
4. Parallel calls for independent subtasks, or voting where errors are expensive.
5. A single agent loop with a small toolset and a step budget.
6. Orchestrator and workers, or several agents, only when one agent cannot hold the prompt or the toolset.

The workflow patterns are in [[guide:building-and-orchestrating-agents.md#workflow-patterns]], and the ladder is in
[[guide:building-and-orchestrating-agents.md#choosing-the-simplest-pattern-that-works]]. Use
[[guide:building-and-orchestrating-agents.md#when-not-to-build-an-agent]] as the test for rung 5. A cheap model that
escalates to a larger one on low confidence is a cascade, listed under
[[category:Small-model cascades and escalation (answer cheaply, escalate on low confidence)]].

## 3. Confirm that the model and server can call tools

Many failures labelled "the model cannot use tools" are serving mismatches. Before building on a model:

1. Serve it with the runtime the machine will use. Check whether that runtime returns tool calls as structured data. The
   runtimes are listed under
   [[category:LLM inference engines and OpenAI-compatible local servers (llama.cpp, Ollama, vLLM, SGLang, MLX-LM, ExLlamaV3, mistral.rs)]].
2. Check that the chat template renders tool definitions and tool results, and that the tool-call parser matches the
   model family. See [[guide:building-and-orchestrating-agents.md#chat-templates-and-tool-call-parsers]].
3. Send one tool call end to end to a fake tool, and read the raw request and the raw response.
4. Set the context length explicitly. Local runtimes can default to a window smaller than the model supports.
5. Repeat steps 2 and 3 whenever the model changes, even within one family, because fine-tunes often change the markup.

Find candidates with `find_models(` using the tool-calling job in plain words, then run `check_licences(` on the
shortlist. The entries in [[category:Tool / function calling small LLMs]] are candidates, not rankings. Check each
licence, status and footprint on its official page before use.

## 4. Design the tools

Tools are the interface the model reads, so design them as carefully as the prompt:

- Keep the active set small. Five to ten tools per agent is a common starting point for small models, with the rest
   hidden behind a routing step or per-task profiles. This is community practice, not a measured result. See
   [[guide:building-and-orchestrating-agents.md#fewer-and-simpler-tools]]. Methods that pick the tools for each step are
   in [[category:Tool and skill retrieval for agents]].
- Give each tool one verb-noun name and a description that says when to use it and when not to.
- Keep parameters flat: few required fields, enum values for closed choices, one example value per parameter, and units
  in the name (for example `timeout_seconds`).
- Make arguments hard to get wrong. Use absolute paths and IDs that the model can copy from an earlier result.
- Prefer a workflow tool to a thin wrapper when the model would otherwise need several calls to finish one step.
- Return short results. Truncate large output and say how to narrow the query. Return errors as normal results that the
  model can read and fix, with the expected format in the message.
- Validate every argument in code before the call runs. Constrained decoding can guarantee the syntax of a call, but it
  cannot choose the right tool or the right value. See
  [[guide:building-and-orchestrating-agents.md#constrained-decoding-and-grammars-for-tool-calls]] and
  [[category:Structured output, constrained decoding and samplers (Outlines, XGrammar, llama.cpp GBNF, antislop sampler, DRY/XTC)]].

If the same tools should be offered to other clients, serve them with [[skill:build-mcp-server]].

## 5. Write the loop by hand, then decide on a framework

A multi-step agent is a loop: ask for the next action, validate it, run it, append the result, and repeat. Write this
loop first, with an explicit schema for each tool and a log of every raw request and response. See
[[guide:building-and-orchestrating-agents.md#start-with-the-plain-loop]].

Adopt a framework only for a specific gain, such as persisted graph state, or a runtime that already parses the model's
tool calls. Compare frameworks by their core abstraction (graph, crew, code agent or typed program), not by popularity,
and check release history and any maintenance banner. See
[[guide:building-and-orchestrating-agents.md#what-the-frameworks-actually-differ-on]] and
[[guide:building-and-orchestrating-agents.md#maintenance-signals-to-check]]. Keep the tools, prompts and state outside the
framework so it can be replaced. See [[guide:building-and-orchestrating-agents.md#lock-in-and-abstraction-cost]].

The candidates are in [[category:Agent frameworks and SDKs that work with local models (LangGraph, LlamaIndex, smolagents, PydanticAI, CrewAI, AG2, Haystack, Agno)]],
for example [[entry:smolagents]] and [[entry:LangGraph]]. Their catalog rows give licence and status only, so read the
official pages for the abstraction each one uses.

## 6. Set stopping rules that do not depend on the model

Every loop needs an exit that code controls:

- A hard step cap per task, plus a token budget and a wall-clock budget. See
  [[guide:building-and-orchestrating-agents.md#stopping-conditions-step-budgets-and-cost-control]] and
  [[guide:building-and-orchestrating-agents.md#timeouts-and-budgets]].
- A terminal action. The final answer must be a structured object that code validates before it is returned.
- Repeated-failure detection. Stop when the same tool call with the same arguments repeats, or when the same error recurs.
- Escalation on policy errors. A permission refusal should stop the loop and go to a person, not trigger a search for
  alternative tools.

A minimal shape, in pseudocode:

```text
for step in range(MAX_STEPS):
    action = next_action(messages)            # one model call, constrained envelope
    if action.kind == "final":
        return validate_answer(action.answer) # deterministic check
    key = (action.tool, canonical(action.args))
    repeats[key] += 1
    if repeats[key] > 2:
        return stop("repeated call")
    check_args(action)                        # schema and policy, in code
    messages.append(run_tool(action))
return stop("step budget reached")
```

## 7. Manage memory and context

- Treat the context window as a budget, and log its size at each step. See
  [[guide:building-and-orchestrating-agents.md#what-enters-the-context-window-at-each-step]].
- Clear old tool output once the model has used it. Summarise only with a prompt that favours recall, and keep the user's
  goal verbatim. See [[guide:building-and-orchestrating-agents.md#trimming-summarising-and-compacting-tool-results]].
- Keep a short notes file with the goal, what is done, open questions and key facts. Re-read it at the start of each step.
  See [[guide:building-and-orchestrating-agents.md#scratchpads-and-notes-files]].
- Keep always-loaded memory small. Retrieve everything else on demand, and store the location of each source as well as
  the extracted text. See [[guide:building-and-orchestrating-agents.md#short-term-and-long-term-memory]] and
  [[guide:building-and-orchestrating-agents.md#retrieval-as-memory]].
- Adopt a memory framework only when storage or retrieval is the real bottleneck. The options are in
  [[category:Agent memory and context-engineering frameworks (Letta, mem0, Zep Graphiti, Cognee, LangMem, A-MEM)]]. For
  search over documents, see [[skill:build-local-rag]].

## 8. Gate the actions that cannot be undone

- Put approval in code at the tool boundary. A prompt that says "ask before deleting" is advice to the model. A tool that
  refuses without an approval record is a control. See
  [[guide:building-and-orchestrating-agents.md#interrupts-and-approval-gates]].
- Show the approver the exact arguments, not the model's summary. Re-check the state before running an approved action,
  because data can change during a long pause.
- Treat any free text a reviewer adds as untrusted before it returns to the prompt.
- Express the allowed calls as a policy that code evaluates, using an engine from
  [[category:Policy-as-code and authorisation engines for tool calls (OPA/Rego, Cedar, Casbin, OpenFGA, SpiceDB, execpolicy)]].
  Run any code the agent writes inside a sandbox, such as one from
  [[category:Agent sandboxing and runtime isolation (bubblewrap, Firejail, Landlock, sandbox-runtime)]] or
  [[category:Agent code-execution sandboxes and runtimes (E2B self-host, Daytona, microsandbox, Docker sandboxes, Jupyter kernels)]].
  The guide's section on [[guide:building-and-orchestrating-agents.md#sandboxing-least-privilege-guard-models-and-action-monitors]]
  covers least privilege.
- Keep reads autonomous. Gate writes that spend money, send messages or delete data.

## 9. Make state durable

- Save progress after each successful step, so that a crash resumes from the last good step rather than the start. See
  [[guide:building-and-orchestrating-agents.md#resuming-after-a-crash]].
- Make write tools idempotent, or pass an idempotency key, so that a retry does not repeat the action. See
  [[guide:building-and-orchestrating-agents.md#retries-and-idempotent-tools]].
- For runs that last minutes or days, consider a durable execution engine, listed under
  [[category:Durable execution and workflow engines for agents (Temporal, Restate, DBOS, Hatchet, Inngest, LangGraph checkpointers)]].

## 10. Add more agents only when one cannot do the job

Read [[guide:building-and-orchestrating-agents.md#when-multiple-agents-help-and-when-they-hurt]] before adding a second
agent. Give each worker an objective, an output format, a narrow tool set and a clear boundary. Pass artifacts between
agents rather than whole transcripts. See
[[guide:building-and-orchestrating-agents.md#passing-state-and-artifacts-instead-of-transcripts]]. Team shapes that
suit small specialist models are in
[[category:Pipelines and teams of small specialist models (orchestrator and workers, compound systems)]]. Framework
support for supervisor, swarm and handoff patterns is listed in
[[category:Multi-agent orchestration frameworks (supervisor, swarm, handoffs, group chat: LangGraph, CrewAI, AutoGen/AG2, OpenAI Agents SDK, CAMEL, MetaGPT)]].

## 11. Test, trace and serve

- Run each task several times, and read failing transcripts before trusting any score. Report the number of runs. For
  the full evaluation method, see [[skill:evaluate-agents]]. A harness for running the task suite is listed in
  [[category:Agent evaluation harnesses and trajectory tooling (tau-bench, Inspect agents, AgentDojo, OpenHands evaluation, trajectory replay)]].
- Trace every model call and tool call, with arguments and results. Redact private data before the traces are stored. See
  [[guide:building-and-orchestrating-agents.md#tracing-and-observability]]. A tracer such as one in
  [[category:LLM application tracing and observability (Langfuse, Arize Phoenix, Opik)]] stores these records. Loop
  metrics such as step counts and timeouts fit in
  [[category:Observability stacks for metrics, logs and traces (Prometheus, Grafana Loki, OpenTelemetry Collector, VictoriaMetrics, Jaeger)]].
  When a run fails, work through its trace with [[skill:troubleshoot-systems-and-logs]].
- Serve the model with [[skill:serve-models-locally]]. Pin the quantization, context length and chat template whenever
  two configurations are compared.

Background on the broader choice of pattern, with links to the open articles behind it, is in
[Anthropic's guide to building effective agents](https://www.anthropic.com/engineering/building-effective-agents).

## Common mistakes

- Giving the model decisions that a few lines of code could make, such as which step comes next when the steps are known.
- Trusting the final text. Check the tool result in code, because a small model may call a tool, get an error and still
  report success.
- Swapping a model within a family without re-checking the parser and template.
- Adding tools until the model picks the wrong one. Measure tool choice on a test set that includes near-miss tasks.
- Relying on a grammar to pick the right tool. A grammar fixes syntax, not judgement.
- Using a framework whose abstractions hide the prompt. Log the raw requests from the first day.
- Letting old tool output bury the instructions. Clear it once it has been used.
- Sizing the model from its download size. The running size includes the context cache. See
  [[skill:size-hardware-and-memory]].
- Giving the agent write access before the read-only version passes the task suite.
- Testing only the happy path. A suite with no refusal or ask-first cases makes an agent that acts on everything look good.

## 12. Deliver

Report the following, and keep each item tied to its evidence:

- the task, its success test, and the number of tasks and runs;
- the pattern chosen, the rung it sits on, and why the rung below did not pass;
- the model, the runtime, the template and the parser, with the context length and memory used;
- the tool list, each tool's schema, and the code checks applied to its arguments;
- the stopping rules and budgets;
- what was checked (task results, traces, tool-call tests on the chosen model) and what was not (other models, load,
  hostile input, long sessions);
- the official pages to confirm the licence, size and hardware of every component. Catalog text is third-party data, so
  treat it as a lead and not as a fact.

The report layout is in [[skill:present-findings-and-reports]]. Work through
[references/checklist.md](references/checklist.md) before reporting.
