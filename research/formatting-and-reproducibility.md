# When the child used line breaks and the parent did not

The archived child (reviewer) produced valid, multiline JSON without an explicit line-break instruction. A parent (coordinator) failure used one line and omitted its final brace. Both prompts contained the same single-line JSON example. This observation was missing from the earlier publication.

The full system messages differed, so this is not a controlled test of parent versus child roles. The repeated child records inspected in runs 039 and 046 have identical request bodies and assembled answer bytes; this establishes repeated byte equality, not statistical independence.

In a separate October 30 comparison of an early natural success and a later natural failure (A13), the child request and answer were also byte-identical. In that comparison, the CLI versions differed in seven changed Python files and one added file; the parent's tool return, generated history and final input length differed. This version comparison concerns the October 30 pair, not runs 039 and 046.

Layout alone does not separate success from failure: in A2, the four valid parent answers in the B and P arms were also single-line.

## The formatting counterexample

The A2 formatting condition changed only the example to an indented, multiline form. Two requests with identical bytes then produced different results:

| Saved response | LF characters | JSON parses | Observed reused prefix tokens |
|---|---:|---|---:|
| F1 | 41 | Yes | 0 |
| F2 | 0 | No | 12,327 |

The order was fixed: the zero-reuse request preceded the request with reuse. The second reply shows that an indented example alone does not ensure valid JSON. This pair leaves cache and role effects unresolved.

A2 saved eight responses: five parsed and three did not. One failure contained an unescaped quotation mark before the end and also lacked an outer closing brace. The other two were rejected at the end. Thus even this small sample did not have a single syntax-error shape. All responses were saved, but the formatting arm failed its original shutdown check; a later observation confirmed release. Saving an answer and completing shutdown were separate results.

## What the layer comparison adds

During this publication review, a separate reviewer reconstructed the retained A, A2 and A3 responses from the archive members and pinned vocabulary. For each response, decoded content agreed across the eight observed boundaries; SSE bytes agreed across the four transport/save boundaries. This independently checks the saved reconstruction, not the historical inference experiment. Native pipe bytes and logits were not captured.

The original natural failure had 12,134 cached prompt tokens. A later replay of its body failed with zero observed prefix reuse and succeeded on the following request with reuse. The original API cache field and the diagnostic native counter are different observations. The evidence does not support a cold-only failure.

The vocabulary contained a token for `}}}`, but no exact token for the tested quote-plus-three-braces or LF-plus-brace strings. This lookup does not reveal the model's chosen segmentation, token scores or reason for ending. In failing replay request 01, the inspected 64-token history window lacked the single-brace token; each of passing requests 02–04 contained it in the generated window before EOS. The API supplied the window-size default. The local check therefore rejected the proposed direct penalty on that token at that point in request 01; correspondence with the installed binary and indirect effects remain unverified.

## Correcting the denominator

All sixteen A3 responses parsed as JSON. The original pair table remains in [measurement tables](measurement-tables.md#structured-output). A group view adds information that pair equality alone hides:

| A3 condition | Zero-reuse responses | Distinct zero-reuse outputs | Positive-reuse responses | Distinct positive-reuse outputs | Matching paired outputs |
|---|---:|---:|---:|---:|---:|
| B | 4 | 3 | 4 | 1 | 1 / 4 |
| P | 4 | 1 | 4 | 2 | 1 / 4 |

An older internal account selected A2 P1/P2 and the four A3 P zero-reuse responses, calling all six cold. That was incorrect: five had zero observed reuse and one had positive reuse. Across **all ten** A2/A3 P responses, seven share the selected content hash: five zero-reuse and two positive-reuse. The selected six and the matching seven are different sets.

Here, zero reuse means the recorded prefix counter was zero. It does not certify cold disk, driver, image or optional-slot caches. These fixed-order observations do not estimate failure probability or establish a causal cache effect.

Separately, the earlier A diagnostic's saved launch arguments contained no added conversation disk/RAM cache flags or slot-save path. The source note specified keeping and checking that same condition for A2. This earlier observation and later requirement do not establish a completed argument check for every A2/A3 run.

## How to use this result

Keep the original failed text, the exact request, the formatting example, completion evidence and cache counters together. In a future comparison, vary formatting separately from role/system text, counterbalance order, and grade JSON validity independently of answer correctness and shutdown. That comparison has not been run in this collection.

[Expanded findings A01–A14](expanded-findings.md#generation-format-and-cache) retain the individual observations and corrections. [Expanded diagnostics](../evidence/expanded-diagnostics.json) publishes selected safe values; [expanded sources](../evidence/expanded-sources.json) identifies the retained originals. Private prompts, images and full transport payloads are not distributed, so readers cannot recompute every original hash from the public selection.
