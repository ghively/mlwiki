# MCP security: scanners, tool-poisoning defences, authorization servers and sandboxed runtimes

*Family: [Agent frameworks, MCP & local AI apps](README.md) · 21 entries · maturity: moving-fast · researched 2026-12-10*

Tools that check MCP servers and their tool descriptions for poisoning and rug pulls, wrappers that pin and filter traffic, open OAuth servers for MCP authorization, and container or kernel sandboxes that limit what a server can reach.

**Uses:** Scan installed MCP servers and agent configs for tool poisoning and rug pulls before using them.; Put a pinning wrapper or gateway in front of a server so a changed tool definition is blocked until reviewed.; Run each third-party MCP server in its own container with only the secrets it needs.; Protect an HTTP MCP endpoint with an OAuth 2.1 authorization server that you host yourself.; Limit a local server to specific directories with a kernel sandbox such as Landlock.

## State of play

The MCP specification revision 2026-07-28 moves authorization onto OAuth 2.1, with Protected Resource Metadata (RFC 9728), Resource Indicators (RFC 8707) and Client ID Metadata Documents; a server acts as an OAuth 2.1 resource server. The same revision adds tool annotations and structured output (outputSchema and structuredContent), which scanners can use to check what a tool says it does. Scanners now cover tool-description poisoning, shadowing and rug pulls, and some also review configuration or source code. Most of the scanners are young, several are single-author projects, and their rule sets change quickly, so detection is not a settled answer. Containers (ToolHive, Docker MCP Gateway) and microVMs or user-space kernels (Firecracker, gVisor) isolate servers, while Landlock gives a lighter filesystem limit on Linux. Open OAuth servers (Keycloak, Ory Hydra, Authelia, ZITADEL, Logto) cover the token side, but they differ in how much of the MCP client flow they handle, and that was not tested here.

## What's still missing

