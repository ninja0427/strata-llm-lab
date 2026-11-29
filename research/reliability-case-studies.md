# Tracing failures and evidence across local AI agents

Tsumugi's research asks how to tell what actually happened when an AI produces an incomplete answer, delegates a reading task, or fails after a child has returned useful information.

The studies used historical Strata builds and a custom local CLI. They combine model observations, communication records and application checks. An inference result, a successful HTTP exchange, valid JSON, source correctness and completed work are separate claims. The [2026 report](2026-report.md) retains the wider memory, timing, document and unfinished-integration history.

## 1. Locate the first observed deficiency

### Problem

A parent response ended with an incomplete JSON object. Repairing the final brace would hide the symptom without answering whether generation, decoding, transport or storage had lost it.

### Observation method

The historical diagnostic replayed retained request bodies and recorded native token IDs, detokenizer output, parser input/output, service output, API content, received SSE content and saved assembly. Comparisons used the same request at each boundary. These were custom diagnostic probes; the current standard API monitor does not supply all these layers.

The [selected saved review fields](../evidence/failure-localization.json) contain four requests. One was syntactically invalid. In that request the recorded ending went from the token for `"}}` directly to `<|im_end|>`. The valid endings included an additional `}` token before the end token. The saved review used a pinned vocabulary to decode the IDs. [S21, S22]

For each request, the eight recorded content hashes matched; the separately recorded SSE send, receive and saved hashes also matched. The malformed request nevertheless had a recorded completion marker and `stop` finish. The evidence therefore places the observed missing brace at the native output sequence, with no observed later content loss.

### What this establishes

It is a concrete localization result for the captured requests. It does **not** establish why the model selected its end token, identify an engine fix, or prove that a current Strata version has the same behavior. The four requests were generated with the engine's control vector applied ([A15](expanded-findings.md#generation-format-and-cache)); its effect on the missing brace was not isolated. Raw native pipe bytes and logits were not captured. The fixed-input cold/warm observations also do not isolate cache state from request order; later [A3 comparisons](measurement-tables.md#structured-output) did not reproduce the malformed ending in their limited sample. Repeated requests with byte-identical bodies also produced different outputs, with the first difference at varying positions ([A17 and A19](expanded-findings.md#generation-format-and-cache)).

The public export contains selected review fields, not the original request bodies, source image, vocabulary package or complete layer payloads. Readers can inspect the recorded relationships, but cannot independently recompute the original content hashes from this selection.

The [expanded formatting study](formatting-and-reproducibility.md) restores the child/parent line-break observation, A2's contradictory same-request outcomes and corrected A3 denominators. A separate reviewer reconstructed the retained layer data during the expanded publication review; this was a check of saved evidence, not a rerun of inference.

```sh
python tools/check_failure_evidence.py
```

This checks the exported relationships only. It does not run an AI model or reproduce the defect.

## 2. Verify what the child actually received

### Problem

Agreement between two agents can be answer copying or shared error. It does not, by itself, show that both inspected the original source.

### Recorded design and result

The child in the printed-image reading case received a fresh system instruction plus the original question and image. The saved communication review checked that the parent's generated goal, answer, tool results and memory were not passed to the child. The audit-only expected answer was kept outside model input. Parent and child outputs were graded against the source after execution. The retained acceptance is limited to that printed-image case. [S08, S13, S24]

The review also separated schema validity, unit/sign checks and actual image-reading correctness. Runtime arithmetic checks did not promote unverified image understanding to verified correctness. The later human-facing research account distinguishes that runtime status from the separate retrospective grading.

### Next comparison, not a completed result

Compare source-only child input with parent-answer-plus-source input on the same tasks and model/settings. Predefine correct, incorrect and unverified outcomes; include intentionally incorrect parent answers as well as correct ones. Measure harmful adoption, correction, missing information and complete-workflow time. Counterbalance run order and preserve failures.

