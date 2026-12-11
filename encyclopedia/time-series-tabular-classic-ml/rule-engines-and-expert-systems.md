# Rule engines and expert systems

*Family: [Time series, tabular & classic ML](README.md) · 28 entries · maturity: mature · researched 2026-12-02*

Apply explicit if-then rules, decision tables or logic programs to facts to reach decisions you can read, audit and explain, without training a model.

**Uses:** business decisions (pricing, eligibility, routing) kept in editable rules; authorisation and policy checks; home and event-driven automation; diagnostic and configuration expert systems; static analysis and knowledge-graph reasoning with Datalog; deterministic guardrails around LLM output

## State of play

The classic engines are alive but quiet: CLIPS is public-domain software from NASA with version 6.4.2 current, Drools has moved into the Apache KIE incubator, Clara Rules lives on as an Oracle sample repository, and Easy Rules has been in bug-fix-only maintenance since December 2020. The energy has moved to rules as data: GoRules ZEN (a Rust engine with Node, Python, Go and Java bindings and a JSON decision model), json-rules-engine for JavaScript and policy engines such as Open Policy Agent and AWS-born Cedar for authorisation. Python's expert-system libraries are thin, with Experta a CLIPS-inspired fork of the abandoned PyKnow and few signs of life elsewhere. Prolog and Datalog are the logic-programming side (SWI-Prolog, Scryer, Soufflé, Cozo, DataScript, ProbLog) and a growing research theme pairs LLMs with symbolic solvers so the model writes facts or logic and a deterministic engine does the reasoning. Home Assistant, Node-RED and openHAB are the rule engines most hobbyists touch daily without calling them that. Every engine here is tiny and runs in megabytes.

## What's still missing

