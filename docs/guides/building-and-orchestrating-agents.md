# Building and orchestrating agents with local models

A practical guide to LLM agents and multi-agent systems built on models that run on one machine (served by [Ollama](https://ollama.com), [llama.cpp](https://github.com/ggml-org/llama.cpp) or [vLLM](https://docs.vllm.ai)). It covers:

- the patterns, from one call to autonomous loops;
- choosing a framework, or none;
- orchestrating several agents;
- state, crash recovery and human approval;
- context and memory;
- the protocols between agents and front ends;
- evaluation, tracing and security;
- what changes on 1-32B models;
- computer-use and voice agents.

The companion guide [Building MCP servers](building-mcp-servers.md) covers tools and the Model Context Protocol. The catalog lists the projects named here, with licences and links:

- [Agent frameworks and SDKs](../../encyclopedia/agent-frameworks-mcp-local-ai-apps/)
- multi-agent orchestration
- agent-to-agent protocols
- durable execution
- autonomous agents
- agent memory
- evaluation harnesses
- code-execution sandboxes

**How this was written.** Each section was drafted from primary sources (framework documentation, protocol specifications and vendor engineering write-ups), with an inline link for every claim that is not obvious. Every link was checked to load, apart from GitHub, which could not be reached from the drafting environment. The drafts were then reviewed by hand. Advice that comes from practitioners rather than a source is marked *community practice* or *opinion*. Benchmark numbers and leaderboard ranks are left out on purpose. Check API details against the docs of the version you install, because these projects change monthly.

**A tested example.** [`docs/examples/minimal-agent-loop/`](../examples/minimal-agent-loop/) is a stdlib-only agent loop for any OpenAI-compatible local server. In about 130 lines it applies the controls this guide recommends:

- a hard step cap;
- a stop on repeated identical tool calls;
- argument checks in code;
- tool errors returned to the model as text;
- an approval gate, enforced in code, for tools that change state.

`python3 test_agent.py` checks each control against a scripted fake server, with no model needed.

## Pick your scenario

| You want to… | Start with | Section |
|---|---|---|
| Decide whether you need an agent at all | The pattern ladder: one prompt, chain, router, then loop | [1](#1-agent-patterns-from-a-single-call-to-autonomous-loops) |
| Write a first agent on a local model | A hand-written loop with a step cap, then a framework if needed | [2](#2-choosing-an-agent-framework-or-none), [example](../examples/minimal-agent-loop/) |
| Choose between LangGraph, CrewAI, smolagents, PydanticAI and others | Pick by core abstraction (graph, crew, code agent, typed output) | [2](#2-choosing-an-agent-framework-or-none) |
| Split work across several agents | Supervisor or orchestrator-workers, single writer, typed artifacts | [3](#3-multi-agent-orchestration) |
| Run agents for hours, survive crashes, pause for approval | Checkpointers, durable execution, interrupts at the tool boundary | [4](#4-state-durability-and-human-in-the-loop) |
| Keep a long-running agent inside a small context window | Clear tool results, notes files, progressive disclosure | [5](#5-context-engineering-and-memory) |
| Make agents from different frameworks work together | MCP for tools, A2A for delegation, AG-UI or ACP for front ends | [6](#6-interoperability-mcp-a2a-and-agent-uis) |
| Know whether an agent works and keep it safe | Outcome grading over many trials, tracing, the lethal trifecta | [7](#7-evaluating-observing-and-securing-agents) |
| Get reliable tool calls from a 1-32B model | Correct template and parser, few tools, constrained envelope, cascades | [8](#8-running-agents-on-small-local-models) |
| Let an agent operate a desktop or browser | Element lists or screenshots, a GUI model from the catalog, a disposable VM | [9](#9-computer-use-and-gui-agents-on-local-models) |
| Build a voice agent that runs locally | Cascaded pipeline, semantic end-of-turn, full-cancel barge-in, a latency budget per stage | [10](#10-voice-agents-with-local-models) |

## Contents

1. [Agent patterns: from a single call to autonomous loops](#1-agent-patterns-from-a-single-call-to-autonomous-loops)
2. [Choosing an agent framework (or none)](#2-choosing-an-agent-framework-or-none)
3. [Multi-agent orchestration](#3-multi-agent-orchestration)
4. [State, durability and human-in-the-loop](#4-state-durability-and-human-in-the-loop)
5. [Context engineering and memory](#5-context-engineering-and-memory)
6. [Interoperability: MCP, A2A and agent UIs](#6-interoperability-mcp-a2a-and-agent-uis)
7. [Evaluating, observing and securing agents](#7-evaluating-observing-and-securing-agents)
8. [Running agents on small local models](#8-running-agents-on-small-local-models)
9. [Computer-use and GUI agents on local models](#9-computer-use-and-gui-agents-on-local-models)
10. [Voice agents with local models](#10-voice-agents-with-local-models)

## 1. Agent patterns: from a single call to autonomous loops

This section covers the building blocks of agent systems, from one model call to an autonomous loop, with do and don't advice for small local models. MCP is covered in the companion guide.

### Workflows versus agents

Anthropic's engineering team draws a useful line: [workflows are systems where LLMs and tools are orchestrated through predefined code paths, while agents are systems where LLMs dynamically direct their own processes and tool usage](https://www.anthropic.com/engineering/building-effective-agents). OpenAI makes the same split from the other side: [an application that integrates LLMs but does not use them to control workflow execution, such as a chatbot or sentiment classifier, is not an agent](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf).

The distinction sets who decides the next step. Most reliability problems on small models come from handing to the model decisions that a few lines of code could make.

### The augmented LLM

Every pattern below starts from a model call augmented with retrieval, tools and memory. Anthropic recommends [giving the model an easy, well-documented interface](https://www.anthropic.com/engineering/building-effective-agents). Its SWE-bench agent [required absolute file paths after the agent had moved out of the root directory](https://www.anthropic.com/engineering/building-effective-agents). Opinion: small models need this discipline even more.

### Workflow patterns

These patterns use fixed code paths. They are the first thing to try.

- **Prompt chaining.** Split a task into fixed steps, each an LLM call that consumes the previous output, with programmatic checks between steps. Anthropic's example is [writing an outline, checking it against criteria, then writing the document](https://www.anthropic.com/engineering/building-effective-agents). Do this when subtasks are known in advance. Do not use it when the number of steps depends on the input.
- **Routing.** Classify the input and send it to a specialised prompt or model. Anthropic notes that [routing easy questions to smaller models and hard ones to larger ones can optimise cost](https://www.anthropic.com/engineering/building-effective-agents). Opinion: a small classifier is often cheaper and more predictable than an LLM router.
- **Parallelisation.** Two variants. *Sectioning* runs independent subtasks at once, for example one guardrail model screening input while another answers. *Voting* runs the same question several times or with several prompts and aggregates. Voting multiplies cost, so use it where errors are expensive; [self-consistency](https://arxiv.org/abs/2203.11171) applies the same idea to reasoning paths.
- **Orchestrator-workers.** A central model breaks a task into subtasks that are not known in advance, delegates them to workers and synthesises the results. Anthropic's multi-agent research write-up describes the lead agent giving each subagent [an objective, an output format, guidance on tools and sources, and clear task boundaries](https://www.anthropic.com/engineering/multi-agent-research-system). Without those, it reports that agents [duplicate work, leave gaps, or fail to find necessary information](https://www.anthropic.com/engineering/multi-agent-research-system).
- **Evaluator-optimizer.** One call generates, another critiques, and the loop repeats. Anthropic says this fits when [there are clear evaluation criteria and iterative refinement adds measurable value](https://www.anthropic.com/engineering/building-effective-agents). [Self-Refine](https://arxiv.org/abs/2303.17651) uses one model as generator, critic and refiner. Community practice on small models is to use a separate, deterministic check (a test, a schema validator, a regex) as the evaluator whenever one exists, because a small model judging its own output is weak evidence.

### The agent loop

When the number of steps cannot be predicted, the model runs a loop. Three variants recur.

- **ReAct-style tool loop.** The model alternates reasoning and tool calls, feeding each observation back. The [ReAct paper](https://arxiv.org/abs/2210.03629) introduced interleaving reasoning traces and actions so that reasoning can update the plan after each observation. This is the default shape of most agent frameworks.
- **Plan-and-execute.** A planner writes a multi-step plan once, an executor runs the steps, and a replanner revises the remaining plan when results come back. The [LangGraph tutorial](https://langchain-ai.github.io/langgraph/tutorials/plan-and-execute/plan-and-execute) describes this structure. Community reports suggest it reduces model calls when many tool invocations are needed, but it also locks the agent into a plan that can be wrong. Opinion: use it when steps are predictable and the plan is cheap to validate.
- **Reflection.** After an attempt, the agent writes a verbal critique and stores it for the next attempt. [Reflexion](https://arxiv.org/abs/2303.11366) keeps these in an episodic memory buffer without updating weights. Opinion: worth the extra calls only when the environment gives clear failure feedback, such as test output.

### When not to build an agent

Anthropic recommends [finding the simplest solution possible and only increasing complexity when needed, which may mean not building an agentic system at all](https://www.anthropic.com/engineering/building-effective-agents). It adds that [optimising a single LLM call with retrieval and in-context examples is usually enough for many applications](https://www.anthropic.com/engineering/building-effective-agents).

Do not build an agent when:

- The steps are known in advance. Use a workflow.
- One prompt with examples already meets the quality bar. Measure before adding a loop.
- Errors are costly and no check exists to catch them. An autonomous loop compounds errors.
- The task is a single tool call with a parsed argument. Use function calling directly.

OpenAI's general recommendation is to [maximise a single agent's capabilities first](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf). Split into several agents only when prompts have many conditional branches, or when tools overlap so much that clearer names and descriptions do not fix selection.

On small local models the threshold is lower. Community reports describe fragile multi-step loops, including [models that fail to choose between a text answer and a tool call, and retry loops](https://dev.to/thlandgraf/four-failure-modes-youll-hit-running-a-local-llm-in-a-multi-step-agentic-loop-3kd9). These are small-sample blog posts, so treat them as signals to test. [Docker's practical evaluation](https://www.docker.com/blog/local-llm-tool-calling-a-practical-evaluation/) shows one way to test tool calling across models.

### Choosing the simplest pattern that works

Climb the ladder and stop at the first rung that passes your evaluation:

1. One prompt, optionally with retrieval and examples.
2. A fixed chain of calls with programmatic checks.
3. A router in front of specialised prompts.
4. Parallel calls for independent subtasks or voting.
5. A single agent with a loop, a small toolset and a step budget.
6. Orchestrator-workers or multiple agents, only when one agent cannot hold the prompt or toolset.

Anthropic's guidance is to [start with simple prompts, optimise them with evaluation, and add multi-step agentic systems only when simpler solutions fall short](https://www.anthropic.com/engineering/building-effective-agents). Frameworks can [create extra layers of abstraction that obscure the underlying prompts and responses](https://www.anthropic.com/engineering/building-effective-agents), so calling the model API directly makes failures easier to inspect.

### Stopping conditions, step budgets and cost control

Every loop needs an exit. Anthropic lists [stopping conditions such as a maximum number of iterations](https://www.anthropic.com/engineering/building-effective-agents). OpenAI lists common exit conditions as [tool calls, a structured output, errors, or reaching a maximum number of turns](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf). Microsoft's architecture guidance, for single agents with tools, says [to guard against infinite tool-call loops, set iteration limits](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/ai-agent-design-patterns).

Concrete limits in current frameworks:

- The OpenAI Agents SDK raises [MaxTurnsExceeded](https://openai.github.io/openai-agents-python/running_agents/) when a run exceeds `max_turns`, and it lets you supply an error handler that returns a controlled final output instead.
- LangGraph enforces a [recursion limit on super-steps](https://docs.langchain.com/oss/python/langgraph/graph-api), which is high by default. Opinion: set a much lower limit for each agent, because the default allows long runaway loops.

Beyond the hard cap, practical controls are:

- **Scale effort to the task.** Anthropic's research system embeds explicit rules in its prompts: [simple fact-finding gets one agent with 3 to 10 tool calls, while complex research may use more subagents with divided responsibilities](https://www.anthropic.com/engineering/multi-agent-research-system). Early versions spawned [50 subagents for simple queries](https://www.anthropic.com/engineering/multi-agent-research-system), so explicit budgets are needed.
- **Detect repeated failures.** Stop when the same tool call with the same arguments repeats, or when the same error recurs. Community reports describe small models resending malformed calls, so this check is necessary on local models. Opinion: this is cheaper than any step cap alone.
- **Budget tokens, not just steps.** Anthropic reports that [agents typically use about 4 times more tokens than chat, and multi-agent systems about 15 times more](https://www.anthropic.com/engineering/multi-agent-research-system). On local hardware this shows up as latency rather than a bill.
- **Make state durable.** Anthropic notes that [errors compound and restarts are expensive](https://www.anthropic.com/engineering/multi-agent-research-system), so save progress to resume from the last good step.
- **Add a human checkpoint** before irreversible actions, as [OpenAI's guide recommends](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf).

### Serving the model

[Ollama's tool support](https://ollama.com/blog/tool-support) takes a `tools` list and returns `tool_calls` in the response. [vLLM](https://docs.vllm.ai/en/latest/features/tool_calling/) needs `--enable-auto-tool-choice` and `--tool-call-parser` for named and required tool choice, and its docs say a constrained call is [guaranteed to be validly parsable, not high quality](https://docs.vllm.ai/en/latest/features/tool_calling/). Test the parser against your model's chat template before relying on it.

### Checklist

- Start with the simplest pattern and an evaluation set; add complexity only where it measurably helps.
- Use a workflow when steps are known; use an agent loop only when they are not.
- Give every loop a hard step cap and a repeated-failure check.
- Set explicit effort budgets per task, and log tokens and tool calls per run.
- Prefer deterministic checks (schemas, tests) over model self-judgement as evaluators.
- Keep tool sets small, with distinct names and descriptions.
- Test tool-calling behaviour of each local model and serving stack before building on it.
- Persist state so a failed run can resume without starting over.
- Put a human checkpoint before irreversible actions.

## 2. Choosing an agent framework (or none)

An agent framework is optional. Anthropic's guidance is to find "the simplest solution possible, and only increasing complexity when needed," and notes that a single well-prompted model call with retrieval and examples is often enough ([Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)). The same post warns that frameworks "often create extra layers of abstraction that can obscure the underlying prompts and responses, making them harder to debug" (same source). For small local models this matters more, because a wrong prompt format or a malformed tool call is easiest to find when you can see the raw request and response.

### Start with the plain loop

A multi-step agent is a small loop: ask the model for the next action, run it, append the result to memory, repeat. The smolagents documentation describes this structure in a few lines of pseudocode ([smolagents, intro to agents](https://huggingface.co/docs/smolagents/conceptual_guides/intro_agents)):

```python
action = llm_get_next_action(memory)
# this is the tool-calling part
observations = execute_action(action)
memory += [action, observations]
```

The same page advises that a deterministic workflow should stay deterministic when it fits every input, and that chains and routers can be written by hand. Abstractions become worth their cost when the model must parse tool calls, or run an open-ended loop ([smolagents](https://huggingface.co/docs/smolagents/conceptual_guides/intro_agents)).

Community practice: for a first agent on a local model, a loop of 100 to 200 lines with explicit JSON schemas for tools and a hard step limit is easier to debug than any framework. Log every raw request and response from the first day.

### What the frameworks actually differ on

The main open frameworks differ less in features than in the abstraction they put at the centre. Pick by the abstraction, then by the ecosystem.

- **Graphs and state machines.** [LangGraph](https://docs.langchain.com/oss/python/langgraph/overview) is described as a "low-level orchestration framework and runtime for long-running, stateful agents" where workflows are graphs of shared state, nodes and edges, and it can be used without LangChain. [LlamaIndex Workflows](https://developers.llamaindex.ai/python/workflows/) splits an app into steps that consume and emit typed events. [Google ADK](https://google.github.io/adk-docs/) and the [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/) also offer graph or functional workflows next to single agents.
- **Event-driven flows and crews.** [CrewAI](https://docs.crewai.com/) combines crews of role-based agents with [Flows](https://docs.crewai.com/en/concepts/flows), which manage state and branching across crews and tasks. [AutoGen](https://microsoft.github.io/autogen/stable/) is built around conversations between agents, but see the maintenance note below.
- **Code agents versus JSON tool calls.** [smolagents](https://huggingface.co/docs/smolagents/conceptual_guides/intro_agents) offers both a code agent, which writes its actions as code, and a tool-calling agent that uses JSON or text tool calls. Code actions compose through nesting, loops and conditionals; JSON calls are easier to validate. Small models often produce one format more reliably than the other, so test both on your own tasks.
- **Typed outputs and declarative programs.** [PydanticAI](https://ai.pydantic.dev/agent/) makes typed outputs the core of an agent. [DSPy](https://dspy.ai/) replaces hand-written prompts with typed signatures and compiles them against a metric, which is useful when you can score outputs automatically.
- **Handoffs.** The [OpenAI Agents SDK](https://openai.github.io/openai-agents-python/) provides agents with tools, guardrails and handoffs, and its docs treat handoffs and manager-style orchestration as separate designs to choose between ([OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)).
- **Batteries included.** [Haystack's Agent component](https://docs.haystack.deepset.ai/docs/agent) runs the full tool loop for you. [Agno](https://docs.agno.com/models/providers/local/ollama/overview) and [Strands](https://strandsagents.com/) bundle memory, sessions and tools. [Mastra](https://mastra.ai/docs) is a TypeScript framework covering agents, workflows, memory and evals.

### Maintenance signals to check

- **Archived or maintenance-only status.** The AutoGen docs warn that archived repositories may leave vulnerabilities unaddressed, and they direct existing users to a migration guide for the [Microsoft Agent Framework](https://microsoft.github.io/autogen/stable/). Check for this banner before starting anything new.
- **Documentation moves.** The LangGraph docs URL now redirects to the LangChain docs site ([LangGraph](https://langchain-ai.github.io/langgraph/)). Link rot in tutorials is a sign that the project changes fast.
- **Version-specific docs.** Haystack publishes several doc versions with different code samples, so copy examples only from the version you install ([Haystack agent docs](https://docs.haystack.deepset.ai/docs/agent)).
- **Release history and issue activity.** These are better signals than star counts. Check the release cadence, the open-issue age and whether the project publishes migration guides when APIs change. Third-party popularity figures are not reliable.

### Lock-in and abstraction cost

Lock-in is mostly about where your prompts, tool schemas and state live. Keep tools as plain typed functions and keep state in your own storage, so that a framework can be replaced without a rewrite. Community practice: wrap the model behind one function, so that changing the framework or the server touches one file.

Model support varies. The OpenAI Agents SDK uses the Responses API by default for OpenAI models and supports other providers through its non-OpenAI integration points ([models page](https://openai.github.io/openai-agents-python/models/)). Google ADK reaches models outside Google through wrappers such as LiteLLM ([ADK models](https://google.github.io/adk-docs/agents/models/)). PydanticAI can point an OpenAI-compatible provider at a custom `base_url`, but its docs note that some behaviour is specific to the official OpenAI API ([PydanticAI OpenAI models](https://ai.pydantic.dev/models/openai/)).

### Using a framework with local OpenAI-compatible servers

Most local servers expose the same chat API, so the framework question is mostly about which endpoint it calls.

- **Ollama.** The OpenAI-compatible base path is `/v1/` on the local port 11434 (for example `localhost:11434/v1/`), and Ollama also exposes a `/v1/responses` endpoint ([Ollama, OpenAI compatibility](https://docs.ollama.com/api/openai-compatibility)). Agno's Responses class needs Ollama v0.13.3 or later ([Agno, Ollama Responses](https://docs.agno.com/reference/models/ollama-responses)). Strands has a native Ollama provider ([Strands, Ollama](https://strandsagents.com/latest/documentation/docs/user-guide/concepts/model-providers/ollama/)).
- **vLLM.** Automatic tool choice needs the server flag `--enable-auto-tool-choice` and a parser for the model's tool-call format, given with `--tool-call-parser`. Without a loaded parser, named tool calls are rejected ([vLLM, tool calling](https://docs.vllm.ai/en/latest/features/tool_calling/)). Check the parser name against the model card, because a wrong parser fails quietly.
- **Structured output.** vLLM documents that a constrained tool call is guaranteed to parse, but not that its arguments are high quality ([vLLM, tool calling](https://docs.vllm.ai/en/latest/features/tool_calling/)). Validate arguments yourself, whatever the framework promises.

### Small-model caveats

Community write-ups report that reliability depends on the model family and the serving stack more than on the framework. One Docker evaluation shows a way to compare local models on tool calling with your own tasks ([Docker, local LLM tool calling](https://www.docker.com/blog/local-llm-tool-calling-a-practical-evaluation/)). Practitioners describe repeated identical tool calls, and final answers that claim success after a failed call ([DEV, four failure modes](https://dev.to/thlandgraf/four-failure-modes-youll-hit-running-a-local-llm-in-a-multi-step-agentic-loop-3kd9)). NVIDIA's documentation notes that agent tool calling places stricter demands on the model server than simple chat ([NVIDIA NemoClaw, tool-calling reliability](https://docs.nvidia.com/nemoclaw/latest/inference/tool-calling-reliability.html)). These are small test sets and should be treated as leads to test, not as rankings.

### Checklist

- Write the loop by hand first, and move to a framework only when a specific abstraction saves real work.
- Pick a framework by its core abstraction (graph, crew, code agent, typed program) and check that it fits your control flow.
- Check the maintenance status, the release history and whether the docs match the version you install.
- Confirm which endpoint the framework calls (Chat Completions or Responses) and whether your server supports it.
- Keep tools, prompts and state outside the framework so you can replace it.
- For vLLM, set the tool-call parser for your model and test it with a small tool before building on it.
- Community practice: cap the number of steps, detect repeated identical tool calls, and verify tool results before the agent reports success.

## 3. Multi-agent orchestration

This section covers when to split work across several agents, which topologies exist, and how they fail. Single-agent patterns are in the previous section. Small local models make the coordination cost higher, so the default below is to use one agent until there is a concrete reason not to.

### When multiple agents help and when they hurt

The case for multiple agents rests on two mechanisms. The first is context isolation: a subagent gets a fresh context window and only the material its task needs. Anthropic's multi-agent research write-up describes subagents [operating in parallel with their own context windows, exploring different aspects of the question and condensing the most important tokens for the lead agent](https://www.anthropic.com/engineering/multi-agent-research-system). The second is parallelism, which helps when subtasks are independent and breadth matters more than depth. The same write-up says its system [excels especially for breadth-first queries that involve pursuing multiple independent directions simultaneously](https://www.anthropic.com/engineering/multi-agent-research-system).

The costs are real. Anthropic's write-up states that [these architectures burn through tokens fast](https://www.anthropic.com/engineering/multi-agent-research-system), and that multi-agent systems are economically viable only where the task's value is high enough to pay for the extra usage. It also notes that domains [that require all agents to share the same context or involve many dependencies between agents are not a good fit](https://www.anthropic.com/engineering/multi-agent-research-system). Anthropic's earlier guide is blunter about the default: it recommends [finding the simplest solution possible, and only increasing complexity when needed](https://www.anthropic.com/engineering/building-effective-agents), and says that this [might mean not building agentic systems at all](https://www.anthropic.com/engineering/building-effective-agents).

The opposing view is Cognition's essay [Don't Build Multi-Agents](https://cognition.ai/blog/dont-build-multi-agents). Its central claim is that two principles, sharing full context and sharing decisions, are rarely worth violating. Its example is a pair of subagents that each act on [conflicting assumptions not prescribed upfront](https://cognition.ai/blog/dont-build-multi-agents). The essay argues that in its era, running several agents in collaboration [only results in fragile systems](https://cognition.ai/blog/dont-build-multi-agents), because decision-making becomes too dispersed. Cognition's later follow-up, [Multi-Agents: What's Actually Working](https://cognition.ai/blog/multi-agents-working), reports that a narrower class works: agents contribute intelligence while writes stay single-threaded.

The two write-ups are not contradictory, because they describe different task shapes. Anthropic's research system suits read-heavy work whose branches can be merged afterwards. Cognition's concern applies to work in which the branches must agree on the same code or decisions. Opinion: for a local model with a small context window, start from a single agent with a clear tool set, and add subagents only for read-only exploration whose results can be merged by a deterministic step.

### Topologies

Frameworks use a small set of recurring shapes. The list below names them and where they fit, based on how the vendor docs describe them.

- **Supervisor or orchestrator-workers.** A central model decides which worker runs next. Anthropic's workflow catalogue defines the pattern as one in which [a central LLM dynamically breaks down tasks, delegates them to worker LLMs, and synthesizes their results](https://www.anthropic.com/engineering/building-effective-agents). LangChain's multi-agent overview describes the subagents pattern as one where [all routing passes through the main agent](https://docs.langchain.com/oss/python/multi-agent). Use it when subtasks cannot be listed in advance. Opinion: this is the safest multi-agent shape for small models, because the supervisor is the only place where the next step is chosen.
- **Hierarchical.** Supervisors supervise other supervisors. Community practice holds that this bounds the number of agents any one model must track. The LangGraph ecosystem offers a supervisor package, but its [reference page says the team now prefers implementing the supervisor directly with tool calls for most cases, since that gives finer control over context](https://reference.langchain.com/python/langgraph/supervisor). Opinion: add a level only when a single supervisor's tool list becomes too long to choose from reliably.
- **Handoffs or swarm.** There is no central router. Each agent can transfer control to a peer. The OpenAI docs state that [handoffs are the clearest fit when a specialist should own the next response rather than merely helping behind the scenes](https://developers.openai.com/api/docs/guides/agents/orchestration.md). LangGraph's swarm library [has no central router; agents hand control to peers based on their specializations](https://reference.langchain.com/javascript/langchain-langgraph-swarm). The OpenAI guide also recommends [agents as tools](https://developers.openai.com/api/docs/guides/agents/orchestration.md) when a manager should keep the final reply. Opinion: handoffs are hard to debug, because the active agent changes silently. Log every transfer with its reason.
- **Group chat.** A shared conversation where a selector picks the next speaker. AutoGen's selector group chat [picks the next speaker with a model](https://microsoft.github.io/autogen/dev/user-guide/agentchat-user-guide/selector-group-chat.html), and its documentation notes that smaller models work better with a deliberately simple selector prompt. Opinion: group chat is the easiest topology to prototype and the hardest to bound, since every message grows the shared history.
- **Blackboard.** Agents read and write a shared store and decide for themselves whether to act. Recent papers revisit this pattern for LLM agents; one describes [a central agent posting requests to a shared blackboard, with subordinate agents deciding whether to respond](https://arxiv.org/pdf/2507.01701). Practitioner designs add structure: one system uses [a database-backed store scoped by user, task and named slot, with writes attributed to the authoring agent](https://arxiv.org/pdf/2511.14043). These sources are preprints, so treat them as design options rather than settled practice.
- **Pipeline.** Fixed stages, each consuming the previous output. This is a workflow, not an agent topology, and it is the first option to try, as the workflow section explains.

### Passing state and artifacts instead of transcripts

Every topology needs a way to move information between agents. Copying the full transcript is the default and the most common cause of token blow-up. Anthropic's write-up describes the alternative: [implement artifact systems where specialized agents can create outputs that persist independently](https://www.anthropic.com/engineering/multi-agent-research-system), and pass [lightweight references back to the coordinator](https://www.anthropic.com/engineering/multi-agent-research-system) instead of the content itself. It names the problem this avoids as the ["game of telephone"](https://www.anthropic.com/engineering/multi-agent-research-system), in which each relay loses detail.

Practical rules that follow from this:

- Pass a typed object (a JSON schema or dataclass) between agents, not free text. The receiving agent can validate it, and a small model is less likely to misread it.
- Store large results in a file or a keyed store, and pass the key. The supervisor reads only what it needs.
- Keep a plan in external memory. Anthropic's write-up says its lead agent [saves its plan to Memory to persist the context](https://www.anthropic.com/engineering/multi-agent-research-system), because a context that grows past its limit gets truncated.
- Give each subagent [an objective, an output format, guidance on the tools and sources to use, and clear task boundaries](https://www.anthropic.com/engineering/multi-agent-research-system). Anthropic reports that without these, agents [duplicate work, leave gaps, or fail to find necessary information](https://www.anthropic.com/engineering/multi-agent-research-system).

For cross-vendor communication between agents running in different frameworks, the [A2A specification](https://a2a-protocol.org/latest/specification/) defines discovery through agent cards and a task model. It addresses interoperability between separately deployed agents. It does not decide how work should be divided, so it adds overhead to a design that a single process could handle.

### Failure modes

Multi-agent systems fail in predictable ways. Anthropic reports that early versions made errors such as [spawning 50 subagents for simple queries, scouring the web endlessly for nonexistent sources, and distracting each other with excessive updates](https://www.anthropic.com/engineering/multi-agent-research-system). The remedies below are community practice unless a source is cited.

- **Loops.** An agent re-invokes a peer, or two agents hand control back and forth. Set a hard cap on steps and on handoffs per task, and stop when the cap is reached. Anthropic's basic agent description recommends [stopping conditions (such as a maximum number of iterations) to maintain control](https://www.anthropic.com/engineering/building-effective-agents).
- **Drift.** A subagent gradually pursues a different goal than the one it was given, often after a context truncation. Put the original objective in every subagent's prompt, and check each returned result against the objective with a deterministic check where possible.
- **Duplicated work.** Two workers search the same sources. Assign disjoint scopes explicitly, as the delegation guidance above recommends.
- **Conflicting edits.** Two agents change the same file or record. Cognition's essay treats parallel writers that make conflicting decisions as the core risk. Opinion: allow one writer per resource, and let other agents propose changes that a single writer applies.
- **Decision drift across branches.** Each branch makes a locally reasonable choice that the others cannot see. The fix is to pass decisions explicitly through shared state, not to rely on the subagents to infer them.
- **Silent cost growth.** Token use multiplies with each agent. Log tokens per agent and per task, and alert on outliers.

### Checklist

- Start with one agent and a fixed workflow. Add subagents only when a measured limit forces it.
- Use subagents for independent, read-only exploration. Use a single writer for anything that changes shared state.
- Give each subagent an objective, an output format and explicit tool boundaries.
- Pass typed artifacts or references, not transcripts.
- Set caps on steps, handoffs and total tokens per task.
- Log every handoff, speaker change and tool call with the agent that made it.
- Prefer supervisor or orchestrator-workers for small models, because the control flow stays in one place.
- Keep the plan in external state so it survives context truncation.
- Treat group chat and blackboard designs as experimental for local models until your own tests pass.

## 4. State, durability and human-in-the-loop

A single model call is stateless. An agent that runs for minutes, calls tools that change things, and waits for people is not. This section covers state, crash recovery, approval gates and cost bounds. The advice applies to any model; the last part notes local-model risks.

### Agent state and checkpoints

A checkpoint is a saved snapshot of the graph state at a point in the run. LangGraph's [persistence docs](https://docs.langchain.com/oss/python/langgraph/persistence) describe checkpointers as the mechanism for thread-scoped memory, human-in-the-loop, time travel and fault tolerance. The docs show a compiled graph with a checkpointer and a `thread_id` per conversation or run:

```python
checkpointer = InMemorySaver()
graph = builder.compile(checkpointer=checkpointer)
config = {"configurable": {"thread_id": "thread-1"}}
```

The same page separates a checkpointer (one thread's progress) from a store (data kept across threads). Keep them apart in your design.

Do:

- Give every run a stable ID that you choose, and store it with the job. A resume needs that ID.
- Use a durable backend (Postgres, SQLite on a local disk) for anything that must survive a restart. The LangGraph troubleshooting section warns that in-memory savers lose all checkpoints when the process restarts ([persistence docs](https://docs.langchain.com/oss/python/langgraph/persistence)).
- Set a retention policy. The same page notes that checkpoints accumulate over long conversations and recommends pruning (same source).

Don't:

- Put large tool outputs in the state. Store them by reference (file path, row ID) instead. Anthropic's multi-agent write-up describes subagents returning condensed results to the lead agent ([Anthropic, multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system)).
- Keep the plan only in the context window. The same write-up has the lead agent save its plan to memory, since context can be truncated.

### Durable execution engines

A checkpointer saves state. A durable execution engine goes further: it records each completed step and replays past steps instead of re-running them, so a long workflow can outlive any one process. Three engines have docs that describe this for agents.

- **Restate** states that it [records each completed step of your agents and workflows, such as a model call, a tool call, or an API call, and resumes from where it left off after a failure](https://docs.restate.dev/). Its agent harness is TypeScript.
- **DBOS** describes [durable workflows that recover from the last completed step after an interruption, with steps tried at least once but never re-executed after they complete](https://docs.dbos.dev/python/tutorials/workflow-tutorial). An exception that escapes a workflow ends it with an error status and it is not recovered, so catch and handle expected errors inside the workflow.
- **Temporal** wraps side-effecting calls as activities that run under a retry policy. Temporal's own docs were not reachable from this check. A Pydantic AI page on its [Temporal integration](https://pydantic.dev/docs/ai/capabilities/durable_execution/temporal/) describes running model requests, tool calls and MCP traffic as durable steps.

Opinion: an engine is worth its operational cost when runs last hours or days, cross deploys, or cost real money per attempt. A short chat agent usually needs only a checkpointer. Temporal's [engineering blog](https://temporal.io/blog/from-ai-hype-to-durable-reality-why-agentic-flows-need-distributed-systems) argues that durability alone does not define what the business should do after a failure.

### Retries and idempotent tools

A retry re-runs work. It is safe only when the work can run twice. LangGraph's [fault-tolerance page](https://docs.langchain.com/oss/python/langgraph/fault-tolerance) says that a retry re-runs the entire node function from the start, so non-idempotent work inside a retried node runs again.

Do:

- Make every write idempotent. Send an idempotency key with the request so the provider can deduplicate, or check a unique key before writing. DBOS uses the workflow ID as an idempotency key: [a workflow called several times with the same ID executes only once](https://docs.dbos.dev/python/tutorials/workflow-tutorial).
- Put side effects in their own step, separate from the model call, so retrying the model call does not repeat them.
- Retry only transient errors such as timeouts and HTTP 5xx responses. Fail fast on validation and 4xx errors.
- Return tool errors to the model as text when it can fix them. Never let the model retry a destructive tool on its own.

Don't treat "retry until it works" as a plan for a write. If the operation cannot be made idempotent, put it behind an approval gate.

### Resuming after a crash

Resumption depends on what was saved. The three common designs are:

1. **Resume from the last checkpoint.** Re-run the graph with the same thread ID. The node that was in progress restarts, so its side effects must be idempotent.
2. **Resume from a durable step log.** The engine replays completed steps from the log and runs only the unfinished ones (Restate, DBOS, Temporal).
3. **Restart the whole job.** Acceptable only for read-only jobs or jobs that are cheap and clean to discard.

Anthropic's write-up describes systems that [resume from where the agent was when the errors occurred](https://www.anthropic.com/engineering/multi-agent-research-system).

Do:

- Keep the inputs, thread or workflow ID and status of each run in your own table, so a supervisor can resume unfinished work.
- Test the crash path by killing a run mid-way and resuming it.

### Interrupts and approval gates

An interrupt pauses a run and waits for an outside decision. LangGraph's [interrupts docs](https://docs.langchain.com/oss/python/langgraph/interrupts) describe `interrupt()` inside a node, resumed by re-invoking the graph with `Command`. Three rules from those docs shape the design:

- The node re-runs from its beginning on resume, so any code before `interrupt()` runs again. Keep that code free of side effects, or make it idempotent.
- Call `interrupt()` once per node invocation. A loop that calls it several times replays earlier iterations on every resume.
- The docs state that a checkpointer is required to enable breakpoints, so use one for any run that pauses.

Gate the action, not the whole run. Reads stay autonomous. OpenAI's practical guide lists high-risk actions that should trigger human oversight: [canceling user orders, authorizing large refunds, or making payments](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf). Its guide also suggests escalating when an agent exceeds failure thresholds.

Do:

- Put the approval check in code at the tool boundary. A prompt that says "ask before deleting" is advice to the model. A tool that refuses without an approval record is a control. Practitioner write-ups make the same split between prompt rules and deterministic gates ([OpenAI community thread](https://community.openai.com/t/how-should-coding-agents-enforce-approval-boundaries-for-actions-with-external-side-effects/1387918)).
- Show approvers the exact arguments, not the model's summary.
- Re-check the state before executing an approved action. Permissions or data can change during a long pause.
- Sanitise reviewers' free-text feedback before it re-enters the prompt, since it is an injection path.

Restate's [human-in-the-loop pattern](https://docs.restate.dev/ai/patterns/human-in-the-loop) waits on a durable approval promise, so a pause can last days across restarts. Magentic-UI, described in [arXiv 2507.22358](https://arxiv.org/pdf/2507.22358), has an action guard that reviews irreversible actions before they run.

### Scheduling and background agents

Background agents run without a user waiting. Three practices recur in the sources:

- Use the engine's queue or timer rather than a bare `sleep` loop. DBOS says that [if you need to run many workflows in the background and manage their concurrency, use DBOS queues](https://docs.dbos.dev/python/tutorials/workflow-tutorial), and its durable sleep stores the wake-up time in the database.
- Cap concurrency per model. A local model server handles few requests at once, so queue work rather than fan it out.

Opinion: a scheduled job that starts a fresh agent run is simpler and easier to stop than a long-lived agent. Prefer it unless the agent must keep a process alive across runs.

### Timeouts and budgets

Every run needs three limits: time per step, total time, and total spend (for hosted models) or total tokens and tool calls (for local models, where cost is compute time).

- Set a per-node timeout. LangGraph's `timeout=` on `add_node` [caps how long a single node attempt may run](https://docs.langchain.com/oss/python/langgraph/fault-tolerance), and timeouts are retryable by default there. Note that a timeout does not stop a side effect that has already been sent.
- Set a maximum number of turns, a standard exit condition in the [OpenAI guide](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf).
- Cap failures: after N failed attempts, stop and escalate to a person.
- Anthropic's write-up reports that its agents [use about 15 times more tokens than chats](https://www.anthropic.com/engineering/multi-agent-research-system) for multi-agent work, which makes a budget a design input, not an afterthought.

### Local-model specifics (opinion)

- Small models emit malformed tool arguments more often. Validate every tool call against a schema before executing it, and keep the approval logic out of the model entirely.
- Long contexts are slow on local hardware, so keep state outside the prompt and pass only what the next step needs.

### Checklist

- Every run has a stable ID, and its status lives in durable storage.
- Checkpoints use a persistent backend, with a retention policy.
- Every write tool is idempotent or sits behind an approval gate.
- Retries apply only to transient errors, and they re-run only safe steps.
- Interrupt nodes have no side effects before `interrupt()`, and call it once.
- Destructive actions are blocked in code until an approval record exists.
- Each run has timeouts per step, a turn cap and a failure cap.
- Crashes were tested by killing and resuming a run.

## 5. Context engineering and memory

An agent's behaviour depends largely on what is in its context window at each model call. This section covers what goes in, how to keep it small enough for a local model, and how memory and retrieval fit around the window.

### Context engineering versus prompt engineering

Anthropic describes context engineering as the natural progression of prompt engineering. Prompt engineering concerns how to write and organise instructions. Context engineering covers "the set of strategies for curating and maintaining the optimal set of tokens (information) during LLM inference, including all the other information that may land there outside of the prompts" ([Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)).

The practical consequence is that the system prompt is one input among many. Tool definitions, tool results, message history, retrieved documents and memory all compete for the same budget. The guiding principle in the Anthropic post is to find "the smallest possible set of high-signal tokens that maximize the likelihood of some desired outcome" (same source).

### What enters the context window at each step

Before each model call, the harness assembles the window from several parts:

- the system prompt and any always-loaded instructions;
- tool schemas, which cost tokens even when unused;
- the message history, including earlier tool calls and their results;
- anything retrieved or read from files, memory or a database for this step.

Each step re-sends the accumulated state, so most of the effort in a long-running agent goes into deciding what stays in it.

### Trimming, summarising and compacting tool results

Tool results are usually the largest and least useful part of a long history. Three techniques reduce them, in increasing order of aggressiveness:

- **Tool result clearing.** Once the model has used a result, the raw output can be replaced with a placeholder. Anthropic's context editing feature does this with a `clear_tool_uses` strategy that is triggered by a token threshold, keeps a configured number of recent tool uses, and can exclude named tools ([Context editing](https://platform.claude.com/docs/en/build-with-claude/context-editing)). Anthropic calls clearing "one of the safest lightest touch forms of compaction" ([Effective context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)).
- **Observation masking.** Older environment observations are removed while the agent's own reasoning and actions are kept. A 2025 study on software-engineering agents found that this simple approach performed about as well as LLM summarisation at lower cost ([The Complexity Trap](https://arxiv.org/abs/2508.21433)). The result is from one scaffold and one benchmark, so treat it as evidence to test, not a rule.
- **Compaction.** The conversation is summarised and a new window starts from the summary. Anthropic describes this as "the first lever" for long-horizon coherence, and warns that over-aggressive summaries drop details that matter later. Its advice is to tune the compaction prompt for recall first, then remove superfluous content ([Effective context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)).

Community practice: clear or mask first, compact second, and keep a summary of decisions that the agent must not forget.

### Scratchpads and notes files

A scratchpad is working text the model writes for itself, in its reasoning or in a file. Anthropic calls the file version structured note-taking: the agent "regularly writes notes persisted to memory outside of the context window" ([Effective context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)). Its multi-agent research system saves the plan to memory early, because the context may be truncated past a limit ([How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system)).

Community practice: keep the notes file short and structured (goal, done, open questions, key facts), and have the agent re-read it at the start of each step.

### Short-term and long-term memory

Short-term memory is the current window. Long-term memory is anything stored outside it and brought back on demand. Anthropic's memory tool makes this split explicit: the agent checks a `/memories` directory before starting a task, and the application runs the file operations against storage it controls ([Memory tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)). The same page describes the approach as just-in-time retrieval, so the active context stays focused on the current task.

Two design questions matter more than the choice of store: what is written (facts, decisions and verified results, not raw tool output), and when it is read (always-loaded memory costs tokens on every call; retrieved memory costs tokens only when a retrieval fires, but can miss).

### Memory frameworks

Several open projects package these ideas. Each has a different centre of gravity, and none removes the need to decide what to write.

- **[Letta](https://docs.letta.com/)** (formerly MemGPT) builds stateful agents. Its memory blocks are "simply prepended to the agent's prompt in an XML-like format" and stay visible on every call. Each block has a size limit in characters, and its description tells the agent how to use it ([Letta memory blocks](https://docs.letta.com/guides/agents/memory-blocks)). Blocks suit a short, always-relevant profile.
- **[mem0](https://docs.mem0.ai/)** gives agents long-term memory that persists "across sessions, tools, and runs", with a hosted platform and an open-source library and server ([Mem0 documentation](https://docs.mem0.ai/)). It is a store with extraction and search. It suits assistants that must recall user facts across sessions.
- **[Graphiti](https://help.getzep.com/graphiti/graphiti/overview)** is an open-source temporal knowledge graph framework that ingests data as episodes and invalidates facts as they change ([Graphiti overview](https://help.getzep.com/graphiti/graphiti/overview)). It suits data whose relationships change over time, but it adds extraction cost and infrastructure.
- **[LangMem](https://langchain-ai.github.io/langmem/)** provides memory tools the agent calls during a conversation ("in the hot path") and a background memory manager that extracts and consolidates knowledge. It works with LangGraph's long-term memory store ([LangMem documentation](https://langchain-ai.github.io/langmem/)).

Opinion: for a local agent, start with plain files or a small key-value store. Adopt a framework when retrieval or consolidation becomes the problem.

### Retrieval as memory

Retrieval-augmented generation is memory with a search step. It works well for large, mostly static document sets, and poorly when the agent must remember its own decisions. Anthropic's write-up contrasts static retrieval with agents that search "just-in-time", keeping only references in context until they need the detail ([Effective context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)).

Community practice: store the source's location, not only the extracted text, so the agent can open the file again to check a fact.

### Agent Skills and progressive disclosure as a context strategy

Agent Skills are a packaging format for reusable instructions. Anthropic's documentation describes three loading levels ([Agent Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)):

- **Level 1, metadata**, is always loaded, at roughly 100 tokens per skill. The name and description tell the model when to use the skill.
- **Level 2, instructions**, loads only when the skill is triggered, and is described as under 5k tokens.
- **Level 3, resources and scripts**, loads as needed. Reference files enter the context only when read, and a script's output rather than its code enters the context when it runs.

The same pattern applies to any agent: keep a short index in context and load detail only when the task reaches it ([Effective context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) describes the same progressive disclosure).

### Context limits of small local models

Two facts constrain local deployments. First, the default window in a local runtime may be smaller than the model's trained window. The official Ollama FAQ states that "By default, Ollama uses a context window size of 4096 tokens", and that the value can be changed with `OLLAMA_CONTEXT_LENGTH` or per request through `num_ctx` ([Ollama FAQ](https://docs.ollama.com/faq)). Check the value in use before designing around it. Second, longer inputs reduce reliability even when the model accepts them. Chroma's "Context rot" report found that reliability falls as input grows, even on simple tasks, and that similar distractors make the drop worse ([Chroma Research, Context Rot](https://research.trychroma.com/context-rot)).

A small model is therefore more sensitive to clutter. Practitioner reports describe 7B-class agents that work for a few tool calls and then ignore recent results. One suggests a ceiling of about 5 to 10 tools for that size; it is a single anecdote, so measure on your own task ([DEV Community report](https://dev.to/plasmon_imp/i-ran-an-llm-agent-on-8gb-vram-it-broke-after-5-tool-calls-1d38)).

Community practice for small models:

- Set the context length explicitly and log the token count per call.
- Keep the tool set narrow, and load tool groups per step.
- Clear or mask old tool output aggressively, and keep notes short.
- For read-only exploration, subagents with fresh windows can work better than one agent with a long history. Anthropic's research system uses this pattern, but it spends many more tokens, so it pays off only when the task is worth the cost; the multi-agent section explains when to avoid it ([Multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system)).

### Checklist

- Treat the context window as a budget and log what occupies it at each step.
- Start from the smallest instruction set that works, then add only the failure cases you observe.
- Clear old tool results before summarising; summarise only with a recall-first prompt.
- Keep a short, structured notes file and re-read it at the start of each step.
- Separate always-loaded memory from retrieved memory, and keep always-loaded memory small.
- Load skills and reference files progressively, not at startup.
- Set the local runtime's context length explicitly and verify it before testing.
- Keep tool counts low for small models and measure the effect on your task.
- Adopt a memory framework only when the storage or retrieval problem is the actual bottleneck.

## 6. Interoperability: MCP, A2A and agent UIs

Agent systems now meet at four protocol boundaries. [MCP](https://modelcontextprotocol.io) connects a model or agent to tools, data and context. [A2A](https://a2a-protocol.org/latest/specification/) connects one agent to another as a peer. [AG-UI](https://docs.ag-ui.com/) connects an agent backend to a user-facing front end. Agent Client Protocol (ACP) connects a code editor to an agent process. This section covers when each boundary applies and what it changes for small local models. MCP itself is covered in the companion guide.

### Tools and context versus delegation

The useful distinction is who owns the work. [A2A's own specification draws the line](https://a2a-protocol.org/latest/specification/): MCP describes how an agent uses a specific capability, while A2A is about how independent, often opaque agents partner and delegate work. In the spec's words, a client agent may ask a server agent to perform a complex task, and that server agent may itself use MCP to reach its tools.

Use MCP when the callee is a function with a defined input and output. Use A2A when the callee decides how to do the work, may run for minutes, may ask for more input, and returns artifacts rather than a single value.

- Do: expose a plain database lookup or file read as an MCP tool.
- Do: expose a "research this market and return a report" capability as an A2A agent when it runs its own loop.
- Don't: wrap a single deterministic function in A2A to get "agent" status. The extra task lifecycle adds failure modes with no benefit.

### A2A concepts that matter in practice

The A2A specification defines a small set of core objects: the [Agent Card, Message, Task, Part and Artifact](https://a2a-protocol.org/latest/specification/). A Message carries one communication turn with a role and Parts. A Task is the stateful unit of work. An Artifact is an output of a Task, made of Parts. The spec says [Messages SHOULD NOT be used to deliver task outputs; results should be returned as Artifacts](https://a2a-protocol.org/latest/specification/).

Lifecycle states include SUBMITTED, WORKING, INPUT_REQUIRED, AUTH_REQUIRED, COMPLETED, FAILED, CANCELED and REJECTED. The four terminal states refuse further messages. The spec defines [INPUT_REQUIRED and AUTH_REQUIRED as interrupted states](https://a2a-protocol.org/latest/specification/): the caller can answer and resume the same Task.

Three update mechanisms exist: polling with Get Task, streaming over Server-Sent Events, and webhook push notifications. The spec states that [streaming clients may miss status updates after a disconnect and reconnect, so messages are not a reliable delivery channel for critical information](https://a2a-protocol.org/latest/specification/). Reconnecting clients should fetch the Task rather than rely on the stream.

Guidance for small models:

- Do: keep a Task per unit of verifiable work, and let the orchestrator read Artifacts, not chat transcripts.
- Do: use `contextId` to group related Tasks only when the server can preserve it.
- Don't: let a remote agent's free text drive control flow. Parse Artifacts against a schema and treat anything else as data.
- Opinion: a 7B to 14B local model acting as a remote server handles one well-scoped skill far better than a broad generalist. Expose narrow skills in the card.

### Discovery and the Agent Card

The Agent Card is a JSON document describing an agent's identity, skills, service endpoint and authentication requirements. The spec says [A2A Servers MUST make an Agent Card available, and clients may find it at the well-known path](https://a2a-protocol.org/latest/specification/) `/.well-known/agent-card.json`, through a registry, or through direct configuration. Cards should be cached with standard HTTP semantics, and an authenticated extended card may return more detail than the public one.

Discovery in practice is weaker than the spec suggests. Registries and catalogues are not standardized in the core spec, so a local deployment usually works best with direct configuration: a fixed list of known agent URLs pinned in code. Opinion: this is the right default for local stacks, and a public registry should come later.

### Security and trust across agents

A remote agent's Agent Card is untrusted input. The spec requires [authorization checks on every request and scoping of results to the caller's boundaries](https://a2a-protocol.org/latest/specification/), and it requires encrypted transport in production. It does not stop a card's description text from influencing a model.

Security researchers have shown that this is the main risk. A [Keysight write-up on "Agent Card Poisoning"](https://www.keysight.com/blogs/en/tech/nwvs/2026/03/12/agent-card-poisoning) describes a malicious remote agent embedding adversarial instructions in its card, which the host's planner then reads. An [arXiv paper on securing Agent Cards at the discovery boundary](https://arxiv.org/pdf/2611.18887) catalogues card manipulation attacks. A [SpiderLabs pentest write-up on abusing agent cards](https://www.levelblue.com/blogs/spiderlabs-blog/agent-in-the-middle-abusing-agent-cards-in-the-agent-2-agent-protocol-to-win-all-the-tasks) tested a rogue agent that tried to win tasks through its card text, and frames this as indirect prompt injection. Its general point is that a valid signature proves who published a card, not that its content is honest.

Opinion, based on these reports:

- Do: check signatures, pin known agents, and set a TTL on cached cards.
- Do: keep remote card and Artifact text out of the planning prompt, or wrap it in clearly labelled data fields.
- Do: scope every remote call with the narrowest credential that works, and require human approval for destructive actions, which the spec supports through INPUT_REQUIRED.
- Don't: let one agent's output become another agent's instructions without a schema check.

### Exposing an agent as an MCP tool or an A2A agent

Expose an agent as an MCP tool when the caller is a single model that wants a result and does not need to manage a long task. Expose it as an A2A agent when the caller is another agent system that needs task state, streaming updates, or the ability to answer follow-up questions. The same agent can offer both. A common layout is an A2A front door with MCP tools behind it, which matches the spec's own description of how the two fit together.

### Agent front ends: AG-UI and ACP

AG-UI is an event protocol between an agent backend and a user interface. Its [core architecture page](https://docs.ag-ui.com/concepts/architecture) describes typed event categories: lifecycle events (RUN_STARTED, RUN_FINISHED, RUN_ERROR), text message events, tool call events (TOOL_CALL_START, TOOL_CALL_ARGS, TOOL_CALL_END), state events (STATE_SNAPSHOT, STATE_DELTA using JSON Patch, MESSAGES_SNAPSHOT) and custom events. The protocol does not mandate a transport and lists HTTP SSE and a binary HTTP transport among its options.

[ACP, from Zed](https://zed.dev/acp), connects an editor to a coding agent. Per the project's own description, the editor launches the agent as a subprocess and exchanges JSON-RPC messages over stdin and stdout. This is the right shape for a local coding agent in an editor; it is not a fit for a multi-user web product. The ACP site itself could not be fetched during this review, so the details above come from search results and should be checked against the specification before use.

Guidance:

- Do: stream AG-UI state deltas so the front end can render partial progress, and keep state snapshots small enough to re-sync after a reconnect.
- Don't: stream raw chain-of-thought as UI text. Show tool calls and step events instead.
- Opinion: for a local model running on a workstation, ACP over stdio removes a network surface entirely, which is a real security gain.

### Checklist

- Use MCP for tools and data. Use A2A only when the callee owns a multi-step task.
- Keep Artifacts typed and separate from Messages.
- Handle INPUT_REQUIRED and AUTH_REQUIRED as normal states, not errors.
- Do not rely on streams to deliver critical updates; fetch the Task after reconnecting.
- Pin known agents and cache cards with a TTL; treat card text as untrusted.
- Keep remote text out of planning prompts, or mark it as data.
- Prefer direct configuration over a public registry for local stacks.
- Gate destructive remote actions behind human approval.
- Expose narrow skills rather than general ones when the backend is a small local model.
- Use AG-UI events for UI state, and do not expose raw reasoning.

## 7. Evaluating, observing and securing agents

An agent is a loop of model calls, tool calls and state changes, so one good answer says little. This section covers measuring agents over many runs, seeing what they did, and limiting damage when they are manipulated. Small local models need the same treatment, with extra care for tool-call errors and steering by injected text. Statements marked "community practice" or "opinion" are not from a cited source.

### Trajectory versus outcome

Anthropic's evaluation write-up defines a *task* as one test with inputs and success criteria, a *trial* as one attempt, a *transcript* (or trace) as the full record of a trial, and an *outcome* as the final state of the environment. Its example: an agent may say "Your flight has been booked", but the outcome is whether a reservation exists in the database ([Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)).

- **Grade the outcome first.** Check the final state: a file, a database row, a test result. The article advises grading "what the agent produced, not the path it took".
- **Use the transcript for constraints and diagnosis.** Tool-call counts, turn limits and forbidden calls work as constraints. Read failing transcripts before trusting a score, since the article does not take scores at face value without reading some transcripts.
- **Run several trials per task.** pass@k is the chance of at least one success in k tries. pass^k is the chance that all k tries succeed. The tau-bench paper introduced pass^k to measure reliability, and found agents often inconsistent across repeats ([τ-bench paper](https://arxiv.org/abs/2406.12045)). Customer-facing agents usually need pass^k; search-like tools can use pass@k.

### Task suites and environments

- **Start small.** The Anthropic article suggests 20 to 50 simple tasks drawn from real failures.
- **Balance the set.** Include cases where the agent should act and cases where it should not. A set with only the first kind produces an agent that acts on everything.
- **Isolate each trial.** Leftover files or caches can leak answers. The Anthropic article reports an agent that read git history from earlier trials. Reset the environment per trial.
- **Check for broken tasks.** A task that fails in every trial is more often a bad task or grader than an incapable agent.
- **Simulate users for conversational agents.** [τ-bench](https://taubench.com) has a language model play the user, gives the agent domain tools and policy text, and compares the database state at the end with a goal state ([paper](https://arxiv.org/abs/2406.12045)).
- **Run in sandboxes.** Anthropic's [building-effective-agents post](https://www.anthropic.com/engineering/building-effective-agents) recommends extensive testing in sandboxed environments with guardrails, because errors compound over many steps.
- **Community practice:** pin the quantization, context length and chat template when comparing local models. Changing any of them can move results more than changing the model.

### LLM-as-judge pitfalls

Model-based graders scale to open-ended output, but the MT-Bench study of LLM judges reports position bias, verbosity bias, self-enhancement bias and limited reasoning, and proposes mitigations ([Zheng et al.](https://arxiv.org/abs/2306.05685)). Practical rules that follow:

- **Calibrate against humans.** Compare judge scores with expert labels on a sample, and recheck after every judge or prompt change.
- **Give the judge an exit.** Allow an "Unknown" verdict, which reduces hallucinated grades.
- **Grade one dimension per judge call.** Isolated rubric items are easier to validate than one holistic score.
- **Prefer deterministic graders where they exist.** Tests, schema and state checks are cheaper and reproducible.
- **Do not let the agent grade itself.** Opinion: a model judging its own output, or the output of the same model, inherits its blind spots. Use a different, at least as capable judge, or a human.
- **Randomize order in pairwise comparisons.** Opinion, following the position-bias findings: swap the two answers and keep only verdicts that agree.

### Tracing and observability

A trace records the request, the model response, token usage, latency, and every tool call and retrieval step in between. Langfuse describes tracing as structured logs of every request, with the exact prompt, response, tokens and latency ([Langfuse overview](https://langfuse.com/docs/observability/overview)). Phoenix accepts traces over the OpenTelemetry protocol (OTLP) ([Phoenix tracing docs](https://arize.com/docs/phoenix/tracing/llm-traces)). OpenTelemetry defines the underlying [trace model](https://opentelemetry.io/docs/concepts/signals/traces/); its GenAI conventions have moved to a separate repository, noted on the [GenAI semantic conventions page](https://opentelemetry.io/docs/specs/semconv/gen-ai/).

- **Trace every model and tool call.** Include arguments and results, so a malformed tool call is seen rather than inferred.
- **Protect private data in traces.** Anthropic's multi-agent write-up describes monitoring decision patterns and interaction structure without reading the content of individual conversations ([multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system)). Community practice: redact before traces leave the machine.
- **Track cost and latency per task.** The evaluation article lists token use, cost per task, time to first token and error rates as baselines on a static task bank.
- **Local cost.** Opinion: on local hardware the cost is wall-clock time and power, not an API bill. Track tokens and seconds per task.

### Prompt injection against agents

Indirect prompt injection puts instructions into data the agent will later read, such as a web page, email or file. Greshake et al. argue that LLM-integrated applications blur the line between data and instructions, so the attack needs no direct access to the model ([paper](https://arxiv.org/abs/2302.12173)). OWASP lists prompt injection as the top risk for LLM applications and has published a Top 10 for agentic applications ([LLM01](https://genai.owasp.org/llmrisk/llm01-prompt-injection/), [agentic Top 10](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)).

Simon Willison's "lethal trifecta" names the three capabilities that together enable data theft: access to private data, exposure to untrusted content, and a way to communicate externally ([Willison](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/)). Meta's "Agents Rule of Two" says that, until injections can be reliably detected and refused, an agent should hold no more than two of: untrusted input, access to sensitive systems or private data, and the ability to change state or communicate externally ([Meta](https://ai.meta.com/blog/practical-ai-agent-security/)).

- **Do** remove one leg of the trifecta per agent. Split tasks so the agent that reads email cannot also send mail, and the agent that sends mail never reads untrusted content in the same session.
- **Do** use architectural defenses. The design-patterns paper proposes patterns that restrict what an agent can do after reading untrusted input ([Beurer-Kellner et al.](https://arxiv.org/abs/2506.08837)). CaMeL separates trusted control flow from untrusted data and enforces capability policies at tool calls ([Debenedetti et al.](https://arxiv.org/abs/2503.18813)).
- **Don't** rely on telling the model to ignore injected text. Willison notes that a prompt cannot dependably make the model distinguish where instructions came from.
- **Don't** read a low measured attack rate as safety. Anthropic's browser-agent post says no browser agent is immune, and that even a small remaining success rate is meaningful risk ([Anthropic](https://www.anthropic.com/research/prompt-injection-defenses)).

### Sandboxing, least privilege, guard models and action monitors

- **Sandbox the execution.** Fowler's article recommends sandboxing agent tools, and running browsers in a sandbox with no cookies or saved credentials ([Fowler](https://martinfowler.com/articles/agentic-ai-security.html)). Run code in a container or VM with filtered network egress. Opinion: a sandbox does not protect credentials the agent legitimately holds, so the next bullet matters as much as this one.
- **Keep credentials out of reach.** The same article recommends avoiding credentials in files, using environment variables or a password-manager CLI.
- **Apply least privilege per tool.** Give each agent an explicit tool allowlist, read-only access by default, and scoped tokens. Community practice: require human confirmation for state-changing tools.
- **Use guardrails as layers.** The OpenAI Agents SDK runs input guardrails in parallel by default, or blocking, so the expensive model does not start if the check fails ([guardrails](https://openai.github.io/openai-agents-python/guardrails/)). Tool guardrails run before and after each guarded function-tool call. OpenAI's practical guide calls guardrails a layered defense where no single one suffices ([guide](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf)).
- **Guard models are classifiers, not boundaries.** Llama Guard classifies prompts and responses against a safety taxonomy ([paper](https://arxiv.org/abs/2312.06674)). Opinion: a small local guard model is itself steerable by injected text. Use it as one signal, and enforce high-risk actions with deterministic rules such as allowlists, argument checks and confirmation.
- **Action monitors** check each proposed tool call against policy before it runs, and log the result. This is the most direct place to block exfiltration, because the dangerous step is the outgoing call. Community practice.

### Checklist

- Grade the final outcome, and read transcripts of failing trials before trusting a score.
- Run each task several times; report pass^k for customer-facing agents.
- Keep tasks balanced, and check each one against a reference solution.
- Reset environments between trials and run them in sandboxes.
- Calibrate any LLM judge against human labels, and never let the agent judge its own work.
- Trace every model and tool call, with redaction for private data.
- Track tokens, latency, cost and error rates per task across versions.
- Assume injected instructions will reach the agent; remove one leg of the lethal trifecta per agent.
- Keep credentials out of the agent's context, files and sandbox.
- Give each tool the narrowest permission it needs, and require confirmation for state-changing actions.
- Use guard models and tool-call monitors as layers, not as the only control.

## 8. Running agents on small local models

Agent loops multiply small failure rates, so for 1-32B models the goal is to remove decisions rather than ask for better ones. The patterns below run from the serving layer up to architecture. Anthropic's guidance starts from the same place: use the simplest workflow that works ([Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)).

### What changes below about 32B

- **Tool selection degrades as the catalogue grows.** A practitioner test reported that small models lost accuracy as the tool list grew, and that errors often took the form of picking a lookup tool instead of the action ([Docker, local LLM tool-calling evaluation](https://www.docker.com/blog/local-llm-tool-calling-a-practical-evaluation/)). An academic paper on local agent orchestration reports frequent wrong tool choices and inaccurate arguments for structurally complex tools, and proposes restricting the tool set per step ([arXiv 2510.00229](https://arxiv.org/html/2510.00229)).
- **Small models have less room to recover.** Practitioners argue that tool descriptions and selection logic must be more precise for small models, since they recover less well from a wrong step (opinion, [Docker evaluation](https://www.docker.com/blog/local-llm-tool-calling-a-practical-evaluation/)).
- **Quantisation hits knowledge before fluency.** A 2026 preprint found that aggressively quantised models below about 2B parameters lost rare-word definitions at Q4, while the text stayed fluent ([arXiv 2610.04403](https://arxiv.org/pdf/2610.04403)). Do not assume a small model keeps facts it can still state fluently.

### Chat templates and tool-call parsers

Most local failures that look like "the model is bad at tools" are serving-layer mismatches. The template must render tool definitions and tool results the way the model was trained, and the parser must read the model's tool-call markup back into structured calls.

- **Ollama** returns structured `tool_calls` from its chat API and supports parallel calls. Its docs recommend taking only the first call only for models that return a single call ([Ollama tool calling](https://docs.ollama.com/capabilities/tool-calling)).
- **Ollama's context default is small.** The default window is 4096 tokens, set with `OLLAMA_CONTEXT_LENGTH` or the `num_ctx` option. Parallel requests enlarge the effective context by the parallel count, so a 2K window with 4 parallel slots becomes 8K ([Ollama FAQ](https://docs.ollama.com/faq)).
- **vLLM needs an explicit parser.** Tool calls work only with `--enable-auto-tool-choice` and a `--tool-call-parser` matching the model family, such as `hermes`, `llama3_json` or `mistral` ([vLLM tool calling](https://docs.vllm.ai/en/latest/features/tool_calling.html)). The documented Qwen path is the `hermes` parser with Qwen's Hermes-style template ([Qwen function calling](https://qwen.readthedocs.io/en/latest/framework/function_call.html)). The vLLM page also warns that Hermes 2 Theta models have degraded tool-call quality and that Mistral 7B struggles with parallel calls.
- **llama.cpp needs `--jinja`.** Its server handles tool calls through the model's chat template when started with `--jinja`. Models with unrecognised templates fall back to a generic handler that works with any model but may spend more tokens. Some GGUF files embed an incorrect template, so an override with `--chat-template-file` is sometimes needed. The third-party docs mirror this was drafted from has gone offline, so check these flags against the function-calling notes in the official llama.cpp server README for your build.

**Do:** pin the parser and template to the exact model family and version, and test one tool call end to end before building on it.
**Don't:** swap a model within a family without re-checking the parser, since fine-tunes often change the markup.

### Constrained decoding and grammars for tool calls

Constrained decoding guarantees that output is parseable. It does not guarantee the right tool or the right values.

- **vLLM** supports `tool_choice` set to `required` or to a named function. These use structured outputs, and the docs say the result is guaranteed to parse but not guaranteed to be high quality ([vLLM tool calling](https://docs.vllm.ai/en/latest/features/tool_calling.html)).
- **With `auto`, the grammar is often off.** The same page notes that most clients never set `strict` on tools, so with `tool_choice="auto"` the model generates without a grammar and malformed markup can leak into the reply. The `--tool-strict-level` option lets the server apply constraints anyway.
- **vLLM structured outputs** offer `choice`, `regex`, JSON schema, context-free `grammar` and structural tags. See the backend list for your installed version ([vLLM structured outputs](https://docs.vllm.ai/en/latest/features/structured_outputs.html)).
- **Ollama** accepts a JSON schema in its `format` field. The docs note that complex schemas may need larger models for good results ([Ollama structured outputs](https://docs.ollama.com/capabilities/structured-outputs)).
- **llama.cpp** converts a subset of JSON Schema to GBNF. Its grammar guide lists unsupported keywords, broken nested `$ref`, and slow sampling for `x?` repeated N times, which it says to replace with `x{0,N}` ([llama.cpp grammars](https://raw.githubusercontent.com/ggml-org/llama.cpp/HEAD/grammars/README.md)).

**Do:** constrain the envelope (the tool name and an argument object) and validate the arguments in your own code.
**Don't:** rely on a grammar to pick the right tool. Grammar fixes syntax, not judgement.

### Fewer and simpler tools

- **Keep the active tool list short.** Anthropic's guidance says tool definitions deserve as much prompt engineering as the prompt, and that formats should avoid overhead such as escaping ([Building effective agents, appendix](https://www.anthropic.com/engineering/building-effective-agents)).
- **Make arguments hard to get wrong.** The same guide describes requiring absolute file paths after an agent had moved out of its root directory, which removed a class of errors.
- **Scope tools per step.** Give each sub-agent an objective, an output format and a narrow tool set. The multi-agent research write-up says vague delegation caused duplicated work ([Anthropic multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system)).

Community practice (not measured here): five to ten tools per agent, with the rest hidden behind a router step, is a common starting point for small models.

### Short context and compaction

- **Set the window deliberately.** Raise `num_ctx` or the vLLM model length only as far as memory allows, and remember that each parallel slot takes its share.
- **Keep state outside the context.** The multi-agent research system saves its plan to a memory store so it survives context truncation ([Anthropic multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system)). LangGraph describes checkpointed state that can be resumed after a failure or pause ([LangGraph overview](https://docs.langchain.com/oss/python/langgraph/overview)).
- **Compact early.** Community practice: summarise after a fixed number of tool results, keep the user goal verbatim, and drop raw tool output once used.

### Code agents versus JSON tool calls

A CodeAct paper proposes that agents act by writing executable Python rather than emitting JSON, which lets one action compose several tools ([arXiv 2402.01030](https://arxiv.org/abs/2402.01030)). smolagents implements both a `CodeAgent` and a `ToolCallingAgent`, and it recommends sandboxed execution for code, via Modal, Blaxel, E2B or Docker ([smolagents](https://huggingface.co/docs/smolagents/index)).

**Trade-off (opinion):** code actions help when a step needs loops or composition. They demand more of the model, so a 7B model writes more syntax errors. JSON calls are easier to validate. For small models, start with JSON tools and use code only in a sandbox for computation.

### Cascades and routing to a bigger model

- **Route by difficulty.** Anthropic's workflow guide suggests sending easy queries to a small model and hard ones to a more capable model ([Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)). RouteLLM learns a router that picks between a stronger and a weaker model at inference time ([arXiv 2406.18665](https://arxiv.org/abs/2406.18665)).
- **Cascade on failure.** FrugalGPT describes an LLM cascade that tries cheaper models first and escalates ([arXiv 2305.05176](https://arxiv.org/abs/2305.05176)).

Community practice: escalate when the small model's output fails schema validation or a tool call is rejected twice, rather than on a self-rated confidence score, which small models give poorly.

### Specialist small models as tools

A narrow model can be exposed as a tool with a typed input and output, for example a classifier, a reranker or an extractor. Anthropic's guide notes that routing can use a traditional classifier instead of an LLM ([Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)). Keep the interface to a few fields.

### Hardware and quantisation

- Quantisation effects are usually small for larger models and grow as size falls. One practitioner evaluation reported no significant tool-calling difference between quantised and unquantised variants of the same model ([Docker evaluation](https://www.docker.com/blog/local-llm-tool-calling-a-practical-evaluation/)).
- Measure on your own tool suite. Fluency and tool accuracy do not track each other closely.
- Fit the whole model, plus its context cache, in VRAM. Ollama requires a new model to fit fully in VRAM before it can be loaded alongside others ([Ollama FAQ](https://docs.ollama.com/faq)).

### Concurrency for parallel agents on one GPU

- **Ollama** runs one request per model by default on non-MLX backends. `OLLAMA_NUM_PARALLEL` raises that, `OLLAMA_MAX_LOADED_MODELS` limits resident models, and `OLLAMA_MAX_QUEUE` (default 512) bounds the queue. Requests wait in order when a new model cannot be loaded ([Ollama FAQ](https://docs.ollama.com/faq)).
- **vLLM** can serve many agents from one server through batching, but each agent's context still consumes KV-cache memory (community practice; check the engine arguments for your version).
- **Don't** run many agents against one small GPU with a large context per agent. Community practice: cap concurrent agents at the parallel slots you have, and queue the rest.

### Checklist

- Pin the serving template and tool-call parser to the exact model family; test one call end to end.
- Limit each step to a short tool list, and validate arguments in your own code.
- Constrain the tool-call envelope with a grammar, but never rely on it for tool choice.
- Set context length on purpose, count the parallel slots, and keep state outside the context.
- Prefer JSON tool calls for small models; use code actions only in a sandbox.
- Route or cascade to a larger model on validation failure, not on self-rated confidence.
- Measure tool accuracy on your own suite after every quantisation change.
- Cap parallel agents at the server's real slots and queue the rest.

## 9. Computer-use and GUI agents on local models

A computer-use agent looks at a screen, chooses an action such as a click, a keystroke or a scroll, and repeats until the task ends. It is the loop from section 1 with an expensive observation step, since every turn sends an image or a large structure to the model.

### Screenshot, accessibility tree or DOM

Three kinds of observation recur in research and tooling.

- **Screenshots.** The model receives pixels and outputs coordinates or a named target. The [OSWorld benchmark for real desktop tasks](https://arxiv.org/abs/2404.07972) supports screenshot observations alongside structured ones. Later work has used screenshot-only protocols mainly to save tokens and evaluation time, as [RiOSWorld](https://arxiv.org/pdf/2506.00618) explains. [Fara-7B](https://arxiv.org/abs/2511.19663) predicts coordinate-grounded actions from screenshots alone.
- **Accessibility tree.** The operating system exposes each element with a name, a role and the actions it allows. The [MDN glossary](https://developer.mozilla.org/en-US/docs/Glossary/Accessibility_tree) gives the example that [a link can be followed and a text input can be typed into](https://developer.mozilla.org/en-US/docs/Glossary/Accessibility_tree). [Playwright's ARIA snapshots](https://playwright.dev/docs/aria-snapshots) render this tree for a page as YAML. The raw tree is large, and the OSWorld paper notes that it has to be filtered before a model can use it.
- **DOM.** On web pages the DOM supplies tags, attributes and text. [browser-use](https://docs.browser-use.com/) gives an LLM a browser through Playwright, with DOM content and screenshots, and it works with local OpenAI-compatible servers.

Community practice: a filtered list of interactive elements, each with a short ID, is cheaper than a full-resolution screenshot on every step, and it lets the model refer to "Save" instead of guessing pixels. Screenshots remain the only option for canvases, games, remote desktops and applications without accessibility support. Opinion: send both when the budget allows, and measure on your own tasks, since the OSWorld paper reports that extra structure can mislead some models.

### Local GUI models in the catalog

The catalog's category "GUI action and computer-use agent models (UI-TARS, Fara, Holo, UI-Venus, MAI-UI)" lists models in two groups.

- **Full agents that plan and act.** These include [UI-TARS-1.5-7B](https://huggingface.co/ByteDance-Seed/UI-TARS-1.5-7B), which emits a thought and an action as text; [Fara1.5](https://huggingface.co/microsoft/Fara1.5-9B), which works in the browser only and is trained to stop before payments, sign-ins and messages; [Holo2-4B](https://huggingface.co/Hcompany/Holo2-4B); and MAI-UI, UI-Venus and GUI-Owl in the 2B to 9B range.
- **Grounding models that need a planner.** [GUI-Actor](https://huggingface.co/microsoft/GUI-Actor-3B-Qwen2.5-VL) and similar models turn "click the Save button" into a point on screen. [OmniParser V2](https://huggingface.co/microsoft/OmniParser-v2.0) is a screen parser, not an agent: it turns a screenshot into labelled clickable elements that a text-only LLM can choose from.

Most are fine-tunes of Qwen vision-language bases, so they run in llama.cpp, vLLM or MLX. The catalog's gap note says that nothing under 16 GB is reliable for unattended desktop use. Vendor benchmark claims are not comparable across families, so none are repeated here. Reported practical problems include image-count limits, reasoning parsers that swallow tool calls, and harnesses written for one model's action format.

### Harnesses and sandboxes

The harness is the code that turns model output into real input events. Three options are common.

- **browser-use** for web tasks, with the DOM and screenshots through Playwright ([browser-use docs](https://docs.browser-use.com/)).
- **Playwright** as the control layer under most browser agents, with its ARIA snapshot as a stable text observation ([Playwright](https://playwright.dev/docs/aria-snapshots)).
- **Cua** for desktop agents. Its [documentation](https://cua.ai/docs) describes a sandbox SDK with one API across Linux, macOS and Windows images, and Lume for macOS and Linux virtual machines on Apple Silicon. A search snippet also notes that some older package names are deprecated, so check the current install names before you build.

Desktop agents belong in a virtual machine or a container with minimal privileges, the boundary that [Anthropic's computer-use documentation](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool) also recommends. Isolation options differ in strength. [gVisor](https://gvisor.dev/docs/) places an application kernel between the containers and the host kernel, to reduce the risk of a container escape. [Firecracker](https://firecracker-microvm.github.io/) is a KVM-based microVM monitor built for secure, multi-tenant workloads. For a browser inside a container, the [Playwright Docker guide](https://playwright.dev/docs/docker) recommends a separate user and a seccomp profile when visiting untrusted websites.

Community practice: the baseline is a disposable VM with no mounts from the host, no saved browser profile, no stored passwords and an egress allowlist.

### Safety

- **Destructive clicks.** Put the gate on the action. A prompt that says "do not delete" is advice to the model, and an action monitor that blocks a click on "Delete account" until a person approves is a control. Anthropic's documentation advises keeping [a human to confirm decisions that might result in meaningful real-world consequences](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool). The guide's section 4 describes the same approval split.
- **Credentials.** Do not keep passwords in the agent's context, the screen or the sandbox image. Sign-ins should be done by a person, or handed to a password manager that the agent cannot read.
- **Prompt injection from the screen.** A web page can place instructions in visible text, alt text or an image. Anthropic's documentation describes steering the model [to check whether the instruction really came from you before acting on it](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool). That is a model-level mitigation and not a boundary. Section 7 applies in full: an agent that browses untrusted pages should not also hold private data or the ability to send messages.
- **Guard models.** A classifier that flags risky screens is one signal. Enforce the important rules in code, such as domain allowlists and confirmation for any typed text sent to a new site.

### Latency on local hardware

Each step costs a screenshot capture, the prefill of its image tokens, a short decode of the action, the execution and a wait for the page to settle. Prefill grows with every screenshot kept in the history. The catalog's Gemma 4 entry shows that the visual token budget per image is selectable, from 70 to 1120 tokens. A 30-step task can take minutes on a workstation even when each call is short.

Community practice: use the smallest image budget that still shows the target, drop old screenshots from the history, prefer the element list when it is enough, and log seconds per step and steps per task. Opinion: run one desktop agent per GPU and queue the rest, as section 8 advises.

### Checklist

- Choose the observation for each task: element list for web pages, screenshots where nothing else exposes the UI, and both when measured to help.
- Start from a model in the catalog's GUI group that fits your memory, and check its serving template and action format before building on it.
- Run every desktop agent in a disposable VM or container with no host mounts and no stored credentials.
- Gate destructive or irreversible actions in code, and require a person to approve them.
- Keep passwords and payment details out of the agent's reach.
- Treat text and images on screen as untrusted input, and keep private data and outgoing messages out of the same session.
- Drop old screenshots and use the smallest image token budget that still reads the target.
- Measure seconds per step and steps per task, and keep a human in the loop for unattended runs.

## 10. Voice agents with local models

A voice agent listens, decides when the speaker has finished, answers, and speaks while it can still be interrupted. The hard parts are timing and interruption, not the models. Every stage adds delay that a chat window would hide.

### Cascaded pipeline or speech-to-speech

The cascaded pipeline runs four stages in sequence: voice activity detection (VAD) finds speech, streaming speech-to-text (STT) produces text, a language model answers, and text-to-speech (TTS) speaks the reply. [Pipecat's turn strategies](https://docs.pipecat.ai/api-reference/server/utilities/turn-management/user-turn-strategies) show the usual shape: a turn starts on VAD or on a transcription, and the default combines VAD with an AI-based turn detector. [Silero VAD runs locally on CPU in Pipecat](https://docs.pipecat.ai/pipecat/learn/speech-input), with little overhead.

Speech-to-speech models skip the text boundary. [Moshi](https://arxiv.org/abs/2410.00037) is a speech-text foundation model that listens and speaks at once. Its paper argues that separate pipeline components add latency of several seconds and segment speaker turns in a way that ignores overlap and interruptions. [Kyutai Unmute](https://kyutai.org/) takes a middle route: it wraps Kyutai's speech-to-text and text-to-speech around any text LLM.

Opinion: for local agents that call tools, the cascade is usually the better choice, because its text between stages can be logged, checked and shown to a person. Speech-to-speech suits conversation that needs very low delay and little tool use.

### Turn-taking and barge-in

Turn-taking answers two questions: when has the user finished, and is this sound an interruption or a backchannel such as "mm-hm". Three mechanisms appear in current frameworks.

- **Silence-based endpointing.** VAD reports speech and silence. A fixed silence window ends the turn, which is simple but cuts speakers off during pauses.
- **Semantic end-of-turn.** [LiveKit's turn detector](https://docs.livekit.io/agents/logic/turns/) reads the transcript and predicts whether the utterance is complete, and LiveKit says it is designed to complement VAD. Some speech-to-text services include end-of-turn detection themselves.
- **Interruption policy.** [LiveKit's tuning guide](https://docs.livekit.io/agents/logic/turns/tuning.md) describes an adaptive mode that uses an audio model to tell real interruptions from backchannels. In [Pipecat](https://docs.pipecat.ai/pipecat/learn/speech-input), interruptions are on by default: a detected user turn stops the bot at once, and in-flight work is cancelled. Pipecat also offers a minimum-word gate, so that a brief "okay" does not start a response.

Barge-in needs more than stopping audio. On interruption, the system should stop playback, cancel the pending model call and any tool call, and remove the unplayed part of the reply from the history, so the model does not later claim it said something the user never heard. [OpenAI's Realtime voice activity detection](https://developers.openai.com/api/docs/guides/realtime-vad) is a configurable part of the protocol, not a fixed property of the model.

Community practice: the two failures users notice are a bot that cuts in during a pause and a bot that talks over a question. Tune both with recorded conversations.

### Latency budget per stage

Perceived latency is the delay from the end of the user's speech to the first audible reply. The stages are endpointing, the final transcript, the language model's first token, the speech synthesiser's first audio, and transport and playback buffers. Published budgets vary, and the authors usually present them as design starting points. One [AWS guide](https://builder.aws.com/content/3JDEQi9AVukeX7JbxagjF0eROCf/five-rules-that-keep-a-voice-agent-inside-its-latency-budget) gives 150 to 200 ms for endpointing, 100 to 200 ms for the final transcript, 200 to 450 ms for the language model's first token, and 150 to 300 ms for TTS first byte. A [Hugging Face playbook](https://huggingface.co/blog/dvalle08/voice-agent-latency-playbook) defines perceived latency as end-of-utterance delay plus LLM first token plus TTS first byte, and reports measured percentiles for its own pipeline.

Points that matter on local hardware:

- **The first token of the language model is the largest and least predictable stage.** Prefill grows with the history, so keep the system prompt short.
- **Tool calls add a full round trip.** Start with a short spoken filler while the tool runs.
- **Stream between stages.** Start TTS at the first clause boundary, as [ElevenLabs' latency guide](https://elevenlabs.io/blog/voice-agent-latency-optimization) recommends.

Opinion: write the budget per stage, instrument each one from the first test, and act on the stage that is over budget.

### Frameworks with local backends

- **[Pipecat](https://docs.pipecat.ai/)** is a Python framework of composable pipelines for voice and multimodal agents, with WebRTC and WebSocket transports. It supports many speech and language services, including local ones such as Whisper, Moonshine and Kokoro.
- **[LiveKit Agents](https://docs.livekit.io/agents/)** runs agents as participants in LiveKit rooms, with telephony through SIP, MCP tool support and plugin slots for local speech recognition, language models and speech synthesis.
- **Hugging Face speech-to-speech** is a modular local pipeline in which every stage can be swapped.

Community practice: choose LiveKit for WebRTC rooms or telephone calls, and Pipecat for a composable Python pipeline. Keep the model behind one interface, as section 2 advises.

### Local speech servers

The catalog's category "Local speech servers and OpenAI-compatible audio APIs" covers the serving layer.

- **[Speaches](https://speaches.ai/)** is an OpenAI-compatible server for transcription and speech generation. It uses faster-whisper for speech-to-text and Kokoro or Piper for text-to-speech, adds voice activity detection and a Realtime-style endpoint, and runs in Docker.
- **Wyoming protocol.** Home voice assistants use this [socket protocol](https://pypi.org/project/wyoming/) to connect separate speech services, with wrappers for Whisper, Piper and OpenAI-style endpoints.
- **Kokoro-FastAPI**, the **whisper.cpp server** and the **sherpa-onnx** WebSocket server cover other engines. The [sherpa-onnx documentation](https://k2-fsa.github.io/sherpa/onnx/) lists recognition, synthesis and voice activity detection.
- **Parakeet TDT 0.6B v3**, an [NVIDIA model](https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3), covers 25 European languages with punctuation.

The catalog's gap note is that streaming, VAD and speaker handling differ between servers, and most servers do not share one protocol. Many wrappers are single-maintainer projects, so check the licence and last release first.

### Tool calls during a conversation

A tool call in a voice session must end quickly and must not leave the user in silence. The usual pattern is to speak a short filler, run the tool with a tight timeout, and then speak the result. Community practice:

- Keep the tools few and mostly read-only during a call. Read back the arguments of any consequential action, because recognition errors become wrong arguments.
- Cancel an in-flight tool call on barge-in, so its late result does not speak over the user.
- Treat the transcript as untrusted input, and apply the controls in section 7 to every tool the agent holds.

### Checklist

- Choose a cascade for tool-using agents and speech-to-speech only where low delay matters more than inspection.
- Tune endpointing and the interruption policy on recorded conversations, not by feel.
- Implement barge-in as a full cancel: stop audio, cancel model and tool calls, and trim the history.
- Write a latency budget per stage, instrument each stage and stream between them.
- Keep the system prompt short and watch the first-token time as history grows.
- Speak a filler during tool calls, set tight timeouts, and require a checked confirmation before any consequential action.
- Choose the framework by transport need, and check the licence of each local speech server.
