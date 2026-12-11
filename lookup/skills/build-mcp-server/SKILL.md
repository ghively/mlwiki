---
name: build-mcp-server
description: Build a Model Context Protocol server with tools, resources and prompts, covering schemas, errors, transports, authorization, security and testing with an inspector. Use when someone wants to expose a database, files, an API or a local model to AI clients through MCP, or asks how to test, secure or debug an MCP server.
license: CC-BY-4.0
---

# Build an MCP server

The goal is a server that offers a small set of well-described tools, resources and prompts over the Model Context
Protocol. It should have typed schemas, errors that a model can act on, a transport that fits the deployment, authorization
when it is remote, and tests that cover the protocol, the tool logic and the way a model picks the tools. The companion
guide holds the detail, and this skill gives the order of work. To make a model use tools in its own loop, see
[[skill:build-agent]]. To guard what the tools may do, see [[skill:add-guardrails-and-safety]].

## 1. Decide that a server is the right form

1. A script or a command-line tool is enough when one person runs it locally. Build a server when several clients the
   author does not control need the same live, authenticated access to a system. See
   [[guide:building-mcp-servers.md#when-to-build-an-mcp-server]].
2. Find your row in the scenario table: a local tool over files, a front end to an existing REST or OpenAPI service,
   a remote multi-user service, read-only knowledge, or a wrapper around a small model. See
   [[guide:building-mcp-servers.md#pick-your-scenario]].
3. Start from an official SDK or a framework, not from raw messages. The options are listed under
   [[category:MCP server frameworks, templates and API-to-MCP generators (FastMCP, official SDKs, mcp-go, rmcp, OpenAPI converters)]]
   and [[category:MCP SDKs, gateways, proxies and inspectors (official SDKs, FastMCP, MCP Inspector, mcpo, Docker MCP Gateway, ToolHive)]].
   The entries [[entry:FastMCP]] and [[entry:MCP Python SDK (mcp)]] give licence and status; confirm both on the official
   pages before choosing.

## 2. Choose tool, resource or prompt

- A **tool** is called by the model with arguments, and it may change state. See
  [[guide:building-mcp-servers.md#choosing-between-a-resource-a-tool-and-a-prompt]].
- A **resource** is read-only data that a client or user selects by URI. See
  [[guide:building-mcp-servers.md#resources]].
- A **prompt** is a template that the user chooses. See [[guide:building-mcp-servers.md#prompts]].

Put every state-changing operation behind a tool. Never put one behind a resource.

## 3. Write each tool's contract

1. **Name.** Use a service prefix and a verb, for example `notes_search` and `notes_get`. Names must be unique within the
   server. See [[guide:building-mcp-servers.md#naming-and-descriptions]].
2. **Description.** Say when to use the tool, when not to, the ID formats it expects, and what it returns.
3. **Input schema.** Use an object with `additionalProperties` set to false, few required fields, enums for closed choices,
   and one example per parameter. See [[guide:building-mcp-servers.md#wire-shape-of-a-tool]].
4. **Output schema.** Add one for structured results, and send the same JSON in a text block as well.
5. **Granularity.** Prefer a few workflow tools to one tool per endpoint. See
   [[guide:building-mcp-servers.md#workflow-tools-not-thin-wrappers]].
6. **Size.** Offer a concise and a detailed response mode, and paginate or truncate large results. See
   [[guide:building-mcp-servers.md#token-efficient-responses]].

## 4. Set annotations honestly, and enforce permissions in code

Annotations such as read-only, destructive, idempotent and open-world drive the confirmation prompts that clients show.
They are hints, and clients must treat them as untrusted, so they enforce nothing. See
[[guide:building-mcp-servers.md#annotations-are-hints-not-security]].

Inside each handler, validate the input, check the caller's access on every call, rate-limit the calls, and treat the
output of any third-party content as untrusted.

## 5. Return errors that the model can act on

- The protocol has two error channels. Protocol errors cover requests the server cannot process at all. Tool execution
  errors are normal results marked as errors, so the model can read them and try again. See
  [[guide:building-mcp-servers.md#errors-results-versus-protocol-errors]].
- Never return an error string as a successful answer.
- Say what to change: the accepted format, the valid range, or one valid example value.
- Test which channel each SDK uses for an unknown tool name and for a bad argument. SDKs differ on this.

## 6. Pick the transport and the deployment

- **Local, one client, files or desktop access:** use stdio. The server runs with the client's privileges. See
  [[guide:building-mcp-servers.md#stdio]].
- **Remote, many clients:** use Streamable HTTP, with stateless replicas where possible. See
  [[guide:building-mcp-servers.md#streamable-http]] and [[guide:building-mcp-servers.md#stateless-scaling]]. The older HTTP with SSE transport has been replaced by
  Streamable HTTP in the specification, so check the current specification before choosing a transport.
- **Cross-call state:** mint an explicit handle with an expiry, and verify it on every call. See
  [[guide:building-mcp-servers.md#stateful-tools-and-handles]].
- **Behind a gateway or proxy:** check that the header and the body match, and that idle timeouts are longer than the
  stream keep-alives. See [[guide:building-mcp-servers.md#proxies-and-gateways]].
- **Secrets:** keep them out of parameters and tool output. Read them from the environment or a token store. See
  [[guide:building-mcp-servers.md#configuration-and-secrets]].
- **Distribution:** see [[guide:building-mcp-servers.md#packaging-and-distribution]] and
  [[category:MCP registries, packaging and distribution (official MCP Registry, MCP Bundles .mcpb, Docker MCP Catalog)]].

## 7. Secure the server and its tools

1. For HTTP, implement protected resource metadata, validate the audience of every token, and never pass a client's
   token through to a downstream API. Send the right challenge on 401 and 403. See
   [[guide:building-mcp-servers.md#authorization-for-http-servers]].
2. Keep the scopes small, and challenge with the scope that failed rather than the whole catalogue. See
   [[guide:building-mcp-servers.md#scope-design]].
3. Treat tool output and tool descriptions as untrusted input. Hash each full tool definition, including its
   description, and review it again on any change. This catches a definition that changes after approval. See
   [[guide:building-mcp-servers.md#prompt-injection-tool-poisoning-rug-pulls-and-shadowing]].
4. Require explicit confirmation, or a separate tool, for irreversible actions. See
   [[guide:building-mcp-servers.md#least-privilege-confirmation-and-secrets]].
5. Scanners and defences for tool poisoning are listed under
   [[category:MCP security: scanners, tool-poisoning defences, authorization servers and sandboxed runtimes]].

## 8. Test the protocol, the logic and the model's choice

Test at four layers, because each one catches a different failure:

1. **Protocol surface.** Use the inspector's command-line client to list and call the tools, and run its command-line checks
   in continuous integration. Run the same checks under each protocol era your clients use. See
   [[guide:building-mcp-servers.md#inspect-the-protocol-surface]] and the entry [[entry:MCP Inspector]].
2. **Tool logic.** Use in-memory client tests for most cases. Keep a few subprocess tests for stdio, because only a real
   launch catches stray output on the stream. See [[guide:building-mcp-servers.md#in-memory-client-tests]].
3. **Schema contracts.** Snapshot the tool list and fail the build on unintended differences. A renamed parameter is the
   most common silent break, because a model that learned the old name keeps sending it. See
   [[guide:building-mcp-servers.md#contract-tests-for-schemas]].
4. **Model behaviour.** Run a task suite of positive, negative and near-miss tasks against each model you support, and
   record the model, quantization, context length and sampling settings. See
   [[guide:building-mcp-servers.md#evaluate-with-real-models]] and
   [[guide:building-mcp-servers.md#regression-tests-for-descriptions]]. Test tools are listed under
   [[category:MCP testing, debugging, evaluation and observability tools (MCP Inspector, MCPJam, mcp-evals)]]. For the
   evaluation method itself, see [[skill:evaluate-agents]].

## 9. Serve small local models as clients

Small local models are the clients most sensitive to the design of the tool surface:

- Expose a small subset per request, using per-task profiles or client-side discovery. See
  [[guide:building-mcp-servers.md#designing-for-small-local-models]].
- Keep argument schemas flat. Accept common variants, such as a name in place of an ID, and normalise them on the server.
- Keep responses short, and make every error message a concrete correction.
- For reliability notes on small models and tool calling, see
  [[guide:building-mcp-servers.md#tool-calling-reliability-with-small-models]].

## 10. Log and observe without leaking data

- On stdio, log to stderr and never to stdout. See [[guide:building-mcp-servers.md#logging]].
- At each tool call, log the tool name, the request ID, the duration, the outcome class and the result size. Do not log raw
  arguments that may hold secrets or personal data.
- Count protocol errors and tool execution errors separately, because they mean different things for an error budget. See
  [[guide:building-mcp-servers.md#error-budgets]].
- Propagate trace context through the request metadata. See [[guide:building-mcp-servers.md#tracing-with-opentelemetry]].
  Send the counts and durations to the stack in
  [[category:Observability stacks for metrics, logs and traces (Prometheus, Grafana Loki, OpenTelemetry Collector, VictoriaMetrics, Jaeger)]].
  For a server that fails in use, triage its logs with [[skill:troubleshoot-systems-and-logs]].

## 11. Serve skills when the server holds instructions

If the server hands out reusable instructions, follow
[[guide:building-mcp-servers.md#serving-skills-from-an-mcp-server]] and
[[guide:building-mcp-servers.md#security-of-skills-and-scripts]]. The server should never run scripts on behalf of a
client, and it should refuse any path that escapes the skill folder. The options are under
[[category:Agent Skills and skill-serving MCP servers (SKILL.md packages, skill loaders, skills over MCP)]].

## Common mistakes

- Writing anything other than protocol messages to stdout in a stdio server. One stray print breaks the stream.
- Renaming a parameter. The model keeps sending the old name, and nothing in the protocol warns about it.
- Treating annotations as access control. They are hints only.
- Returning an error message as a successful result. The model and the client UI treat it as the answer.
- Designing around a client feature that the specification marks as deprecated. Check the deprecation list before adding a
  dependency on any feature.
- Putting secrets in parameters, or logging raw arguments.
- Passing one token through to several downstream services. Use a separate credential for each one.
- Assuming a stateless HTTP replica can hold session memory. Move state into a handle store with an expiry.
- Testing only in memory. The client's working directory and environment differ from the test process.

## 12. Deliver

Report in the layout of [[skill:present-findings-and-reports]], covering the following, and tie each item to its
evidence:

- the server's purpose, the primitives used, and the tool list with each schema and annotation;
- the transport and the deployment, and the authorization model if the server is remote;
- the tests run: protocol checks under each protocol era used, tool-logic tests, the schema snapshot, and the model task
  suite with the model, quantization and context length recorded;
- what was not checked, such as other clients, a real identity provider, hostile input at scale, and load;
- the official specification and SDK pages for each dependency, with licence and status confirmed on those pages, since
  the catalog rows are third-party data.

Work through [references/checklist.md](references/checklist.md) before reporting.
