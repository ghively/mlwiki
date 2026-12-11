# Pre-run checklist for an agent evaluation

Work through this list before the first trial, and again before any result is reported.

## Task suite and environment

- [ ] Each task has a request, a starting state, allowed tools, success criteria and resource limits.
- [ ] Success is checked on the final state wherever a state check is possible.
- [ ] The suite includes tasks where the right behaviour is to ask, refuse or do nothing.
- [ ] Each task has a reference solution that was run and passed.
- [ ] Each trial starts from a fresh file system, database, cache and agent memory.
- [ ] The sandbox blocks a request to a host outside the allow-list, and this was tested.
- [ ] No real credentials or live accounts are reachable from the sandbox.

## Graders and configuration

- [ ] Deterministic graders decide every check they can decide.
- [ ] Any model judge was calibrated on human labels, and the agent does not grade its own runs.
- [ ] Model, quantisation, context length, chat template and sampling settings are recorded before the first trial.
- [ ] A hash of the exact tool schema sent to the model is recorded, with the prompts and harness version.

## Trajectory, budgets and safety

- [ ] Forbidden-call, required-order, argument-validity, loop, error-recovery and step rules are each named.
- [ ] Budgets for calls, tokens, time and cost are fixed before the run, and runs that stop at a limit are counted.
- [ ] Injected instructions are placed in every channel the agent reads, with benign look-alikes included.

## Trials and reporting

- [ ] Each task was run several times, and the k used for the reliability figure is stated.
- [ ] Step and tool-call distributions are reported, not only means.
- [ ] Every failing trace was read, and a sample of passing traces was read.
- [ ] Results are laid out as in the present-findings skill, with intervals.
- [ ] The report states what was not checked: live services, other models and untested channels.