The existing run establishes an input boundary, not an accuracy improvement or statistical independence. The proposed comparison has not been run. Related work already studies harmful answer shifts during multi-agent debate: [Wynn et al., *Talk Isn't Always Cheap*](https://arxiv.org/abs/2509.05396). That result motivates a comparison; it is not evidence that this implementation prevents those shifts.

## 3. Preserve useful child output without hiding parent failure

### Problem

If a parent fails after a child returns, retrying or silently repairing the parent can obscure which answer was actually produced. Discarding everything also loses potentially useful information.

### Isolated deliberate-interruption case: October 30

In the isolated October 30 route-B run, the gate added only the stop condition to its prepared final-parent body; it did not mutate the other prepared bodies. The archived report gives 917,352 bytes before and 917,367 bytes after that addition. It records a malformed parent answer, an eligible completed child, and the `parent_invalid_child_reference` branch. The parent remained unverified; eligible child measurements were displayed with a label meaning **child-origin; comparison with parent unverified**. This within-run check is not a controlled comparison with a natural failure. [S23]

The saved report compared the displayed text with stored history and a new CLI invocation within the same OS process, while retaining the original parent/child responses. The eligible child reference covered numeric fields q3/q4. A `length` cutoff was outside this branch's eligibility and was not used. Retrospective content grading did not rewrite the application's unverified status. The test establishes that this branch ran under the recorded conditions; it does not measure the natural frequency of malformed output, cross-process recovery or a general recovery benefit.

### Production-entry deliberate stop: run 046

A later deliberate test at the production CLI entry (run 046, 31 October) exercised the same `parent_invalid_child_reference` branch: the 182-byte parent output was invalid JSON, the eligible child's q3/q4 were displayed with attribution, and the parent and overall result stayed unverified. Independent acceptance and lifecycle reviews passed, and with the earlier parent-valid production run both production-entry branches were exercised. It remains a deliberate stop reopened within the same OS process, not a natural failure rate ([BC32](expanded-findings.md#delegation-completion-and-test-controller-errors)).

### Separate request comparison: runs 039 and 046

The [saved request comparison](../evidence/cross-run-request-comparison.json) concerns a different pair of runs: natural run 039 and production-entry deliberate run 046. It does not compare the October 30 isolated run above with a natural run. Matching metadata identifies the same send order in each of 039 and 046: parent step 1, child step 1, parent step 2 and parent step 3. All three parent body pairs differ; the child pair is byte-identical. These two runs are therefore not a one-variable stop-condition comparison.

Within run 046, the prepared final-parent body was 916,304 bytes and the wire body was 916,319 bytes. Parsing both shows only the added `stop: ["}"]`; the wire bytes match the saved POST body. This is a separate within-run check from the October 30 numbers above. The comparison covers saved request bodies, not full HTTP framing or server receipt. Private inputs are not published, so the public hashes alone do not permit independent recomputation.

### Next comparison, not a completed result

Use public synthetic documents and inject interruptions at defined boundaries. Include an invalid parent, a failed child, contradictory measurements, a missing completion event and a failed save. Compare silent repair, retry, complete rejection and explicitly attributed partial results. Define false success and useful retained information before testing. Any future implementation should preserve the failure record and make uncertainty visible.

## Reusable method and limits

1. Identify each request and the source material it was permitted to receive.
2. Record generation, delivery, parsing, persistence and content grading separately.
3. Compare like representations within the same request; raw SSE bytes and decoded answer text are different representations.
4. Preserve the original failure and distinguish a useful fallback from successful completion of the original task.
5. Publish unsuccessful conditions and missing observations alongside successful cases.

These case studies do not claim new foundational methods, independent community reproduction, or adoption by Strata. They are bounded engineering investigations with selected evidence. [Sources and publication limits](evidence-and-coverage.md) explain what is withheld; [the source catalog](../evidence/sources.json) records the retained originals' hashes.
