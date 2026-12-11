# Hardware and storage diagnostics (smartmontools, Memtest86+, lm-sensors, stress-ng, fio)

*Family: [Security & ops](README.md) · 6 entries · maturity: mature · researched 2026-12-11*

Tools that test or read the health of disks, memory, temperatures and system stability on one machine, so that a hardware fault can be told apart from a software fault. Some read the health data a device reports about itself, some run a test pattern on memory outside the operating system, and some apply a controlled load to see whether the system stays stable.

**Uses:** Checking a hard drive or SSD for warning signs with its own S.M.A.R.T. health data and scheduled self-tests; Testing system RAM for errors from a stand-alone boot image, outside the installed operating system; Reading CPU, board and fan temperatures and voltages on a Linux machine to look for overheating; Applying a controlled CPU, memory, filesystem or kernel load to see whether a system crashes or reports errors; Reproducing a specific storage workload to check how a disk or filesystem behaves under it; Managing and checking NVMe drives from the Linux command line

## State of play

The category groups tools that read or test the health of disks, memory, temperatures and system load on a single machine. Each tool answers a different question: smartmontools and nvme-cli read the drive's own health and management data, Memtest86+ tests memory outside the running system, lm-sensors reads temperature, fan and voltage values exposed by the kernel, and stress-ng and fio apply controlled load to the CPU, memory and storage. All six are open-source and run on ordinary Linux and x86 machines. Their official pages show recent activity, such as a Memtest86+ 9.10 release dated 2026-12-03 and stress-ng and nvme-cli tags in late 2026, while the first-release dates of most projects were not shown on the pages read.

## What's still missing

