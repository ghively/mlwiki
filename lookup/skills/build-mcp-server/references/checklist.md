# Done-when checklist: build an MCP server

## Form and primitives

- [ ] The problem needs live, authenticated access for clients the author does not control, so a server is justified.
- [ ] Each capability is a tool, a resource or a prompt, and every state-changing operation sits behind a tool.
- [ ] The SDK or framework is chosen, and its licence and status are confirmed on its official page.

## Tool contracts

- [ ] Names use a service prefix and a verb, and are unique within the server.
- [ ] Each description says when to use the tool, when not to, the ID formats and what it returns.
- [ ] Input schemas set additionalProperties to false, use enums for closed choices and have an example per parameter.
- [ ] Large results are paginated or truncated, and a concise and a detailed mode exist.

## Errors and annotations

- [ ] Protocol errors and tool execution errors are used for their own cases, and no error is returned as a success.
- [ ] Each error message names the fix: the format, the valid range or one valid example value.
- [ ] Annotations are documented as hints, and each handler checks access, validates input and rate-limits calls.

## Transport and security

- [ ] The transport fits the deployment: stdio for one local client, Streamable HTTP for remote clients.
- [ ] Remote servers check the audience of every token and never pass a client token to a downstream service.
- [ ] Secrets stay out of parameters, tool output and logs.
- [ ] Tool definitions are hashed, and a changed definition is reviewed again before use.
- [ ] Irreversible actions need explicit confirmation or a separate tool.

## Tests and models

- [ ] Protocol checks run in continuous integration under each protocol version the clients use.
- [ ] Tool logic has in-memory tests, and a few subprocess tests cover the stdio launch.
- [ ] A schema snapshot fails the build on unintended changes to names or parameters.
- [ ] A task suite of positive, negative and near-miss tasks runs on each supported model, with the model, quantization and context length recorded.

## Logs

- [ ] Stdio servers write logs to stderr only.
- [ ] Each tool call logs its name, request ID, duration, outcome class and result size, but not raw arguments.
