# Strata LLM Lab

**A 2026 research collection on making local AI workloads measurable, recoverable, and honest about failure.**

This independent project by [ninja0427](https://github.com/ninja0427) documents research using [Strata](https://github.com/Niko1221/Strata) and a custom local AI CLI. It covers memory headroom, latency variation, PDF workflows, native vision, structured output, parent/child task execution, and the boundary between a completed response and a completed task.

The main historical workstation used Windows, an Intel Core i9-13900K, an NVIDIA RTX 3090 Ti with 24 GB VRAM, and 128 GiB installed RAM. Hardware facts are historical records, not a fresh measurement of the reader's machine. These experiments used the then-installed model packages and engine builds. They are **not a benchmark of today's Strata release**.

## Start here

| Resource | What it contains |
|---|---|
| [2026 research report](research/2026-report.md) | Findings, unsuccessful approaches, and unfinished work |
| [Measurement tables](research/measurement-tables.md) | Tables calculated from the published historical evidence |
| [Measurement protocol](research/measurement-protocol.md) | Clock boundaries, cache state, memory accounting, and stopping conditions |
| [Evidence and coverage](research/evidence-and-coverage.md) | Source provenance, publication scope, and withheld material |
| [Data](evidence/) | Selected historical measurements and original synthetic inputs |
| [Small upstream fix](patches/README.md) | A separately tested home-folder error-handling patch |

## Try it and report what happened

Start with the [CPU-only walkthrough](docs/try-it.md). You can check the published tables without installing Strata or a model. Then share a [reproduction result](https://github.com/ninja0427/strata-llm-lab/issues/new?template=reproduction-report.md) or a [real use case](https://github.com/ninja0427/strata-llm-lab/issues/new?template=usage-report.md). Failed and incomplete attempts are welcome. [Contribution guidance](CONTRIBUTING.md) explains what to include; the [community evidence register](research/community-evidence.md) separates reports from verified outcomes.

## Findings worth carrying forward

- A memory guard stopped the lower-headroom long-input trial. A larger-headroom follow-up completed its scoped long and short tasks. This supports a local operating decision, not a universal configuration recommendation.
- Shortening intermediate narration did not improve the final PDF workflow and was not adopted. The slower result is retained.
- Preserving converted vision values, returning valid JSON, reading a particular image correctly, and completing the parent/child workflow are separate acceptance questions.
- The same output can have different generation time. Cache, work distribution, and host-to-GPU supply must be examined before attributing a speed change to sampling or clocks.
- A stream that ends without the expected completion marker must not silently become a successful task.
- The integrated multimodel project remained unfinished. A late setup failure is included alongside the successful limited checks.

## Inspect the published results locally

Python 3.10+ and the standard library are sufficient. These commands read saved records; they do not load a model, contact an API, or change machine settings.

```sh
python tools/summarize.py --check
python -m unittest discover -s tests -v
python tools/verify_manifest.py
```

Original Japanese synthetic test inputs are retained in [headroom19-inputs.json](evidence/headroom19-inputs.json). The surrounding documentation is English. This release does not provide a one-command reproduction of the historical GPU environment: exact executable revisions, local model packages, and some raw time series are not fully available in the public package.

## Related architecture research

[Episodic Agent Architecture](https://github.com/ninja0427/Episodic-Agent-Architecture) studies restarting an agent process for each work cycle and carrying work forward through explicit records. Strata is a possible inference backend, not a prerequisite for that architecture. Its CPU-only example is newly written for publication and is not presented as a historical Strata measurement.

## Scope and license

This is an independent research project, not an official Strata or Anthropic repository. No upstream adoption or program eligibility is implied. Code and original explanatory documentation are provided under [MIT](LICENSE); retained third-party notices are listed in [NOTICE.md](NOTICE.md). Model weights, private conversations, credentials, and third-party image collections are not distributed here.