No one tool covers the whole chain: scanning, pinning, sandboxing and authorization are separate projects, and no common test suite exists to compare scanners. Licence traps: ZITADEL's licence is reported inconsistently (AGPL in one source), so a hosted use may carry obligations; several scanners send tool text to a vendor or an LLM, which is not fully offline; Docker's governance features (per-user access, audit) are in the enterprise tier. Several licences in this category could not be confirmed from a primary source and are marked unverified.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Authelia](#authelia) | tool-app | 0.1 GB | ≤16 GB | cpu | Apache-2.0 (per the project site) | active |
| [cisco-ai-mcp-scanner (mcp-scanner)](#cisco-ai-mcp-scanner-mcp-scanner) | tool-app | 0.3 GB | ≤16 GB | cpu | unverified: check the LICENSE file | active |
| [Docker MCP Gateway](#docker-mcp-gateway) | tool-app | 0.5 GB | ≤16 GB | cpu | MIT (per the Docker blog and docs) | active |
| [Firecracker](#firecracker) | tool-app | 0.2 GB | ≤16 GB | cpu | unverified: check the LICENSE file | active |
| [gVisor](#gvisor) | tool-app | 0.2 GB | ≤16 GB | cpu | unverified: check the LICENSE file | active |
| [Keycloak](#keycloak) | tool-app | 1 GB | ≤16 GB | cpu | Apache-2.0 (per a secondary comparison; verify) | active |
| [Landlock](#landlock) | tool-app | <1 MB | ≤16 GB | cpu | GPL-2.0 (Linux kernel; not confirmed) | active |
| [Logto](#logto) | tool-app | 1 GB | ≤16 GB | cpu | unverified: MIT in one directory listing; confirm on the repository | active |
| [mcp-audit-scanner (Credenzo)](#mcp-audit-scanner-credenzo) | tool-app | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [mcp-context-protector](#mcp-context-protector) | tool-app | 0.1 GB | ≤16 GB | cpu | Apache-2.0 (per a secondary listing; verify) | maintained |
| [mcp-security-guard](#mcp-security-guard) | tool-app | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [mcp-server-security-scanner](#mcp-server-security-scanner) | tool-app | 0.1 GB | ≤16 GB | cpu | MIT | maintained |
| [mcpscan-cli](#mcpscan-cli) | tool-app | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [mcpshield-cli (MCPShield)](#mcpshield-cli-mcpshield) | tool-app | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [Ory Hydra](#ory-hydra) | tool-app | 0.2 GB | ≤16 GB | cpu | Apache-2.0 (per a secondary listing; verify) | active |
| [snyk-agent-scan (formerly Invariant mcp-scan)](#snyk-agent-scan-formerly-invariant-mcp-scan) | tool-app | 0.2 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [ToolHive](#toolhive) | tool-app | 0.5 GB | ≤16 GB | cpu | unverified: check the LICENSE file | active |
| [trustmcp](#trustmcp) | tool-app | 0.1 GB | ≤16 GB | cpu | MIT | maintained |
| [ZITADEL](#zitadel) | tool-app | 1 GB | ≤16 GB | cpu | unverified: sources conflict (AGPL-3.0 in one July 2026 post, Apache-2.0 in another); check LICENSE | active |
| [LlamaFirewall (cross-listed guardrail)](#llamafirewall-cross-listed-guardrail) | library | 2 GB | ≤16 GB | cpu, nvidia, apple | unverified: MIT per a secondary comparison; PyPI metadata has no licence field | stale |
| [mcp-shield (riseandignite)](#mcp-shield-riseandignite) | tool-app | 0.1 GB | ≤16 GB | cpu | MIT | stale |

## Entries

### Authelia

**tool-app** · by Authelia project · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 (per the project site) · released unknown · active

- **What it does:** Login portal and forward-auth gateway for self-hosted services; also works as an OpenID Connect provider for applications.
- **Good at:** Lightweight; adds two-factor sign-in in front of an MCP HTTP endpoint without changing the server.
- **Weak at:** Designed for a small home or team setup, not as a full multi-tenant identity platform. OAuth details for MCP clients need checking against the spec.
- **What people say:** One thread asks how to store and mount self-signed certificate and key pairs for encrypting traffic between containers such as Redis and Authelia.
- **Links:** [Paper](https://www.authelia.com/integration/openid-connect/introduction/) · [Home](https://www.authelia.com/)
- **Discussion:** [1](https://stackoverflow.com/questions/67108184)

### cisco-ai-mcp-scanner (mcp-scanner)

**tool-app** · by Cisco AI Defense · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: unverified: check the LICENSE file · released 2025-09 · active

- **What it does:** Python scanner for MCP servers, tools, prompts, resources and server instructions. Combines YARA rules, optional LLM-based analysis and a Cisco AI Defense inspect API; can scan PyPI packages inside a Docker sandbox.
- **Good at:** Local YARA rules give a deterministic first pass; covers more than tool descriptions (prompts, resources, package contents).
- **Weak at:** Parts of the analysis use a hosted Cisco API or an LLM, so some checks leave the machine. Licence was not confirmed from the package metadata (no licence field); a secondary comparison names Apache-2.0.
- **What people say:** No community discussion linked yet.
- **Links:** [Paper](https://blogs.cisco.com/ai/securing-the-ai-agent-supply-chain-with-ciscos-open-source-mcp-scanner) · [Home](https://pypi.org/project/cisco-ai-mcp-scanner/)

### Docker MCP Gateway

**tool-app** · by Docker · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT (per the Docker blog and docs) · released unknown · active

- **What it does:** Docker CLI plugin that runs MCP servers in containers, exposes them through one gateway, and manages their secrets with docker mcp secret set. An option --block-secrets scans payloads for credential-like content.
- **Good at:** Keeps secrets out of the host environment and out of server processes that do not need them; one gateway in front of many servers.
- **Weak at:** Some governance features (per-user access, policy, audit) sit in Docker's enterprise offer, not the open edition. The open edition has a single shared token. Advisory claims from one review were not verified here.
- **What people say:** No community discussion linked yet.
- **Links:** [Paper](https://www.docker.com/blog/docker-mcp-gateway-secure-infrastructure-for-agentic-ai/) · [Home](https://docs.docker.com/ai/mcp-catalog-and-toolkit/mcp-gateway/)

### Firecracker

**tool-app** · by AWS and the Firecracker project · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: unverified: check the LICENSE file · released 2018-11 · active

- **What it does:** Lightweight virtual machine monitor that starts microVMs with their own guest kernel, used to run untrusted code or a single MCP server behind a hard boundary.
- **Good at:** Strongest isolation of the options here, since the guest has its own kernel; fast start for short-lived sandboxes.
- **Weak at:** Needs KVM access on the host, so it is not usable on many laptops or inside plain containers. Building the MCP plumbing around it is manual.
- **What people say:** Users ask how Firecracker differs from gVisor and Ignite, and how to build a custom kernel and ext4 root filesystem for a microVM. One question asks whether Firecracker can replace Docker in GitLab CI.
- **Links:** [Home](https://firecracker-microvm.github.io/)
- **Discussion:** [1](https://stackoverflow.com/questions/56996602) · [2](https://stackoverflow.com/questions/53938944) · [3](https://stackoverflow.com/questions/59549662)

### gVisor

**tool-app** · by Google · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: unverified: check the LICENSE file · released 2018-05 · active

- **What it does:** User-space kernel that intercepts a container's system calls, so a server cannot reach the host kernel directly. Used to run MCP servers with --network none in tests.
- **Good at:** Runs on ordinary Linux and Kubernetes without VM hardware; lower overhead than a full VM.
- **Weak at:** Adds overhead on syscall-heavy work (one self-reported figure of about 5 to 10 percent, not verified). Network policy must be enforced outside the sandbox.
- **What people say:** One commenter welcomes recent additions to gVisor's Linux compatibility. Another recalls that it used to lack some obscure syscalls that broke debuggers, and says Google moved its Cloud Run runtime away from gVisor partly for that reason.
- **Links:** [Home](https://gvisor.dev/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50803013) · [2](https://news.ycombinator.com/item?id=50802064)

### Keycloak

**tool-app** · by Red Hat and the Keycloak community (CNCF) · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 (per a secondary comparison; verify) · released 2014-09 · active

- **What it does:** Open-source identity and OAuth 2.0 / OpenID Connect server. Issues the access tokens an MCP server checks as an OAuth 2.1 resource server.
- **Good at:** Mature, widely deployed; fits the MCP authorization model where the server only validates tokens issued elsewhere.
- **Weak at:** Heavy (Java) to run for a single laptop. Whether its client registration meets what MCP clients expect (dynamic registration or Client ID Metadata Documents) was not tested here.
- **What people say:** Users ask where the OAuth 2.0 authorization, token and OpenID Connect userinfo endpoints are in a Keycloak realm. Another asks how to map legacy per-capability permissions onto Keycloak resources and scopes.
- **Links:** [Paper](https://www.keycloak.org/docs/latest/server_admin/) · [Home](https://www.keycloak.org/)
- **Discussion:** [1](https://stackoverflow.com/questions/28658735) · [2](https://stackoverflow.com/questions/42186537)

### Landlock

**tool-app** · by Linux kernel project · needs about <1 MB of memory (estimate) · runs on cpu · licence: GPL-2.0 (Linux kernel; not confirmed) · released unknown · active

- **What it does:** Linux security module that lets an unprivileged process restrict its own file access, so a local MCP server can only read the directories it needs.
- **Good at:** No root or container needed; can be added inside a server's own code or a small launcher.
- **Weak at:** Linux only, and it limits filesystem access, not network access. Needs a recent kernel. The kernel documentation is the reference.
- **What people say:** No community discussion linked yet.
- **Links:** [Paper](https://kernel.org/doc/html/latest/userspace-api/landlock.html) · [Home](https://landlock.io/)

### Logto

**tool-app** · by Logto · needs about 1 GB of memory (estimate) · runs on cpu · licence: unverified: MIT in one directory listing; confirm on the repository · released unknown · active

- **What it does:** Open-source identity platform with sign-in flows, OIDC and role-based access control; can be self-hosted.
- **Good at:** Ready-made sign-in pages and an organisation model; the docs state open-source self-hosting explicitly.
- **Weak at:** Licence not confirmed from a primary source here. Resource-server setup for MCP needs checking against the spec.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://docs.logto.io/)

### mcp-audit-scanner (Credenzo)

**tool-app** · by Credenzo (formerly mcp-audit) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** Privacy-first scanner for MCP server configuration files. Reads local client configs and flags risky setups (secrets in config, over-broad commands, unsafe server sources) without sending the configs out.
- **Good at:** Keeps configuration data on the machine; useful as a quick audit of what is already installed.
- **Weak at:** Checks configuration rather than the running tool behaviour, so it does not catch poisoned tool descriptions.
- **What people say:** No community discussion linked yet.
- **Links:** [Paper](https://pypi.org/project/mcp-audit-scanner/) · [Home](https://credenzo.io)

### mcp-context-protector

**tool-app** · by Trail of Bits · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 (per a secondary listing; verify) · released 2025-07 · maintained

- **What it does:** Wrapper that sits between an MCP client and a downstream server with no changes to either side. It pins each server configuration (trust on first use), can run a guardrail scanner on tool responses, quarantines flagged responses and strips control characters.
- **Good at:** Works as a proxy, so it adds protection to servers you did not write; the configuration-change block catches silent tool-definition changes.
- **Weak at:** Beta; the author describes it as lighter than mcp-scan's proxy mode, not as complete. Guardrail scanning needs a second component (LlamaFirewall is named). Release activity was not checked beyond the PyPI page.
- **What people say:** No community discussion linked yet.
- **Links:** [Paper](https://pypi.org/project/mcp-context-protector/) · [Home](https://blog.trailofbits.com/2025/07/28/we-built-the-security-layer-mcp-always-needed/)

### mcp-security-guard

**tool-app** · by petrovicistefan (independent) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2026-11 · active

- **What it does:** Scanner built for Claude Code that looks for tool poisoning, tool shadowing (one server imitating another), rug pulls (later changes to a trusted tool) and risky configuration.
- **Good at:** Covers shadowing and rug pulls explicitly, which the install-time scanners often skip.
- **Weak at:** Focused on Claude Code setups; other clients are not described on its page.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://registry.npmjs.org/mcp-security-guard)

### mcp-server-security-scanner

**tool-app** · by vpatser1 (independent) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2026-08 · maintained

- **What it does:** MCP server that scans other MCP configurations, tool definitions and source code for security issues, so an agent can run the check itself.
- **Good at:** Exposes the scan as an MCP tool, so an agent can audit a server before using it.
- **Weak at:** Its own security depends on the host running it; a scanner that is itself an MCP server adds one more server to trust.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://aivp-mcp.vercel.app)

### mcpscan-cli

**tool-app** · by glatinone (independent) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2026-08 · active

- **What it does:** Supply-chain scanner for MCP servers and Claude Code projects. Looks for tool poisoning, command injection and risky permissions before a server is installed.
- **Good at:** Targets the install step, so it can stop a bad server before it runs; works on Claude Code project layouts.
- **Weak at:** Install-time scanning does not catch a server that changes its tool list later. Author-maintained write-up is a secondary source.
- **What people say:** No community discussion linked yet.
- **Links:** [Paper](https://www.kielltampubolon.id/writing/mcp-security-guide/) · [Home](https://pypi.org/project/mcpscan-cli/)

### mcpshield-cli (MCPShield)

**tool-app** · by MCPShield-Dev · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2026-04 · active

- **What it does:** CLI that scans live MCP servers for security problems, with rules tied to the OWASP MCP Top 10 list.
- **Good at:** Scans running servers, not only config files; rules are named against a public list, so findings are easy to read.
- **Weak at:** Small weekly download count on npm, so community review is thin; the vendor site is the main documentation.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://registry.npmjs.org/mcpshield-cli)

### Ory Hydra

**tool-app** · by Ory · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 (per a secondary listing; verify) · released unknown · active

- **What it does:** OAuth 2.0 and OpenID Connect server that issues tokens. Login and consent screens are supplied by your own application, which suits MCP servers that need a custom sign-in.
- **Good at:** Small and API-first; separates token issuing from user login, so MCP authorization can use your own identity flow.
- **Weak at:** You build the login and consent UI and user store yourself (Ory Kratos is the companion for that). The enterprise features sit in a commercial tier.
- **What people say:** One commenter reports Ory Hydra was lightweight and usable, in contrast to a Keycloak setup they found a nightmare.
- **Links:** [Paper](https://www.ory.sh/docs/hydra) · [Home](https://www.ory.sh/hydra/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48671991)

### snyk-agent-scan (formerly Invariant mcp-scan)

**tool-app** · by Snyk (origin: Invariant Labs) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2025-04 · active

- **What it does:** Command-line scanner that finds MCP servers and agent configurations on the machine (Claude Code and Desktop, Cursor, Gemini CLI, Windsurf) and checks tool descriptions for poisoning, prompt injection and risky tool combinations.
- **Good at:** Discovers existing agent configs without manual listing; covers the tool-poisoning and rug-pull threats that the original MCP-Scan was built for.
- **Weak at:** Sends tool names and descriptions (and, per its README, skill and agent data) to the vendor, so it is not fully offline. The PyPI name mcp-scan is now a redirect to snyk-agent-scan. Licence is from the PyPI metadata; the GitHub repository was not readable.
- **What people say:** No community discussion linked yet.
- **Links:** [Paper](https://invariantlabs.ai/blog/introducing-mcp-scan) · [Home](https://pypi.org/project/snyk-agent-scan/)

### ToolHive

**tool-app** · by Stacklok · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: unverified: check the LICENSE file · released unknown · active

- **What it does:** Manager that runs MCP servers from container images (or builds them from package managers) in isolated containers with a minimal permission profile, an encrypted secrets store and network controls, and serves them to clients.
- **Good at:** Gives each server its own container and no host credentials; secrets are passed with a flag rather than left in config files.
- **Weak at:** Depends on a working container runtime. Licence and first release date were not confirmed from the repository (the GitHub page was not readable).
- **What people say:** Commenters see ToolHive as a practical way to sandbox MCP servers in containers. One calls it handy after discovering it, and another says enforcing permissions through an authorization proxy, as ToolHive does, is the right approach.
- **Links:** [Home](https://docs.stacklok.com/toolhive/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44220416) · [2](https://news.ycombinator.com/item?id=44186616) · [3](https://news.ycombinator.com/item?id=44142455)

### trustmcp

**tool-app** · by v0idw4lker (independent) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2026-08 · maintained

- **What it does:** Security scanner for MCP servers with static analysis of the code, live (dynamic) checks, and an authentication-posture review. Gives a graded score and SARIF output for the GitHub Security tab.
- **Good at:** SARIF output fits existing code-scanning pipelines; covers the authentication side as well as tool text.
- **Weak at:** Young project with a single recent release line; a grade is only as good as its rules and was not compared with other tools here.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://pypi.org/project/trustmcp/)

### ZITADEL

**tool-app** · by ZITADEL · needs about 1 GB of memory (estimate) · runs on cpu · licence: unverified: sources conflict (AGPL-3.0 in one July 2026 post, Apache-2.0 in another); check LICENSE · released unknown · active

- **What it does:** Identity and access platform with OpenID Connect and OAuth 2.0 support, self-hostable.
- **Good at:** Full identity product with organisations and projects, so it can cover multi-team MCP access.
- **Weak at:** Licence is the trap: if the licence is AGPL, offering it as a hosted service carries obligations. Heavier to run than Authelia or Hydra.
- **What people say:** Users ask where to get the AES encryption key for the Go login example, and one thread reports an 'invalid key size' error when the key is left empty. Other threads report OpenID Connect problems with the Rust openidconnect crate, an audience check failure, and a 301 redirect error when using NextAuth.
- **Links:** [Home](https://zitadel.com/docs)
- **Discussion:** [1](https://stackoverflow.com/questions/78080163) · [2](https://stackoverflow.com/questions/76217815) · [3](https://stackoverflow.com/questions/74975413)

### LlamaFirewall (cross-listed guardrail)

**library** · by Meta · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: unverified: MIT per a secondary comparison; PyPI metadata has no licence field · released 2025-04 · stale

- **What it does:** Open guardrail framework for agents: PromptGuard 2 for prompt injection, an agent alignment check that reviews the trace of tool calls, and CodeShield for generated code.
- **Good at:** Checks multi-step agent behaviour, not only single messages, so it can flag a tool result that steers the agent to a different goal.
- **Weak at:** Last PyPI release is from 2025-05 at the time of checking. Whether it inspects MCP tool output specifically was not confirmed. It needs a model download, so memory use depends on the chosen classifier.
- **What people say:** No community discussion linked yet.
- **Links:** [Paper](https://arxiv.org/abs/2505.03574) · [Home](https://pypi.org/project/llamafirewall/)

### mcp-shield (riseandignite)

**tool-app** · by riseandignite (independent) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2025-04 · stale

- **What it does:** npx-run scanner for installed MCP servers that looks for tool poisoning, exfiltration channels and cross-origin escalation. Can call a Claude API key for an extra analysis pass.
- **Good at:** Runs with npx and needs no install; simple to try on a laptop.
- **Weak at:** Last npm release is from 2025-04, so rules may lag current attacks. The optional LLM step sends tool text to a hosted model.
- **What people say:** Commenters are skeptical of this scanner. One says its denylist-style regex checks can be bypassed and that allowlists would be needed, and another asks how a server could show different tools to the scanner than to clients. The author responded by adding an option to mimic specific client identities.
- **Links:** [Home](https://registry.npmjs.org/mcp-shield)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43690143) · [2](https://news.ycombinator.com/item?id=43689507) · [3](https://news.ycombinator.com/item?id=43689354)

## Where to watch

- <https://modelcontextprotocol.io/specification/2026-07-28/changelog>
- <https://blog.trailofbits.com/categories/mcp/>
- <https://invariantlabs.ai/blog/introducing-mcp-scan>
- <https://blogs.cisco.com/ai/securing-the-ai-agent-supply-chain-with-ciscos-open-source-mcp-scanner>
- <https://www.docker.com/blog/whats-next-for-mcp-security/>
- <https://docs.stacklok.com/toolhive/>
