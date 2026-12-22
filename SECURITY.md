# Security

## Reporting

Use GitHub's private vulnerability reporting on this repository.

## Threat model

An unattended agent reads text written by strangers and publishes to a public repository.

| Threat | Controls |
|---|---|
| Prompt injection via model cards, comments or web pages | Third-party text is fenced and declared untrusted; the model has no shell, file or repository tools; replies must match a JSON schema |
| Hostile output reaching pages | Only known fields accepted; sanitised in `agent/safety.py`, checked again by `tools/validate.py` (entry and category text, and the agent state before it is pushed), HTML escaped and links neutralised by the page builder |
| Invented or malicious links | Only links that were supplied to the model, or returned by its search, and are plain http(s); the agent cannot change the links of an entry that is already listed |
| A poisoned model card getting listed | Minimum popularity, model judgement, field checks, a cap on new entries per run |
| Compromised dependency | Hash-pinned packages, SHA-pinned actions, Dependabot; that job cannot write, and the writing job takes only data files from it |
| Key theft | The key is a repository secret given to one step; no pull-request or fork trigger |
| Runaway cost | Fixed budget; the daily run is capped at its share per day and at a tenth of the budget, the build-out only at what is left |

Tests for the injection paths are in `tests/`.

## Known residual risks

- The MCP server returns third-party descriptions to the calling agent. It sanitises them and says they are data, but cannot make that agent obey. Its dependencies are version-pinned, not hash-pinned.
- Plain, well-formed but **false or slanted text** passes every automated check on the daily summaries. Built-out guides are judged and spot-checked ([docs/fact-checking.md](docs/fact-checking.md)); the daily summaries are not yet.
- The gate checks that a link is a well-formed web address, not where it leads. A new entry's links are not opened by a person first.
- The research job holds the API key while running third-party packages; pinning reduces this but does not remove it.
- `main` is protected against force pushes and deletion only: it does not require pull requests, because the bot commits its state there.
- Content merged on green is not read by a human first.
