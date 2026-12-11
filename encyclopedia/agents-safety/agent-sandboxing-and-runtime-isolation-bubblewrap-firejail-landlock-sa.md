# Agent sandboxing and runtime isolation (bubblewrap, Firejail, Landlock, sandbox-runtime)

*Family: [Agents & safety](README.md) · 12 entries · maturity: mature · researched 2026-12-02*

Operating-system level isolation that limits which files, network hosts and system calls an agent-launched process can reach, without trusting the model to behave.

**Uses:** Run shell commands from coding agents with write access limited to the project; Restrict network egress to an allowlist; Contain local MCP servers; Run untrusted code in a microVM

## State of play

The building blocks are classic Linux features: namespaces and seccomp (via bubblewrap, nsjail, Firejail), Landlock (a kernel feature, 5.13 and later, letting unprivileged processes restrict themselves, now with network and socket controls), and microVMs (Firecracker, gVisor, Kata, microsandbox). Agent products now wrap them: Anthropic's sandbox-runtime (bubblewrap on Linux, sandbox-exec on macOS plus a filtering proxy) is open source, and OpenAI's Codex CLI ships a Rust helper using bubblewrap and seccomp. The recurring problem is portability: Ubuntu 24.04's AppArmor restrictions on unprivileged user namespaces, Docker's default seccomp profile and nested containers break bubblewrap and so break the agents that rely on it. Network egress control through a proxy is the other hard part; it can be bypassed by anything that ignores proxy settings. None of this involves a model, and all of it runs in a few MB of RAM.

## What's still missing

