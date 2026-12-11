---
name: troubleshoot-systems-and-logs
description: Troubleshoot a slow, crashing or misbehaving computer or service in a fixed order: write down the symptom and what changed, check each resource with the USE method, read logs, profile busy processes, check the network, test hardware, then change one thing at a time and confirm the fix. Use when a machine or service is slow, out of memory or disk, crashing, freezing, overheating or losing its network.
license: CC-BY-4.0
---

# Troubleshoot a slow, crashing or misbehaving computer or service

The goal is a confirmed cause and a fix that removes the symptom under the same load that caused it. Most problems
follow a change, so the first work is the timeline, not the tools. Work through the steps in order. Each step narrows
the search, and evidence is collected before any restart or change. For the step-by-step stack with live tool picks for
a specific symptom, use the `troubleshoot` tool. It returns the same steps as this skill, in the same order. For an
incident that has already reached users, [[skill:investigate-incident-root-cause]] widens the search across services.

## 1. Write down the symptom and what changed

- State the symptom in one sentence: what is slow, crashing or missing, and for which user or request.
- Record since when it happens, how often, and under what load. A problem that appears only during a backup window or
  after a login points at a schedule or a workload.
- List every change in the last few days: software updates, new packages, configuration edits, new workloads, a full
  disk, a new cable or device, a power or temperature event.
- Build a timeline and mark the first bad moment on it. Every later step is checked against this timeline.
- If the machine or service is managed, compare its configuration with the last known good state. A difference that
  started at the first bad moment is a strong lead. Drift tools are in [[category:Config drift detection]].

Done when: there is a timeline with the first bad moment on it.

## 2. Check every resource with the USE method

The USE method asks three questions of each resource: utilisation (how busy it is), saturation (how much work is
waiting for it) and errors (how many faults it reports). Check all three for every resource, including the ones that
look fine. Checking each resource the same way stops the search from following a hunch.

| Resource | Utilisation | Saturation | Errors |
|---|---|---|---|
| CPU | Share of time busy, per core | Run queue length, load average against core count | Thermal throttling and machine check events |
| Memory | Used against total, and page cache size | Swap-in and swap-out rates, reclaim activity | Out-of-memory kills in the kernel log |
| Disk | Busy time per device | Queue depth and wait time | Read and write errors, request timeouts |
| Network | Bytes per second against link speed | Dropped packets, retransmits, buffer overruns | Interface error and CRC counters |
| GPU | Share of time busy, memory in use | Queued work, memory pressure | Driver resets, ECC errors |

Per-resource counters come from [[category:System performance profiling and tracing (perf, bpftrace, BCC, py-spy, sysstat, strace)]].
A metrics stack keeps the readings over time, so the first bad moment can be compared with a normal hour:
[[category:Observability stacks for metrics, logs and traces (Prometheus, Grafana Loki, OpenTelemetry Collector, VictoriaMetrics, Jaeger)]].

Concrete checks:

- CPU: is the load average above the core count for a sustained period, or is one core pinned while the others idle?
- Memory: are swap-in and swap-out rates above zero during the slow period? Is available memory falling steadily?
- Disk: is wait time high while busy time is also high? Is free space low on any filesystem?
- Network: are retransmits or drops rising while throughput stays flat?
- GPU: is memory full while utilisation is low? That points at transfers or memory, not compute.

Done when: each resource has a reading for the slow period and for a normal period, so the two can be compared.

## 3. Find the busy process, then profile where its time goes

1. Sort processes by CPU, memory and disk activity for the slow period. Note the top three in each list.
2. Check whether the busiest process is the one the symptom points at. Often the cause is a neighbour that competes
   for the same resource.
3. Profile that process with a sampler. Use perf for native code and kernel time, py-spy for Python without changing the
   program, and strace for system calls that block, such as open, read, poll or lock waits. See
   [[entry:perf (perf_events)]], [[entry:py-spy]] and [[entry:strace]].
