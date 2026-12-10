# Config drift detection

*Family: [Security & ops](README.md) · 15 entries · maturity: mature · researched 2026-12-02*

Detects when a system, cluster or cloud account no longer matches its declared or baseline configuration.

**Uses:** Terraform and OpenTofu drift checks in CI; GitOps out-of-sync detection in Kubernetes; file integrity monitoring on servers; compliance baselines such as CIS profiles

## State of play

Config drift is solved with deterministic comparison, not learned models: terraform or tofu plan against live state, GitOps controllers like Argo CD and Flux that continuously reconcile, agent-based convergence from Puppet, OpenVox and Salt, and file-integrity tools like AIDE and Wazuh. Snyk's driftctl, the best-known open tool for cloud resources not in Terraform, is now in maintenance mode, leaving smaller newcomers (driftd, DriftHound). The most-voiced practitioner pain is noise: controllers that legitimately mutate resources produce permanent out-of-sync alerts, which is why Argo CD users keep asking for per-resource ignore-differences. Machine learning shows up only in neighbouring problems (anomaly detection on logs, data and model drift libraries), so ML for configuration drift is a real gap.

## What's still missing

No open learned model for configuration drift (for example ranking which changes are risky); the neural options are for adjacent problems such as log anomalies. driftctl is in maintenance mode, leaving no mature open tool for cloud resources outside IaC.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AIDE](#aide) | classical-method | 0.1 GB | ≤16 GB | cpu | GPL-2.0 | maintained |
| [Ansible check mode](#ansible-check-mode) | tool-app | 0.3 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [Argo CD](#argo-cd) | tool-app | 1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [driftd](#driftd) | tool-app | 0.3 GB | ≤16 GB | cpu | MIT | active |
| [DriftHound](#drifthound) | tool-app | 0.5 GB | ≤16 GB | cpu | AGPL-3.0 | active |
| [dyff](#dyff) | library | 50 MB | ≤16 GB | cpu | MIT | active |
| [Flux](#flux) | tool-app | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Goss](#goss) | tool-app | 50 MB | ≤16 GB | cpu | Apache-2.0 | active |
| [OpenSCAP and Lynis](#openscap-and-lynis) | tool-app | 0.2 GB | ≤16 GB | cpu | OpenSCAP LGPL-2.1; Lynis GPL-3.0 | active |
| [OpenTofu (plan and refresh-only)](#opentofu-plan-and-refresh-only) | classical-method | 0.2 GB | ≤16 GB | cpu, apple | MPL-2.0 | active |
| [osquery](#osquery) | tool-app | 0.2 GB | ≤16 GB | cpu | Apache-2.0 or GPL-2.0 (GitHub shows no single SPDX id) | active |
| [Puppet, OpenVox and Salt](#puppet-openvox-and-salt) | tool-app | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Wazuh FIM and SCA](#wazuh-fim-and-sca) | tool-app | 0.2 GB | ≤16 GB | cpu | GPL-2.0 per the project (GitHub licence field shows NOASSERTION) | active |
| [driftctl](#driftctl) | tool-app | 0.2 GB | ≤16 GB | cpu | Apache-2.0 | stale |
| [Tripwire Open Source](#tripwire-open-source) | classical-method | 0.1 GB | ≤16 GB | cpu | GPL-2.0 | stale |

## Entries

### AIDE

**classical-method** · by community · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: GPL-2.0 · released 2019-01 (GitHub; project is older) · maintained

- **What it does:** Advanced Intrusion Detection Environment builds a database of file hashes and attributes and reports differences on later checks.
- **Good at:** Simple, trusted file integrity baseline.
- **Weak at:** Remote database over http has caused segfaults in some user reports.
- **What people say:** A user found aide --check segfaulting with an http database_in unless an IP address replaced the hostname; the maintainer could not reproduce it.
- **Links:** [Repo](https://github.com/aide/aide)
- **Discussion:** [1](https://github.com/aide/aide/issues/229)
- **Popularity:** 774 GitHub stars · licence on record: GPL-2.0
- **Discussions that name it:** [1](https://github.com/aide/aide/issues/182) · [2](https://github.com/aide/aide/issues/124)

### Ansible check mode

**tool-app** · by Red Hat and community · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2012-03 · active

- **What it does:** Running playbooks with --check --diff reports what would change on a host without changing it, a common agentless drift check.
- **Good at:** No agent; reuses existing playbooks.
- **Weak at:** Not all modules support check mode accurately.
- **Links:** [Repo](https://github.com/ansible/ansible)
- **Popularity:** 71,733 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=14456352) · [2](https://news.ycombinator.com/item?id=5985645) · [3](https://news.ycombinator.com/item?id=23784117)

### Argo CD

**tool-app** · by Argo Project (CNCF) · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2018-02 · active

- **What it does:** GitOps controller that compares live Kubernetes objects with Git and marks applications Out of Sync, optionally self-healing.
- **Good at:** Continuous drift detection and auto-remediation for clusters.
- **Weak at:** Resources mutated by other controllers create permanent noise unless ignore-differences is configured.
- **What people say:** A long-running request asks for ignoreDifferences as a per-resource annotation instead of a growing list in the Application spec, with several users saying they need it for ConfigMaps updated by other apps.
- **Links:** [Repo](https://github.com/argoproj/argo-cd)
- **Discussion:** [1](https://github.com/argoproj/argo-cd/issues/12686)
- **Popularity:** 24,737 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Argo CD is a declarative GitOps continuous delivery tool for Kubernetes.” [source](https://github.com/argoproj/argo-cd)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50725669) · [2](https://news.ycombinator.com/item?id=50721041) · [3](https://github.com/argoproj/argo-cd/issues/2789) · [4](https://github.com/argoproj/argo-cd/pull/12508) · [5](https://github.com/argoproj/argo-cd/pull/10432) · [6](https://github.com/argoproj/argo-cd/pull/20074)

### driftd

**tool-app** · by driftdhq · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: MIT · released 2026-01 · active

- **What it does:** Read-only service that continuously runs terraform plan for Terraform and Terragrunt stacks and shows drift in a web UI and API.
- **Good at:** Lightweight visibility layer alongside Atlantis or CI.
- **Weak at:** Very small project.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/driftdhq/driftd)
- **Popularity:** 6 GitHub stars · licence on record: MIT

### DriftHound

**tool-app** · by drifthoundhq · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 · released 2025-11 · active

- **What it does:** Rails web app that receives Terraform drift reports via an authenticated API and tracks history with notifications.
- **Good at:** History and alerts on drift across projects.
- **Weak at:** Needs you to send reports from CI; AGPL.
- **Links:** [Repo](https://github.com/drifthoundhq/drifthound)
- **Popularity:** 77 GitHub stars · licence on record: AGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “DriftHound is a Rails WebApp that receives Terraform drift reports via API and provides visibility into infrastructure drift across your projects.” [source](https://github.com/drifthoundhq/drifthound)
- **When to use it, from the project's page** (picked by a model, not rewritten): “DriftHound provides a CLI to automate drift checks in CI/CD pipelines.” [source](https://github.com/drifthoundhq/drifthound)
- **Discussions that name it:** [1](https://github.com/drifthoundhq/drifthound/issues/164) · [2](https://github.com/drifthoundhq/drifthound/pull/167)

### dyff

**library** · by homeport · needs about 50 MB of memory (estimate) · runs on cpu · licence: MIT · released 2018-03 · active

- **What it does:** Semantic diff for YAML and JSON that understands list reordering, useful to compare Kubernetes manifests and configs.
- **Good at:** Readable config diffs that ignore irrelevant ordering.
- **Weak at:** A diff tool, not a monitor.
- **Links:** [Repo](https://github.com/homeport/dyff)
- **Popularity:** 1,911 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/homeport/dyff/issues/173) · [2](https://github.com/homeport/dyff/issues/264) · [3](https://github.com/homeport/dyff/issues/235) · [4](https://github.com/homeport/dyff/pull/233) · [5](https://github.com/homeport/dyff/pull/358)

### Flux

**tool-app** · by Flux (CNCF) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2020-04 · active

- **What it does:** GitOps toolkit that continually reconciles a cluster to Git and reverts drift.
- **Good at:** Lightweight controllers; strong reconciliation model.
- **Weak at:** Less UI than Argo CD.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/fluxcd/flux2)
- **Popularity:** 8,572 GitHub stars · licence on record: Apache-2.0

### Goss

**tool-app** · by community · needs about 50 MB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2015-10 · active

- **What it does:** YAML-defined server validation that checks files, ports, services and packages against expected state.
- **Good at:** Fast assertion-style checks that fit in CI and health checks.
- **Weak at:** You must write the expectations.
- **What people say:** One commenter in a 2018 thread sees no added value in Goss-style server tests, arguing that running Ansible to check for config drift does the same job.
- **Links:** [Repo](https://github.com/goss-org/goss)
- **Discussion:** [1](https://news.ycombinator.com/item?id=18050327)
- **Popularity:** 6,012 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Goss is a YAML based serverspec alternative tool for validating a server's configuration.” “It eases the process of writing tests by allowing the user to generate tests from the current system state.” [source](https://github.com/goss-org/goss)
- **Discussions that name it:** [1](https://github.com/goss-org/goss/issues/1049)

### OpenSCAP and Lynis

**tool-app** · by OpenSCAP; CISOfy · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: OpenSCAP LGPL-2.1; Lynis GPL-3.0 · released 2013-12 · active

- **What it does:** Audit hosts against security baselines (SCAP profiles, CIS-style checks) and report deviations.
- **Good at:** Standard compliance checks with reports.
- **Weak at:** Checks, not continuous state.
- **Links:** [Repo](https://github.com/CISOfy/lynis)
- **Popularity:** 16,868 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/CISOfy/lynis/issues/264) · [2](https://github.com/CISOfy/lynis/issues/1342) · [3](https://github.com/CISOfy/lynis/issues/1338) · [4](https://github.com/CISOfy/lynis/issues/1672) · [5](https://github.com/CISOfy/lynis/issues/198)

### OpenTofu (plan and refresh-only)

**classical-method** · by OpenTofu / Linux Foundation · needs about 0.2 GB of memory (estimate) · runs on cpu, apple · licence: MPL-2.0 · released 2023-08 · active

- **What it does:** Open fork of Terraform whose plan against refreshed state shows what changed outside code; CI jobs commonly run plan with a detailed exit code to detect drift.
- **Good at:** The standard way to detect drift for managed resources.
- **Weak at:** Only sees resources it manages; Terraform itself moved to a source-available licence.
- **Research note (no link, unverified):** Most drift tools in this space (driftd, DriftHound, terradrift) are wrappers around scheduled plans.
- **Links:** [Repo](https://github.com/opentofu/opentofu)
- **Popularity:** 31,068 GitHub stars · licence on record: MPL-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50739623) · [2](https://news.ycombinator.com/item?id=50739791)

### osquery

**tool-app** · by osquery (Linux Foundation) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 or GPL-2.0 (GitHub shows no single SPDX id) · released 2014-07 · active

- **What it does:** Exposes the operating system as SQL tables so scheduled queries return differential results showing what changed.
- **Good at:** Flexible host state history with a query language.
- **Weak at:** You write the queries and keep the baseline.
- **Links:** [Repo](https://github.com/osquery/osquery)
- **Popularity:** 23,821 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9755455) · [2](https://news.ycombinator.com/item?id=9753738) · [3](https://news.ycombinator.com/item?id=9514980)

### Puppet, OpenVox and Salt

**tool-app** · by Puppet / Vox Pupuli; Salt Project · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2010-09 · active

- **What it does:** Agent-based configuration management that converges hosts to declared state and can run in no-op or test mode to show drift; OpenVox is the open implementation of Puppet.
- **Good at:** Continuous convergence of fleets; report of changed resources.
- **Weak at:** Needs agents and a server; steep learning curve.
- **What people say:** Commenters describe Puppet as keeping hosts from drifting from their declared state, in contrast to Ansible, which runs only when invoked. One commenter argues that running Puppet or Ansible on a fixed loop is not always worthwhile and depends on how often a given environment changes.
- **Links:** [Repo](https://github.com/OpenVoxProject/openvox)
- **Discussion:** [1](https://news.ycombinator.com/item?id=21577218) · [2](https://news.ycombinator.com/item?id=18053464)
- **Popularity:** 218 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9448569) · [2](https://news.ycombinator.com/item?id=21391409) · [3](https://news.ycombinator.com/item?id=42789773)

### Wazuh FIM and SCA

**tool-app** · by Wazuh · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: GPL-2.0 per the project (GitHub licence field shows NOASSERTION) · released 2015-08 · active

- **What it does:** Agents watch files and registries for changes and score hosts against CIS-style policy checks; OSSEC is the older base.
- **Good at:** Drift detection integrated with alerting.
- **Weak at:** Server stack is heavy and can be noisy.
- **What people say:** Users report long-standing false positives such as rootcheck calling a normal diff binary trojaned.
- **Links:** [Repo](https://github.com/wazuh/wazuh)
- **Discussion:** [1](https://github.com/wazuh/wazuh/issues/19346)
- **Popularity:** 18,041 GitHub stars
- **When to use it, from the project's page** (picked by a model, not rewritten): “Wazuh monitors the file system, identifying changes in content, permissions, ownership, and attributes of files that you need to keep an eye on.” “Wazuh agents pull software inventory data and send this information to the server, where it is correlated with continuously updated CVE (Common Vulnerabilities and Exposure) databases, in order to identify well-known vulnerable software.” [source](https://github.com/wazuh/wazuh)

### driftctl

**tool-app** · by Snyk · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2020-09 · stale

- **What it does:** Go CLI that compares cloud resources (AWS, GitHub, Azure, GCP) with Terraform state to find unmanaged and drifted resources.
- **Good at:** Found cloud resources not covered by IaC, which plan cannot see.
- **Weak at:** Now in maintenance mode with no promised reviews; last release in December 2023; throttles on big AWS accounts.
- **What people say:** Users hit ThrottlingException on large accounts, and the maintainers pointed to non-deep mode and a driftignore file; the README now says to fork it for changes.
- **Links:** [Repo](https://github.com/snyk/driftctl)
- **Discussion:** [1](https://github.com/snyk/driftctl/issues/1344)
- **Popularity:** 2,660 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Measures infrastructure as code coverage, and tracks infrastructure drift.” “Spot discrepancies as they happen: driftctl is a free and open-source CLI that warns of infrastructure drifts and fills in the missing piece in your DevSecOps toolbox.” [source](https://github.com/snyk/driftctl)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=36560819) · [2](https://news.ycombinator.com/item?id=31962876) · [3](https://news.ycombinator.com/item?id=25263489) · [4](https://github.com/snyk/driftctl/pull/904) · [5](https://github.com/snyk/driftctl/pull/189)

### Tripwire Open Source

**classical-method** · by Tripwire · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: GPL-2.0 · released 2015-05 (GitHub) · stale

- **What it does:** The classic file integrity checker with signed policy and database.
- **Good at:** Historic reference design.
- **Weak at:** Last pushed in early 2024.
- **What people say:** Commenters note that Tripwire is packaged in most Linux distributions and suggest it for detecting changes to system files. One commenter observes that on an immutable system such as Fedora Silverblue it is less useful, because system files rarely change, and another says it does not guard against malicious third-party code loaded from a CDN.
- **Links:** [Repo](https://github.com/Tripwire/tripwire-open-source)
- **Discussion:** [1](https://news.ycombinator.com/item?id=34389726) · [2](https://news.ycombinator.com/item?id=18025309)
- **Popularity:** 943 GitHub stars · licence on record: GPL-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Open Source Tripwire ® is a security and data integrity tool for monitoring and alerting on file & directory changes.” “A Tripwire check compares the current filesystem state against a known baseline state, and alerts on any changes it detects.” “The baseline and check behavior are controlled by a policy file, which specifies which files or directories to monitor, and which attributes to monitor on them, such as hashes, file permissions, and ownership.” [source](https://github.com/Tripwire/tripwire-open-source)
- **Discussions that name it:** [1](https://github.com/Tripwire/tripwire-open-source/issues/48) · [2](https://github.com/Tripwire/tripwire-open-source/issues/11) · [3](https://github.com/Tripwire/tripwire-open-source/issues/42)

## Where to watch

- github.com/opentofu/opentofu
- github.com/argoproj/argo-cd issues
- github.com/wazuh/wazuh
- r/devops, r/kubernetes and r/Terraform