No single tool here tells a hardware fault from a software fault on its own. Diagnosis means reading several outputs together, such as S.M.A.R.T. data, memory test results, sensor readings and kernel logs. The pages reviewed did not describe an open combined dashboard that does this. Several first-release dates could not be confirmed from official pages, so those are marked unknown rather than estimated. Tools for other operating systems are not covered by these pages.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [fio](#fio) | tool-app | 0.1 GB | ≤16 GB | cpu | GPL-2.0 | maintained |
| [lm-sensors](#lm-sensors) | tool-app | 10 MB | ≤16 GB | cpu | GPL-2.0 and LGPL-2.1 (library under LGPL-2.1, the rest under GPL-2.0) | maintained |
| [Memtest86+](#memtest86) | tool-app | 50 MB | ≤16 GB | cpu | GPL-2.0 | active |
| [nvme-cli](#nvme-cli) | tool-app | 50 MB | ≤16 GB | cpu | GPL-2.0 | active |
| [smartmontools (smartctl)](#smartmontools-smartctl) | tool-app | 50 MB | ≤16 GB | cpu | GPL-2.0 | maintained |
| [stress-ng](#stress-ng) | tool-app | 0.1 GB | ≤16 GB | cpu | GPL-2.0 | active |

## Entries

### fio

**tool-app** · by fio project · not applicable params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: GPL-2.0 · released unknown · maintained

- **What it does:** A flexible I/O tester. It runs storage workloads defined in job files or on the command line, spawning threads or processes that issue the I/O pattern the user specifies, and is used for performance testing and for reproducing I/O bugs.
- **Good at:** Reproducing a specific storage workload, such as random reads from several threads, and reporting how a device or filesystem behaves under it.
- **Weak at:** Results depend on the job file and system settings. A workload run does not diagnose a failing disk on its own, and a write job pointed at the wrong device can destroy data.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/axboe/fio) · [Home](https://fio.readthedocs.io/en/latest/fio_doc.html)

### lm-sensors

**tool-app** · by lm-sensors project · not applicable params · needs about 10 MB of memory (estimate) · runs on cpu · licence: GPL-2.0 and LGPL-2.1 (library under LGPL-2.1, the rest under GPL-2.0) · released unknown · maintained

- **What it does:** A user-space toolkit for Linux hardware monitoring. It provides the sensors command for printing readings such as chip temperatures, fan speeds and voltages, sensors-detect to probe for supported chips, and the sensord logging daemon.
- **Good at:** Showing and logging the temperature, fan and voltage readings that the kernel hardware-monitoring drivers expose on a Linux machine.
- **Weak at:** It reports only the sensors that the installed kernel drivers support, so newer hardware may need a newer kernel. The package contains no chip-specific logic of its own.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/lm-sensors/lm-sensors) · [Home](https://github.com/lm-sensors/lm-sensors)

### Memtest86+

**tool-app** · by Memtest86+ project (memtest.org) · not applicable params · needs about 50 MB of memory (estimate) · runs on cpu · licence: GPL-2.0 · released unknown · active

- **What it does:** A free, open-source stand-alone memory tester that runs from its own boot image, outside the installed operating system, and loops its tests until stopped. The v9.10 release page lists SIMD-based pattern tests, a bus stress test aimed at DDR5 and server interfaces, an improved bit fade test, an optional Rowhammer test and SPD integrity checks.
- **Good at:** Testing system memory for errors without an operating system running, which keeps the operating system's own behaviour out of the result.
- **Weak at:** It has no interface to the running system, and the optional Rowhammer test must be enabled by hand. A memory error shows that memory misbehaved but does not by itself separate a memory fault from a power or CPU cause.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/memtest86plus/memtest86plus) · [Home](https://memtest.org/)

### nvme-cli

**tool-app** · by linux-nvme project · not applicable params · needs about 50 MB of memory (estimate) · runs on cpu · licence: GPL-2.0 · released unknown · active

- **What it does:** A command-line tool for managing NVMe storage devices. It works with local NVMe drives and NVMe-oF fabrics over TCP, RDMA and FC, supports vendor-specific plugins, and runs on top of the libnvme library.
- **Good at:** Managing NVMe drives and fabric connections from the Linux command line, and reaching vendor-specific features through plugins.
- **Weak at:** It covers NVMe devices only. Vendor plugins depend on the hardware vendor's support for that drive.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/linux-nvme/nvme-cli) · [Home](https://github.com/linux-nvme/nvme-cli)

### smartmontools (smartctl)

**tool-app** · by smartmontools project · not applicable params · needs about 50 MB of memory (estimate) · runs on cpu · licence: GPL-2.0 · released unknown · maintained

- **What it does:** A set of utility programs that read and control the S.M.A.R.T. health data built into most ATA and SCSI disks. The smartctl program reports and runs tests on one drive, and smartd runs scheduled tests and writes log messages or sends alert mails when a failure appears predictable.
- **Good at:** Reading a drive's own health attributes, error logs and self-test results, and scheduling regular checks so that a deteriorating disk is flagged early.
- **Weak at:** The official page describes support for ATA and SCSI disks. The results are only as informative as what each drive's firmware reports, and the tool does not test memory, CPU or power.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://sourceforge.net/projects/smartmontools/) · [Home](https://www.smartmontools.org/)

### stress-ng

**tool-app** · by stress-ng project · not applicable params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: GPL-2.0 · released unknown · active

- **What it does:** A tool that stress-tests a computer in selectable ways. Its repository page describes it as designed to exercise the physical subsystems of a computer and the operating system kernel interfaces, and lists over 390 stress tests covering CPU, virtual memory, file system and cache.
- **Good at:** Loading a machine in chosen ways to see whether it crashes, hangs or reports errors under sustained load, including kernel interface paths.
- **Weak at:** A failing run shows that something broke under load but not which component caused it, so it is best read together with kernel logs and sensor or drive health data.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/ColinIanKing/stress-ng) · [Home](https://github.com/ColinIanKing/stress-ng)

## Where to watch

- <https://www.smartmontools.org/>
- <https://memtest.org/>
- <https://fio.readthedocs.io/en/latest/fio_doc.html>
- <https://github.com/ColinIanKing/stress-ng>
- <https://github.com/linux-nvme/nvme-cli/releases>
- <https://github.com/lm-sensors/lm-sensors>
