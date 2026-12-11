# Network troubleshooting and packet analysis (Wireshark, tcpdump, mtr, iperf3, Nmap)

*Family: [Security & ops](README.md) · 6 entries · maturity: mature · researched 2026-12-11*

Classic command-line and desktop tools for finding why a network is slow, dropping packets or taking an odd path. They capture and decode packets, trace the route packets take and show loss per hop, measure the throughput a link can carry, and check which ports are open on hosts you run or are authorised to test.

**Uses:** Capturing and decoding packets to see whether a slow or failing connection is a protocol, DNS, TLS or retransmission problem; Tracing the path to a host and watching loss and latency per hop over time with mtr; Measuring maximum TCP or UDP throughput between two machines with iperf3 to check a link or a path after a change; Checking which ports and services are reachable on your own systems with Nmap before or after a firewall change; Saving a short packet capture on a server with tcpdump and opening it later in Wireshark on a desktop

## State of play

These tools are long established and still released regularly. The official sites show tcpdump 4.99.7 dated September 2026, Nmap 7.993 dated October 2026, iperf3 3.22.1 dated November 2026, and a Wireshark 5.0.0 source package dated December 2026. Wireshark and tshark share one protocol decoder set, and tcpdump writes capture files that Wireshark can read. mtr is the least recently released of the five, with its latest source archive dated September 2025 on the official file listing. Together they cover capture, decoding, path tracing, throughput testing and port checks, which are the usual first steps in a network fault investigation.

## What's still missing

None of these tools diagnoses a fault on its own: each shows measurements that a person must interpret. mtr and iperf3 measure only from the machine they run on, and a throughput test needs a cooperating second host. Captures of encrypted traffic show metadata but not payloads, and the official pages do not describe automated root-cause analysis. Nmap's licence does not allow use and redistribution inside commercial products without a separate OEM agreement.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [iperf3](#iperf3) | tool-app | 50 MB | ≤16 GB | cpu | BSD-3-Clause | active |
| [mtr](#mtr) | tool-app | 50 MB | ≤16 GB | cpu | GPL (version not stated on the official page) | maintained |
| [Nmap](#nmap) | tool-app | 0.1 GB | ≤16 GB | cpu | Nmap Public Source License (NPSL) | active |
| [tcpdump](#tcpdump) | tool-app | 50 MB | ≤16 GB | cpu | BSD-3-Clause | active |
| [tshark](#tshark) | tool-app | 0.1 GB | ≤16 GB | cpu | GPL-2.0-only | active |
| [Wireshark](#wireshark) | tool-app | 0.3 GB | ≤16 GB | cpu | GPL-2.0-only | active |

## Entries

### iperf3

**tool-app** · by ESnet and Lawrence Berkeley National Laboratory · not applicable params · needs about 50 MB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released unknown · active

- **What it does:** Active measurement tool for the maximum achievable bandwidth on IP networks. It runs as a client and a server, reports measured throughput and, for UDP tests, loss and related parameters, and can output JSON.
- **Good at:** Measuring TCP and UDP throughput between two hosts, with tuning of test parameters and machine-readable output for scripts.
- **Weak at:** Both ends must run iperf3, and it is not backwards compatible with the original iperf. The official project lists Ubuntu Linux, FreeBSD and macOS as its only officially supported platforms.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/esnet/iperf) · [Home](https://software.es.net/iperf/)

### mtr

**tool-app** · by BitWizard B.V. · not applicable params · needs about 50 MB of memory (estimate) · runs on cpu · licence: GPL (version not stated on the official page) · released unknown · maintained

- **What it does:** Network diagnostic tool that combines the functions of traceroute and ping. It investigates the connection between the host it runs on and a target, then prints running statistics for each machine on the path.
- **Good at:** Showing loss and latency per hop over time, which helps locate where packets are being lost or slowed along a route.
- **Weak at:** Results describe the path from the machine it runs on. The official page notes that a public web front end for running it from several locations had gone offline by 2020.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/traviscross/mtr) · [Home](https://www.bitwizard.nl/mtr/)

### Nmap

**tool-app** · by Nmap Software LLC (The Nmap Project) · not applicable params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Nmap Public Source License (NPSL) · released unknown · active

- **What it does:** Free and open source utility for network discovery and security auditing. It finds hosts, checks which ports are open and identifies services and operating systems, and it has a scripting engine for further checks.
- **Good at:** Host discovery and port scanning using many techniques, with service and operating system detection on networks you administer.
- **Weak at:** The NPSL prohibits use and redistribution within commercial software or hardware products without an OEM licence. On Windows, the packet capture driver Npcap is a separate work with its own licence.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/nmap/) · [Home](https://nmap.org/)

### tcpdump

**tool-app** · by The Tcpdump Group · not applicable params · needs about 50 MB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released unknown · active

- **What it does:** Command-line tool that prints a description of packets on a network interface that match a Boolean filter expression. It can also save the packet data to a file for later analysis, and it is built on the libpcap capture library.
- **Good at:** Quick, lightweight capture and checks on a server, with saved files that other analysers can open later.
- **Weak at:** Filtering depends on writing a Boolean expression in the pcap filter syntax, and the decoded output is plain text.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://git.tcpdump.org/) · [Home](https://www.tcpdump.org/)

### tshark

**tool-app** · by Wireshark Foundation · not applicable params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: GPL-2.0-only · released unknown · active

- **What it does:** Command-line network protocol analyser from the Wireshark project. It captures packets from a live interface or reads a saved capture file and prints a decoded form of the packets, or writes them to a file.
- **Good at:** Printing decoded packets to standard output, which suits terminal sessions, scripts and remote machines without a desktop.
- **Weak at:** Output is text with no interactive graphical view, so large captures are narrowed with filters and summaries rather than explored visually.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://gitlab.com/wireshark/wireshark/) · [Home](https://www.wireshark.org/docs/man-pages/tshark.html)

### Wireshark

**tool-app** · by Wireshark Foundation · not applicable params · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: GPL-2.0-only · released unknown · active

- **What it does:** Graphical network protocol analyser. It captures packets from a live network or opens saved capture files, decodes them across hundreds of protocols and lets the user filter and follow traffic with display filters.
- **Good at:** Interactive inspection of decoded packets across a very wide set of protocols, with powerful display filters and support for many capture file formats.
- **Weak at:** It is a desktop application, so unattended capture on a machine without a graphical session is usually done with its command-line companion tshark.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://gitlab.com/wireshark/wireshark/) · [Home](https://www.wireshark.org/)

## Where to watch

- <https://www.wireshark.org/>
- <https://www.wireshark.org/docs/relnotes/>
- <https://www.tcpdump.org/>
- <https://www.bitwizard.nl/mtr/>
- <https://software.es.net/iperf/>
- <https://nmap.org/changelog.html>
