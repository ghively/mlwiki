# Done-when checklist: build the front end of an AI app

## Where the model runs

- [ ] The server or device choice is written down, with the reason for it.
- [ ] Any in-browser or on-device model has its licence, download size and hardware confirmed on its official page.
- [ ] A server fallback exists for devices that cannot run the local model.

## Streaming and stopping

- [ ] Tokens render as they arrive, at most one render per animation frame.
- [ ] Every stream ends with a final event that carries the complete text, the sources and the finish reason.
- [ ] The stop control aborts the client request and cancels the model call on the server.
- [ ] Model output is rendered as text or sanitised markdown, never as raw HTML.

## States, waits and errors

- [ ] The states are idle, waiting for the first token, streaming, complete, stopped and failed.
- [ ] A waiting message appears after a short delay, with an elapsed-time counter after a longer one.
- [ ] Network failure, timeout, rate limit, content refused, input too long, malformed output and server fault each have their own message.
- [ ] Partial output is kept on failure and marked as incomplete, and the user input is preserved.
- [ ] Automatic retries apply only to requests without side effects.

## Sources and uncertainty

- [ ] Each citation links to the exact passage, and only retrieved identifiers are linked.
- [ ] Unsupported sentences are shown as unverified, not as false.
- [ ] Uncertainty levels are plain and match what was measured, with no unvalidated percentage.
- [ ] Each low-confidence answer offers a next step.

## Accessibility

- [ ] Streamed text is announced at completion or paragraph breaks, not per token.
- [ ] The keyboard reaches the answer, the sources and the retry control, and Escape stops generation. Buttons are labelled, and animation respects reduced motion.

## Tests

- [ ] A fake stream covers the layout, stop, retry and error states with no model running.
- [ ] A slow first token, a dropped connection, a rate limit and a malformed final event each show the right state.
- [ ] Keyboard-only and screen-reader passes were run on every new state.
