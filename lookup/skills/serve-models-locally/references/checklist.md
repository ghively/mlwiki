# Done-when checklist: serve a model locally

## Requirements and runtime

- [ ] The model, its file hash, its quantization and the runtime version are pinned.
- [ ] Latency, throughput, input and output lengths and the data sensitivity are written down.
- [ ] The server licence was checked alongside the model licence.

## Requests and limits

- [ ] Each endpoint the product uses was tested on a fixed set of prompts.
- [ ] A maximum output length and a maximum context length are set on every request.
- [ ] Inputs over the limit are rejected with a clear error, not truncated silently.

## Concurrency

- [ ] A load test ran at increasing concurrency, with realistic prompts and output lengths.
- [ ] The concurrency cap and queue length come from the load test, with the p95 latency recorded.
- [ ] Interactive and batch traffic use separate queues.
- [ ] Each request has a timeout, and disconnected clients release their slot.

## Health

- [ ] Liveness, readiness and a canary answer are each checked on a schedule.
- [ ] Readiness waits for the model to finish loading.
- [ ] Queue length, memory headroom and error rate are checked with the same schedule.

## Monitoring

- [ ] Each request logs model version, token counts, timings, status and the caller class, without raw content.
- [ ] Alerts fire on sustained change in error rate, p95 latency, queue wait, memory and output length.
- [ ] Each alert has a named owner and a written response.

## Access and rollout

- [ ] The runtime listens on localhost or a private network, behind a gateway with authentication and rate limits.
- [ ] Administration and model-management endpoints are not reachable by callers.
- [ ] A new model or runtime was evaluated on the same set as the old one before it took traffic.
- [ ] The previous model file and runtime are kept until a full traffic cycle has passed.
