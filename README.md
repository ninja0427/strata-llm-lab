# Strata LLM Lab

> **Corrected research revision.** The [research register](research/expanded-findings.md) includes omitted observations, counterexamples and corrections, with evidence levels and limits. A later verbatim reading pass of the archive added findings A16–A23, BC32–BC46, S30–S38 and O26–O29 and disclosed the Strata fork, model packages and control vector used. The [correction account](research/publication-corrections.md) explains the source-classification errors, corrected conditions and remaining coverage limits. Start with [child/parent formatting](research/formatting-and-reproducibility.md) and [integration failures](research/integration-case-studies.md).

**Tracing failures across local AI systems: from generated tokens to delegated work and saved results.**

This independent project by **Tsumugi / [ninja0427](https://github.com/ninja0427)** studies how failures arise, cross component boundaries, and reach the user when local AI agents delegate work. The research uses [Strata](https://github.com/Niko1221/Strata) and a custom local AI CLI.

The main studies trace a malformed answer back through the inference and delivery path, verify that a child receives original source material rather than its parent's answer, and exercise a fallback that preserves the origin and uncertainty of a child's result after the parent fails. Memory, latency, PDF and vision experiments supply the operating context.

## Central studies

| Question | Recorded result | Still unproven |
|---|---|---|
| Where did an incomplete answer first appear? | A missing closing brace was already absent in the recorded native token sequence; observed downstream content matched. | Why the model selected its end token; whether the issue occurs in a current release. |
| Did the child inspect the source, or inherit the parent's answer? | The saved reading run records source-only child input and separately graded parent/child outputs. | A causal accuracy benefit over showing the parent's answer; statistical independence. |
| What can be returned when the parent fails? | A deliberate interruption exercised a child-reference branch that retained an unverified status and explicit attribution. | General recovery reliability, natural failure rate, or an accuracy/speed improvement. |

Read the [reliability case studies](research/reliability-case-studies.md) for the observation boundaries, evidence, and proposed comparisons. These are scoped engineering investigations, not a claim of a new general theory or a fully validated agent system.

The main historical workstation used Windows, an Intel Core i9-13900K, an NVIDIA RTX 3090 Ti with 24 GB VRAM, and 128 GiB installed RAM. Hardware facts are historical records, not a fresh measurement of the reader's machine. These experiments used the then-installed model packages and engine builds. They are **not a benchmark of today's Strata release**.

**Studied systems.** The Qwen work used the Qwen3.8-Flash_Next_Q8_0 package with an installed fork of Strata, not an upstream release. A 25 October usage manual in the archive names that fork as [`sergqwer/strata-nvfp4`](https://github.com/sergqwer/strata-nvfp4), engine 0.1.45.3; the engine logs of runs 039 and 046 (31 October) and of the C6 run (4 November) report engine 0.1.45.3 and refer to "this fork's packs". The Qwen engine was configured with a control vector that the fork's source describes as a refusal-direction projection; a request applies it unless the request disables the switch (`uncensored` or `experimental_speed_projection`). [A15](research/expanded-findings.md#generation-format-and-cache) records where it was applied and what was not isolated. The archive's architecture notes describe the DeepSeek path as upstream Strata; a 9 November review recorded the installed DeepSeek engine build as 0.1.49.2 and found no proof that it was the same implementation as the retained upstream source record. The DeepSeek work used [`dealignai/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8`](https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8), a redistributed build whose weights its distributor edited. It is not the official DeepSeek base model, and its saved 9 November launch settings add no control vector.

## Start here

| Resource | What it contains |
|---|---|
| [Expanded research register](research/expanded-findings.md) | Generation, delegation, monitoring, recovery, performance and peripheral findings |
| [Child/parent formatting](research/formatting-and-reproducibility.md) | Spontaneous child line breaks, the same-input counterexample and corrected cache denominators |
| [Strata client state and recovery](research/client-state-and-recovery.md) | Saved tool requests, cancellation, ownership transfer and source/schema checks |
| [Integration cases](research/integration-case-studies.md) | Complete transport with a wrong answer, setup failures and cumulative API accounting |
| [Reliability case studies](research/reliability-case-studies.md) | Failure localization, source-only delegation, and attributed fallback |
| [Selected stage evidence](evidence/failure-localization.json) | Token endings and recorded content/transport hashes; no private payloads |
| [2026 research report](research/2026-report.md) | Findings, unsuccessful approaches, and unfinished work |
| [Measurement tables](research/measurement-tables.md) | Tables calculated from the published historical evidence |
| [Measurement protocol](research/measurement-protocol.md) | Clock boundaries, cache state, memory accounting, and stopping conditions |
| [Evidence and coverage](research/evidence-and-coverage.md) | Source provenance, publication scope, and withheld material |
| [Data](evidence/) | Selected historical measurements and original synthetic inputs |
| [Small upstream fix](patches/README.md) | A separately tested home-folder error-handling patch |

## Try it and report what happened

Start with the [CPU-only walkthrough](docs/try-it.md). You can check the published tables without installing Strata or a model. Then share a [reproduction result](https://github.com/ninja0427/strata-llm-lab/issues/new?template=reproduction-report.md) or a [real use case](https://github.com/ninja0427/strata-llm-lab/issues/new?template=usage-report.md). Failed and incomplete attempts are welcome. [Contribution guidance](CONTRIBUTING.md) explains what to include; the [community evidence register](research/community-evidence.md) separates reports from verified outcomes.

## Findings worth carrying forward

- A response can report a normal end and still contain malformed JSON. In the recorded diagnostic, the missing brace was already absent before delivery; downstream equality narrowed the location without establishing the generation root cause.
- A child used line breaks without an explicit instruction while a parent failure used one line. A same-request formatting counterexample prevents treating indentation or the child role as a demonstrated fix.
- Source-only child input is an observable interface condition. Agreement between agents is not, by itself, proof of independent reasoning or correct reading.
- When the parent fails, returning an attributed child reference is different from declaring the parent successful. The deliberate-interruption case preserves that distinction through storage and reopening.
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
python tools/check_failure_evidence.py
python -m unittest discover -s tests -v
python tools/verify_manifest.py
```

Original Japanese synthetic test inputs are retained in [headroom19-inputs.json](evidence/headroom19-inputs.json) and [stage1-tasks-bc.json](evidence/stage1-tasks-bc.json). The surrounding documentation is English. This release does not provide a one-command reproduction of the historical GPU environment: exact executable revisions, local model packages, and some raw time series are not fully available in the public package.

## Separate architecture project

[Episodic Agent Architecture](https://github.com/ninja0427/Episodic-Agent-Architecture) studies restarting an agent process for each work cycle and carrying work forward through explicit records. That project is independent. The Strata results published here are not its evidence base; its CPU-only example is newly written and is not a historical Strata measurement. The earlier classification of Strata recovery cases as architecture evidence has been corrected.

## Scope and license

This is an independent research project, not an official Strata or Anthropic repository. No upstream adoption or program eligibility is implied. Code and original explanatory documentation are provided under [MIT](LICENSE); retained third-party notices are listed in [NOTICE.md](NOTICE.md). Model weights, private conversations, credentials, and third-party image collections are not distributed here.
