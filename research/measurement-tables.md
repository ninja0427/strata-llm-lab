# Measurement tables

Generated from published historical JSON. These are saved observations, not new model runs.

## Headroom

| Trial | Prompt tokens | Output tokens | Decode seconds | Recomputed tokens/s | Minimum available GiB | Completed |
|---|---:|---:|---:|---:|---:|---|
| headroom12 (aborted) | 54131 | 97 | 9.0213 | — | 7.585 | False |
| headroom19 / 54k | 54131 | 105 | 11.3468 | 9.254 | 14.408 | True |
| headroom19 / short | 58 | 262 | 22.2524 | 11.774 | 16.992 | True |

Source: [headroom12](../evidence/headroom12.json), [headroom19](../evidence/headroom19.json). Interrupted speed is not ranked against completed tasks. Each headroom19 row is one run.

## PDF workflow

| Archived case ID | Requests | Workflow seconds | Prefill seconds | Generation seconds | Output tokens |
|---|---:|---:|---:|---:|---:|
| old657 | 13 | 656.985 | 75.448 | 578.642 | 7759 |
| baseline | 11 | 577.035 | 56.938 | 517.760 | 7190 |
| cd | 10 | 458.731 | 46.644 | 410.115 | 5581 |
| final | 13 | 507.780 | 61.291 | 444.086 | 6448 |

Source: [PDF record](../evidence/pdf.json). `old657` had competing work. Cross-clock residuals are not network latency. The final narration change was not adopted.

## Structured output

| Pair | Condition | Identical content | JSON-valid responses | Native tokens, cold / warm |
|---|---|---|---|---|
| B1 | B | True | 2/2 | 284 / 284 |
| P1 | P | False | 2/2 | 282 / 284 |
| P2 | P | False | 2/2 | 282 / 284 |
| B2 | B | False | 2/2 | 289 / 284 |
| B3 | B | False | 2/2 | 289 / 284 |
| P3 | P | True | 2/2 | 282 / 282 |
| P4 | P | False | 2/2 | 282 / 284 |
| B4 | B | False | 2/2 | 286 / 284 |

Identical-content pairs: B: 1/4; P: 1/4.

Source: [cold/warm pair record](../evidence/json-cold-warm.json). B used the recorded default presence penalty; P set it to zero. These are small descriptive samples, not an estimated population rate.

## Reading workflow

| Request | Role | Prompt / cached | Completion tokens | HTTP seconds | Finish | DONE observed |
|---|---|---|---:|---:|---|---|
| 1 | coordinator | 5550 / 0 | 331 | 87.477 | tool_calls | True |
| 2 | reviewer | 4787 / 0 | 270 | 21.674 | stop | True |
| 3 | coordinator | 11794 / 0 | 341 | 31.843 | tool_calls | True |
| 4 | coordinator | 12264 / 12134 | 364 | 26.057 | stop | True |

Source: [reading workflow](../evidence/reading-workflow.json). Request completion and semantic acceptance are separate.