No maintained, permissively licensed Python Rete engine comparable to Drools or CLIPS: Experta is a small LGPL fork and PyKnow is dormant.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ansible-rulebook](#ansible-rulebook) | tool-app | 0.3 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Apache Jena](#apache-jena) | library | 1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Casbin](#casbin) | library | 50 MB | ≤16 GB | cpu, browser | Apache-2.0 | active |
| [Cedar](#cedar) | library | 50 MB | ≤16 GB | cpu, browser | Apache-2.0 | active |
| [Cerbos](#cerbos) | tool-app | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Clara Rules](#clara-rules) | library | 0.1 GB | ≤16 GB | cpu, browser | Apache-2.0 | maintained |
| [CLIPS](#clips) | library | 10 MB | ≤16 GB | cpu, mcu, phone, browser | public domain | maintained |
| [Drools (Apache KIE)](#drools-apache-kie) | library | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [durable_rules](#durable_rules) | library | 50 MB | ≤16 GB | cpu | MIT | maintained |
| [GoRules ZEN Engine](#gorules-zen-engine) | library | 50 MB | ≤16 GB | cpu, phone, browser, apple | MIT (engine); paid GoRules platform around it | active |
| [Grule](#grule) | library | 50 MB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [Home Assistant automations, Node-RED and openHAB rules](#home-assistant-automations-node-red-and-openhab-rules) | tool-app | 0.5 GB | ≤16 GB | cpu, phone | Home Assistant: Apache-2.0; Node-RED: Apache-2.0; openHAB core: EPL-2.0 | active |
| [json-rules-engine](#json-rules-engine) | library | 10 MB | ≤16 GB | cpu, browser, phone | ISC | maintained |
| [Logica](#logica) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [Microsoft RulesEngine](#microsoft-rulesengine) | library | 0.1 GB | ≤16 GB | cpu | MIT | maintained |
| [NRules](#nrules) | library | 0.1 GB | ≤16 GB | cpu | MIT | maintained |
| [Open Policy Agent (Rego)](#open-policy-agent-rego) | tool-app | 0.1 GB | ≤16 GB | cpu, browser, apple | Apache-2.0 | active |
| [OpenFGA](#openfga) | tool-app | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [ProbLog](#problog) | library | 0.2 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [rule-engine (Python expression language)](#rule-engine-python-expression-language) | library | 10 MB | ≤16 GB | cpu | BSD-3-Clause | active |
| [Scryer Prolog and Trealla Prolog](#scryer-prolog-and-trealla-prolog) | library | 50 MB | ≤16 GB | cpu, browser, apple | Scryer: BSD-3-Clause; Trealla: MIT | active |
| [Soufflé](#soufflé) | library | 1 GB | ≤16 GB | cpu | UPL-1.0 | active |
| [SpiceDB](#spicedb) | tool-app | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [SWI-Prolog](#swi-prolog) | library | 0.1 GB | ≤16 GB | cpu, apple, browser, phone | BSD-2-Clause | active |
| [business-rules (Venmo)](#business-rules-venmo) | library | 10 MB | ≤16 GB | cpu | MIT | stale |
| [CozoDB and DataScript (embedded Datalog)](#cozodb-and-datascript-embedded-datalog) | library | 0.1 GB | ≤16 GB | cpu, browser, phone | Cozo: MPL-2.0; DataScript: EPL-1.0 | stale |
| [Easy Rules](#easy-rules) | library | 50 MB | ≤16 GB | cpu | MIT | stale |
| [Experta and PyKnow](#experta-and-pyknow) | library | 50 MB | ≤16 GB | cpu | LGPL-3.0 | stale |

## Entries

### ansible-rulebook

**tool-app** · by Ansible (Red Hat) · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2022-02 · active

- **What it does:** Command-line event-driven automation: rulebooks watch event streams and run playbooks when rules match.
- **Good at:** If-this-event-then-run-this-playbook infrastructure automation.
- **Weak at:** Tied to Ansible; not a general rule engine.
- **What people say:** One thread reports a Kafka connection error (SSL) when activating a rulebook that uses the ansible.eda.kafka source.
- **Links:** [Repo](https://github.com/ansible/ansible-rulebook)
- **Discussion:** [1](https://stackoverflow.com/questions/78731810)
- **Popularity:** 226 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40496456) · [2](https://news.ycombinator.com/item?id=39514569)

### Apache Jena

**library** · by Apache Software Foundation · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2013-01 (GitHub) · active

- **What it does:** Java framework for RDF, SPARQL, OWL and rule-based inference with Fuseki server.
- **Good at:** Knowledge-graph reasoning.
- **Weak at:** JVM weight.
- **What people say:** Issues: a deadlock in JenaSystem.init, slow query parsing with 100 MB literals and compacting Fuseki.
- **Links:** [Repo](https://github.com/apache/jena)
- **Discussion:** [1](https://github.com/apache/jena/issues/2787) · [2](https://github.com/apache/jena/issues/1324) · [3](https://github.com/apache/jena/issues/1252)
- **Popularity:** 1,516 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=6307655) · [2](https://news.ycombinator.com/item?id=8700796) · [3](https://news.ycombinator.com/item?id=8430681)

### Casbin

**library** · by Casbin community · needs about 50 MB of memory (estimate) · runs on cpu, browser · licence: Apache-2.0 · released 2017-04 · active

- **What it does:** Authorisation library with ACL, RBAC and ABAC models in many languages.
- **Good at:** Access-control rules.
- **Weak at:** Model syntax is a learning curve.
- **What people say:** Threads ask when to call BuildRoleLinks, Enforcer versus SyncedEnforcer and scaling ABAC rules.
- **Links:** [Repo](https://github.com/apache/casbin)
- **Discussion:** [1](https://github.com/apache/casbin/issues/455) · [2](https://github.com/apache/casbin/issues/504) · [3](https://github.com/apache/casbin/issues/354)
- **Popularity:** 20,530 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Apache Casbin is a powerful and efficient open-source access control library for Golang projects.” “In Casbin, an access control model is abstracted into a CONF file based on the PERM metamodel (Policy, Effect, Request, Matchers).” [source](https://github.com/apache/casbin)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Users usually have their passwords, and Apache Casbin is not designed as a password container.” [source](https://github.com/apache/casbin)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46324108) · [2](https://news.ycombinator.com/item?id=46401481)

### Cedar

**library** · by Amazon Web Services (open-source community) · needs about 50 MB of memory (estimate) · runs on cpu, browser · licence: Apache-2.0 · released 2023-04 · active

- **What it does:** Rust authorisation policy language and engine for RBAC and ABAC rules with schema validation and a symbolic compiler that can verify policy properties.
- **Good at:** Fast, analysable permission policies in a Rust or WebAssembly app.
- **Weak at:** Authorisation only, not general business rules.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/cedar-policy/cedar)
- **Popularity:** 1,918 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Cedar is a language for writing and enforcing authorization policies in your applications.” [source](https://github.com/cedar-policy/cedar)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Using Cedar, you can write policies that specify your applications' fine-grained permissions.” [source](https://github.com/cedar-policy/cedar)

### Cerbos

**tool-app** · by Cerbos · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2021-03 · active

- **What it does:** Policy-decision service where YAML policies decide access.
- **Good at:** Stateless policy decisions.
- **Weak at:** Open-core.
- **What people say:** Issues: overlay storage driver, git storage failing with known_hosts key mismatch and listing permissions for a role.
- **Links:** [Repo](https://github.com/cerbos/cerbos)
- **Discussion:** [1](https://github.com/cerbos/cerbos/issues/1106) · [2](https://github.com/cerbos/cerbos/issues/517) · [3](https://github.com/cerbos/cerbos/issues/1608)
- **Popularity:** 4,678 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Cerbos is an authorization layer that evolves with your product.” “It enables you to define powerful, context-aware access control rules for your application resources in simple, intuitive YAML policies; managed and deployed via your Git-ops infrastructure.” “It provides highly available APIs to make simple requests to evaluate policies and make dynamic access decisions for your application.” [source](https://github.com/cerbos/cerbos)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41005344) · [2](https://news.ycombinator.com/item?id=40940100) · [3](https://news.ycombinator.com/item?id=42308432)

### Clara Rules

**library** · by Oracle samples (originally Cerner) · needs about 0.1 GB of memory (estimate) · runs on cpu, browser · licence: Apache-2.0 · released 2013-07 · maintained

- **What it does:** Forward-chaining rules engine in Clojure and ClojureScript with Java interop and a developer-centric approach to expert systems.
- **Good at:** Rules next to data transformations in the Clojure ecosystem.
- **Weak at:** Moved from Cerner to an Oracle samples repository; no stated maintenance status.
- **Research note (no link, unverified):** The repo shows 78 open issues.
- **Links:** [Repo](https://github.com/oracle-samples/clara-rules)
- **Popularity:** 1,236 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Clara is a forward-chaining rules engine written in Clojure(Script) with Java interoperability.” [source](https://github.com/oracle-samples/clara-rules)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9096785) · [2](https://news.ycombinator.com/item?id=48952837)

### CLIPS

**library** · by NASA Johnson Space Center (original); CLIPS community · needs about 10 MB of memory (estimate) · runs on cpu, mcu, phone, browser · licence: public domain · released 1985 · maintained

- **What it does:** C-language production-rule system, the classic expert-system shell, with forward chaining on a Rete network, objects and a LISP-like rule language that embeds into C and other languages.
- **Good at:** Compact, portable, fast forward-chaining rules with no dependencies and a permissive public-domain status.
- **Weak at:** Old-school syntax and tooling; little modern ecosystem.
- **Research note (no link, unverified):** Its site lists 6.4.2 as the download and states it has been public domain since 1996.
- **Links:** [Home](https://www.clipsrules.net/)

### Drools (Apache KIE)

**library** · by Apache KIE (incubating; originally Red Hat) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2011-02 (GitHub) · active

- **What it does:** Java business rules, decision-model (DMN) and complex-event-processing engine with a rule language (DRL), Excel decision tables, forward and backward chaining.
- **Good at:** Large rule sets in JVM applications and DMN decision models.
- **Weak at:** Heavyweight for small projects; tied to the JVM; project is in Apache incubation, which the ASF says does not imply stability.
- **Research note (no link, unverified):** GitHub also shows a kiegroup/drools fork pointing users back to the Apache repository.
- **Links:** [Repo](https://github.com/apache/incubator-kie-drools)
- **Popularity:** 6,343 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Drools — a rule engine, DMN engine, and complex event processing (CEP) engine for Java.” “The rule engine in Drools is a business rule management system with a forward-chaining and backward-chaining inference, allowing fast and reliable evaluation of business rules and complex event processing.” [source](https://github.com/apache/incubator-kie-drools)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It is a fundamental building block to react to situations that emerge from the combination of many events over time — such as fraud detection, systems monitoring, and IoT applications — rather than from any single event alone.” [source](https://github.com/apache/incubator-kie-drools)
- **Discussions that name it:** [1](https://github.com/apache/incubator-kie/pull/4503) · [2](https://github.com/apache/incubator-kie/pull/5049)

### durable_rules

**library** · by jruizgit (community) · needs about 50 MB of memory (estimate) · runs on cpu · licence: MIT · released 2013-12 · maintained

- **What it does:** Polyglot (Python, Node.js, Ruby) rules micro-framework with a C core doing Rete-style forward chaining, flowcharts and statecharts; Redis is optional in version 2.
- **Good at:** Event-driven rules and state machines with durable state.
- **Weak at:** No maintenance statement; small contributor base.
- **What people say:** Users ask how to combine durable_rules with Django REST framework models. Another asks whether the library includes an HTTP server for its JSON rule API.
- **Links:** [Repo](https://github.com/jruizgit/rules)
- **Discussion:** [1](https://stackoverflow.com/questions/62631637) · [2](https://stackoverflow.com/questions/58004315)
- **Popularity:** 1,303 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “A full forward chaining implementation (Rete) is used to evaluate facts and events in real time.” [source](https://github.com/jruizgit/rules)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40215502) · [2](https://news.ycombinator.com/item?id=25164636) · [3](https://github.com/jruizgit/rules/issues/17) · [4](https://github.com/jruizgit/rules/issues/36)

### GoRules ZEN Engine

**library** · by GoRules · needs about 50 MB of memory (estimate) · runs on cpu, phone, browser, apple · licence: MIT (engine); paid GoRules platform around it · released 2023-03 · active

- **What it does:** Rust business-rules engine that evaluates decisions stored as portable JSON (decision tables, expression graphs, switches), with bindings for Node, Python, Go, Java, Kotlin, .NET, Swift and Android.
- **Good at:** Embedding readable decision tables in apps with microsecond-scale evaluation (per the project).
- **Weak at:** The maintainers are not currently accepting code contributions beyond docs and tests; the visual editor and governance tooling sit in the commercial platform.
- **Research note (no link, unverified):** The README describes version 2.0 as the first stable release of the new engine line.
- **Links:** [Repo](https://github.com/gorules/zen)
- **Popularity:** 2,171 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44729363) · [2](https://github.com/gorules/zen/issues/143)

### Grule

**library** · by Hyperjump Technology · needs about 50 MB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2019-12 · maintained

- **What it does:** Go rule engine with its own rule language (GRL) for forward-chaining on Go structs.
- **Good at:** Rules embedded in Go services.
- **Weak at:** Last release in 2025; modest community.
- **What people say:** One thread asks how to skip the remaining rules in a cycle and move to the next iteration, reporting that retract only affects later iterations.
- **Links:** [Repo](https://github.com/hyperjumptech/grule-rule-engine)
- **Discussion:** [1](https://stackoverflow.com/questions/77410333)
- **Popularity:** 2,540 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Grule is a Rule Engine library for the Go (Golang) programming language.” [source](https://github.com/hyperjumptech/grule-rule-engine)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41944497) · [2](https://github.com/hyperjumptech/grule-rule-engine/issues/463)

### Home Assistant automations, Node-RED and openHAB rules

**tool-app** · by Home Assistant (Open Home Foundation); OpenJS Foundation; openHAB community · needs about 0.5 GB of memory (estimate) · runs on cpu, phone · licence: Home Assistant: Apache-2.0; Node-RED: Apache-2.0; openHAB core: EPL-2.0 · released 2013-09 · active

- **What it does:** Home-automation platforms whose trigger-condition-action automations, flow editors and rule engines are the everyday rule engines on local servers.
- **Good at:** Local, readable rules for devices and events on a Raspberry Pi-class machine.
- **Weak at:** General business-rule features such as large decision tables are not their focus.
- **What people say:** One commenter uses an AI coding tool to update their Home Assistant automations. Another says controlling a TV through Home Assistant automations works much better after rooting it.
- **Links:** [Repo](https://github.com/home-assistant/core) · [Home](https://github.com/node-red/node-red)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50373734) · [2](https://news.ycombinator.com/item?id=50329240)
- **Popularity:** 92,694 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/home-assistant/core/pull/156090) · [2](https://github.com/home-assistant/core/pull/176238)

### json-rules-engine

**library** · by CacheControl and contributors · needs about 10 MB of memory (estimate) · runs on cpu, browser, phone · licence: ISC · released 2016-01 · maintained

- **What it does:** Lightweight JavaScript rules engine where rules, conditions (nested all/any) and events are JSON, with async facts and no eval(); about 17 KB gzipped.
- **Good at:** Rules stored in a database and evaluated in Node or the browser.
- **Weak at:** Last tagged release in late 2023; no UI.
- **Research note (no link, unverified):** The repo has about 3.2k stars and 61 open issues.
- **Links:** [Repo](https://github.com/CacheControl/json-rules-engine)
- **Popularity:** 3,153 GitHub stars · licence on record: ISC
- **When to use it, from the project's page** (picked by a model, not rewritten): “This example demonstrates an engine for detecting whether a basketball player has fouled out (a player who commits five personal fouls over the course of a 40-minute game, or six in a 48-minute game, fouls out).” [source](https://github.com/CacheControl/json-rules-engine)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=27442629) · [2](https://github.com/CacheControl/json-rules-engine/issues/58)

### Logica

**library** · by Evgeny Skvortsov (Google) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2020-10 · maintained

- **What it does:** Logic-programming language that compiles to SQL for BigQuery, SQLite and Postgres.
- **Good at:** Datalog-style reasoning on SQL engines.
- **Weak at:** Small community.
- **What people say:** Issues: tutorial improvements, connecting to SQLite/Postgres from scripts and VS Code syntax highlighting.
- **Links:** [Repo](https://github.com/evgskv/logica)
- **Discussion:** [1](https://github.com/EvgSkv/logica/issues/39) · [2](https://github.com/EvgSkv/logica/issues/34) · [3](https://github.com/EvgSkv/logica/issues/35)
- **Popularity:** 2,155 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/EvgSkv/logica/pull/298) · [2](https://github.com/EvgSkv/logica/pull/70)

### Microsoft RulesEngine

**library** · by Microsoft · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2019-07 · maintained

- **What it does:** JSON-driven .NET rules engine with dynamic expressions.
- **Good at:** Externalised business rules.
- **Weak at:** Maintenance questions.
- **What people say:** The second-most-discussed issue is 'Repo maintained anymore?'; others ask for rule actions and cancellation tokens.
- **Links:** [Repo](https://github.com/microsoft/RulesEngine)
- **Discussion:** [1](https://github.com/microsoft/RulesEngine/issues/604) · [2](https://github.com/microsoft/RulesEngine/issues/23) · [3](https://github.com/microsoft/RulesEngine/issues/609)
- **Popularity:** 4,375 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Rules Engine is a library/NuGet package for abstracting business logic/rules/policies out of a system.” “It provides a simple way of giving you the ability to put your rules in a store outside the core logic of the system, thus ensuring that any change in rules don't affect the core system.” [source](https://github.com/microsoft/RulesEngine)
- **Discussions that name it:** [1](https://github.com/microsoft/RulesEngine/issues/67)

### NRules

**library** · by Sergiy Nikolayev and contributors · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2014-10 · maintained

- **What it does:** Rete-based production rule engine for .NET with a C# internal DSL.
- **Good at:** Rules in .NET apps.
- **Weak at:** Compilation can be slow with big rule sets.
- **What people say:** Issues ask for faster fact propagation through the Rete graph, a sorted aggregator and faster session factory compilation.
- **Links:** [Repo](https://github.com/NRules/NRules)
- **Discussion:** [1](https://github.com/NRules/NRules/issues/200) · [2](https://github.com/NRules/NRules/issues/171) · [3](https://github.com/NRules/NRules/issues/191)
- **Popularity:** 1,660 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “NRules is an open source production rules engine for .NET, based on the Rete matching algorithm.” “Rules are authored in C# using internal DSL.” [source](https://github.com/NRules/NRules)
- **Discussions that name it:** [1](https://github.com/NRules/NRules/pull/314) · [2](https://github.com/NRules/NRules/pull/391) · [3](https://github.com/NRules/NRules/pull/313)

### Open Policy Agent (Rego)

**tool-app** · by CNCF (originally Styra) · needs about 0.1 GB of memory (estimate) · runs on cpu, browser, apple · licence: Apache-2.0 · released 2015-12 (GitHub) · active

- **What it does:** General-purpose policy engine where services ask OPA for allow/deny or richer decisions evaluated from Rego rules; embeddable as a Go library, REST service or WebAssembly module.
- **Good at:** Policy as code for Kubernetes, APIs and infrastructure with a graduated CNCF project behind it.
- **Weak at:** Rego has its own learning curve.
- **Research note (no link, unverified):** The repo carries a published third-party security audit and about 260 open issues.
- **Links:** [Repo](https://github.com/open-policy-agent/opa)
- **Popularity:** 12,557 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49935247) · [2](https://news.ycombinator.com/item?id=49935467) · [3](https://news.ycombinator.com/item?id=48897592)

### OpenFGA

**tool-app** · by Okta / CNCF · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2022-06 · active

- **What it does:** Relationship-based authorisation engine inspired by Google Zanzibar.
- **Good at:** Fine-grained permissions.
- **Weak at:** Needs a database.
- **What people say:** Issues: playground referencing play.fga.dev, deadline_exceeded with exhausted DB connections and batch-check slowdown between versions.
- **Links:** [Repo](https://github.com/openfga/openfga)
- **Discussion:** [1](https://github.com/openfga/openfga/issues/338) · [2](https://github.com/openfga/openfga/issues/2422) · [3](https://github.com/openfga/openfga/issues/2672)
- **Popularity:** 6,239 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “OpenFGA is a high-performance, flexible authorization/permission engine inspired by Google Zanzibar.” [source](https://github.com/openfga/openfga)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48820391) · [2](https://news.ycombinator.com/item?id=48821796) · [3](https://news.ycombinator.com/item?id=47413966)

### ProbLog

**library** · by KU Leuven DTAI group · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2019-05 (GitHub) · maintained

- **What it does:** Probabilistic logic programming: Prolog-style rules whose facts carry probabilities, with exact inference by weighted model counting and learning from partial interpretations.
- **Good at:** Uncertain-knowledge reasoning with readable rules.
- **Weak at:** Inference cost grows with program complexity.
- **What people say:** Users ask how to write a constraint that exactly one element of a list is true in ProbLog or Prolog. One thread asks why a path probability computed by ProbLog differs from a hand calculation on a small probabilistic graph.
- **Links:** [Repo](https://github.com/ML-KULeuven/problog)
- **Discussion:** [1](https://stackoverflow.com/questions/36012947) · [2](https://stackoverflow.com/questions/53598659)
- **Popularity:** 433 GitHub stars · licence on record: Apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “The engine tackles several tasks such as computing the marginals given evidence and learning from (partial) interpretations.” [source](https://github.com/ML-KULeuven/problog)
- **Discussions that name it:** [1](https://github.com/ML-KULeuven/problog/issues/78) · [2](https://github.com/ML-KULeuven/problog/issues/113) · [3](https://github.com/ML-KULeuven/problog/issues/65) · [4](https://github.com/ML-KULeuven/problog/issues/23)

### rule-engine (Python expression language)

**library** · by Spencer McIntyre (zeroSteiner) · needs about 10 MB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2018-03 · active

- **What it does:** Lightweight optionally typed expression language with a custom grammar for filtering and matching Python objects safely.
- **Good at:** User-supplied filter expressions evaluated safely without eval.
- **Weak at:** Expression filtering rather than a full inference engine.
- **Links:** [Repo](https://github.com/zeroSteiner/rule-engine)
- **Popularity:** 605 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/zeroSteiner/rule-engine/pull/41) · [2](https://github.com/zeroSteiner/rule-engine/issues/38) · [3](https://github.com/zeroSteiner/rule-engine/pull/35) · [4](https://github.com/zeroSteiner/rule-engine/issues/32) · [5](https://github.com/zeroSteiner/rule-engine/issues/55)

### Scryer Prolog and Trealla Prolog

**library** · by Mark Thom and contributors; Andrew Davison · needs about 50 MB of memory (estimate) · runs on cpu, browser, apple · licence: Scryer: BSD-3-Clause; Trealla: MIT · released 2016-10 · active

- **What it does:** Modern ISO-conformant Prolog implementations: Scryer is mostly Rust with built-in CLP(Z) and CLP(B), tabling and a basic WebAssembly build; Trealla is a compact interpreter in C.
- **Good at:** Small, standards-focused Prolog runtimes you can embed or run in the browser.
- **Weak at:** Younger than SWI-Prolog; Scryer is still finishing a compacting garbage collector.
- **Research note (no link, unverified):** The Scryer README lists a reasoning engine used by a Belgian company and a doc generator as applications.
- **Links:** [Repo](https://github.com/mthom/scryer-prolog) · [Home](https://github.com/trealla-prolog/trealla-prolog)
- **Popularity:** 2,481 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/mthom/scryer-prolog/pull/1880) · [2](https://github.com/mthom/scryer-prolog/pull/2465) · [3](https://github.com/mthom/scryer-prolog/pull/3394)

### Soufflé

**library** · by Soufflé community (University of Sydney origin, Oracle Labs support) · needs about 1 GB of memory (estimate) · runs on cpu · licence: UPL-1.0 · released 2016-03 · active

- **What it does:** Datalog variant that compiles logic specifications into parallel C++ programs, built for program-analysis and large relational reasoning, with provenance and profiling tools.
- **Good at:** Fast bottom-up Datalog over millions of facts.
- **Weak at:** A tool-designer's language with a C++ toolchain.
- **Research note (no link, unverified):** The repo shows 124 open issues and very active development.
- **Links:** [Repo](https://github.com/souffle-lang/souffle)
- **Popularity:** 1,200 GitHub stars · licence on record: UPL-1.0
- **Discussions that name it:** [1](https://github.com/souffle-lang/souffle/pull/1133) · [2](https://github.com/souffle-lang/souffle/pull/1115) · [3](https://github.com/souffle-lang/souffle/pull/1440)

### SpiceDB

**tool-app** · by AuthZed · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2021-08 · active

- **What it does:** Zanzibar-inspired permissions database with a schema language.
- **Good at:** Scalable relationship-based authorisation.
- **Weak at:** Operational overhead.
- **What people say:** Issues: multi-test schema validation, embedding as a Go library and DynamoDB datastore feasibility.
- **Links:** [Repo](https://github.com/authzed/spicedb)
- **Discussion:** [1](https://github.com/authzed/spicedb/issues/1437) · [2](https://github.com/authzed/spicedb/issues/205) · [3](https://github.com/authzed/spicedb/issues/1083)
- **Popularity:** 7,260 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Similar to a relational database, developers define a schema, write data in the form of relationships, and then use SpiceDB's clients to issue permission checks in their application to determine what actions a user can take on a resource.” “SpiceDB is focused purely on *authorization* and is designed to be fully agnostic to *authentication* solutions/identity providers.” [source](https://github.com/authzed/spicedb)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50570379) · [2](https://news.ycombinator.com/item?id=49667281) · [3](https://news.ycombinator.com/item?id=49671082)

### SWI-Prolog

**library** · by Jan Wielemaker and community · needs about 0.1 GB of memory (estimate) · runs on cpu, apple, browser, phone · licence: BSD-2-Clause · released 1987 · active

- **What it does:** Full Prolog system with modules, threads, a debugger and tooling, and a WebAssembly build with an npm JavaScript API; the practical default for logic programming and knowledge-based rules.
- **Good at:** Expert-system style backward chaining and symbolic reasoning, increasingly used to give LLMs a deterministic reasoning back end.
- **Weak at:** Prolog's declarative style takes learning; performance tuning needs care.
- **What people say:** Commenters note that SWI-Prolog, like GNU Prolog, has a bidirectional C interface, so Prolog can be used as a mini-language under C. One commenter says they use SWI-Prolog themselves.
- **Links:** [Repo](https://github.com/SWI-Prolog/swipl-devel) · [Home](https://github.com/SWI-Prolog/swipl-devel)
- **Discussion:** [1](https://news.ycombinator.com/item?id=9248404) · [2](https://news.ycombinator.com/item?id=9280640)
- **Popularity:** 1,323 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9275314) · [2](https://news.ycombinator.com/item?id=9275040)

### business-rules (Venmo)

**library** · by Venmo · needs about 10 MB of memory (estimate) · runs on cpu · licence: MIT · released 2014-04 · stale

- **What it does:** Python DSL where developers define variables and actions in code and rules are JSON structures that a UI can build for non-developers.
- **Good at:** Letting business users configure simple rules stored as JSON.
- **Weak at:** No bundled rule editor; evaluates objects one by one; last pushed in 2024.
- **Research note (no link, unverified):** The README notes float equality uses a small epsilon.
- **Links:** [Repo](https://github.com/venmo/business-rules)
- **Popularity:** 1,000 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/venmo/business-rules/pull/20) · [2](https://github.com/venmo/business-rules/pull/32) · [3](https://github.com/venmo/business-rules/issues/11)

### CozoDB and DataScript (embedded Datalog)

**library** · by Ziyang Hu; Nikita Prokopov · needs about 0.1 GB of memory (estimate) · runs on cpu, browser, phone · licence: Cozo: MPL-2.0; DataScript: EPL-1.0 · released 2014-04 · stale

- **What it does:** Embeddable Datalog query engines: Cozo adds graph algorithms, HNSW vector indices and full-text search; DataScript is an immutable in-memory database for Clojure and JavaScript.
- **Good at:** Rule-like recursive queries beside your data, in a library you can ship.
- **Weak at:** Cozo is pre-1.0 with no API stability promise and its last push was December 2024.
- **Research note (no link, unverified):** The Cozo README says it is still very young and versions before 1.0 do not promise syntax or storage compatibility.
- **Links:** [Repo](https://github.com/cozodb/cozo) · [Home](https://github.com/tonsky/datascript)
- **Popularity:** 4,155 GitHub stars · licence on record: MPL-2.0
- **Discussions that name it:** [1](https://github.com/cozodb/cozo/issues/71) · [2](https://github.com/cozodb/cozo/issues/213)

### Easy Rules

**library** · by Mahmoud Ben Hassine · needs about 50 MB of memory (estimate) · runs on cpu · licence: MIT · released 2013-03 · stale

- **What it does:** Simple Java rules engine with annotated rules, composite rules and expression-language conditions.
- **Good at:** Small rule sets inside a Java app with minimal learning curve.
- **Weak at:** Only bug fixes since December 2020; version 4.1.x is the only supported line.
- **Research note (no link, unverified):** The README itself says it has been in maintenance mode since December 2020.
- **Links:** [Repo](https://github.com/j-easy/easy-rules)
- **Popularity:** 5,257 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/j-easy/easy-rules/issues/138) · [2](https://github.com/j-easy/easy-rules/issues/13) · [3](https://github.com/j-easy/easy-rules/issues/36)

### Experta and PyKnow

**library** · by nilp0inter (community); buguroo · needs about 50 MB of memory (estimate) · runs on cpu · licence: LGPL-3.0 · released 2015-06 · stale

- **What it does:** Python expert-system library strongly inspired by CLIPS; Experta is the maintained fork of PyKnow, and migrating means renaming imports.
- **Good at:** CLIPS-style rules, facts and an agenda inside Python code.
- **Weak at:** Small project (about 200 stars), last pushed early 2025; PyKnow has been dormant since 2020; LGPL-3.0.
- **Research note (no link, unverified):** The repository shows 23 open issues and a CLIPS-inspired design.
- **Links:** [Repo](https://github.com/nilp0inter/experta) · [Home](https://github.com/buguroo/pyknow)
- **Popularity:** 196 GitHub stars · licence on record: LGPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=18774400) · [2](https://github.com/nilp0inter/experta/issues/10) · [3](https://github.com/nilp0inter/experta/issues/14) · [4](https://github.com/nilp0inter/experta/issues/34)

## Where to watch

- Apache KIE (Drools) mailing lists
- github.com/gorules/zen
- SWI-Prolog Discourse
- r/prolog and r/homeassistant
- CNCF OPA community
- Hugging Face papers search 'neuro-symbolic'
