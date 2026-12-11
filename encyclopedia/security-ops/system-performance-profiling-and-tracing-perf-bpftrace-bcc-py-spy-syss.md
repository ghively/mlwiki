# System performance profiling and tracing (perf, bpftrace, BCC, py-spy, sysstat, strace)

*Family: [Security & ops](README.md) · 6 entries · maturity: mature · researched 2026-12-11*

Command-line tools that show where a computer or a program spends CPU time, memory, disk I/O and system calls. They sample or trace running processes, the kernel and the Python interpreter, and summarise the results as reports, flame graphs or live views. Used to troubleshoot slowness, stalls and hangs without changing the program being observed.

**Uses:** Finding which functions or kernel paths use most of the CPU in a slow program (perf record and report, flame graphs); Watching which system calls a hung process is blocked on (strace); Sampling a running Python process to see which lines are hot, without restarting it or editing its code (py-spy); Writing short tracing scripts that count or time kernel and user-space events on a live system (bpftrace, BCC); Recording CPU, memory, disk and network statistics over time to compare a slow period with a normal one (sysstat sar, iostat, mpstat, pidstat)

## State of play

The Linux tracing stack is built from long-standing parts: perf (perf_events) comes from the kernel tree, strace and sysstat have been packaged for many years, and the eBPF-based tools bpftrace and BCC use the in-kernel BPF virtual machine. Recent releases of sysstat and py-spy show continued maintenance, and bpftrace has a numbered release line that is still moving. The BCC project pages describe its tools as built on kernel features from the 4.x series onward. Together these tools cover kernel events, user-space code and Python-level stacks, so one ordinary machine can run them without extra hardware.

## What's still missing

Official pages for several of these tools did not state a first-release date or a latest-release date, so the timeline here is incomplete. The BCC project site is older in style than its code, and its tool documentation is spread across man pages and example files. Tracing from inside containers or on hardened kernels depends on privileges that the official pages describe only in general terms. None of these tools gives a single view across kernel and Python frames at once, so the user usually combines two of them.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [BCC (BPF Compiler Collection)](#bcc-bpf-compiler-collection) | library | 0.3 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [bpftrace](#bpftrace) | tool-app | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [perf (perf_events)](#perf-perf_events) | tool-app | 0.1 GB | ≤16 GB | cpu | GPL-2.0 WITH Linux-syscall-note | active |
| [py-spy](#py-spy) | tool-app | 50 MB | ≤16 GB | cpu | MIT | active |
| [strace](#strace) | tool-app | 50 MB | ≤16 GB | cpu | LGPL-2.1-or-later | maintained |
| [sysstat (sar, iostat, mpstat, pidstat)](#sysstat-sar-iostat-mpstat-pidstat) | tool-app | 50 MB | ≤16 GB | cpu | GPL-2.0 | active |

## Entries

### BCC (BPF Compiler Collection)

**library** · by IO Visor Project contributors · not applicable params · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released unknown · maintained

- **What it does:** Toolkit for writing BPF-based tracing programs, with Python and Lua front ends. It ships a set of ready-made performance tools with example files and man pages, and supports kprobes, uprobes, tracepoints and USDT probes.
- **Good at:** Ready-made tools for block I/O, TCP, file system and syscall tracing, plus a Python API for custom tools. No third-party kernel module is required.
- **Weak at:** It uses kernel features from the 4.x series onward, so older kernels are not a target. Many tools are shipped as separate scripts, so finding the right one takes some reading.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/iovisor/bcc) · [Home](https://iovisor.github.io/bcc/)

### bpftrace

**tool-app** · by bpftrace project contributors · not applicable params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released unknown · maintained

- **What it does:** High-level tracing language and command-line tool for Linux. Scripts are compiled to eBPF bytecode and attach to kernel dynamic tracing (kprobes), user-space dynamic tracing (uprobes) and tracepoints. The language is described as inspired by awk, C, DTrace and SystemTap.
- **Good at:** Quick one-line and short-script investigations of kernel or application behaviour, such as counting system calls or timing functions, without writing a kernel module.
- **Weak at:** Scripts go through an LLVM backend, so that toolchain must be present. The official site lists separate documentation for each release line, so examples written for one version may not match another.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/bpftrace/bpftrace) · [Home](https://bpftrace.org/)

### perf (perf_events)

**tool-app** · by Linux kernel developers (perf tool, shipped in the kernel source tree) · not applicable params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: GPL-2.0 WITH Linux-syscall-note · released unknown · active

- **What it does:** Linux command-line profiler built on the perf_events kernel interface. It can sample CPU performance counters and record tracepoints, kprobes and uprobes, then report results per process, per function and per source line. The wiki covers perf stat, record, report, annotate and top, with examples that produce flame graphs.
- **Good at:** Whole-system CPU profiling, including kernel code, and counting hardware events for a short run. It is installed with the kernel tooling on most Linux distributions.
- **Weak at:** Its output is raw samples and symbol tables, so reading flame graphs and annotated code takes practice. Available counters and features depend on the kernel and CPU, which the wiki describes only in general terms.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://perfwiki.github.io/main/)

### py-spy

**tool-app** · by py-spy project contributors · not applicable params · needs about 50 MB of memory (estimate) · runs on cpu · licence: MIT · released 2018-08 · active

- **What it does:** Sampling profiler for Python programs, written in Rust. It attaches to a running process by PID or launches a command, and has record, top and dump subcommands. Record can write flame graphs as SVG, speedscope profiles or raw data.
- **Good at:** Profiling a running Python process without restarting it or changing its code, and without running inside the profiled process. Useful for finding hot functions and for dumping the stacks of a hung process.
- **Weak at:** It samples Python-level stacks, so it does not show time spent inside native extensions or the kernel. It supports a range of CPython versions, and the PyPI page lists the exact ranges.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/benfred/py-spy) · [Home](https://pypi.org/project/py-spy/)

### strace

**tool-app** · by strace project contributors · not applicable params · needs about 50 MB of memory (estimate) · runs on cpu · licence: LGPL-2.1-or-later · released unknown · maintained

- **What it does:** Linux system call and signal tracer. It runs a command or attaches to a running process by PID and prints each system call with its arguments and return value, with options for timing, filtering and file output.
- **Good at:** Finding where a hung or failing program is blocked, such as a file open, a network call or a wait, and seeing which files it touches.
- **Weak at:** It shows the system call boundary only, not CPU use inside the program. Tracing a busy process adds overhead. The official site says development takes place on a mailing list and gives package sources rather than a release schedule.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/strace/strace) · [Home](https://strace.io/)

### sysstat (sar, iostat, mpstat, pidstat)

**tool-app** · by sysstat project maintainers · not applicable params · needs about 50 MB of memory (estimate) · runs on cpu · licence: GPL-2.0 · released unknown · active

- **What it does:** Collection of Linux performance monitoring tools. sar, sadf, mpstat, iostat, tapestat, pidstat and cifsiostat report CPU, memory, disk, network and per-process statistics, and sar keeps daily data files so past periods can be replayed.
- **Good at:** Recording system activity over days and comparing a slow period with a normal one. Low overhead and present on most Linux servers.
- **Weak at:** It shows counters and averages rather than call stacks, so it points to a resource but not to the code that uses it. Its official page lists the current release as 12.8.1 from November 2026.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/sysstat/sysstat) · [Home](https://sysstat.github.io/)

## Where to watch

- <https://perfwiki.github.io/main/>
- <https://bpftrace.org/>
- <https://iovisor.github.io/bcc/>
- <https://pypi.org/project/py-spy/>
- <https://sysstat.github.io/>
- <https://strace.io/>
