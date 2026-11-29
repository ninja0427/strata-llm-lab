# Additional historical observations

These tables translate contemporary written reports. Unlike the tables generated from the public JSON, their underlying raw time series are not fully included here. They are **historically reported measurements**, not newly rerun or independently recalculated results. Source IDs refer to [sources.json](../evidence/sources.json).

## Phase 0: keep unsuccessful attempts visible

| Experiment | Reported duration / count | Recorded outcome |
|---|---|---|
| PDF v1, three roles | 702.91 s; 31 calls | Failed: an incorrect internally generated value was attributed to the user |
| PDF v2, two roles | 181.52 s; 12 calls | Incomplete: generation-count limit reached |
| PDF v3, two roles | 656.99 s; 17 calls | Passed the synthetic 20-page PDF content check |
| Two-role delegation, earlier reviewer prompt | 10/10; 44.18–58.07 s per case | Content, identifiers, and delivery matched |
| DeepSeek, medium thinking, output limit 1024 | 213.55 s | Explanation and code example completed |
| New-session handoff | 254.92 s | Correct result after recovery from an extraction error |
| Broken PDF | 13.01 s | Correctly reported unreadable; no invented content |
| Updated-reviewer medium delegation | 47.63 s | Completed the scoped check |

Source: S11. The v3 check covered source references, totals, and a pending/unapproved entry. Its validator was fixture-specific. The 17 workflow calls in this table and the 13 API responses in the later timing accounting are different counters, not contradictory measurements of the same quantity. The earlier v3 timing had competing work and cannot be used as a controlled baseline.

The API content evaluation separately recorded three matching long extraction cases and nine short cases, of which seven completed and two remained incomplete at the output limit. The earlier DeepSeek failure at an output limit of 512 was preserved after the later success at 1024. An earlier Qwen attempt did not pass the available-RAM start condition and therefore produced no generation-speed measurement. That is not a zero-throughput benchmark. [S05, S11]

## Timing distribution

Each row below describes five measured requests after warmup in the archived timing study. Output generation was capped at a fixed length; finishing at that limit was not a claim of task completion. The thinking-on condition did not reach a final answer in the recorded requests.

| Condition | Decode median tok/s | Min–max tok/s | IQR tok/s | First delta median s | Prefill median s | Decode median s |
|---|---:|---|---:|---:|---:|---:|
| Temperature 0, thinking off | 15.91 | 13.87–27.87 | 0.97 | 2.211 | 2.097 | 16.088 |
| Alternate sampling, thinking off | 25.27 | 15.90–32.82 | 9.85 | 2.059 | 1.992 | 10.130 |
| Alternate sampling, thinking on | 16.05 | 14.52–16.22 | 1.47 | 1.686 | 1.603 | 15.955 |

Source: S10. The sampling settings were temperature/top_p/presence of `0/0.8/1.5`, `0.7/0.8/1.5`, and `1.0/0.95/0`, respectively. Common settings included seed 123, top_k 20, min_p 0, repetition penalty 1, and checkpoint disabled. The model/template inputs differed across thinking conditions. Do not infer a prefill improvement from comparing unlike input templates.

Two earlier timing attempts stopped before generation because Windows process information could not be obtained. The first cleanup was initially reported incomplete and was later checked again. Those failed attempts were retained; the successful timing run did not erase them. [S10]

The reported installation used engine `0.1.45.3` and the `qwen3.8-flash-next-q8_0` package. Expert weights and other components had different formats; the package identifier does not mean every component was Q8. No GPU overclocking change was applied.

## Identical output, different runtime

The archived slow/fast pair had the same prompt, sampling, output hash, 256 output tokens, 47 windows, and 214 accepted draft tokens. Decode time was reported as 18.4566 s versus 9.1847 s. This was **not an overclocking result**.

| Observed quantity | Slow run | Fast run |
|---|---:|---:|
| Sampled GPU SM clock mean, MHz | 2055 | 2040 |
| CPU expert operations per layer-window | 13.72 | 6.59 |
| VRAM hit entries per layer-window | 26.45 | 44.94 |
| PCIe expert operations per layer-window | 11.63 | 5.28 |
| Summed jobs interval, approximately s | 9.029 | 3.747 |
| Summed CPU worker interval, approximately s | 5.127 | 2.302 |
| Summed GPU-arrival wait interval, approximately s | 3.301 | 2.234 |

Source: S10. These associated changes motivate supply/cache investigation; they do not prove one isolated cause. The intervals can overlap and are not a partition to be added into wall time. Instrumentation overhead was not measured. Source raw logs remain unavailable in this public package.

## Experiment-specific settings

The headroom follow-up used a start gate of available RAM at least 10 GiB and CPU utilization at most 15%, and stopped after available RAM remained below 8 GiB for 10 seconds. The short-task acceptance floor was 10 decode tok/s. It used temperature 0.6, top_p 0.95, seed 123, output limit 512, thinking off, control vector (CV) off ([A15](expanded-findings.md#generation-format-and-cache)), and checkpoint off. These are local study conditions, not recommended defaults. [S20]

The PDF comparisons used medium thinking, CV off, temperature 0.6, top_p 0.95, top_k 20, seed 123, and a per-response output limit of 4096. The later cases used headroom 19 GiB. C restricted the reviewer to three checks; D enabled the PDF cache. The last case added an intermediate-narration suppression instruction to the same C/D setup. Each compared workflow was a single trial. No universal improvement from fewer agents, fewer instructions, or the cache alone was established. [S19]

Passing the principal PDF text/numeric checks did not make every explanation correct. The archived audit retained an incorrect compression explanation in the baseline, a recovered command-argument error in C/D, and an overconfident final statement that text-layer extraction meant there was no adverse effect. The last claim extended beyond the verified text/numeric scope to untested image/layout effects and was not endorsed. [S19]
