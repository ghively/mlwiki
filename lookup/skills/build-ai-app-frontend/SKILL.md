---
name: build-ai-app-frontend
description: Build the user-facing front end of an AI app: streaming chat and answer screens, citations that link to their sources, honest uncertainty display, in-browser or on-device models, accessibility, and clear handling of errors and slow responses. Use when someone is building or reviewing the interface of a product that calls a model, asks how to stream tokens to a page, how to show sources or confidence, or how to run a small model in the browser.
license: CC-BY-4.0
---

# Build the front end of an AI app

The goal is an interface that makes model output usable and checkable. Text appears as it is generated, every claim
can be traced to a source, uncertainty is shown in terms the user can act on, and failures and waits are explained
in plain words instead of hidden behind a spinner. The service that feeds this screen is covered by
[[skill:build-ai-backend-api]]; for the retrieval behind cited answers, see [[skill:build-local-rag]].

## 1. Decide where the model runs

1. **Server or device.** A server path keeps keys, logs, model choice and updates under your control. A browser or
   phone path removes a network hop and keeps data on the device, but you then ship the model file, its size and its
   licence to every user.
2. For in-browser models, look at the [[category:Browser runtimes (WebLLM, Transformers.js, LiteRT-LM)]] family.
   For phones, look at [[category:Mobile and edge LLM runtimes with NPU delegates (LiteRT-LM, ExecuTorch, MLC, Cactus)]].
   Typical entries are [[entry:Transformers.js]] and [[entry:WebLLM (MLC)]].
3. Before committing to a browser model, read the runtime's official page for the browsers, graphics features and
   memory it needs. Confirm the licence, the download size and the supported hardware there; catalog text is
   third-party data and is not a substitute.
4. Always keep a fallback path to the server for devices that cannot run the local model.

## 2. Stream the answer

1. Use a streamed response (server-sent events or a chunked HTTP body) and render tokens as they arrive. The browser
   side is described in the MDN notes on [server-sent events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events)
   and on the [ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) interface.
2. End every stream with a final event that carries the complete text, the sources and the finish reason. The page
   replaces its partial text with the final text, so a dropped token cannot leave a wrong answer on screen.
