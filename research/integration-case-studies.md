# Complete transport, incorrect answers, and failed setup

These cases concern a historical custom Strata CLI and its test controller. The records distinguish a model error from transport, monitoring, setup and accounting failures. No model or remote API was run for this publication review.

## A complete response can still fail the task

A child running a local Qwen model was asked to read a 48-line document, report its line count, count the exact uppercase token `ORBIT`, and return line 17. The saved tool response contains all 48 lines. Recounting finds 24 uppercase matches and six lowercase instances. The child returned the correct line count and line 17, but reported 15 uppercase matches.

The case made two generation requests and one file read. Both generation exchanges completed and matched their requests. The first requested the read; the second returned a syntactically valid answer. The runner stopped after the answer mismatch, leaving one failed case and 38 unstarted cases in the fixed matrix. This case exercised the child only. The parent had a queued record and made no generation request.

A later saved observation found the recorded owners and monitored listeners released. A preserved independent database review still reported the parent as queued, the controller as active and the model as resident. Selected operation records were complete and contained no remaining leases. The database itself was not reopened for this publication. The shutdown also recorded a guard failure and a process whose exit was still unconfirmed when the Job reported zero members. These are distinct observation times and sources; they do not establish normal unload, a closed ledger or acceptance of the remaining cases.

The CPU rehearsal used generated fixture answers. It was not evidence that the model could answer the matrix. A later design kept completed-answer mismatches as failures while continuing within fixed bounds, and still stopped on protection or protocol failures. CPU fixtures checked that policy. The subsequent live diagnostic failed in preparation before testing it.

## When monitoring and setup fail at different boundaries

One setup run recorded a process disappearing while the guard queried CPU time. In another setup, the revised guard recorded an exit during sampling and continued, while the controller separately stopped with `NoSuchProcess`, no deep stack and a null guard-error field. A separate observation error and a successful snapshot-publish retry did not identify that controller call site.

A short-lived process test found 28 failures in 30 trials for the older version and none in 30 for the revision. The revision still recorded 46 handled capture errors, so successful handling did not mean that the underlying race disappeared. Versions ran in fixed order on lightweight CPU fixtures. This difference does not identify the original failure line or validate heavy native shutdown.

An earlier guard-writer failure recorded a permission error. The temporary snapshot matched the last sample-log entry and the published snapshot matched the preceding entry. That is consistent with failure around replacement; the original call site and handle owner were unavailable. A later run recorded two successful snapshot-publication retries, each on its second attempt. A monitoring retry is not a generation resend.

The later live diagnostic stopped before model load: a download worker received permission error 13 while opening the guard snapshot. The parent reported setup failure; the guard's own error field was null. None of the diagnostic cases began, and no server counters supplemented the preparation record. A separate Windows workstation reproduced the reader-side symptom during concurrent replacement; bounded rereads recovered the tested cases. The machines and Python versions differed. This is not a measured production error rate or proof of the original host's exact interaction. The proposed reader change remained limited to this snapshot, retained freshness/authorization/stop checks and was not yet implemented as the next live revision.

## Four remote API openings across two attempts

The first authorized adapter attempt opened one request and received HTTP 400, leaving two requests unattempted. A separately authorized attempt added explicit workspace routing. Its first request body was the same 241 bytes with the same hash. Three non-streaming requests then returned HTTP 200, with stop reasons `end_turn`, `tool_use` and `end_turn`. The third request carried a result tied to the preceding tool call.

There were therefore four opens across the two attempts. Applying the archived pricing formula to the successful usage records gives 11, 78 and 64 micro-US dollars, totaling 153. The rejected request's actual cost remains unknown. This arithmetic is not a provider invoice, and client exit does not prove provider idle state or cancellation. No thinking/signature block appeared in these successful live responses.

## What can be carried forward

Preserve the received evidence before grading it. Give setup, model correctness, shutdown, ledger state and delivery separate outcomes. Keep failed attempts in cumulative accounting, including unknown cost. A wider test can finish with failures; its completion should not silently promote those failures to passes.

The [expanded register](expanded-findings.md#stage-1-monitoring-and-durable-execution) retains the other Stage 1 observations, including shared-input drift, schema checks and UI scope. [Expanded sources](../evidence/expanded-sources.json) gives provenance. The separate [episodic case studies](https://github.com/ninja0427/Episodic-Agent-Architecture/blob/main/research/historical-case-studies.md) describe the CPU recovery prototype without attributing its results to the new public reference implementation.
