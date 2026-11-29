# Measurement protocol

This protocol distills the historical experiments. It is a checklist for designing a new measurement, not authorization to execute the old commands or load the old models.

## Freeze the comparison

Record the engine commit, executable hash, model package and revision, tokenizer/chat template, quantization, context, KV format, GPU/driver, CPU/thread count, RAM, storage, operating system, and active background work. Preserve the complete sent request, including defaults that the server applies. A model's marketing name is not enough to identify a configuration.

State the question before running: memory survival, latency, output determinism, content correctness, end-to-end completion, or cleanup. Name the acceptance and stopping conditions for that question. Do not replace them after seeing the result.

## Separate clocks

| Measurement | Boundary |
|---|---|
| Load | Start of a load request to the recorded ready state |
| Client first delta | Request start to the first nonempty content/reasoning delta; specify which |
| Engine prefill/decode | Engine-defined timing fields; retain their definitions |
| HTTP interval | Client monotonic start/end of the request |
| Workflow | Named start/end around the complete task |
| Cleanup | Separate resource-release observation |

Keep clock sources and origins. An engine timestamp, client monotonic duration, and database UTC timestamp are not interchangeable. Derive token rates from each request's own token count and duration. Do not multiply independently aggregated medians to reconstruct total work.

## Track cache and workload

Report prompt tokens, reused/cached tokens, output tokens, finish reason, thinking mode, and whether a final answer was produced. Prefix reuse is not proof that all device and OS caches are cold. Keep warmups out of the declared measured sample, but preserve their effect on state. Record the run order and whether each comparison restarted the model or only the client.

For a controlled comparison, change one variable and retain baseline/restoration checks. Report a competing-work run as such. When raw logs are unavailable, label reported summary statistics as historical summaries rather than independently recomputed measurements.

## Protect the measurement

Set memory and duration guards for the actual machine and task. The historical guard values in this repository are local experiment conditions, not universal safety limits. Preserve aborted trials. Monitor overhead is itself a potential confounder. Do not clear caches, adjust clocks, restart services, or interrupt other workloads merely to imitate the historical setup.

## Grade the right thing

Separate transport completion, syntax validity, source-grounded correctness, workflow completion, and resource release. Use expected values tied to a known fixture. Never pass the hidden expected answer to the model being graded. Treat unsupported file types, broken inputs, and unreadable content explicitly. Missing results remain missing; no silent JSON repair, regeneration, or conversion of null to zero.

## Preserve and publish

Keep original failures immutable. Export public numeric fields and synthetic inputs with source hashes, an extraction description, and known omissions. Publish successful and unsuccessful conditions together. Remove secrets and private material before any commit; `.gitignore` alone is not a secret scanner and does not remove already tracked content.