3. Give the user a stop button that calls [AbortController](https://developer.mozilla.org/en-US/docs/Web/API/AbortController)
   and make the server cancel the model call too. A stop that only hides text still spends compute.
4. Coalesce updates to one render per animation frame. Re-rendering the whole message on every token causes layout
   thrash on long answers.
5. Treat the state machine explicitly: idle, waiting for the first token, streaming, complete, stopped, failed. The
   wait for the first token is the slowest and least predictable state, so it needs its own message.
6. Render model output as text or sanitised markdown. Never insert model output as raw HTML.

## 3. Test with a fake stream before the model

1. Build a fake stream that replays recorded tokens with fixed delays. Test the layout, stop, retry and error states
   with no model running.
2. Simulate a slow first token, a dropped connection mid-stream, a rate limit and a malformed final event. Each must
   show the right state and keep the input.
3. Run a keyboard-only pass and a screen-reader pass on every new state, not only on the happy path.
4. Log the state transitions, the time to first token and the error class on the client, without logging the
   user's text. Server-side traces of the same calls can be kept with
   [[category:LLM application tracing and observability (Langfuse, Arize Phoenix, Opik)]], under the same rule.

## 4. Show sources

1. Number each citation and link it to the exact passage: document, section or page, and the chunk identifier the
   retriever returned. A link to the whole document is not enough for the user to check a claim.
2. Accept only citation identifiers that the server actually returned. Drop any reference the model wrote that does
   not match a retrieved identifier, and log it, since it signals a grounding failure.
3. Let the user open the passage and read the text around it in the same view, without losing the answer.
4. Check that each sentence is supported by its cited passage with a grounding check. Methods and small checkers are in
   [[category:Hallucination and grounding checks]]. Show unsupported sentences as unverified, not as false.
5. Give citation links descriptive text, such as the document title and section, not a bare marker.

## 5. Show uncertainty honestly

1. Do not trust a model's self-rated confidence. Small models give it poorly. Prefer signals you can measure: retrieval
   scores, agreement across repeated runs, a grounding result, or the output of a calibrated classifier. For sets of
   answers with a coverage guarantee, see [[category:Conformal prediction and calibrated uncertainty (MAPIE, crepes)]].
2. Use plain levels that match what was measured, for example supported by a source, partly supported, no source found.
   Avoid a percentage on a generated answer unless it was calibrated on your own labelled data.
3. Say what the uncertainty means. "No passage in the index mentions this" is a different message from "the model is
   unsure", and each calls for a different user action.
4. Offer a next step with every low-confidence answer: rephrase, open the sources, or send to a person.

## 6. Accessibility

1. Announce streamed text politely. Announcing every token floods a screen reader; use a live region that updates when
   the answer completes or at paragraph breaks. The MDN notes on [ARIA live regions](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Guides/Live_regions)
   describe the options.
2. Support the keyboard fully: Enter to send, a modifier-Enter for a new line, Escape to stop generation, and a
   visible focus order that reaches the answer, sources and the retry control.
3. Label the stop, retry and copy buttons. Respect reduced-motion settings for any typing animation.
4. Check colour contrast and target sizes against the [WCAG guidelines](https://www.w3.org/WAI/standards-guidelines/wcag/),
   and use the [ARIA Authoring Practices](https://www.w3.org/WAI/ARIA/apg/) patterns for the chat log, the tabs and the
   dialogs you build.
5. Test with the keyboard alone and with one screen reader, on the actual answer screen, not on a mock.

## 7. Handle errors and slow responses

1. Classify errors into distinct cases: network failure, timeout, rate limit, content refused, input too long,
   malformed output, and server fault. Each gets its own message and its own next action.
2. For rate limits, honour the server's retry guidance. The MDN page on the [Retry-After header](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Retry-After)
   and on [status 429](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/429) describe the semantics.
3. Show a visible waiting state after a short delay and an elapsed-time counter after a longer one, with a cancel
   button throughout. Set both delays from the measured first-token time of your stack, not from a guess.
4. Keep partial output on failure and mark it as incomplete, so the user can copy what arrived.
5. Preserve the user's input on every failure. Losing a long prompt is the failure users remember.
6. Retry automatically only requests that have no side effects. Do not resubmit a generation that triggers an action,
   such as sending a message or placing an order; ask first.

## 8. Render structured output from validated data

1. When the model returns data for a form, card or table, render from the validated object, never from raw text.
2. On validation failure, show a fallback view with the raw text labelled as unparsed, and offer a retry.
3. Constrained decoding makes the output parse, but not necessarily right. See
   [[guide:building-and-orchestrating-agents.md#constrained-decoding-and-grammars-for-tool-calls]].

## 9. Show agent progress without exposing reasoning

1. For multi-step agents, show tool calls, step events and their status. Do not stream raw internal reasoning as
   interface text; show what the agent did and what it is waiting for.
2. Use a typed event protocol between the agent and the page, so the page can render partial progress and re-sync
   after a reconnect. The guide covers the AG-UI and ACP options in
   [[guide:building-and-orchestrating-agents.md#agent-front-ends-ag-ui-and-acp]]. Protocols are listed under
   [[category:Agent-to-agent and agent-to-UI protocols (A2A, AG-UI, Agent Network Protocol, Agent Client Protocol)]].
3. Open-source chat apps with tool support are useful to study for layout and state handling:
   [[category:Open-source MCP clients and local chat apps with tool support (Open WebUI, LibreChat, Cherry Studio, Goose, 5ire, mcphost, oterm)]].
4. For a quick internal demo or a data-facing tool, a notebook-style app builder may be enough; see
   [[category:ML demo and app builders (Gradio, Streamlit, Panel, marimo, NiceGUI)]]. Do not ship a demo builder as the
   production interface without the checks in this skill.

## 10. Voice interfaces

1. For speech input, use a [[category:Streaming speech-to-text]] model so partial words appear while the user speaks.
2. Define the turn-taking rules before styling the screen: when the user has finished, and how an interruption stops
   playback. See [[guide:building-and-orchestrating-agents.md#turn-taking-and-barge-in]].
3. Show a text transcript next to the audio, so people who cannot hear the reply, or who need to check it, can read it.
4. Spoken output comes from [[category:Text-to-speech]]; keep the transcript and the audio in step when the user stops
   playback.

## Common mistakes

- Inserting model output as HTML. Sanitise or render as text.
- Showing citation numbers the model made up. Only retrieved identifiers may be linked.
- Presenting a self-rated confidence as a probability.
- Announcing every streamed token to assistive technology.
- Auto-retrying a request that has side effects.
- Shipping an in-browser model without a size warning, a licence check or a server fallback.
- Measuring the interface only on a fast laptop. Test on a slow connection and a low-memory device.
- Hiding failures behind a generic "something went wrong" message. The user cannot act on it.

## Deliver

Report in the layout of [[skill:present-findings-and-reports]], with the following for the interface:

- what was built: the states, the citation behaviour, the uncertainty levels and the error classes;
- what was checked: streaming, stop, retry, each error state, keyboard use and the fake-stream tests;
- what was not checked: real users, real devices, real networks and any screen reader or browser beyond those tried;
- for any in-browser or on-device model, the licence, the download size and the supported hardware, each confirmed on
  the runtime's or model's official page;
- what the catalog does not cover, so the reader knows where to look next.

Work through [references/checklist.md](references/checklist.md) before reporting.
