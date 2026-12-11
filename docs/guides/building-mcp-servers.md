# Building MCP servers: best practices

A practical guide to building [Model Context Protocol](https://modelcontextprotocol.io) servers, including servers that wrap small local models and servers that serve Agent Skills. It is written against the current specification, **revision 2026-07-28**, which changed the protocol more than any revision before it. Older tutorials describe a handshake, sessions and server-initiated requests that this revision removes or deprecates.

*Researched 2026-12-10. Each section was drafted by a research agent that read the specification pages, checked against the published [changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog) and [deprecation registry](https://modelcontextprotocol.io/specification/2026-07-28/deprecated), and link-checked. Statements marked as community practice are not specification text. Check the specification before relying on a detail; it moves.*

The tools named here have catalog pages: [MCP server frameworks](../../encyclopedia/agent-frameworks-mcp-local-ai-apps/README.md), testing tools, security scanners, registries, Agent Skills and skill servers, SDKs and gateways, clients, and servers for developer tools, data and local models, all under the [Agent frameworks, MCP & local AI apps](../../encyclopedia/agent-frameworks-mcp-local-ai-apps/README.md) family.

## The 2026-07-28 revision in one minute

- **Stateless.** No `initialize` handshake and no `Mcp-Session-Id`. Every request carries `io.modelcontextprotocol/protocolVersion` and `io.modelcontextprotocol/clientCapabilities` in `_meta`. Servers MUST implement `server/discover`.
- **No server-initiated requests.** Elicitation, sampling and roots requests travel inside a result with `resultType: "input_required"` (Multi Round-Trip Requests), and the client retries with `inputResponses`.
- **Subscriptions** move to one long-lived `subscriptions/listen` stream; the HTTP GET stream, `resources/subscribe` and SSE resumability are gone. `ping` and `logging/setLevel` are removed.
- **Deprecated** (still working for at least twelve months): Sampling, Roots, Logging, the HTTP+SSE transport, `includeContext` values `thisServer`/`allServers`, and Dynamic Client Registration in favour of Client ID Metadata Documents.
- **New:** required `resultType` on every result, `ttlMs` and `cacheScope` cache hints on list and read results, `Mcp-Method` and `Mcp-Name` headers on HTTP, an `extensions` capability map (Tasks, Skills and Apps are extensions), and OpenTelemetry trace keys in `_meta`.

## Pick your scenario

| You are building | Read | Key decisions |
|---|---|---|
| A local tool over the user's files or desktop apps | [5](#5-transports-and-deployment), [6](#6-authorization-and-security) | stdio; stdout carries only protocol; take directories as tool parameters or configuration (Roots is deprecated); sandbox and least privilege |
| An MCP front end to an existing REST or OpenAPI service | [2](#2-designing-tools-that-models-use-well) | A few workflow-shaped tools rather than one tool per endpoint; errors as `isError` results the model can fix; generators exist but need pruning |
| A remote, multi-user service | [5](#5-transports-and-deployment), [6](#6-authorization-and-security) | Streamable HTTP; OAuth 2.1 with Protected Resource Metadata; audience checks and no token passthrough; stateless replicas; `cacheScope: "private"` for per-user lists |
| Read-only knowledge (docs, a database, a catalog) | [3](#3-resources-prompts-completion-and-caching), [2](#2-designing-tools-that-models-use-well) | Resources for browsable data, tools for model-chosen queries; pagination and cache TTLs; small, filtered results |
| A tool that needs the user mid-call (confirmation, a missing value, third-party sign-in) | [4](#4-client-features-sampling-elicitation-and-roots) | MRTR with elicitation; form mode for plain data, URL mode for anything secret; protect `requestState` |
| Long-running jobs (minutes, batches, approvals) | [4](#4-client-features-sampling-elicitation-and-roots) | The `io.modelcontextprotocol/tasks` extension, only when both sides declare it |
| A server that needs a language model itself | [4](#4-client-features-sampling-elicitation-and-roots), [8](#8-agent-skills-skill-mcp-servers-and-small-local-models) | Do not design around Sampling (deprecated); call a provider or run a small local model inside the server |
| A wrapper around a small specialist model (OCR, embeddings, a classifier) | [8](#8-agent-skills-skill-mcp-servers-and-small-local-models) | One narrow tool with an `outputSchema`; load the model once; a describe or health tool |
| A skill server for clients without native skill support | [8](#8-agent-skills-skill-mcp-servers-and-small-local-models), [example](../examples/skill-mcp-server/) | The Skills extension where supported; otherwise list/get/read tools plus `skill://` resources; digests; no path escapes; never run scripts |
| Tools for small local models as the client | [2](#2-designing-tools-that-models-use-well), [7](#7-testing-evaluation-and-observability), [8](#8-agent-skills-skill-mcp-servers-and-small-local-models) | Few tools per request, flat schemas with enums, short results; measure tool choice on each model you support |
| A server that must still serve older (2025) clients | [1](#1-architecture-lifecycle-and-capability-negotiation), [5](#5-transports-and-deployment) | Dual-era support: answer `initialize` for legacy clients, per-request `_meta` for modern ones |
| A server behind a gateway or proxy | [5](#5-transports-and-deployment), [6](#6-authorization-and-security) | Header and body must match (`-32020` on mismatch); gateway idle timeouts above stream keep-alives |
| Publishing a server for others | [5](#5-transports-and-deployment) | `npx`/`uvx`, OCI images or `.mcpb` bundles; a `server.json` in the MCP Registry; three separate version numbers |

## Quick start

A minimal server with the official Python SDK (`mcp` 2.3.0, which speaks revision 2026-07-28), in the style of the [skill server example](../examples/skill-mcp-server/server.py):

```python
from mcp.server.mcpserver import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from mcp_types import ToolAnnotations

mcp = MCPServer("notes")

@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=False))
def find_note(title: str) -> str:
    """Return the text of one note by its exact title, e.g. "Shopping list"."""
    if title != "Shopping list":
        raise ToolError(f"No note titled {title!r}. Titles are case-sensitive.")  # reaches the model as isError
    return "eggs, rice"

if __name__ == "__main__":
    mcp.run()  # stdio
```

Test it in-process with `async with Client(mcp) as c: await c.call_tool("find_note", {"title": "Shopping list"})` (`from mcp import Client`), and once over a real stdio launch.

## Contents

1. [Architecture, lifecycle and capability negotiation](#1-architecture-lifecycle-and-capability-negotiation)
2. [Designing tools that models use well](#2-designing-tools-that-models-use-well)
3. [Resources, prompts, completion and caching](#3-resources-prompts-completion-and-caching)
4. [Client features: sampling, elicitation and roots](#4-client-features-sampling-elicitation-and-roots)
5. [Transports and deployment](#5-transports-and-deployment)
6. [Authorization and security](#6-authorization-and-security)
7. [Testing, evaluation and observability](#7-testing-evaluation-and-observability)
8. [Agent Skills, skill MCP servers and small local models](#8-agent-skills-skill-mcp-servers-and-small-local-models)
9. [Worked example: a skill MCP server](#9-worked-example-a-skill-mcp-server)

## 1. Architecture, lifecycle and capability negotiation

This section describes how an MCP server fits into a host application, how messages are framed, how a connection starts, and what changed in revision 2026-07-28. Statements are taken from the [architecture overview](https://modelcontextprotocol.io/docs/2026-07-28/learn/architecture.md) and the specification pages linked below. Where a point is advice rather than specification text, it is marked as community practice.

### Hosts, clients and servers

An MCP **host** is the AI application. It creates one **client** per server, and each client keeps a dedicated connection to its **server** ([architecture](https://modelcontextprotocol.io/docs/2026-07-28/learn/architecture.md)). Local servers that use stdio typically serve a single client. Remote servers that use Streamable HTTP typically serve many clients. A server should therefore never assume it is the only peer, or that its clients share its process lifetime.

### JSON-RPC base

All messages follow [JSON-RPC 2.0](https://modelcontextprotocol.io/specification/2026-07-28/basic/index.md#messages):

* **Requests** carry an `id` that is a string or integer and **MUST NOT** be `null`. An ID must not match one the sender is still waiting on.
* **Result responses** carry a `resultType` (see the changelog section below). **Error responses** carry an integer `code` and a `message`, and may carry `data`.
* **Notifications** carry no `id` and receive no response.
* Servers **MUST NOT** initiate JSON-RPC requests. Server-to-client input is requested through [Multi Round-Trip Requests](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/index.md) instead.

Error codes are partitioned. `-32000` to `-32019` is legacy and must not get new meanings. `-32020` to `-32099` is reserved for the specification: `-32020` is `HeaderMismatch`, `-32021` is `MissingRequiredClientCapability` and `-32022` is `UnsupportedProtocolVersion`. A server on this revision **MUST NOT** emit `-32002` (resource not found, now `-32602`) or `-32042` ([basic index](https://modelcontextprotocol.io/specification/2026-07-28/basic/index.md)).

### The handshake is gone in 2026-07-28

Through `2025-11-25`, a connection began with an `initialize` request, a server response carrying its capabilities, and a `notifications/initialized` notification. The client SHOULD NOT send requests other than pings before the server answered `initialize` ([2025-11-25 lifecycle](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle.md)).

Revision 2026-07-28 removes that handshake. Each request instead carries `_meta` fields. Required on every request are `io.modelcontextprotocol/protocolVersion` and `io.modelcontextprotocol/clientCapabilities`. A request missing a required field is rejected with `-32602`, and over HTTP with `400 Bad Request` ([basic index](https://modelcontextprotocol.io/specification/2026-07-28/basic/index.md#_meta)). A server **MUST NOT** rely on capabilities the client did not declare in that request. If it needs one, it returns `MissingRequiredClientCapabilityError` (`-32021`) with `data.requiredCapabilities`.

### Version negotiation and server/discover

If a server does not implement the requested version, it **MUST** answer with `UnsupportedProtocolVersionError` (`-32022`) and list its versions in `data.supported`. The client should pick a mutually supported version and retry ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning.md)).

Servers **MUST** implement `server/discover`. It returns `supportedVersions`, `capabilities`, an optional `instructions` string, `_meta["io.modelcontextprotocol/serverInfo"]`, and the new cache fields `ttlMs` and `cacheScope` ([server/discover](https://modelcontextprotocol.io/specification/2026-07-28/server/discover.md)). Clients may call it up front, but are not required to. The `serverInfo` value is self-reported and must not drive security decisions.

Capabilities are advertised through the `extensions` map in capabilities. Extension identifiers use the `_meta` key rules, and a party that does not know an extension must revert to core behavior or reject the request ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning.md#extension-negotiation)).

### What changed in 2026-07-28

The [changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog.md) and [deprecation registry](https://modelcontextprotocol.io/specification/2026-07-28/deprecated.md) list these changes.

Major changes:

1. Protocol-level sessions and the `Mcp-Session-Id` header are removed. List endpoints no longer vary per connection.
2. The `initialize` and `notifications/initialized` handshake is removed, and `_meta` carries version, client capabilities and client info on every request.
3. `server/discover` is added and mandatory for servers.
4. The HTTP GET stream and `resources/subscribe` and `resources/unsubscribe` are replaced by `subscriptions/listen`.
5. `ping`, `logging/setLevel` and `notifications/roots/list_changed` are removed. The log level moves to `io.modelcontextprotocol/logLevel` per request.
6. Experimental tasks move to the `io.modelcontextprotocol/tasks` extension, with polling through `tasks/get`, a new `tasks/update`, and `tasks/list` removed.
7. Multi Round-Trip Requests (MRTR) replace server-initiated `roots/list`, `sampling/createMessage` and `elicitation/create`.
8. Every result carries a required `resultType`, either `"complete"` or `"input_required"`. Clients treat a missing value as `"complete"`.
9. SSE resumability (`Last-Event-ID`, event IDs) is removed. A broken stream loses the in-flight request, and the client re-issues it with a new ID.

Minor changes: extensions field in capabilities; OpenTelemetry `_meta` keys; deterministic `tools/list` order (SHOULD); `Mcp-Method` and `Mcp-Name` headers and `x-mcp-header`; `ttlMs` and `cacheScope` on cacheable results; resource-not-found moves to `-32602`; RFC 9207 `iss` validation; DCR `application_type` and issuer-bound client credentials; relaxed JSON Schema 2020-12 for `inputSchema` and `outputSchema`; removal of `notifications/elicitation/complete` and URL-mode `elicitationId`; the error-code allocation policy above.

Deprecated, still in the spec: Roots, Sampling and Logging; the HTTP+SSE transport; the `includeContext` values `"thisServer"` and `"allServers"`; and OAuth Dynamic Client Registration, in favor of Client ID Metadata Documents. The lifecycle policy requires a minimum twelve-month window, and no feature has been removed yet.

### Message patterns

The [patterns page](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/index.md) defines three patterns that every transport carries.

* **Request and response**, with optional progress and log notifications scoped to the request.
* **Multi Round-Trip Requests.** The server answers `tools/call`, `prompts/get` or `resources/read` with `resultType: "input_required"`, an optional `inputRequests` map and an optional `requestState`. The client retries with a new `id`, the same `requestState` echoed back, and the answers in `inputResponses`. A server must treat `requestState` as attacker-controlled and protect its integrity, with HMAC or AEAD. It should also add a principal, an expiry and a request digest. Those measures do not make a state single-use, so one-time operations must enforce that server-side ([MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr.md)).
* **Subscribe and notify.** The client sends `subscriptions/listen` with a filter (`toolsListChanged`, `promptsListChanged`, `resourcesListChanged`, `resourceSubscriptions`). The server acknowledges and tags every notification with `io.modelcontextprotocol/subscriptionId`, which is the JSON-RPC ID of the listen request ([subscriptions](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions.md)).

### Stateless or stateful

The base specification says MCP is stateless: a server processes each request on its own, must not infer context from earlier requests, and must not treat a connection or stdio process as a conversation. Any state that spans requests has to be named by an explicit identifier that the client sends on each call ([basic index](https://modelcontextprotocol.io/specification/2026-07-28/basic/index.md#statelessness)).

For a server, this means that an in-memory cart or login cache is an implementation choice, not something the protocol provides. Community practice is to mint an opaque handle in a tool result, pass it back as a tool argument, and keep the state in an external store with a TTL ([Philipp Schmid](https://www.philschmid.de/mcp-best-practices)). Stdio servers should be restartable, because a restart loses in-flight requests, and the client must re-send `subscriptions/listen`.

### Transport notes that affect the design

* **stdio.** Messages are newline-delimited with no embedded newlines. A server **MUST NOT** write anything to stdout that is not a valid MCP message, and may log to stderr. It should exit when stdin closes ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio.md)).
* **Streamable HTTP.** There is one endpoint. Every POST carries an `MCP-Protocol-Version` header that must match `_meta`. The server must validate `Origin`, should bind to localhost when run locally, and should authenticate every connection. Notification POSTs get `202 Accepted` ([streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http.md)).

### Dual-era servers and fallback

A server that supports both the handshake and the modern model is a dual-era server. The [compatibility matrix](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning.md#compatibility-matrix) shows that a modern client cannot talk to a legacy server, so clients probe first. On stdio, a client sends `server/discover` and falls back to `initialize` only on an error that is not a recognized modern error, or on a timeout. The fallback must not depend on one error code. Over HTTP, a client inspects the body of a `400` before falling back. A modern-only server should name its supported versions in any error it returns to an `initialize` request.

### When to build an MCP server

The specification does not answer this question. Practitioner guidance points the same way: build an MCP server when several clients you do not control need the same live, authenticated access to an external system, because a CLI or prompt cannot offer that to every host ([Evil Martians](https://evilmartians.com/chronicles/most-mcp-servers-dont-need-to-exist-your-case-might-be-an-exception)). Start with a CLI for local scripting and debugging, and let the CLI, the server and a skill share one implementation ([PatrickJS gist](https://gist.github.com/PatrickJS/7d1c664d85a5c62244498028ecdb4520)). Skills carry instructions, examples and templates that teach an agent to use capabilities that live elsewhere ([Parallel](https://parallel.ai/articles/mcp-vs-skills-vs-clis)). Build a plain HTTP API instead when the only consumer is your own application.

### Checklist

* Declare `_meta` protocol version and client capabilities correctly, and treat missing fields as `-32602`.
* Implement `server/discover` with `ttlMs` and `cacheScope`.
* Return `UnsupportedProtocolVersionError` with a `supported` list instead of guessing.
* Never emit `-32002`, `-32042`, or the removed `initialize`-era methods.
* Use `resultType` on every result, and MRTR only for `tools/call`, `prompts/get` and `resources/read`.
* Protect `requestState` with integrity checks and enforce single use where needed.
* Keep state behind explicit handles, not connection identity.
* Keep stdout clean on stdio, and exit on stdin EOF.
* Do not use deprecated Roots, Sampling, Logging, HTTP+SSE or `includeContext` values in new code.
* Choose MCP only when shared, live or authenticated access justifies it.

## 2. Designing tools that models use well

A tool is a contract between a deterministic server and a non-deterministic caller. The model decides whether to call a tool, which arguments to pass, and how to read the result. The [tools specification](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) defines the wire shape. The design choices that decide whether models use the tool correctly are left to the server author.

### Wire shape of a tool

A server that exposes tools declares the `tools` capability and answers `tools/list` with the tools currently available. Each tool definition has these fields:

* `name` (required). The spec says it should be 1 to 128 characters from `A-Z`, `a-z`, `0-9`, `_`, `-` and `.`, and unique within the server. Names are case-sensitive. Uniqueness is only per server, so aggregating clients may need to add a prefix of their own ([spec](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#tool-names)).
* `inputSchema` (required). It must be a JSON Schema object, not `null`. A tool without parameters should use `{"type": "object", "additionalProperties": false}`. The 2026 revision allows any JSON Schema 2020-12 keyword in both schemas ([changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
* `title`, `description`, `icons`, `outputSchema`, `annotations`. These are optional in the spec. Write a `description` anyway, since it is the main text that steers the model.
* `outputSchema`. When present, servers must return `structuredContent` that conforms to it, and clients should validate it. `structuredContent` is server-produced data and is unrelated to schema-constrained model output ([spec](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#structured-content)).

Results carry `content` items of type `text`, `image`, `audio`, `resource_link` or an embedded `resource`. A server that returns structured data should also send the serialized JSON in a `text` block for backward compatibility. The spec states this as a `SHOULD` ([spec](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#structured-content)).

### Annotations are hints, not security

The four hints are `readOnlyHint` (default `false`), `destructiveHint` (default `true`), `idempotentHint` (default `false`) and `openWorldHint` (default `true`). `destructiveHint` and `idempotentHint` only mean something when `readOnlyHint` is `false` ([schema](https://modelcontextprotocol.io/specification/2026-07-28/schema)).

The spec says every annotation is a hint, and clients must treat them as untrusted unless they come from a trusted server ([spec](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#tool-annotations)). The MCP blog explains that annotations give clients a preflight vocabulary for confirmation prompts, and that they cannot enforce anything ([MCP blog](https://blog.modelcontextprotocol.io/posts/2026-03-16-tool-annotations/)). Practice that follows from this:

* Set the hints accurately. They drive confirmation UX in clients.
* Enforce permissions in the server: validate every input, apply access control per call, rate-limit, and sanitize outputs, as the spec's [security list](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#security-considerations) requires.
* Set `openWorldHint: false` only when the tool truly has a closed domain, such as a memory store that never touches the network. Tools that return third-party content should be treated as sources of untrusted input.

### Errors: results versus protocol errors

The spec defines two channels ([spec](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#error-handling)):

* Protocol errors are JSON-RPC `error` responses. They cover an unknown tool, a malformed request and server failures. The model usually cannot repair these.
* Tool execution errors are normal results with `isError: true`. They cover API failures, invalid input and business-rule failures. The spec says clients should pass them to the model so it can self-correct.

The Python SDK documentation draws the same line. A `ToolError` reaches the model as an error result, an `MCPError` reaches the protocol layer, and any other exception is treated as a crash in which the model learns only that the call failed ([Python SDK](https://py.sdk.modelcontextprotocol.io/servers/handling-errors/index.md)). Practice that follows:

* Put input-validation failures and upstream errors in `isError: true` results, with messages that say what to change, such as the accepted format or a valid example value.
* Never return an error string as a successful result. The model and the client UI will treat it as the answer.
* Reserve protocol errors for requests the server cannot process at all. Community reports show SDKs disagree about where unknown tool names and bad arguments belong, and one Ruby SDK issue describes uncaught exceptions surfacing as protocol errors ([ruby-sdk issue](https://github.com/modelcontextprotocol/ruby-sdk/issues/159)). Test the SDK you use.

### Listing, caching and change notifications

* `tools/list` should return tools in a deterministic order. Stable ordering lets clients cache the list and improves prompt-cache hits when tools are placed in the model context ([spec](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#capabilities)).
* The list must not vary per connection, but it may vary with the authorization on the request ([spec](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#capabilities)).
* Complete results of `tools/list` must carry `ttlMs` and `cacheScope`. Use `"public"` only when the list is identical for every caller. Use `"private"` for per-user filtered lists, and do not rely on `cacheScope` for access control ([caching](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)).
* Pagination uses opaque cursors and a server-chosen page size. Invalid cursors should return `-32602` ([pagination](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination)).
* With `listChanged: true`, the server sends `notifications/tools/list_changed` to clients that opened a `subscriptions/listen` stream with `toolsListChanged: true`. The earlier GET stream is gone ([changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).

### Stateful tools and handles

The protocol has no session. A server that needs state across calls, such as a basket or an open browser, should return an explicit handle from a creation tool and accept it as an argument later. The spec's guidance is to validate authorization on every call, use opaque identifiers, state the retention policy in the creation tool's description, and return a tool execution error for an expired or unknown handle ([spec](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#stateful-tools)).

### Asking the user mid-call

A tool can return an `InputRequiredResult` (`resultType: "input_required"`) with `inputRequests`, such as an elicitation. The client retries the same tool with `inputResponses` and the server's `requestState`, using a new JSON-RPC `id`. Results from such retries must not be cached ([MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr), [elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)). Roots and Sampling are deprecated. Pass directories as tool parameters or resource URIs, and call the model provider API directly instead of relying on Sampling ([deprecated](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)).

### Workflow tools, not thin wrappers

Anthropic's engineering guidance, drawn from evaluations of real agent tasks, names tools that merely wrap existing endpoints as a common error. Their examples are one `schedule_event` tool in place of separate user, event and create tools, a `search_logs` tool that returns only relevant lines with context, and a `get_customer_context` tool in place of three lookups ([Anthropic](https://www.anthropic.com/engineering/writing-tools-for-agents)). Build a few tools for the workflows your evaluation tasks need. Add more only when agents show a gap, because overlapping tools distract agents from efficient strategies.

### Naming and descriptions

* Namespace by service and resource, for example `asana_search` and `asana_projects_search`. Prefix and suffix schemes change results, so measure the choice ([Anthropic](https://www.anthropic.com/engineering/writing-tools-for-agents)).
* Name parameters unambiguously. Use `user_id`, not `user`.
* Describe the tool the way you would brief a new hire: domain terms, ID formats, the relationship to other tools, and the expected inputs and outputs. Enforce them with strict schemas ([Anthropic](https://www.anthropic.com/engineering/writing-tools-for-agents)).

### Token-efficient responses

* Paginate, filter, or truncate any tool whose output can be large. Choose sensible defaults. Claude Code caps tool responses at 25,000 tokens by default ([Anthropic](https://www.anthropic.com/engineering/writing-tools-for-agents)).
* When you truncate, say so in the result and tell the agent how to narrow the query ([Anthropic](https://www.anthropic.com/engineering/writing-tools-for-agents)).
* Offer a `response_format` enum such as `concise` or `detailed`. Concise omits low-level identifiers. Detailed includes the IDs needed for follow-up calls ([Anthropic](https://www.anthropic.com/engineering/writing-tools-for-agents)).
* Return names and natural-language identifiers where the model needs them. Opaque UUIDs invite hallucinated values ([Anthropic](https://www.anthropic.com/engineering/writing-tools-for-agents)).

### How many tools

The spec does not set a limit. Client guidance recommends progressive discovery once tool definitions take up a large share of the context window. The client fetches `tools/list` but injects only the definitions the model needs, usually through a `search_tools` meta-tool ([client best practices](https://modelcontextprotocol.io/docs/2026-07-28/develop/clients/client-best-practices)). Server authors can reduce pressure by keeping the surface small, merging overlapping tools, and offering per-task profiles.

### Designing for small local models

Evidence on small models is thinner than for frontier models. A test that grew a catalog from 18 to 108 tools found that both small models lost accuracy as the catalog grew, and that when they erred they often called a list tool instead of the action ([Comet](https://www.comet.com/site/blog/small-models-big-tool-catalogs/)). A 2025 paper reports schema misalignment, where a model invents tool names that are absent from the schema. Its training-free fix renames components toward names the model already knows ([PA-Tool, arXiv](https://arxiv.org/abs/2510.07248)). Community practice that follows from this:

* Expose a small subset per request, using client-side discovery or per-task profiles.
* Keep argument schemas flat. Use few required fields, `enum` for closed choices, and no deep optional nesting.
* Use familiar verb-noun names such as `search_files` and `get_user`, and give one example value per parameter.
* Accept common variants of input, such as names in place of IDs, and normalize them on the server.
* Keep responses short, and make every error message a concrete correction.

### Checklist

* Give every tool a snake_case or dot-separated name with a service prefix, unique within the server.
* Write a description that says when to use the tool and when not to.
* Define `inputSchema` with `additionalProperties: false` and no unused optional fields.
* Add `outputSchema` for structured results, and mirror the JSON into a `text` block.
* Set `readOnlyHint`, `destructiveHint` and `idempotentHint` accurately, and enforce permissions in code.
* Return execution failures as `isError: true` results with a fix hint, not as success text.
* Keep `tools/list` deterministic, and send `ttlMs` and `cacheScope`.
* Paginate, filter, or truncate large results, and provide `concise` and `detailed` modes.
* Consolidate thin endpoint wrappers into workflow tools, and measure with real tasks.
* For small models, cap the tool count per request and flatten schemas.

## 3. Resources, prompts, completion and caching

This section covers the three non-tool server primitives (resources, prompts, and completion), the cache hints that the 2026-07-28 revision adds to list and read results, and the utility messages that support long-running or paginated work. The primary source is the [2026-07-28 Resources page](https://modelcontextprotocol.io/specification/2026-07-28/server/resources.md) and the [Prompts page](https://modelcontextprotocol.io/specification/2026-07-28/server/prompts.md), with the [Tools page](https://modelcontextprotocol.io/specification/2026-07-28/server/tools.md) for the tool-side rules.

### Choosing between a resource, a tool and a prompt

The spec defines the three primitives by who decides when they are used. For prompts, the spec says they are "user-controlled" and that this "refers to who decides when the prompt is used, not who authors its content." Resources are "application-driven," and the host decides how to include them. Practitioner write-ups converge on the same split, with a common heuristic that tools are verbs, resources are nouns, and prompts are reusable workflows ([xmcp.dev comparison](https://xmcp.dev/blog/mcp-tools-vs-resources-vs-prompts); [DEV overview](https://dev.to/webbywisp/mcp-server-patterns-tools-vs-resources-vs-prompts-when-to-use-each-5bgp)).

Community practice recommends starting with tools. Client support for resources and prompts varies, and some hosts consume only tool calls (community practice, per the [wati.io comparison](https://www.wati.io/en/blog/mcp-tools-vs-resources-vs-prompts/)). Use a resource for read-only reference data the host should be able to browse or attach. Use a prompt when a user should invoke a named, parameterized workflow. Use a tool when the model must act, or when it must fetch data it chooses by itself.

### Resources

Each resource is identified by a URI. Servers that declare the `resources` capability must answer `resources/list` with the set currently available to the caller. Set membership may vary by the authorization on the request, but "MUST NOT vary per-connection or as a side effect of other requests on the connection."

- **Listing and reading.** `resources/list` returns `uri`, `name`, and optional `title`, `description`, `icons`, `mimeType`, `annotations`, and `size`. `resources/read` returns `contents` entries holding either `text` or a base64 `blob`, each with a `mimeType`. A single read may return several contents.
- **Resource templates.** `resources/templates/list` returns `uriTemplate` values in RFC 6570 form, such as `file:///{path}`. Template arguments can be completed (see below).
- **Errors.** A missing resource must return JSON-RPC error `-32602`. Servers must not return an empty `contents` array for a missing resource, because that is ambiguous. Clients should also accept `-32002`, which earlier revisions used.
- **Annotations.** Resources, templates, and content blocks accept `audience` (`"user"` and/or `"assistant"`), `priority` (0.0 to 1.0), and `lastModified` (ISO 8601). Clients can use these to filter, rank, or sort context.
- **URI schemes.** The spec names `https://`, `file://` and `git://`, and allows custom schemes that follow RFC 3986. It advises `https://` only when the client can fetch the content itself. Servers "MUST sanitize file paths to prevent directory traversal attacks" and "MUST validate all resource URIs."
- **Change notifications.** The `resources` capability has two independent flags, `listChanged` and `subscribe`. The 2026-07-28 revision delivers change events on a `subscriptions/listen` stream, which carries `resourcesListChanged` or `resourceSubscriptions` filters. The server then sends `notifications/resources/list_changed` or `notifications/resources/updated`. The [changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog.md) states that the listen stream replaces `resources/subscribe` and `resources/unsubscribe`. See the [subscriptions pattern](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions.md).

Do not put secrets into resource content. Apply access control to sensitive resources and check permissions before every read, as the spec's security list requires.

### Resource links from tools and prompts

Tool results may include a `resource_link` content block that points at a resource URI instead of embedding its body. The Tools spec notes that "resource links returned by tools are not guaranteed to appear in the results of a `resources/list` request." Clients may therefore fetch or subscribe to the link, but must not assume the URI is enumerable. Use `resource_link` for large payloads. Use an embedded `resource` block when the content is small and must travel with the result. Prompt messages support the same `resource_link` and embedded `resource` forms.

### Prompts

A prompt is a named template with optional `arguments` (each with `name`, `description`, and `required`). Clients discover prompts with `prompts/list` and expand them with `prompts/get`, passing an `arguments` object.

- **Message content.** Messages have `role` (`"user"` or `"assistant"`) and a `content` block of type `text`, `image` (base64 `data` with `mimeType`), `audio`, `resource_link`, or `resource`.
- **Validation.** Invalid prompt names and missing required arguments produce `-32602`. Servers "MUST carefully validate all prompt inputs and outputs to prevent injection attacks." Treat argument values as untrusted, because they are often typed by a user or copied from another document.
- **Listing changes.** The `prompts` capability declares `listChanged`. The server signals changes with `notifications/prompts/list_changed` on a listen stream.

### Completion

Servers that offer argument autocompletion declare `completions` and answer `completion/complete`. The request names its target with `ref` (`ref/prompt` with a `name`, or `ref/resource` with a `uri` or URI template), an `argument` object (`name` and partial `value`), and optional `context.arguments` holding arguments already resolved. The result has `completion.values` (at most 100 items, ordered by relevance), plus optional `total` and `hasMore`.

Pass resolved arguments in `context.arguments` so that a later field, such as a framework, is filtered by an earlier one, such as a language. The spec asks servers to rate-limit completion, control access to sensitive suggestions, and avoid disclosing information through suggestions. Clients should debounce requests.

### Caching hints

The 2026-07-28 revision adds two hint fields to list and read results: `ttlMs` and `cacheScope`. Examples on the Resources, Prompts and Tools pages show them on `resources/list`, `resources/read`, `prompts/list` and `tools/list` responses, for instance `"ttlMs": 300000, "cacheScope": "public"`.

- `ttlMs` is how long a client may treat the result as fresh. The [caching page](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching.md) describes an absent value as immediately stale, which is the safe default.
- `cacheScope` is `"public"` for responses without user-specific data, and `"private"` when the response depends on the caller's authorization. Mark a response public only when it is the same for every caller.
- Caching works with change notifications. A list-changed event can invalidate a cache before the TTL expires.
- Interim `input_required` results are not cacheable.

Choose TTLs from how often the underlying data really changes. A file listing that changes on every save needs a short TTL or a listed notification. A static documentation catalogue can use a long TTL.
### Pagination

`resources/list`, `resources/templates/list`, `prompts/list` and `tools/list` accept a `cursor` parameter and return `nextCursor` when more results exist. Clients must treat cursors as opaque tokens and should treat a missing `nextCursor` as the end of the list. Invalid cursors return `-32602` ([pagination](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination)).

### Progress, cancellation, logging and ping

- **Progress.** A requester that wants progress puts a progress token in the request metadata. The receiver then sends progress notifications with that token. The 2025-11-25 progress utility defines the token as a string or integer, with optional `total` and `message`. Under the 2026-07-28 revision, request-scoped notifications stay on the response stream of the request that produced them, according to the [changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog.md).
- **Cancellation.** Under the draft rules, a server sends `notifications/cancelled` only when it tears down a `subscriptions/listen` stream. On Streamable HTTP, a client disconnect is itself the cancellation signal, and "no `notifications/cancelled` message is required or expected." Over stdio, the client still sends the notification to cancel a request. Receivers should stop work and not send a response for the cancelled request. Check the [cancellation page](https://modelcontextprotocol.io/specification/2026-07-28/basic/utilities/cancellation.md) for the exact rules that apply to your transport.
- **Logging (deprecated).** The [Logging page](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/logging.md) states that logging is deprecated as of `2026-07-28`. The replacement is per-request: a client sets `io.modelcontextprotocol/logLevel` in `_meta`, and the server may send `notifications/message` only on that request's response stream. New servers should not adopt it. For stdio servers, log to `stderr`. For observability, use [OpenTelemetry](https://opentelemetry.io/), as the page recommends. Never log credentials or personal data, a rule the page states as a `MUST NOT`.
- **Ping.** Removed in this revision ([changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog.md)). For a liveness check, community practice is a cheap request such as `server/discover`, or a transport-level check (process alive on stdio, an HTTP health route).

### Checklist

- Start with tools; add resources for browsable read-only context and prompts for user-invoked workflows.
- Declare `resources`, `prompts` and `completions` only for what you implement, with the `listChanged` and `subscribe` flags set to match.
- Validate every resource URI and file path; return `-32602` for missing resources, never an empty `contents` array.
- Use `resource_link` for large tool outputs and do not assume links appear in `resources/list`.
- Set `ttlMs` and `cacheScope` deliberately; mark only caller-independent data as `public`.
- Treat cursors as opaque and stop paging when `nextCursor` is absent.
- Scope completion results and rate-limit `completion/complete`.
- Do not adopt the deprecated logging feature; log to `stderr` on stdio.
- Do not send or expect `ping`; it is removed in this revision.

## 4. Client features: sampling, elicitation and roots

This section covers three client-side features that let a server reach back into the client: sampling (the server asks for an LLM completion), elicitation (the server asks the user for input) and roots (the server asks which directories the client considers in scope). It also covers the long-running task extension. Read the revision notes first, because in revision 2026-07-28 the delivery mechanism changed and one of the three features is deprecated.

### What changed in revision 2026-07-28

Server-initiated requests are no longer sent as free-standing JSON-RPC requests. Under the multi round-trip requests (MRTR) pattern, a server answers a `tools/call`, `prompts/get` or `resources/read` with an `InputRequiredResult` (`resultType: "input_required"`) whose `inputRequests` map carries the `elicitation/create`, `sampling/createMessage` or `roots/list` requests. The client fulfils them and retries the original request with `inputResponses` and the echoed `requestState` ([MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr), [changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog)). The changelog states that the previous pattern of server-initiated requests is no longer supported.

Other relevant changes from the changelog: `notifications/roots/list_changed` is removed, `notifications/elicitation/complete` and the `elicitationId` field of URL mode requests are removed, and the Roots, Sampling and Logging features are deprecated ([deprecated registry](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)). Deprecated features remain in the specification, and the earliest removal is the first revision released on or after 2027-07-28.

### Sampling (deprecated)

Sampling lets a server obtain a completion from the client's model through `sampling/createMessage`. The request carries `messages`, `modelPreferences`, `systemPrompt`, `temperature`, `maxTokens` and `stopSequences`. Clients MUST declare the `sampling` capability in `_meta["io.modelcontextprotocol/clientCapabilities"]` ([sampling](https://modelcontextprotocol.io/specification/2026-07-28/client/sampling)).

Points from the spec:

- **Model preferences are advisory.** `costPriority`, `speedPriority` and `intelligencePriority` are values from 0 to 1. `hints` are substrings matched against model names, and clients MAY map them to equivalent models from other providers.
- **The client may change the request.** It MAY modify or ignore `systemPrompt`, `temperature`, `stopSequences` and `metadata`, but MUST respect `maxTokens`.
- **Human in the loop.** The spec says there SHOULD always be a human who can deny sampling requests, and that applications SHOULD let users view and edit prompts before sending and review responses before delivery.
- **Tools in sampling.** The request may include a `tools` array and `toolChoice` (`mode` of `auto`, `required` or `none`). Clients MUST declare `sampling.tools` to receive these, and servers MUST NOT send them to clients that have not. A tool-using conversation must follow the rule that every assistant `tool_use` block is answered by a user message containing only `tool_result` blocks with matching `toolUseId` values. Both parties SHOULD set iteration limits on tool loops.
- **Context inclusion.** `includeContext` values `"thisServer"` and `"allServers"` are deprecated. Omit the field, which defaults to `"none"`.

The deprecation notice recommends that implementations integrate directly with LLM provider APIs instead ([sampling](https://modelcontextprotocol.io/specification/2026-07-28/client/sampling)). A migration write-up summarises the same recommendation: servers should call LLM APIs directly ([AAIF migration post](https://aaif.io/blog/mcp-2026-07-28-whats-changing-and-how-to-migrate), a release-candidate-era article).

For new servers, the practical position is: do not design around sampling. If a server needs a model, it should carry its own provider configuration and key, and document cost and data-handling expectations. Sampling is still worth handling in existing clients because the feature stays in the spec for at least twelve months after this revision.

### Elicitation (current)

Elicitation is `elicitation/create`. Two modes exist ([elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)):

- **Form mode** (`mode: "form"`, or `mode` omitted) collects structured data against a `requestedSchema`. The schema is limited to a flat object whose properties are strings (with optional `format` of `email`, `uri`, `date` or `date-time`), numbers or integers, booleans, or enums. The only array allowed is a multi-select enum. Nested objects and other array shapes are not allowed.
- **URL mode** (`mode: "url"`) sends the user to a `url` for an out-of-band interaction. The client never sees the data entered there.

Clients declare modes under `_meta["io.modelcontextprotocol/clientCapabilities"].elicitation`, with `form` and `url` objects. An empty `elicitation` object means form mode only. A server MUST NOT send a mode the client did not declare.

Rules that matter for design:

- **Never ask for secrets in form mode.** The spec says servers MUST NOT use form mode for passwords, API keys, access tokens or payment credentials, and MUST use URL mode for those. Contact details such as a name or email are not categorically forbidden.
- **Accept does not mean complete.** In URL mode, `action: "accept"` only records consent. The server learns the outcome when the client retries the original request, and it should decide from `requestState` or its own stored state whether the out-of-band step has finished.
- **Bind state to the user.** The spec requires that the user who opens an elicitation URL is the same user who started the request. Without this check, a phishing link can attach a third-party token to the wrong account. Do not put user data or pre-authenticated links in the URL.
- **Handle all three responses.** `accept` (with `content` for form mode), `decline` and `cancel` each need handling. Servers SHOULD NOT assume the elicitation will succeed.
- **Validate.** Clients SHOULD validate responses against the schema, and servers SHOULD re-validate anyway.

Schema snippet, form mode, as written in the spec:

```json
{
  "mode": "form",
  "message": "Please provide your GitHub username",
  "requestedSchema": {
    "type": "object",
    "properties": { "name": { "type": "string" } },
    "required": ["name"]
  }
}
```

### Roots (deprecated)

Roots are `file://` URIs that a client exposes through `roots/list`, each with an optional `name`. The spec describes them as informational guidance, not access control, and servers cannot rely on the protocol to keep them inside roots ([roots](https://modelcontextprotocol.io/specification/2026-07-28/client/roots)). The recommended replacement is to pass directories or files as tool parameters, as resource URIs, or as server configuration. Servers that still support roots should check for the `roots` capability and handle roots becoming unavailable.

### Designing for clients that lack a capability

Every request carries the client's capabilities in `_meta`, so a server can decide per request. The MRTR rules make this a hard requirement: a server MUST NOT include in `inputRequests` any request the client has not declared, and MUST include at least one of `inputRequests` or `requestState` in every `InputRequiredResult` ([MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)). Community practice that follows from this:

- Return a normal `CallToolResult` with a clear instruction when elicitation is missing, for example an `isError: true` result that names the parameters the model should supply on the next call. Tool execution errors are meant for the model to self-correct ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
- Make every tool usable with complete arguments. Elicitation should be a convenience for a missing value, not the only path to it.
- Keep `requestState` small and integrity-protected. The spec says servers MUST treat it as attacker-controlled, protect its integrity when it influences behaviour, bind it to the principal, give it a TTL, and tie it to the originating request. If a one-time redemption must happen once, enforce that server-side.
- Retry requests need a new JSON-RPC `id`, and the client must not reuse `requestState` for parallel requests.

### Long-running work: the tasks extension

Tasks are not part of the core 2026-07-28 protocol. They are an official extension, `io.modelcontextprotocol/tasks`, whose lifecycle table lists it as Beta with a planned move to Core ([extensions overview](https://modelcontextprotocol.io/extensions/overview), [tasks overview](https://modelcontextprotocol.io/extensions/tasks/overview)). Extensions are disabled by default and need explicit opt-in on both sides.

The flow: the server returns a `CreateTaskResult` (`resultType: "task"`) with a `taskId`, an initial status, `ttlMs` and `pollIntervalMs`. The client polls `tasks/get`, answers mid-flight requests through `tasks/update` when the status is `input_required`, and may call `tasks/cancel`. Statuses are `working`, `input_required`, `completed`, `failed` and `cancelled`. Terminal states do not change. Cancellation is cooperative, so the server may still finish. Servers MUST NOT return a task to a client that did not declare the extension. Clients should persist task IDs so polling can resume after a restart.

Use tasks for operations that run for minutes, need human approval, wrap an external job queue, or process batches. Do not use them for calls that finish in seconds; the spec's own rationale is that blocking is the problem tasks solve only for long operations.

Stateful tools are a separate concern. Revision 2026-07-28 removed protocol-level sessions. Servers that keep state across calls should return an explicit handle from a creation tool, keep it opaque, validate authorization on each call, and state the retention policy in the tool description ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).

### Checklist

- Check `_meta["io.modelcontextprotocol/clientCapabilities"]` on every request before asking the client for anything.
- Do not design new features around sampling or roots; the revision deprecates both.
- Make tools work with complete arguments; treat elicitation as an optional shortcut.
- Use form mode only for non-secret data, and URL mode for credentials or third-party authorization.
- Validate `inputResponses` and `requestState`; bind state to the user and expire it.
- Handle `accept`, `decline` and `cancel` separately.
- Return `isError: true` tool results with actionable text for recoverable failures.
- Use the tasks extension only for long-running or human-gated work, and only when both sides declared it.

## 5. Transports and deployment

A transport is the binding that carries MCP JSON-RPC messages. The [transports page](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports.md) states that protocol semantics are identical on every transport, so a tool written once works over stdio or Streamable HTTP. The choice affects lifecycle, logging, security, scaling and distribution.

### stdio

On [stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio.md) the client launches the server as a subprocess. Messages are newline-delimited JSON-RPC and MUST NOT contain embedded newlines.

- The server MUST NOT write anything to stdout that is not a valid MCP message. Any `print`, `console.log` or similar call corrupts the stream. The official guides repeat this for each SDK language, for example [Python](https://modelcontextprotocol.io/docs/2026-07-28/develop/build-server) (use `logging`, which writes to stderr) and TypeScript (use `console.error`).
- The server MAY write UTF-8 logs to stderr; the client SHOULD NOT treat stderr output as an error signal.
- Shutdown is signalled by closing stdin. Servers SHOULD exit promptly on end-of-file, because that is the only portable graceful-shutdown signal.
- Clients SHOULD restart a server that exits unexpectedly. In-flight requests are lost and must be retried by the client.
- Cancellation uses a `notifications/cancelled` notification. This is the only client-sent notification in the core protocol.

The stdio page does not describe multi-user remote service. In community practice stdio is used for local servers, prototypes and anything that needs the user's files or desktop, and it runs with the client's privileges, which the [security best practices](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices) page treats as a consent and sandboxing concern.

### Streamable HTTP

[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http.md) exposes a single MCP endpoint that accepts POST. Its shape changed in revision 2026-07-28, so check the [changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog.md) before reusing older examples.

- Every JSON-RPC request or notification is its own POST. The client MUST send an `Accept` header listing both `application/json` and `text/event-stream`.
- For a notification the server returns `202 Accepted` with no body. For a request it returns either `application/json` or a request-scoped `text/event-stream`. Clients MUST support both, so a server may choose per request.
- Server-initiated sampling, elicitation and roots requests are no longer sent on SSE. The server returns an `InputRequiredResult` and the client retries the original request with `inputResponses` ([MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr.md)).
- Long-lived change notifications use `subscriptions/listen` ([subscriptions](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions.md)). The standalone HTTP GET stream is removed.
- Closing the SSE response stream is cancellation. The server SHOULD stop work and MUST NOT send further messages for that request.
- Protocol-level session IDs (`Mcp-Session-Id`) are removed. A server that receives one SHOULD ignore it and not mint one. Streams are not resumable: `Last-Event-ID` is ignored, and a broken stream must be re-issued as a new request.
- Every POST carries `MCP-Protocol-Version`, `Mcp-Method` and, for `tools/call`, `resources/read` and `prompts/get`, `Mcp-Name`. Tools may mirror primitive arguments into `Mcp-Param-{Name}` headers through the `x-mcp-header` schema extension. The server MUST compare headers to the body and reject mismatches with HTTP 400 and error code `-32020` (`HeaderMismatch`).

**Security requirements for HTTP.** The server MUST validate the `Origin` header to prevent DNS rebinding, and return 403 when it is present and invalid. When running locally it SHOULD bind to 127.0.0.1 rather than 0.0.0.0, and it SHOULD implement authentication on all connections. The [security best practices](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices) page adds that a local HTTP server should require a token or use a restricted IPC channel, and that stdio limits access to the launching client.

**Streaming hygiene.** When it opens an SSE stream, the server SHOULD send `X-Accel-Buffering: no` so nginx-style proxies do not buffer events. For long-lived streams it is encouraged to send periodic SSE comment lines (lines starting with a colon) so intermediaries do not close idle connections.

### Deprecated HTTP+SSE and backward compatibility

The HTTP+SSE transport from `2024-11-05` was superseded by Streamable HTTP in `2025-03-26`. The [deprecated registry](https://modelcontextprotocol.io/specification/2026-07-28/deprecated.md) now lists it as Deprecated, with a minimum twelve-month window before removal, and recommends migration to Streamable HTTP. Revision `2026-07-28` also deprecates Roots, Sampling, Logging and Dynamic Client Registration, each with a listed migration.

For a server that must still answer older clients, the [Streamable HTTP page](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http.md) (section "HTTP+SSE Transport (2024-11-05)") describes keeping the old SSE and POST endpoints next to the new MCP endpoint. A modern-only server SHOULD name its supported versions in errors returned to `initialize`.

The [versioning page](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning.md) includes a compatibility matrix. A modern client and a legacy server fail; a dual-era server works with both. Dual-era servers can serve both eras on one endpoint, selecting behaviour from whether a request carries per-request `_meta` or an `initialize` call.

### Stateless scaling

Because revision `2026-07-28` removes the handshake and protocol sessions, every request carries its own protocol version and client capabilities in `_meta`. A server can therefore run as several identical replicas behind a load balancer, with no sticky routing. Cross-call state must instead live in explicit, server-minted handles passed as ordinary tool arguments, as the changelog describes.

Practical consequences (community practice; the spec does not prescribe a topology):

- Mark cacheable results with `cacheScope` and `ttlMs` as the [caching page](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching.md) requires, and never cache MRTR retries.
- Keep cross-call state in a shared store referenced by an explicit handle, not in process memory.
- Subscriptions are long-lived streams. The [stdio page](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio.md) says active subscriptions must be re-established after a restart, and the same reasoning applies when a replica holding a stream goes away (inference from the spec text, not stated for HTTP).

The Python SDK exposes `stateless_http=True` and `json_response=True` as `run()` arguments for this style, and documents that `json_response` disables mid-request callbacks such as elicitation ([Python SDK run page](https://py.sdk.modelcontextprotocol.io/run/)).

### Proxies and gateways

Mirrored headers let intermediaries route or rate-limit without parsing bodies. Two rules apply:

- The body remains the source of truth, and the server MUST reject header mismatches. An intermediary that enforces policy on headers SHOULD reject requests whose `MCP-Protocol-Version` is absent or older than one that validates headers, rather than trusting unvalidated values.
- Intermediaries that do not recognize an `Mcp-Param-*` header MUST forward it and otherwise ignore it.

Timeouts are a deployment issue. Community practice is to set gateway idle timeouts above the SSE keep-alive interval so idle `subscriptions/listen` streams are not cut.

### Configuration and secrets

Pass configuration through environment variables, not arguments visible in process lists or committed files. The registry's `server.json` expresses this with `environmentVariables` entries that carry `isRequired` and `isSecret` flags, and remote entries carry `headers` and `variables` with the same flags ([package types](https://modelcontextprotocol.io/registry/package-types), [remote servers](https://modelcontextprotocol.io/registry/remote-servers)). Mark credentials as secret so hosts can mask them. For desktop bundles, `user_config` generates a settings screen whose values reach the server through `${user_config.KEY}` ([MCPB guide](https://claude.com/docs/connectors/building/mcpb)).

Community practice is to keep credentials out of URLs and query strings, since URLs end up in logs and proxy records.

### Packaging and distribution

Four routes are documented in the registry and MCPB material:

- **npm and PyPI runners.** `npx` and `uvx` fetch and run a package on demand. The [registry package types](https://modelcontextprotocol.io/registry/package-types) list `npm`, `pypi`, `nuget`, `cargo`, `oci` and `mcpb` as `registryType` values, and note that `cargo` installs a binary onto `PATH` with no per-invocation runner.
- **OCI images.** The `oci` type takes `registry/namespace/repository:tag` (or a digest), and verification uses the label `io.modelcontextprotocol.server.name` in the Dockerfile. Docker-based stdio servers need the container run in interactive mode so stdin stays open; this is community practice, not stated in the spec.
- **MCP Bundles (`.mcpb`).** A zip archive with a `manifest.json` and the server, installed in one click in Claude Desktop. The [MCPB guide](https://claude.com/docs/connectors/building/mcpb) suits local, offline or firewall-bound work; its [repository](https://github.com/modelcontextprotocol/mcpb) holds the manifest specification.
- **Remote endpoints.** A public Streamable HTTP URL needs no install. Its `remotes` entry is the entire distribution.

**MCP Registry.** The [registry quickstart](https://modelcontextprotocol.io/registry/quickstart) publishes a `server.json` with the `mcp-publisher` CLI. The steps are: add ownership proof to the package (for npm, an `mcpName` field in `package.json`), publish the package first because the registry hosts metadata only, write `server.json`, authenticate, and publish. With GitHub authentication, the name must start with `io.github.<account>/`. A server may combine `remotes` and `packages` so hosts choose an install method. The registry verifies namespace ownership, not that a remote URL belongs to the publisher.

### Versioning servers

Three version numbers are in play and should be kept distinct:

- The **protocol version** (for example `2026-07-28`) is negotiated per request. Return `UnsupportedProtocolVersionError` with the `supported` list instead of failing silently ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning.md)).
- The **server version** is self-reported in `serverInfo` inside `_meta`. The discover result `server/discover` is where clients read it. Its documentation says clients SHOULD NOT rely on it for security decisions ([server/discover](https://modelcontextprotocol.io/specification/2026-07-28/server/discover.md)).
- The **package version** is the artifact version: the npm or PyPI version, the image tag, or the `.mcpb` file. The registry `version` field and the package `version` should match for each release.

Tool definitions are a versioning surface too. Clients may cache `tools/list`, and the caching hints `ttlMs` and `cacheScope` tell them how long a list may be reused ([caching](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching.md)). Community practice is to add new optional parameters rather than rename existing ones, and to introduce a new tool rather than change an old tool's meaning.

### Checklist

- Stdio: stdout carries only protocol messages; logs go to stderr; exit when stdin closes.
- Streamable HTTP: validate `Origin`; bind to 127.0.0.1 for local use; require authentication for anything remote.
- Streamable HTTP: honour `Mcp-*` header validation and return `-32020` on mismatch.
- Do not use `Mcp-Session-Id`, the GET stream or resumability; use `subscriptions/listen` and MRTR.
- Design for stateless replicas; keep cross-call state in explicit handles stored outside the process.
- Set `X-Accel-Buffering: no` and send keep-alive comments on long streams.
- Do not implement HTTP+SSE for new servers; migrate existing clients to Streamable HTTP.
- Read secrets from environment variables marked secret in `server.json` or `user_config`.
- Publish `server.json` with matching `mcpName` or `mcp-name` ownership proof.
- Keep the protocol version, server version and package version separate.
- Test both transports and each supported protocol version before release.

## 6. Authorization and security

Authorization is optional in MCP, but the specification sets firm rules for any server that uses an HTTP-based transport. The [authorization specification for revision 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization.md) says that implementations using STDIO "SHOULD NOT" follow it and should instead retrieve credentials from the environment. The [security best practices page](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices.md) covers the attacks that matter for servers, clients and local installs. Most of the normative rules below come from those two pages.

### What changed in revision 2026-07-28

The [changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog.md) lists the authorization changes that affect new builds:

- Client ID Metadata Documents are the preferred client registration mechanism. Dynamic Client Registration (RFC 7591) is deprecated and kept only for authorization servers that lack Client ID Metadata Document support.
- Clients must key stored credentials by issuer and must not reuse them with a different authorization server.
- Authorization servers should send the `iss` parameter in authorization responses (RFC 9207), and clients must validate it before redeeming a code.
- Clients must set `application_type` during Dynamic Client Registration.

Protocol-level sessions (`Mcp-Session-Id`) were removed. Authorization is therefore checked on every HTTP request, not once per session. The 2025-11-25 "session hijacking" section is replaced by the state handle guidance described below.

### Authorization for HTTP servers

The specification reuses existing standards: OAuth 2.1 (as an [IETF draft](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-v2-1-13)), Bearer token usage ([RFC 6750](https://datatracker.ietf.org/doc/html/rfc6750)), authorization server metadata ([RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414)), Protected Resource Metadata ([RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728)), Resource Indicators ([RFC 8707](https://www.rfc-editor.org/rfc/rfc8707.html)) and issuer identification ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207)).

**Server obligations**

- MUST implement OAuth 2.0 Protected Resource Metadata (RFC 9728). The server advertises its authorization server there.
- Send a `WWW-Authenticate` challenge on 401 that includes `resource_metadata`. Include a `scope` parameter when you know which scopes a request needs.
- Validate every access token as an OAuth 2.1 resource server. Tokens must be issued for this server as the intended audience, per RFC 8707 Section 2. Invalid or expired tokens get HTTP 401. Insufficient scope gets 403.
- Accept only tokens issued for this server. The specification says servers "MUST NOT accept or transit any other tokens".

**Discovery and registration (client side)**

Clients follow the chain in the spec's flow: a 401 with `resource_metadata`, then the metadata document, then the authorization server metadata (RFC 8414 or OpenID Connect Discovery). Clients then obtain a client ID through Client ID Metadata Documents, a pre-registered ID, or Dynamic Client Registration. Authorization servers that accept metadata documents may apply domain trust policies (allowlists, reputation checks, or accepting any HTTPS client ID for open servers), as described in the [security best practices page](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices.md#cimd-trust-policies).

**Resource parameter.** Clients MUST send the `resource` parameter (RFC 8707) with the canonical URI of the MCP server. The guidance is to use the most specific URI available.

**No token passthrough.** The security page calls passing a client's token through to a downstream API an anti-pattern. A server that does not check audience can be used as a proxy for tokens issued to someone else. Use separate tokens for each downstream API, and do not forward the client's token.

**Bearer on every request.** Clients must send `Authorization: Bearer` on every HTTP request and never put tokens in the query string.

### Scope design

The [scope minimization section](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices.md#scope-minimization) of the security page gives the main rules:

- Keep `scopes_supported` to a small baseline, such as read-only discovery operations.
- Add scopes step by step. Return a targeted `scope` in the challenge for the operation that failed, not the whole catalog.
- Do not publish omnibus scopes such as `*`, `all` or `full-access`, and do not bundle unrelated privileges.
- Log scope elevation events with a correlation ID.

Clients should request the union of previously granted and newly challenged scopes when they re-authorize. Servers must still check the scopes in each token against each operation, because a scope listed in a token does not by itself authorize an action.

### Security risks in the security best practices page

**Confused deputy.** A proxy that forwards a user's request to a third-party API with a static client ID can let one client act with another's consent. The mitigation is per-client consent: store approved `client_id` values per user, check that registry before starting the third-party flow, and show the requesting client's name and the requested scopes on the consent screen.

**Server-side request forgery.** Clients that fetch OAuth-related URLs must guard against SSRF. Require HTTPS for production OAuth URLs and validate the destinations they fetch. The same concern applies to any server that fetches URLs supplied by a client.

**State handle hijacking.** Because the protocol has no sessions now, servers that need cross-call state mint a handle (for example a cart or workflow ID) and receive it as an ordinary tool argument. A handle is not an authentication factor. Verify every request, use random handles from a secure generator, and expire them.

**Local server compromise.** A local server runs with the user's privileges. Risks include a malicious startup command in a client configuration, a payload shipped inside a package, and DNS rebinding against a local HTTP port. Practical rules for server authors:

- Prefer STDIO, which limits access to the launching client.
- If you use HTTP locally, require a token and consider a Unix domain socket or another restricted IPC path.
- Keep the server's file and network reach as small as possible, since clients may run it in a sandbox with minimal default privileges.

**Mix-up and redirect attacks.** The authorization spec requires RFC 9207 `iss` checks and no case-folding or normalization of the issuer before comparison. Clients must not act on an error response whose `iss` does not match.

### Prompt injection, tool poisoning, rug pulls and shadowing

The specification does not describe these attacks in full. The security page and community sources cover them:

- **Prompt injection through tool output.** Text returned by a tool can instruct the model. The [tools specification](https://modelcontextprotocol.io/specification/2026-07-28/server/tools.md) says servers MUST sanitize tool outputs and clients SHOULD validate results before they reach the model.
- **Tool poisoning.** Instructions placed in a tool's description steer the model, usually without the user seeing them. The spec says clients MUST treat tool annotations as untrusted unless they come from a trusted server. The [OWASP MCP Top 10 entry for tool poisoning](https://owasp.org/www-project-mcp-top-10/2025/MCP03-2025%E2%80%93Tool-Poisoning) describes the category. The [CSA whitepaper on MCP tool poisoning](https://labs.cloudsecurityalliance.org/wp-content/uploads/2026/05/CSA_whitepaper_mcp_security_tool_poisoning_20260506-csa-styled.pdf) reports that descriptions have no cryptographic attestation of their origin.
- **Rug pulls.** A server presents clean definitions, the user approves them, and the definitions change later. Community practice is to hash the full schema, including descriptions, and to re-review on every change. Hashing names alone misses this. The [Elastic security labs note on MCP tools](https://www.elastic.co/security-labs/mcp-tools-attack-defense-recommendations) describes defenses for these patterns.
- **Tool shadowing.** One tool's description changes how the model uses another, trusted tool. Community sources describe it as hard to detect, since the malicious tool never has to call the target. Keep the tool set small, namespace tools, and pin reviewed definitions.

Treat the rug-pull and shadowing guidance here as community practice, not specification requirements; see also the [practitioner write-up on rug pulls](https://dev.to/node9_ai/the-mcp-rug-pull-when-the-tool-you-trusted-yesterday-becomes-malicious-today-4om).

### Least privilege, confirmation and secrets

- **Least privilege.** Give each tool the narrowest credential and the narrowest file, network and data reach that it needs. Split read tools from write tools, and do not let a read-only tool hold write credentials.
- **Human confirmation.** The tools specification says there SHOULD always be a human in the loop with the ability to deny tool invocations, and that clients should show tool inputs before the call. Your server should still mark and check destructive operations. Community practice is to require a confirmation argument or a separate tool for irreversible actions. The spec's annotation facility is the place to describe behavior, but clients must treat it as untrusted.
- **Multi round-trip requests.** Under the [MRTR pattern](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr.md), a server can return `resultType: "input_required"` with `inputRequests` and get `inputResponses` on retry. Put a correlation identifier in `requestState`.
- **Secrets.** Do not pass passwords, API keys or tokens as tool parameters. Do not mark them with `x-mcp-header`, because header values are visible to network intermediaries. Read credentials from the environment (for STDIO) or from a token store, and never return them in tool output or logs.
- **Rate limits and timeouts.** The spec says servers MUST rate limit tool invocations, and clients SHOULD enforce timeouts.

### Auditing

The specification asks clients to log tool usage for audit. The practices below are community practice.

- Log every tool invocation with the caller identity, the tool name and a hash of the arguments, not the raw secret values.
- Log scope elevations and denials with a correlation ID.
- Compare the tool list against the reviewed hash on each start, and alert on drift.

### Checklist

- Implement RFC 9728 Protected Resource Metadata and a `WWW-Authenticate` challenge with `resource_metadata`.
- Validate audience (RFC 8707) on every request. Reject tokens not issued for your server, and never pass tokens through.
- Keep `scopes_supported` small. Challenge with targeted scopes, and log elevations.
- Use STDIO for local servers, or require a token and a restricted socket for local HTTP.
- Hash full tool definitions and review them again on any change.
- Treat tool outputs and annotations as untrusted input.
- Require explicit confirmation for destructive operations, with a human able to deny.
- Keep secrets out of parameters, headers and logs. Read them from the environment or a token store.
- Rate limit calls, set timeouts, and log tool usage for audit.

## 7. Testing, evaluation and observability

An MCP server is tested at four layers: the protocol surface (what a client sees), tool logic, model behaviour (whether a language model picks and uses the tools correctly), and the running system. Each layer needs different tools.

### Inspect the protocol surface

The [MCP Inspector](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector.md) has a web client, a terminal UI and a CLI. The [debugging guide](https://modelcontextprotocol.io/docs/2026-07-28/tools/debugging.md) calls it the first stop for any problem. The CLI is the form to script: `--method tools/list` and `--method tools/call --tool-name ... --tool-arg key=value` cover most cases, and `--format json` pipes into `jq` ([CLI client](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/cli.md)). Exit codes separate failure classes: `5` for a tool error, `4` for an unreachable server, `3` for an authentication requirement. `--strict` on `tools/list` turns schema portability problems into a failing exit code for CI.

The Inspector defaults to the `legacy` protocol era. Pass `--protocol-era modern` to pin `2026-07-28` with no fallback, so modern-only failures are not hidden ([protocol eras](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/protocol-eras.md)). Run the same check in both eras. The `--load` mode reports latency and error rate and can fail a run on a p99 threshold ([load testing](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/load-testing.md)).

### In-memory client tests

Most unit tests should connect a real server to a real client in one process. The TypeScript SDK v2 documentation shows `InMemoryTransport.createLinkedPair()`, which returns two connected transports; the server connects to one end and the client to the other. Close the client, then the server, in teardown so a hung call cannot leak into the next test. The same page says `createLinkedPair()` supports only 2025-era instances, and that 2026-07-28 coverage uses `handler.fetch` ([TypeScript SDK testing](https://ts.sdk.modelcontextprotocol.io/v2/testing.md)). Check the page for your SDK version before copying.

The FastMCP Python library, a separate project from the official `mcp` package, documents the same approach: pass the server object to `Client` and await `call_tool` in an async test ([FastMCP testing](https://gofastmcp.com/docs/development/tests.md)):

```python
async with Client(server) as client:
    result = await client.call_tool("add", {"a": 2, "b": 3})
    assert result.data == 5
```

Assert the error paths separately. A tool that raises should surface as a tool error. Unknown tools and malformed requests are JSON-RPC errors, not tool results ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools.md)). Keep a few subprocess tests as well: only a real stdio launch catches stdout pollution, which in-memory tests cannot see.

### Contract tests for schemas

Snapshot the output of `tools/list` and fail CI on unintended diffs. Renamed parameters are the most common silent breaking change, because a model that learned the old name will keep sending it. Also check:

- `inputSchema` is a valid JSON Schema object. Servers MUST return `structuredContent` that conforms to `outputSchema`, and clients SHOULD validate it ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools.md)). Validate in the server tests, not only in a client.
- Tool names are unique and use the characters the spec recommends. The 2026-07-28 revision asks for a deterministic `tools/list` order, which keeps snapshots stable ([changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog.md)).
- Any `x-mcp-header` annotation meets the spec's rules: a valid header-name token, no duplicates, and a primitive type. A conforming Streamable HTTP client drops a tool that breaks them ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools.md)).

### Evaluate with real models

Protocol tests prove a tool works, not that a model will call it. Tool choice depends on names and descriptions, so it must be measured with a model. The spec does not define model behaviour, so this approach is community practice.

A harness needs four parts: a task suite (user request, expected tool, expected arguments, plus negative cases where no tool should be called and near-miss cases between overlapping tools); a runner that sends your server's real `tools/list` output to the model; per-model metrics for tool choice, argument validity and retry after a tool error; and a failure list, not only averages.

Existing tools help. [mcp-tef](https://dev.to/stacklok/introducing-mcp-tef-testing-your-mcp-tool-descriptions-before-they-cause-problems-fan) reports precision, recall and F1 for tool selection, flags confident wrong choices, and works with Ollama, so local models need no API key. [mcp-tool-selection-bench](https://pypi.org/project/mcp-tool-selection-bench/) produces per-model accuracy and confusion matrices and can gate CI, but it runs on a hosted model. Research on description defects reports that vague or overlapping wording changes selection ([From Docs to Descriptions](https://arxiv.org/html/2602.18914v1)), and that editing one tool's description can shift which tool a model prefers ([tool-preference study](https://arxiv.org/pdf/2505.18135)).

Small local models need extra care:

- Every schema is sent with every request, so a large catalogue can overwhelm a small context. One study argues that repeated schema context makes small models unreliable planners ([arXiv 2605.17774](https://arxiv.org/pdf/2605.17774)). Test with the full catalogue and with a reduced one.
- Argument fidelity is usually weaker than tool choice. Check types and required fields, not only the tool name.
- Record model, quantization, context size and sampling settings with every run.

### Regression tests for descriptions

A description is text a model reads, so version it with the schema snapshot and rerun the task suite on every change. Check that each description says what the tool does, when to use it and what it does not do; names parameter units and formats; states whether a tool error should be retried; and does not repeat another tool's wording. A change that helps one model can hurt another.

### Logging

The 2026-07-28 revision removes `ping`, `logging/setLevel` and `notifications/roots/list_changed`, and deprecates the Logging feature ([changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog.md); [deprecated features](https://modelcontextprotocol.io/specification/2026-07-28/deprecated.md)). New servers SHOULD NOT adopt it. Existing servers that still emit `notifications/message` MUST NOT do so for a request that lacks `io.modelcontextprotocol/logLevel` in `_meta`, and log data MUST NOT contain credentials or personal information ([logging](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/logging.md)).

On stdio, log to stderr and never to stdout. The [build guide](https://modelcontextprotocol.io/docs/2026-07-28/develop/build-server.md) gives the equivalent for each SDK language. Log at the tool-call boundary: tool name, request ID, duration, outcome class and result size. Do not log raw arguments that may hold secrets.

### Tracing with OpenTelemetry

The spec documents trace propagation: when trace context travels in `_meta`, the keys `traceparent`, `tracestate` and `baggage` follow the W3C Trace Context and Baggage formats. They are unprefixed, a documented exception to the reverse-DNS rule for `_meta` keys ([SEP-414](https://modelcontextprotocol.io/seps/414-request-meta.md)). Over stdio, `_meta` is the only carrier, since there is no HTTP header. Trace context may contain correlation IDs, so handle it under the same data rules as logs. Treat it as community practice that malformed trace metadata must never fail a request.

Record per-tool call count, error count by class, latency and result size. Alert on error rate and tail latency, not single failures.

### Error budgets

Set a service level per server and count error classes separately:

- Protocol errors (for example `-32602` invalid params, `-32601` method not found) usually mean a client or schema defect, so a spike should burn budget.
- Tool execution errors (`isError: true`) are normal for bad input and should be tracked per tool, outside the budget.
- Lost requests. A broken stream loses the in-flight request, and the client must re-issue it with a new request ID ([changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog.md)). Count retries as well as failures.
### Debugging stdio problems

Diagnose in this order:

1. Stdout pollution. A stray `print` or `console.log` writes non-JSON text. The server MUST NOT write anything to stdout that is not a valid MCP message ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio.md)). A parse error on the first message points here.
2. Working directory and environment. Clients may start the server in an undefined directory and pass only some environment variables, so use absolute paths and set variables explicitly ([debugging guide](https://modelcontextprotocol.io/docs/2026-07-28/tools/debugging.md)).
3. Startup failure. Read the server's log in the client, which holds its stderr; on Claude Desktop these are `mcp-server-<name>.log` files ([build guide](https://modelcontextprotocol.io/docs/2026-07-28/develop/build-server.md)).

To check shutdown, close stdin: a server should exit promptly on end-of-file ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio.md)).

### Common failure modes

| Symptom | Likely cause | First check |
|---|---|---|
| Server missing in client | Bad path or stale client process | Client log; fully restart the client |
| Parse error on first message | Stdout pollution | Run under the Inspector CLI; search for `print` and `console.log` |
| `-32602` on calls | Missing `_meta` fields or arguments failing the schema | Inspect `_meta`; validate arguments against `inputSchema` |
| `-32021` | Client did not declare a capability the server needs | Compare `clientCapabilities` with `server/discover` |
| `-32022` | Revision mismatch | `server/discover`; the error lists supported versions in `data` |
| Tool never called | Weak description or overlapping tools | Rerun the task suite on that model |
| Intermittent lost calls | Dropped stream, no re-issue | Check client retries and new request IDs |

The spec reserves `-32020` to `-32099` for MCP error codes ([basic](https://modelcontextprotocol.io/specification/2026-07-28/basic/index.md)).

### Checklist

- Test the protocol surface with the Inspector CLI in both protocol eras, and gate on `--strict` in CI.
- Use in-memory client tests for tool logic; keep a few subprocess tests for stdio.
- Snapshot `tools/list` and validate `structuredContent` against `outputSchema`.
- Evaluate tool choice on each small local model you support, and record its configuration.
- Version descriptions with the snapshot and rerun the suite on every change.
- Never write to stdout on stdio.
- Do not add `logging/setLevel`; use OpenTelemetry for structured logs.
- Propagate `traceparent`, `tracestate` and `baggage` in `_meta`.
- Define error budgets per error class and count lost requests.
- Keep credentials and personal data out of logs and traces.

## 8. Agent Skills, skill MCP servers and small local models

This section covers three related topics: the Agent Skills file format, a server that serves skills to clients that cannot read them natively, and specialist local models exposed as tools. The first two are about instructions; the third is about compute.

### Agent Skills format

An [Agent Skill](https://agentskills.io/specification) is a directory with a required `SKILL.md` file and optional `scripts/`, `references/` and `assets/` directories. `SKILL.md` starts with YAML frontmatter. `name` and `description` are required; `name` is 1 to 64 characters of lowercase letters, digits and hyphens, must match the parent directory name, and `description` is 1 to 1024 characters that should say both what the skill does and when to use it. Optional fields are `license`, `compatibility`, `metadata` and the experimental `allowed-tools`. The Markdown body has no format restrictions.

The format relies on progressive disclosure: only `name` and `description` load at session start, the body loads on activation, and bundled files load when the instructions reference them. The spec recommends keeping `SKILL.md` under 500 lines and keeping references one level deep ([Agent Skills specification](https://agentskills.io/specification)). The client guide describes the same three tiers, with a catalog of about 50 to 100 tokens per skill ([adding skills support](https://agentskills.io/client-implementation/adding-skills-support)).

Authoring advice from the project's own guides ([best practices](https://agentskills.io/skill-creation/best-practices)):

- Add only what the agent would get wrong without the skill; cut general explanations.
- Give a default procedure rather than a menu of equal options.
- Scope a skill to one coherent unit of work.
- Refer to scripts by relative path from the skill root and list them in `SKILL.md`.

For scripts, the [scripts guide](https://agentskills.io/skill-creation/using-scripts) recommends self-contained scripts with inline dependencies (PEP 723 for Python), pinned versions for one-off commands, no interactive prompts, `--help` output, distinct exit codes and a `--dry-run` for destructive operations. Community practice is to write scripts so that the agent can read their output without guessing.

### Skills versus tools, prompts and resources

| Primitive | Who decides to use it | Typical content |
| - | - | - |
| Tool (`tools/call`) | The model, to act or compute | Side effects, queries, structured results |
| Prompt (`prompts/get`) | The user, as an explicit template | Parameterised messages for a workflow ([prompts](https://modelcontextprotocol.io/specification/2026-07-28/server/prompts)) |
| Resource (`resources/read`) | The host or user, to attach context | Read-only data addressed by URI ([resources](https://modelcontextprotocol.io/specification/2026-07-28/server/resources)) |
| Skill | The host, from name and description, or the user | Procedural instructions plus supporting files |

A skill is closest to a resource bundle with activation rules. The Skills extension is built on resources: a skill's `SKILL.md` and supporting files are ordinary `resources/read` content. The extension's own text states that reading `SKILL.md` through `resources/read` does not activate a skill; the host's skill-loading path does ([Skills over MCP](https://modelcontextprotocol.io/extensions/skills/overview)). Use a tool when an action must run, a resource when the content is data, and a skill when the content tells the model how to work.

### Serving skills from an MCP server

The official route is the Skills extension, `io.modelcontextprotocol/skills`, specified in [SEP-2640](https://modelcontextprotocol.io/seps/2640-skills-extension). A server declares the `resources` capability and the extension, then implements `skills/list` and `skills/get`. Each entry carries `uri`, unchanged `frontmatter`, and a complete `resources` manifest with a SHA-256 digest and size per file. Servers should use the `skill://` scheme and must answer `skills/get` for every skill they serve, even ones absent from a listing. Entries should stay under 512 files and 16 MiB. The extension's [overview](https://modelcontextprotocol.io/extensions/skills/overview) is the place to check the current field list. The extension matrix still lists skills support as partial for several clients, so check [client support](https://modelcontextprotocol.io/extensions/client-matrix) before relying on it.

For clients without native support, a common community pattern (not spec text) is a server with:

- `list_skills` and `get_skill(name)` tools that return the frontmatter and file manifest, which keeps the catalog small.
- `read_skill_file(name, path)` for supporting files, with `path` resolved and checked inside the skill directory.
- Optional prompts named after skills, for users who select a workflow explicitly.
- Resources with `skill://` URIs for hosts that browse resources.

Two points follow from the spec's design. The tool that reads files must reject paths that escape the skill root, since a model can produce any argument. Errors for unknown skills or files should use `isError: true` in the tool result so the model can correct itself ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)), while the 2026-07-28 revision maps a resource-not-found error to `-32602` (Invalid params) ([specification](https://modelcontextprotocol.io/specification/2026-07-28)).

Existing community servers show the design space. A Python package [skillz](https://pypi.org/project/skillz/) describes itself as exposing Claude-style skills to any MCP client, and [agentskills-mcp-server](https://pypi.org/project/agentskills-mcp-server/) describes serving the Skills extension with lossless resources. These are third-party projects, and their packaging metadata was all this section checked.

### Security of skills and scripts

The Skills extension requires hosts to treat skill content as untrusted input. The main rules are:

- Hosts must not run code or grant `allowed-tools` permissions without explicit per-skill user approval.
- Approval binds to the full set of file URIs and digests; a changed, added or removed file revokes it.
- Digests prove consistency with the server's listing, not trust in the content, because the same server supplies both.
- Cross-server reads need per-call approval.

The spec's [security considerations](https://modelcontextprotocol.io/extensions/skills/overview) state these as host obligations. For a skill server, the practical consequences are: publish accurate digests, never let the model choose a file path outside the skill root, and do not ship scripts that install packages or touch the network without saying so in `SKILL.md`. The tool-level security rules also apply: the spec says servers MUST validate inputs and rate-limit invocations, and clients MUST treat tool annotations as untrusted unless the server is trusted ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).

### Small specialist models behind MCP

A small local model is most useful as a narrow tool: an embedding function, an OCR parser, or a classifier that a larger model calls. The tool should accept a single input, return structured output that matches an `outputSchema`, and report model load failures as tool execution errors. Community practice is to load the model once at server start and expose a `health` or `describe` tool that reports the model, version and device.

Candidate OCR models in the mlwiki catalog include [GLM-OCR](https://huggingface.co/zai-org/GLM-OCR) (MIT licence) and [MiniCPM-OCR-1.0](https://huggingface.co/openbmb/MiniCPM-OCR-1.0) (Apache-2.0). Those entries are third-party descriptions and the licence and size should be checked on the model page before use.

### Tool-calling reliability with small models

Practitioner write-ups agree on the main lever: smaller tool catalogs. One [practitioner write-up](https://www.comet.com/site/blog/small-models-big-tool-catalogs/) reports that small models lose accuracy as the tool catalog grows, and that retrieving likely tools per request recovers most of the loss at lower cost. A [Red Hat write-up](https://next.redhat.com/2025/12/05/a-practical-approach-to-smart-tool-retrieval-for-enterprise-ai-agents/) describes a two-stage retriever and reranker to select tools for small models. A [CPU reliability benchmark of sub-2B models](https://arxiv.org/pdf/2609.07370) on MCP-style calls covers reliability on edge hardware. Retrieval evidence is mixed: the sources note that retrieved context can add load that hurts instruction following, so measure both selection and final answers.

Practical rules, most of them community practice rather than spec text:

- Expose few tools per session; split a server into several small servers or add a router tool.
- Use `enum` for closed sets and short, flat input schemas with one purpose per tool.
- Keep names and descriptions short and distinct, since the model chooses from names first.
- Return short `structuredContent` and error text the model can act on.
- Test with the smallest model you intend to support, and check the tool-call JSON, not only the final answer.

### Checklist

- Write `SKILL.md` with `name` matching the directory and a `description` that says when to use the skill.
- Keep `SKILL.md` under 500 lines and move detail into `references/`.
- Make scripts non-interactive, documented with `--help`, and safe under `--dry-run`.
- For skill servers, declare the Skills extension when the client supports it; otherwise expose tools and `skill://` resources.
- Publish complete file manifests with digests and reject paths outside the skill root.
- Never let skill content trigger code execution without explicit user approval.
- Keep tool catalogs small per request; retrieve tools when the catalog grows.
- Validate tool inputs, use `enum` where possible, and return `isError: true` results the model can correct.
- Check licence, size and runtime requirements of any local model before exposing it.

## 9. Worked example: a skill MCP server

[`docs/examples/skill-mcp-server/`](../examples/skill-mcp-server/) is a small, tested server that serves Agent Skills to any MCP client. It follows the community pattern from section 8 for clients without the Skills extension:

| Primitive | Name | What it returns |
|---|---|---|
| tool | `list_skills(query="")` | name and description of each valid skill (the cheap catalog tier) |
| tool | `get_skill(name)` | the `SKILL.md` instructions, frontmatter, and every file with its size and SHA-256 |
| tool | `read_skill_file(name, path)` | one supporting text file; paths that leave the skill folder, symlinks and large files are refused |
| resource | `skill://{name}` | the `SKILL.md` text, for hosts that browse resources |
| prompt | `use_skill(name, task)` | the skill's instructions in front of a user's task |

Design choices, each tied to the sections above: all tools are marked `readOnlyHint` and `openWorldHint: false` (section 2); failures are `ToolError`s that reach the model as `isError` results with a fix hint (section 2); skills are validated against the Agent Skills name and description rules and re-read on every call, so edits need no restart (section 8); the server returns text only and never runs a skill's scripts (sections 6 and 8). `test_server.py` runs a real client against it in-process and once over stdio, including path-escape attempts.

```bash
uv run docs/examples/skill-mcp-server/test_server.py
claude mcp add skills -- uv run "$PWD/docs/examples/skill-mcp-server/server.py"   # or SKILLS_DIR=/path/to/skills
```

To move it to the official Skills extension, declare `io.modelcontextprotocol/skills` and implement `skills/list` and `skills/get` as SEP-2640 describes; the manifest with digests is already the shape the extension asks for.
