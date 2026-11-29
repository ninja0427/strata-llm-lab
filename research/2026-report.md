# 2026 research report

## Research question

Where do failures arise when local AI agents generate, delegate, and save work, and which boundaries let us detect a failure without turning it into apparent success?

The work developed along two tracks: inference measurements using Strata, and a custom CLI that delegates work, carries source material to another agent, records tool operations, and distinguishes successful completion from interruption. An engine result and a custom-client result are identified separately throughout this report.

This report is an English synthesis of archived research. Numerical evidence has been re-extracted from saved records for publication; the model experiments have not been rerun. Source identifiers refer to [the source catalog](../evidence/sources.json). Source hashes identify retained originals; a hash alone does not make a private original independently reproducible. [Additional historical observations](reported-observations.md) retain the reported timing distributions, Phase 0 failures, and experiment-specific settings where the complete raw logs are not public.

## Central results: locating failure and preserving provenance

Bracketed IDs such as [S21] in this report refer to the source catalog. The expanded register uses a separate namespace for finding IDs.

The [expanded register](expanded-findings.md) restores omitted observations across the archive, including the [child's spontaneous multiline JSON and same-input counterexample](formatting-and-reproducibility.md), and [completed transport with an incorrect answer](integration-case-studies.md). It retains original failures, corrected classifications, CPU-only work and unrun plans as separate evidence.

The [reliability case studies](reliability-case-studies.md) present the main investigations in detail:

- **Failure localization:** a malformed JSON ending was reproduced and compared from recorded native token IDs through detokenization, parsing, service output, API delivery, and saved assembly. The closing brace was already missing in the native sequence; the observed downstream content hashes matched. This localizes the observed deficiency, but does not explain the model's end-token choice. The selected fields are published in [failure-localization.json](../evidence/failure-localization.json). [S21, S22]
- **Source-only delegation:** the accepted printed-image case records a child receiving the original question and image without the parent's generated answer, goal, tool results, or audit-only expected answer. Saved communication and separate content grading support this scoped input-boundary result. They do not establish statistically independent errors or a measured advantage over answer-sharing. [S08, S13, S24]
- **Attributed fallback:** deliberately interrupting the parent's structured answer exercised a branch that kept the parent's result unverified while exposing eligible child measurements with an explicit child-origin and unverified-comparison label. The saved report also checked persistence and reopening. This was a custom-client experiment, not a Strata engine patch or a general accuracy improvement. [S23]

The memory, timing and document studies below provide the operating conditions and additional findings. They remain part of the research collection, including rejected changes and unfinished work.

## Memory headroom

The headroom experiment asked whether a long input could finish without crossing the workstation's available-memory guard. The lower-headroom trial crossed the guard and was stopped. Its interrupted generation speed is retained as an interrupted observation, not used as if it were a completed task.

The follow-up reserved more memory outside the expert allocation. It completed the long synthetic input and a short task within the predeclared local acceptance conditions. The optional smaller-context fallback was not executed because its trigger did not occur. The decision applied to those trials only: it did not establish long-duration reliability, maximum-context support, or a recommended setting for every machine. [S01, S02, S20]

The report's sizing calculation used the previous run's *system available-memory change* plus additional margin. That difference is not the allocation size of a single model buffer. Observed memory minima were sampled, not continuously measured. The relation between engine events and memory samples also depended on different clock origins; a plausible phase ordering is weaker than an exactly synchronized causal trace.

The request settings and original synthetic messages are included in [the input record](../evidence/headroom19-inputs.json). The numerical outcome is in [the generated tables](measurement-tables.md#headroom). The historical profile used the then-installed Qwen3.8-Flash_Next_Q8_0 package, an INT8 KV cache, and a large configured context. Preserving a stored model package did not prove unchanged numerical behavior throughout all computation.

## Reload memory accounting

A separate DeepSeek reload investigation reproduced a reduction in available RAM after reloading the model. The analysis distinguished large committed regions from the amount of those regions resident in physical memory. A residency increase can explain lower available memory without establishing growth in total allocation. [S05]

The operational lesson is to measure headroom after loading and stabilizing the actual model. A previous model's free-memory figure is not a valid budget for the next one. This observation is not a diagnosis of a current Strata memory leak, and the DeepSeek result is not relabeled as a Qwen result. The public selection retains numeric accounting fields; the complete original process-memory time series remains on the measurement workstation.

## Generation-time variability

The timing study separated request time, prefill, generation, first delivered content, and post-response waiting. It compared fixed-output-length runs under different sampling and thinking settings and examined fast/slow runs with matching output. [S10, S16]

Matching output did not imply matching runtime. The archived analysis associated some slower cases with expert supply, CPU-side work, host/GPU transfers, and cache behavior. These observations support further diagnosis; they do not isolate one cause. Instrumentation overhead was not separately measured, and the complete raw timing logs are not included here, so the historical summary medians are not promoted to a freshly recomputed benchmark.

Several distinctions matter:

- Prefix-cache reuse is different from expert, GPU, operating-system, or filesystem cache warmth.
- A fixed-length generation ending at its output limit can be useful for timing without completing the requested task.
- A thinking-only response does not provide final-answer latency or task success.
- A later faster run can reflect order or adaptive state rather than the changed setting.
- The planned overclocking comparison was not performed. This collection makes no overclocking speedup claim.

The follow-up plan called for a controlled baseline, a single changed variable, and restoration of the baseline. It remains a plan where execution evidence is absent.

## PDF workflow

The PDF work tested a complete custom-CLI workflow rather than a bare generation loop. Parent and child requests, document extraction, arithmetic, source references, and final reporting contributed to the result. Phase 0 PDF v1 failed by attributing an internally generated wrong value to the user; v2 remained incomplete at a generation limit; v3 passed its synthetic document check. Phase 0 also exercised broken-document handling and preserved unresolved/pending information rather than inventing completion. [S11, S19]

A baseline was followed by PDF-specific changes labeled C/D in the records. A subsequent attempt to suppress intermediate narration was slower than C/D and was not adopted. The unsuccessful attempt and the unmet runtime target are retained in [the PDF tables](measurement-tables.md#pdf-workflow). The earlier run with competing work is explicitly a reference, not a controlled baseline for a speedup percentage. [S03]

The accounting method distinguishes:

- server-reported prefill and generation time;
- client-observed HTTP intervals;
- complete workflow wall time;
- tool-receipt intervals;
- nested delegation intervals.

Subtracting server durations from workflow wall time yields a cross-clock residual. It must not be labeled pure network overhead. A delegate interval contains the child's work and cannot be added again to parent/child API totals. Load/unload, external grading, and monitor shutdown were not all inside the PDF workflow timer.

The PDF-specific configuration is not a general recommendation for chat, vision, or all agents. The original evaluator was tied to its fixture and expected values, not a universal document-understanding scorer. The public evidence supports inspection of recorded totals; it does not redistribute the complete historical document environment.

## Vision and parent/child reading

The native-vision work separated conversion integrity, preprocessing, direct API function, and full CLI behavior. Qwen's projector-value comparison and DeepSeek's zero-copy references to visual tensors were separate records; the latter was not a full visual-tensor value comparison. The retained report describes the same two still PNGs on both models in the completed direct trials. An initial monitored Qwen attempt made no image request. These checks do not establish correctness on arbitrary images or complete the parent/child CLI workflow. [S04]

The later C-series investigated that workflow. The child was intended to receive the original question and source image, without the parent's generated answer or the hidden expected answer. This prevents an apparent agreement from being merely answer copying. Communication capture, completion markers, content grading, and resource release were treated as separate evidence.

Several preparation and live attempts stopped because of test-controller, guard, approval-comparison, or child-send contract failures. Those were not silently counted as failed image understanding, nor were successful preparation checks counted as successful model execution. The eventual C6 printed-image case received recorded acceptance after parent/child grading. Earlier reporting reservations about launch order were resolved in the later acceptance record; the earlier report is not rewritten as if the reservation never existed. [S08, S13]

The accepted case does not establish handwriting, arbitrary mixed pages, audio, video, or general multimodal accuracy. Third-party source images and model weights are not republished. The preserved evidence consists of scoped results and their provenance, not a replacement license for those materials.

## Structured output and cold/warm diagnostics

An earlier parent response contained incomplete JSON. The investigation preserved the malformed output rather than silently repairing it or retrying until success. Follow-up tests compared cold/warm request pairs and presence-penalty conditions. [S06, S18]

In the recorded A3 pairs, valid JSON did not imply byte-identical content across a cold/warm pair. The original malformed ending did not recur in that particular sample. This is neither a proven fix nor a proven cause. The [pair table](measurement-tables.md#structured-output) retains both matching and nonmatching pairs.

The ordering was cold then warm. Cache and order effects were therefore not separated. Here, cold means zero observed prefix reuse, not cold state for every system cache. Temperature zero and a fixed seed were not treated as guarantees of identical output. Syntax validity was also kept separate from correct reading of the source image. A native token count, an API usage field, and a parsed document each answer different questions. The [expanded comparison](formatting-and-reproducibility.md#correcting-the-denominator) corrects an older six-response cold classification and shows the separate A2/A3 group denominators.

## Stream completion and controlled changes

The custom client's T01 work addressed a stream that ended without the expected SSE completion marker. That condition must not be marked completed solely because some text arrived. A parent task additionally required a completed child and a nonempty final answer with the expected terminal state. [S12]

This was custom-CLI behavior, not an asserted defect in upstream Strata. Subsequent route-B work used fixed source/input bindings, isolated candidate files, rollback preparation, actual sent requests, and preservation of unsuccessful attempts. The research distinguished a request prepared for sending, a request actually sent, a successful response, and successful task completion.

The later reading-workflow timing record is included as [selected request measurements](../evidence/reading-workflow.json). A request count or elapsed time alone is not a semantic grade. Likewise, a deployment manifest or test-controller pass is not proof of live model correctness.

## Integration and unfinished work

The wider plan combined a common coordinator, interchangeable local/API children, multiple input types, and a GUI/TUI entry point. CPU preparation, transport adaptation, and the limited vision acceptance did not complete that integrated product.

A remote adapter first failed when required workspace context was absent. A later workspace-bound check completed the recorded requests. The public [adapter result](../evidence/remote-adapter.json) omits account state and credentials and preserves the distinction between client attempts and provider-side receipt or cancellation. It is a historical functional check, not current provider guidance. [S09]

The local integration sequence included preflight holds, repeated preparation revisions, a quality mismatch on an early case, and a later setup failure while opening a monitoring snapshot. In that final diagnostic attempt, model generation had not started. The recorded cleanup did not turn the unexecuted diagnostic cases into passes. [S14, S17]

Monitoring and guard work also distinguished a process ID from a process identity, a reused ID from a surviving owned process, and resource release from a merely written success flag. Packaging and restoring an evidence archive verified preservation; it did not complete the feature being studied.

Still unfinished in the reviewed records: general multimodel acceptance, arbitrary GUI/TUI inputs, handwriting, audio/video and long-term reliability. Peripheral voice and USB-display findings are retained as [separate technical notes in the register](expanded-findings.md#performance-earlier-venice-work-and-peripheral-prototypes); no inference-accuracy claim is imported from them. Private branding assets are not distributed.

The project also drafted a separate evaluation for Japanese handwriting and mixed printed pages: independent human transcripts, source-level development/unseen splits, character error rate, exact number/unit/sign checks, and separate counts for false confirmation and appropriate abstention. The reviewed records do not show this evaluation being run. Crops from the same original page were to stay in the same split.

## Small reproducible improvement

The home-folder patch in [patches/](../patches/README.md) handles a path-expansion failure with a useful user-facing message. It was tested separately on the fetched upstream source. It is a small code contribution, not evidence that the broader research or OSS-program eligibility has been accepted upstream.

## What can be reused

The transferable result is a method: keep input and state explicit, record the boundary of every timer and success condition, preserve rejected approaches, and stop when a resource or evidence condition fails. The [measurement protocol](measurement-protocol.md) makes this method available without requiring the original workstation. The [episodic architecture project](https://github.com/ninja0427/Episodic-Agent-Architecture) is separate; these Strata results do not validate it.
