# Policy-as-code and authorisation engines for tool calls (OPA/Rego, Cedar, Casbin, OpenFGA, SpiceDB, execpolicy)

*Family: [Agents & safety](README.md) · 12 entries · maturity: mature · researched 2026-12-02*

Deterministic engines that decide allow, deny or ask for a request (who may call which tool on which resource) from declarative policies, so an agent's tool use is checked by rules rather than by the model.

**Uses:** Gate MCP and tool calls by user, tool and arguments; Command allowlists for coding-agent shells; Relationship-based sharing and access for agent-created resources; Audit-friendly policy decisions with explanations

## State of play

Authorisation engines are old and solid; what is new is pointing them at agents. OPA with its Rego language is the general-purpose standard; Cedar (from AWS) is a smaller, analysable language, and Cedar-for-agents generates Cedar schemas from MCP tool descriptions. Casbin is a lightweight library with many language ports, while OpenFGA, SpiceDB, Ory Keto, Permify and Topaz implement Google Zanzibar-style relationship-based access control as services. Cerbos is a policy decision point with YAML policies. Coding agents ship their own tiny engines: OpenAI's Codex execpolicy matches command prefixes with allow, prompt or forbidden decisions defined in Starlark. All run on CPU in tens of MB. Known problems are Rego performance cliffs on large data, relationship-model latency for exclusions, and the gap between what a policy says and what a model-composed tool call actually does (argument-level policy needs care).

## What's still missing