4. Sample for a short, fixed window under load, then read the hottest functions or the longest blocking calls. A long
   profile adds its own load, so keep the window short.
5. Reproduce the finding. The hot path should appear again when the same load returns.

Concrete checks: a stack that spends most samples in one function; system calls that wait on a lock or a disk; a process
that restarts or forks in a loop.

Done when: the hot path appears again under load.

## 4. Read the logs around the first bad moment

Errors often appear in the logs well before the symptom. Read the system journal and the application logs for the window
from a few minutes before the first bad moment to the end of the slow period.

1. Start with the kernel messages and the system journal. Look for out-of-memory kills, disk errors, filesystems
   remounted read-only, thermal warnings, link resets and driver faults.
2. Read the logs of the failing service, then of every service it depends on: databases, queues, name resolution,
   time sync and authentication. Reading only the failing service misses the cause.
3. Group the messages into templates, so the constant text is separate from the variable parts such as identifiers,
   addresses and durations. See [[category:Log template mining]] and [[entry:Drain3]].
4. Compare the templates with the period before the first bad moment. A new template, or one whose rate rises sharply,
   is a lead; a deployment often explains it, so check the change timeline first. Explain or dismiss each error
   template near the first bad moment, and write down which were dismissed and why.

For many machines or services, [[category:Log anomaly detection]] flags templates that are new, out of sequence or
bursting. Dashboards for the log and metric stores are in
[[category:Self-hosted dashboards and business intelligence (Grafana, Apache Superset, Evidence, Lightdash, Dash)]].

Done when: every error template near the first bad moment is explained or dismissed.

## 5. Check the network path

A slow service is often a slow dependency or a lossy link. Test from the affected machine and toward the dependency it calls.

1. Trace the path and read latency and loss at each hop with mtr. Loss at one hop that does not continue to the hops
   after it is usually a router that limits its own control traffic. Loss that continues to the final hop is real.
2. Measure throughput with iperf3 between two machines on the same path, in both directions, and compare it with the
   link speed.
3. Capture packets with tcpdump on the affected interface for a short window, then open the capture in Wireshark. Look
   for retransmissions, resets, zero-window events and long gaps between a request and its response.
4. Check what is listening on the ports the service uses, and whether the expected program is the one answering. Nmap
   answers that from the outside.
5. Repeat each test from a second machine on a different path. A fault seen from one machine only sits between that
   machine and the rest.

Tools and categories: [[category:Network troubleshooting and packet analysis (Wireshark, tcpdump, mtr, iperf3, Nmap)]].

Done when: the test is repeated from a second machine.

## 6. Rule out the hardware

Intermittent crashes with no software pattern are often hardware. Run these checks before replacing any software.

1. Disk health: read the self-test results and the error counters with smartmontools. Growing counts of reallocated or
   pending sectors mean the drive is failing even if it still works.
2. Memory: run a full memory test from boot media with Memtest86+. A single reported error is enough to act on.
   On machines with error-correcting memory, read the corrected-error counts from the system.
3. Temperatures and fans: read sensor values with lm-sensors while the machine is idle and again under load. A
   temperature that reaches its limit and then drops points at cooling or throttling.
4. Stability under load: apply a controlled load with stress-ng for a fixed time and watch for errors, resets or
   throttling. Measure the disk with fio when the disk is the suspect.
5. Power: note whether failures follow power events, long uptime or a dock. A weak power supply or cable can mimic a software fault.

Stress tests can damage data or hardware. Back up first and run them only on a machine that can be rebooted.

Categories and tools: [[category:Hardware and storage diagnostics (smartmontools, Memtest86+, lm-sensors, stress-ng, fio)]].

Done when: the hardware checks have run before any software is replaced.

## 7. Let a detector find the first signal that moved

If metrics are collected, a detector can point at what changed and when, across many signals at once.

1. Run a metric anomaly detector over the resource readings from step 2, for the period before and after the first bad
   moment. See [[category:Metric anomaly detection]].
