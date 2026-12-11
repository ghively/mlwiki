# Done-when checklist: build a tool-using agent

## Task and tests

- [ ] The task is one sentence, with an example input and an output that a checker can verify.
- [ ] A suite of 20 to 50 tasks exists, with cases where the agent should act and cases where it should refuse, ask or stop.
- [ ] Each task has a deterministic check: a test, a schema or a comparison of the final state.

## Pattern

- [ ] The simplest pattern that passes the suite is chosen, and the rung below it was tested and failed.
- [ ] Steps that are known in advance are coded as a workflow, not left to the model.

## Model and tools

- [ ] The model was served with the runtime the machine will use, and its template and parser are recorded.
- [ ] One tool call was sent end to end to a fake tool, and the raw request and response were read.
- [ ] The context length is set explicitly and recorded.
- [ ] The active tool set is small, or a routing step hides the rest. Each tool name says what it does and when not to use it.
- [ ] Every tool argument is validated in code before the call runs.

## Loop and stops

- [ ] The loop is written by hand, and it logs every raw request and response.
- [ ] A step cap, a token budget and a wall-clock budget stop the loop.
- [ ] A repeated identical call, or a repeated error, stops the loop.
- [ ] The final answer is a structured object that code checks before it is returned.

## Actions and state

- [ ] Writes that spend money, send messages or delete data sit behind an approval gate at the tool boundary.
- [ ] Progress is saved after each successful step, and write tools are idempotent or take an idempotency key.
- [ ] A permission refusal stops the loop and goes to a person.

## Evaluation and delivery

- [ ] Each task was run several times, and the failing transcripts were read.
- [ ] Traces hold arguments, results and context size for each step, with private data redacted.
- [ ] The report gives the number of tasks and runs, what was not tested, and the licence and hardware of each component
      from its official page.