No open, widely adopted policy language is designed around LLM tool-call arguments and taint (what data came from where); engines evaluate requests but leave the translation from a model-composed call to a policy request to each integrator.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Casbin](#casbin) | library | 10 MB | ≤16 GB | cpu, browser | Apache-2.0 | active |
| [Cedar](#cedar) | library | 20 MB | ≤16 GB | cpu, browser | Apache-2.0 | active |
| [cedar-for-agents](#cedar-for-agents) | library | 20 MB | ≤16 GB | cpu, browser | Apache-2.0 | active |
| [Cerbos](#cerbos) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Codex execpolicy](#codex-execpolicy) | library | 10 MB | ≤16 GB | cpu | Apache-2.0 | active |
| [Open Policy Agent (OPA) and Rego](#open-policy-agent-opa-and-rego) | library | 50 MB | ≤16 GB | cpu, browser | Apache-2.0 | active |
| [OpenFGA](#openfga) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Ory Keto](#ory-keto) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [Permify](#permify) | library | 0.1 GB | ≤16 GB | cpu | AGPL-3.0 | active |
| [SpiceDB](#spicedb) | library | 0.2 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Topaz (Aserto)](#topaz-aserto) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Oso (legacy open-source library)](#oso-legacy-open-source-library) | library | 10 MB | ≤16 GB | cpu | Apache-2.0 | superseded |

## Entries

### Casbin

**library** · by Casbin community (Apache) · needs about 10 MB of memory (estimate) · runs on cpu, browser · licence: Apache-2.0 · released 2017-04 · active

- **What it does:** Authorisation library supporting ACL, RBAC and ABAC models through a configurable model file, with ports for Go, Java, Node, Python, Rust and more.
- **Good at:** Embedded in-process; minimal setup; huge language coverage (20k stars).
- **Weak at:** Policies are flat; complex relationship graphs need more.
- **What people say:** Users describe Casbin as long-established and flexible, since its PERM model covers RBAC, ABAC and ReBAC, and one says they are very happy with it alongside Casdoor. A commenter notes that policy engines such as Casbin handle simple permit checks well.
- **Links:** [Repo](https://github.com/apache/casbin)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46324108) · [2](https://news.ycombinator.com/item?id=46401481) · [3](https://news.ycombinator.com/item?id=47065869) · [4](https://news.ycombinator.com/item?id=46296513)
- **Popularity:** 20,530 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Apache Casbin is a powerful and efficient open-source access control library for Golang projects.” “In Casbin, an access control model is abstracted into a CONF file based on the PERM metamodel (Policy, Effect, Request, Matchers).” [source](https://github.com/apache/casbin)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Users usually have their passwords, and Apache Casbin is not designed as a password container.” [source](https://github.com/apache/casbin)

### Cedar

**library** · by Amazon Web Services · needs about 20 MB of memory (estimate) · runs on cpu, browser · licence: Apache-2.0 · released 2023-04 · active

- **What it does:** Authorisation policy language and Rust engine with a schema, formal analysis tools and fast evaluation, used by AWS Verified Permissions.
- **Good at:** Analysable (you can prove properties of policies); simple allow/forbid model; bindings for several languages.
- **Weak at:** Smaller ecosystem than OPA; less flexible for arbitrary data logic.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Often recommended where explainability and verification matter.
- **Links:** [Repo](https://github.com/cedar-policy/cedar)
- **Popularity:** 1,918 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Cedar is a language for writing and enforcing authorization policies in your applications.” [source](https://github.com/cedar-policy/cedar)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Using Cedar, you can write policies that specify your applications' fine-grained permissions.” [source](https://github.com/cedar-policy/cedar)
- **Discussions that name it:** [1](https://github.com/cedar-policy/cedar/pull/557) · [2](https://github.com/cedar-policy/cedar/pull/360) · [3](https://github.com/cedar-policy/cedar/pull/1575)

### cedar-for-agents

**library** · by Cedar project · needs about 20 MB of memory (estimate) · runs on cpu, browser · licence: Apache-2.0 · released 2025-10 · active

- **What it does:** Rust, Python and WebAssembly packages that parse MCP tool descriptions, generate Cedar schemas and authorisation requests from them, and expose Cedar analysis through an MCP server.
- **Good at:** Direct bridge between MCP tool metadata and Cedar policies.
- **Weak at:** Very young (about 70 stars).
- **What people say:** Pull requests in the project add MCP tool input and output validation, request generation that turns MCP calls into Cedar authorisation requests, and WebAssembly and JavaScript bindings for schema generation.
- **Links:** [Repo](https://github.com/cedar-policy/cedar-for-agents)
- **Discussion:** [1](https://github.com/cedar-policy/cedar-for-agents/pull/36) · [2](https://github.com/cedar-policy/cedar-for-agents/pull/51) · [3](https://github.com/cedar-policy/cedar-for-agents/pull/64)
- **Popularity:** 66 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/cedar-policy/cedar-for-agents/pull/73) · [2](https://github.com/cedar-policy/cedar-for-agents/pull/137)

### Cerbos

**library** · by Cerbos · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2021-03 · active

- **What it does:** Self-hosted policy decision point with human-readable YAML policies and SDKs; positions itself for agents and APIs.
- **Good at:** Easy policies; test framework; low latency.
- **Weak at:** Open-core: some features are commercial.
- **What people say:** Commenters call Cerbos straightforward and low-risk to adopt, though it is a microservice that needs callers to supply all decision data. They say it suits role and attribute rules but fits poorly with object-level ACLs, and one says they are a big fan of it.
- **Links:** [Repo](https://github.com/cerbos/cerbos)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41005344) · [2](https://news.ycombinator.com/item?id=40940100) · [3](https://news.ycombinator.com/item?id=42308432) · [4](https://news.ycombinator.com/item?id=39943119)
- **Popularity:** 4,678 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Cerbos is an authorization layer that evolves with your product.” “It enables you to define powerful, context-aware access control rules for your application resources in simple, intuitive YAML policies; managed and deployed via your Git-ops infrastructure.” “It provides highly available APIs to make simple requests to evaluate policies and make dynamic access decisions for your application.” [source](https://github.com/cerbos/cerbos)

### Codex execpolicy

**library** · by OpenAI · needs about 10 MB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2025 · active

- **What it does:** Starlark-based prefix-rule engine for shell commands: prefix_rule(pattern, decision allow\|prompt\|forbidden, justification, match/not_match tests) plus host-executable metadata; used by Codex CLI to decide which commands run without asking.
- **Good at:** Tiny, readable and self-testing rules; justifications can steer the model to an alternative.
- **Weak at:** Only covers command prefixes in this release; the README says a richer language will follow.
- **What people say:** Developers say Codex's approval prompts are a friction point, such as being asked to approve every test run, and one user is writing a custom policy to cut them down. Compared with Claude Code's permission system, one commenter finds Codex's policy system weaker.
- **Links:** [Repo](https://github.com/openai/codex)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45648487)
- **Popularity:** 137,152 GitHub stars · licence on record: Apache-2.0

### Open Policy Agent (OPA) and Rego

**library** · by CNCF (Styra-originated) · needs about 50 MB of memory (estimate) · runs on cpu, browser · licence: Apache-2.0 · released 2015-12 · active

- **What it does:** General-purpose policy engine whose Rego language evaluates JSON input against rules and data; can run as a daemon, library or WebAssembly module.
- **Good at:** Huge ecosystem (Kubernetes, Envoy, Terraform); flexible enough to express tool-call policies on arguments.
- **Weak at:** Rego has a learning curve; performance cliffs with large data or repeated function calls.
- **What people say:** A published issue describes an API-gateway team seeing 100 ms latency and, after upgrading, a huge slowdown with optimisation level 2; maintainers explained call caching and asked for reproduction.
- **Links:** [Repo](https://github.com/open-policy-agent/opa)
- **Discussion:** [1](https://github.com/open-policy-agent/opa/issues/6909)
- **Popularity:** 12,557 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Open Policy Agent (OPA) is an open source, general-purpose policy engine that enables unified, context-aware policy enforcement across the entire stack.” [source](https://github.com/open-policy-agent/opa)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=37859630) · [2](https://github.com/open-policy-agent/opa/pull/7446) · [3](https://github.com/open-policy-agent/opa/pull/3123) · [4](https://github.com/open-policy-agent/opa/pull/3668) · [5](https://github.com/open-policy-agent/opa/pull/2475) · [6](https://github.com/open-policy-agent/opa/pull/7140)

### OpenFGA

**library** · by CNCF (Auth0/Okta-originated) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2022-06 · active

- **What it does:** Relationship-based access control server inspired by Google Zanzibar: you model types and relations and call Check and ListObjects.
- **Good at:** Scales to complex sharing graphs; good fit for agent-owned resources shared with users.
- **Weak at:** Exclusion and intersection operators (but not, and) are slower than unions; needs a datastore.
- **What people say:** A maintainer explained that 'but not' and 'and' cost more because they cannot short-circuit like 'or', after a user saw disproportionate latency in production.
- **Links:** [Repo](https://github.com/openfga/openfga)
- **Discussion:** [1](https://github.com/openfga/openfga/issues/1338)
- **Popularity:** 6,239 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “OpenFGA is a high-performance, flexible authorization/permission engine inspired by Google Zanzibar.” [source](https://github.com/openfga/openfga)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48820391) · [2](https://news.ycombinator.com/item?id=48821796) · [3](https://news.ycombinator.com/item?id=47413966)

### Ory Keto

**library** · by Ory · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2018-03 · maintained

- **What it does:** Open-source Zanzibar-style permission server from the Ory ecosystem.
- **Good at:** Part of a full open-source identity stack.
- **Weak at:** Last push September 2026.
- **What people say:** Users find Ory Keto hard to use, with one calling it an absolute nightmare and preferring other tools for developer experience. It is listed among open-source Zanzibar-style permission servers alongside SpiceDB and Permify, and one commenter considers it heavyweight for simple needs.
- **Links:** [Repo](https://github.com/ory/keto)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41202901) · [2](https://news.ycombinator.com/item?id=46377630) · [3](https://news.ycombinator.com/item?id=38505680)
- **Popularity:** 5,426 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41240044)

### Permify

**library** · by Permify · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 · released 2022-07 · active

- **What it does:** Zanzibar-inspired authorisation service with its own schema language.
- **Good at:** Clear docs.
- **Weak at:** AGPL licence is a blocker for some companies.
- **What people say:** Commenters say Permify works well for yes-or-no access checks across services, but filtering search results by what a user can access does not scale well with large ID lists. Its maintainers suggest the Watch API for building local indexes, and users note the open-source version leaves rollback and snapshot handling to the team.
- **Links:** [Repo](https://github.com/Permify/permify)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47983599) · [2](https://news.ycombinator.com/item?id=47985723) · [3](https://news.ycombinator.com/item?id=41350812)
- **Popularity:** 5,977 GitHub stars · licence on record: AGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Permify is an open-source authorization service for easily building and managing fine-grained, scalable, and extensible access controls for your applications and services.” [source](https://github.com/Permify/permify)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46377630)

### SpiceDB

**library** · by AuthZed · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2021-08 · active

- **What it does:** Zanzibar-inspired permissions database with a schema language and consistency tokens, designed for fine-grained, relationship-based authorisation at scale.
- **Good at:** Mature and widely deployed; strong consistency model (ZedTokens).
- **Weak at:** Operationally heavier than an embedded library; schema modelling takes effort.
- **What people say:** Users see the Zanzibar-style model as powerful but heavier, since it means running another stateful service and rewriting permission checks, which one team avoided. The telemetry that is on by default drew complaints, and the maintainers replied that it is documented and can be turned off.
- **Links:** [Repo](https://github.com/authzed/spicedb)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49667281) · [2](https://news.ycombinator.com/item?id=49671082) · [3](https://news.ycombinator.com/item?id=49669254) · [4](https://news.ycombinator.com/item?id=49695226)
- **Popularity:** 7,260 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Similar to a relational database, developers define a schema, write data in the form of relationships, and then use SpiceDB's clients to issue permission checks in their application to determine what actions a user can take on a resource.” “SpiceDB is focused purely on *authorization* and is designed to be fully agnostic to *authentication* solutions/identity providers.” [source](https://github.com/authzed/spicedb)

### Topaz (Aserto)

**library** · by Aserto · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2022-10 · active

- **What it does:** Authorisation service combining OPA/Rego with a Zanzibar-style directory of relations.
- **Good at:** Mixes RBAC, ABAC and ReBAC in one place.
- **Weak at:** Smaller project.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Niche.
- **Links:** [Repo](https://github.com/aserto-dev/topaz)
- **Popularity:** 1,370 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Topaz is an open-source authorization service providing fine-grained, real-time, policy-based access control for applications and APIs.” [source](https://github.com/aserto-dev/topaz)

### Oso (legacy open-source library)

**library** · by Oso · needs about 10 MB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2020-05 · superseded

- **What it does:** The Polar-language authorisation library; the open-source library is now archived in favour of Oso Cloud.
- **Good at:** Historical.
- **Weak at:** Archived.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: A warning example of an authorisation project moving to hosted only.
- **Links:** [Repo](https://github.com/osohq/oso)
- **Popularity:** 3,480 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/osohq/oso/pull/970) · [2](https://github.com/osohq/oso/pull/391)

## Where to watch

- github.com/open-policy-agent/opa
- github.com/cedar-policy (cedar-for-agents)
- openfga and authzed blogs
- MCP authorisation discussions
- openai/codex execpolicy crate