2. Run a change-point detector on the signals that shift level rather than spike once. A sustained step in memory use
   is a different event from a single outlier. See [[category:Change-point detection (ruptures, BOCPD)]].
3. Check that the first signal that moved agrees with the timeline from step 1. A signal that moved only after the
   symptom began is an effect, not the cause. Confirm any correlation with a profile, a log line or a reproduction.

Done when: the first signal that moved agrees with the timeline.

## 8. Optional: let an assistant gather evidence, read only

An AI assistant can collect and summarise logs and metrics quickly. It must not change the system. Give it read-only
access to logs, metrics and process lists, and no shell with write rights.

1. Limit the assistant to the evidence gathered in steps 2 to 7. Ask it to cite a log line or a metric for each claim.
2. Check every claim in its summary against the source. A claim without a source line is a guess.
3. Treat any suggested command as a proposal, and run it only after a person has read it. A shell-command risk
   classifier can flag the dangerous ones: [[category:Shell-command risk classification]]. Triage tools are in
   [[category:AI-assisted incident triage and root-cause analysis (HolmesGPT, PyRCA, DoWhy root-cause attribution)]].

Done when: every claim in the assistant's summary traces to a log line or a metric.

## 9. Change one thing, measure again, and record it

Changing several things at once leaves the cause unknown.

1. Write down the single change, the reason for it and the effect expected from it, before making it.
2. Apply the change to one machine or one instance first, if the service runs more than one.
3. Measure again under the same load that caused the symptom, using the same readings as steps 2 and 4.
4. If the symptom is gone, keep the change and record it. If not, revert it before trying the next change.
5. Restart a service only after the evidence is saved: logs, profiles and resource readings.

Record configuration changes with [[category:Config drift detection]].

Done when: the symptom is gone under the same load that caused it.

## 10. Write the report

The next person to see the symptom should start from the answer: the timeline, the evidence, the cause, the fix and
the alert that would catch the problem next time. Report generators are in [[category:Notebooks and reproducible report generation (Jupyter, Quarto, Papermill, nbconvert, Pandoc)]],
and timeline charts in [[category:Data visualisation and plotting libraries (Matplotlib, seaborn, Plotly, Vega-Altair, Bokeh, Apache ECharts)]].

Done when: someone else can follow the evidence to the cause.

## First steps for each symptom

Each row lists the steps to start with, in order: symptom, resources, process, logs, network, hardware, anomaly,
assist, fix and report are the sections above. Run the rest of the sequence afterwards.

| Symptom | First steps |
|---|---|
| slow | resources, process, network, logs |
| high CPU | resources, process |
| out of memory (high memory) | resources, process, logs |
| disk full | resources, logs |
| disk errors | hardware, logs |
| crash | logs, hardware, process |
| freeze | hardware, logs, resources |
| network (no network, flaky network) | network, logs |
| overheating | hardware, resources |
| GPU problem | resources, hardware, logs |
| service down | logs, anomaly, network, resources |
| after an update | symptom, logs, fix |

## Common mistakes

- Restarting the service before collecting evidence. A restart clears the state that shows the cause.
- Reading only the logs of the failing service and not those of the services it depends on.
- Profiling under light load, where the hot path does not appear.
- Treating a correlation in the metrics as the cause without a profile, a log line or a reproduction.
- Changing several settings at once, so no single change can be credited or blamed.
- Giving an AI assistant write access to a broken system.

## Related skills

- [[skill:investigate-incident-root-cause]] for the wider root-cause search across services.
- [[skill:anomaly-detection]] for choosing a baseline and threshold for the detectors in step 7.
- [[skill:explore-and-profile-data]] for profiling the readings collected in steps 2 and 4.
- [[skill:present-findings-and-reports]] for laying out the timeline and evidence in step 10.

A checklist for before and after the work is in [references/checklist.md](references/checklist.md).

Starting points: the USE method (utilisation, saturation, errors, described in section 2) and the
[SRE book monitoring chapter](https://sre.google/sre-book/monitoring-distributed-systems/).