No single portable open sandbox gives filesystem, network and syscall control on Linux, macOS and Windows with the same policy file; Ubuntu's AppArmor user-namespace restrictions and nested containers remain the main breakage.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Anthropic sandbox-runtime (srt)](#anthropic-sandbox-runtime-srt) | library | 50 MB | ≤16 GB | cpu, apple | Apache-2.0 | active |
| [bubblewrap (bwrap)](#bubblewrap-bwrap) | library | 10 MB | ≤16 GB | cpu | LGPL-2.0-or-later (GitHub reports NOASSERTION) | active |
| [Codex CLI Linux sandbox (codex-linux-sandbox)](#codex-cli-linux-sandbox-codex-linux-sandbox) | library | 50 MB | ≤16 GB | cpu | Apache-2.0 | active |
| [E2B (open-source sandbox infrastructure)](#e2b-open-source-sandbox-infrastructure) | tool-app | 1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Firecracker](#firecracker) | tool-app | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Firejail](#firejail) | tool-app | 50 MB | ≤16 GB | cpu | GPL-2.0 | active |
| [gVisor](#gvisor) | tool-app | 0.3 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Kata Containers, Lima and Apple Containerization](#kata-containers-lima-and-apple-containerization) | tool-app | 1 GB | ≤16 GB | cpu, apple | Apache-2.0 | active |
| [Landlock (Linux security module)](#landlock-linux-security-module) | classical-method | <1 MB | ≤16 GB | cpu | GPL-2.0 (kernel) | active |
| [landrun](#landrun) | tool-app | 20 MB | ≤16 GB | cpu | MIT | active |
| [microsandbox](#microsandbox) | tool-app | 0.5 GB | ≤16 GB | cpu, apple | Apache-2.0 | active |
| [nsjail](#nsjail) | tool-app | 50 MB | ≤16 GB | cpu | Apache-2.0 | active |

## Entries

### Anthropic sandbox-runtime (srt)

**library** · by Anthropic · needs about 50 MB of memory (estimate) · runs on cpu, apple · licence: Apache-2.0 · released 2025-10 · active

- **What it does:** Open-source CLI and library enforcing filesystem and network restrictions on arbitrary processes without a container, using bubblewrap on Linux and sandbox-exec on macOS plus a domain-filtering proxy; built for Claude Code and usable for any agent or MCP server.
- **Good at:** Secure-by-default allowlists; network domain filtering; library API.
- **Weak at:** Labelled a beta research preview; fails on Ubuntu 24.04 setups with the stock bwrap AppArmor profile and in unprivileged Docker.
- **What people say:** Open issues show Ubuntu 24.04 with AppArmor user-namespace restrictions stopping every sandboxed command, confirmed by several users, and TLS-terminating proxy edge cases.
- **Links:** [Repo](https://github.com/anthropics/sandbox-runtime)
- **Discussion:** [1](https://github.com/anthropics/sandbox-runtime/issues/429)
- **Popularity:** 7,382 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “A lightweight sandboxing tool for enforcing filesystem and network restrictions on arbitrary processes at the OS level, without requiring a container.” [source](https://github.com/anthropics/sandbox-runtime)
- **When to use it, from the project's page** (picked by a model, not rewritten): “A key use case is sandboxing Model Context Protocol (MCP) servers to restrict their capabilities.” [source](https://github.com/anthropics/sandbox-runtime)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50199647) · [2](https://news.ycombinator.com/item?id=49240329) · [3](https://news.ycombinator.com/item?id=49180558) · [4](https://github.com/anthropics/sandbox-runtime/issues/139) · [5](https://github.com/anthropics/sandbox-runtime/issues/85) · [6](https://github.com/anthropics/sandbox-runtime/issues/160)

### bubblewrap (bwrap)

**library** · by containers (Flatpak project) · needs about 10 MB of memory (estimate) · runs on cpu · licence: LGPL-2.0-or-later (GitHub reports NOASSERTION) · released 2016-02 · active

- **What it does:** Low-level unprivileged sandbox tool using namespaces; the engine behind Flatpak and now behind several agent sandboxes.
- **Good at:** Tiny, battle-tested, no root daemon; easy to script.
- **Weak at:** Needs unprivileged user namespaces; blocked by Ubuntu 24.04 AppArmor defaults and by Docker's default seccomp.
- **What people say:** A long-running issue titled 'bubblewrap inside unprivileged docker' collects the fixes (AppArmor and seccomp unconfined; Podman is more permissive) and reports failures inside Kubernetes pods.
- **Links:** [Repo](https://github.com/containers/bubblewrap)
- **Discussion:** [1](https://github.com/containers/bubblewrap/issues/505)
- **Popularity:** 9,715 GitHub stars
- **Discussions that name it:** [1](https://github.com/containers/bubblewrap/pull/101) · [2](https://github.com/containers/bubblewrap/pull/547) · [3](https://github.com/containers/bubblewrap/pull/586) · [4](https://github.com/containers/bubblewrap/pull/25) · [5](https://github.com/containers/bubblewrap/pull/572)

### Codex CLI Linux sandbox (codex-linux-sandbox)

**library** · by OpenAI · needs about 50 MB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2025-04 · active

- **What it does:** Rust helper bundled with Codex CLI that uses distro bubblewrap for filesystem and namespace isolation and seccomp filters for syscalls, with optional transparent TCP proxying.
- **Good at:** A well-documented reference implementation of agent sandboxing in a shipping tool.
- **Weak at:** Needs bwrap on PATH, user and network namespaces and /dev/net/tun for some modes.
- **What people say:** One reviewer criticized the Linux sandbox for spawning bubblewrap as a subprocess, arguing that unshare gives the same isolation without that dependency. Another noted that Codex uses seccomp and Landlock on Linux, with native sandboxing on other platforms.
- **Links:** [Repo](https://github.com/openai/codex)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47605108) · [2](https://news.ycombinator.com/item?id=46604141)
- **Popularity:** 137,152 GitHub stars · licence on record: Apache-2.0

### E2B (open-source sandbox infrastructure)

**tool-app** · by E2B · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2023-03 · active

- **What it does:** Open-source secure environments for agents (Firecracker-based) with SDKs; hosted service plus self-host option.
- **Good at:** Ready-made SDK for code interpreter style tools.
- **Weak at:** Self-hosting is non-trivial.
- **What people say:** Compared with a self-hosted option that runs sandboxes inside your own Kubernetes cluster, E2B is a hosted service. The comparison is made by a vendor of the self-hosted option.
- **Links:** [Repo](https://github.com/e2b-dev/E2B)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50655505)
- **Popularity:** 15,110 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “E2B is an open-source infrastructure that allows you to run AI-generated code in secure isolated sandboxes in the cloud.” [source](https://github.com/e2b-dev/E2B)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50696985)

### Firecracker

**tool-app** · by Amazon Web Services · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2017-10 · active

- **What it does:** Minimal KVM-based microVM monitor that boots in well under a second, used for serverless and agent code sandboxes.
- **Good at:** Hardware-level isolation with small overhead.
- **Weak at:** Needs KVM; guest image management.
- **What people say:** Users ask how Firecracker differs from gVisor and Ignite, and how to build a custom kernel and ext4 root filesystem for a microVM. One question asks whether Firecracker can replace Docker in GitLab CI.
- **Links:** [Repo](https://github.com/firecracker-microvm/firecracker)
- **Discussion:** [1](https://stackoverflow.com/questions/56996602) · [2](https://stackoverflow.com/questions/53938944) · [3](https://stackoverflow.com/questions/59549662)
- **Popularity:** 38,328 GitHub stars · licence on record: Apache-2.0

### Firejail

**tool-app** · by netblue30 · needs about 50 MB of memory (estimate) · runs on cpu · licence: GPL-2.0 · released 2015-08 · active

- **What it does:** SUID sandbox using namespaces and seccomp-bpf with a large library of per-application profiles.
- **Good at:** Ready-made profiles for browsers and desktop apps; mature.
- **Weak at:** SUID root helper widens the attack surface; open issues about X11 and Wayland isolation limits and many profile exceptions.
- **What people say:** Long-time users restrict individual applications with it using namespaces and seccomp, recommending it as a lighter, finer-grained alternative to containers. A profile-request issue tracks which applications still lack profiles.
- **Links:** [Repo](https://github.com/netblue30/firejail)
- **Discussion:** [1](https://news.ycombinator.com/item?id=8232301) · [2](https://news.ycombinator.com/item?id=8353449) · [3](https://github.com/netblue30/firejail/issues/1139)
- **Popularity:** 7,761 GitHub stars · licence on record: GPL-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=8430161) · [2](https://news.ycombinator.com/item?id=9015531)

### gVisor

**tool-app** · by Google · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2018-04 · active

- **What it does:** Application kernel written in Go that intercepts system calls so containers do not talk to the host kernel directly.
- **Good at:** Strong isolation without full VMs.
- **Weak at:** Syscall overhead and some incompatibilities.
- **What people say:** One commenter ran gVisor in KVM mode for integration tests on on-premise infrastructure, citing cost. Another warned that gVisor and Firecracker still need a network engineer or SRE to configure safely.
- **Links:** [Repo](https://github.com/gvisor/gvisor)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50558865) · [2](https://news.ycombinator.com/item?id=50651801)
- **Popularity:** 20,199 GitHub stars · licence on record: Apache-2.0

### Kata Containers, Lima and Apple Containerization

**tool-app** · by OpenInfra; Lima project; Apple · needs about 1 GB of memory (estimate) · runs on cpu, apple · licence: Apache-2.0 · released 2017-2025 · active

- **What it does:** Lightweight-VM approaches for containers: Kata on Linux, Lima for Linux VMs on macOS and Apple's Containerization package for per-container VMs on Apple silicon.
- **Good at:** VM-level boundary with container workflows.
- **Weak at:** Heavier than namespaces; platform specific.
- **Research note (no link, unverified):** Used when a shared-kernel container is not trusted enough.
- **Links:** [Repo](https://github.com/kata-containers/kata-containers)
- **Popularity:** 9,265 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/kata-containers/kata-containers/pull/3306) · [2](https://github.com/kata-containers/kata-containers/pull/5441) · [3](https://github.com/kata-containers/kata-containers/pull/8484) · [4](https://github.com/kata-containers/kata-containers/pull/10559) · [5](https://github.com/kata-containers/kata-containers/pull/3462)

### Landlock (Linux security module)

**classical-method** · by Linux kernel community (Landlock LSM) · needs about <1 MB of memory (estimate) · runs on cpu · licence: GPL-2.0 (kernel) · released 2021 · active

- **What it does:** Kernel feature (5.13 and later) that lets an unprivileged process restrict its own filesystem access, later network (TCP bind and connect), IPC scoping and UNIX-socket access.
- **Good at:** No root or helper binary; irreversible once applied; works for any child process.
- **Weak at:** ABI features depend on kernel version; policies are path-based, so you must enumerate what to allow.
- **What people say:** Landlock's filesystem rules do not cover connect() on named UNIX sockets, and a feature request asks for path-based control there.
- **Links:** [Repo](https://github.com/landlock-lsm/linux) · [Home](https://github.com/landlock-lsm/go-landlock)
- **Discussion:** [1](https://github.com/landlock-lsm/linux/issues/36)
- **Popularity:** 48 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/landlock-lsm/linux/issues/28)

### landrun

**tool-app** · by Zouuup · needs about 20 MB of memory (estimate) · runs on cpu · licence: MIT · released 2025-03 · active

- **What it does:** Command-line wrapper that runs any Linux process under Landlock with read, write and execute paths and TCP restrictions, described as 'firejail but kernel-native'.
- **Good at:** Single static binary; no root; follows new Landlock ABIs (up to v11 in the README).
- **Weak at:** Needs a modern kernel (5.13 minimum, 6.7 for network rules); the author warns about untrusted prebuilt binaries.
- **What people say:** A team building agent sandboxes said it uses chroot on Linux for now and is prototyping landrun's Landlock approach. A user asked for named profiles because the flag list gets unwieldy for fine-grained sandboxes.
- **Links:** [Repo](https://github.com/Zouuup/landrun)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48902221) · [2](https://github.com/Zouuup/landrun/issues/24)
- **Popularity:** 2,360 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “A lightweight, secure sandbox for running Linux processes using Landlock.” “Linux Landlock is a kernel-native security module that lets unprivileged processes sandbox themselves.” “Landrun is designed to make it practical to sandbox any command with fine-grained filesystem and network access controls.” [source](https://github.com/Zouuup/landrun)
- **Discussions that name it:** [1](https://github.com/Zouuup/landrun/issues/9) · [2](https://github.com/Zouuup/landrun/issues/7)

### microsandbox

**tool-app** · by Superrad · needs about 0.5 GB of memory (estimate) · runs on cpu, apple · licence: Apache-2.0 · released 2024-10 · active

- **What it does:** Local-first, programmable microVM runtime and library aimed at untrusted AI-agent workloads.
- **Good at:** Local microVMs with an SDK; fast start.
- **Weak at:** Young and fast-moving.
- **What people say:** Recommended as a local-first way to sandbox agents without a Docker login, and described as much lighter and more elastic than alternatives. It supports fine-grained network policy, and a recent change adds gitignore-style hide_path rules for bind mounts.
- **Links:** [Repo](https://github.com/superradcompany/microsandbox)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50529563) · [2](https://news.ycombinator.com/item?id=50528859) · [3](https://news.ycombinator.com/item?id=50209673) · [4](https://news.ycombinator.com/item?id=50020641) · [5](https://github.com/superradcompany/microsandbox/pull/1448)
- **Popularity:** 9,303 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Microsandbox runs untrusted workloads inside fast, local microVMs: AI agents, user code, plugins, CI jobs, dev environments, scrapers, and automation.” “Hardware Isolation: Hardware-level isolation with tiny virtual machines.” [source](https://github.com/superradcompany/microsandbox)

### nsjail

**tool-app** · by Google · needs about 50 MB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2015-05 · active

- **What it does:** Process isolation using namespaces, cgroups, rlimits and seccomp-bpf with the Kafel policy language; popular for CTF and code-execution services.
- **Good at:** Resource limits and syscall policy in one tool.
- **Weak at:** Configuration is more complex than bubblewrap.
- **What people say:** Practitioners use nsjail to isolate untrusted processes, such as a WeeChat client on a Raspberry Pi. One team said it could not get its software to run under nsjail and dropped sandboxing. A cgroup v2 setup problem is open, and it is recommended alongside gVisor for container isolation.
- **Links:** [Repo](https://github.com/google/nsjail)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45272571) · [2](https://news.ycombinator.com/item?id=46609515) · [3](https://github.com/google/nsjail/issues/196) · [4](https://news.ycombinator.com/item?id=48206594)
- **Popularity:** 4,222 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Linux process isolation tool using namespaces, resource limits, and seccomp-bpf syscall filters.” [source](https://github.com/google/nsjail)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9804860) · [2](https://news.ycombinator.com/item?id=47192131)

## Where to watch

- github.com/anthropics/sandbox-runtime issues
- github.com/containers/bubblewrap
- landlock.io and the Landlock mailing list
- openai/codex linux-sandbox crate
- r/LocalLLaMA and r/linux for agent sandbox write-ups
