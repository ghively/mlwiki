# Troubleshooting checklist

Use this before the first measurement and again before closing the case.

## Before changing anything

- [ ] The symptom is written in one sentence, with what is affected and for which users or requests.
- [ ] The start time, frequency and load under which it happens are recorded.
- [ ] Every change in the last few days is listed, including updates and configuration edits.
- [ ] A timeline exists, with the first bad moment marked on it.
- [ ] Evidence is saved: logs, resource readings and any profile, before any restart.

## Evidence gathering

- [ ] CPU, memory, disk, network and GPU were each checked for utilisation, saturation and errors.
- [ ] Each resource has a reading for the slow period and for a normal period.
- [ ] The busiest processes were identified and profiled for a short window under load.
- [ ] Logs were read for the failing service and for the services it depends on.
- [ ] Every error template near the first bad moment is explained or dismissed.
- [ ] The network path, latency, loss and throughput were tested, and the test was repeated from a second machine.
- [ ] Hardware checks were run: disk health, memory test, temperatures, and stability under a controlled load.

## Before the fix

- [ ] The cause is supported by at least two sources: a profile, a log line, a measurement or a reproduction.
- [ ] Any correlation seen in metrics is marked as a lead until it is confirmed.
- [ ] One change is chosen, with its reason and expected effect written down.
- [ ] A backup or a rollback path exists for the change.

## After the fix

- [ ] The change was applied to one machine or instance first, if the service runs more than one.
- [ ] The symptom is gone under the same load that caused it.
- [ ] The change is recorded, and any change that did not help was reverted.
- [ ] The report gives the timeline, the evidence, the cause, the fix and the alert that would catch it next time.
