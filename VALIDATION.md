# Publication validation

## Disclosure update (30 November)

This revision names the Strata fork and the model packages used, explains the control vector recorded in saved settings, corrects O03 and BC22, and adds 36 register entries (A16–A23, BC32–BC46, S30–S38 and O26–O29) and one evidence file of synthetic Stage 1 tasks. The changes are listed in the [correction account](research/publication-corrections.md#disclosure-of-studied-systems-and-further-corrections), with new sources C65–C204 in the correction catalog. They followed one verbatim reading pass over the archive's Markdown, text and log documents: all 1,156 sections of 1,109 representative files were displayed and recorded against their hashes. 457 duplicate copies, 165 excluded files and non-document files such as JSON, code and binaries were outside that pass; selected JSON files were read separately. An AI assistant session read 427 sections and ten read-only AI sub-readers read 729; their reports were treated as secondary until the cited lines were checked. A transcript-level check that every section reached its reader unabridged was not run. No model, GPU, remote API or live service was started.

`evidence/expanded-diagnostics.json` gained the missing definition of arm S; no measured value changed. Each new catalog entry was generated from the retained original's bytes, and each reviewed line range was checked by tool to contain the cited wording. For the added entries, three read-only AI sub-readers collected the cited lines and their reports were treated as secondary until that check passed. The texts in `evidence/stage1-tasks-bc.json` reproduce the SHA-256 hashes recorded for them, and task C's expected output matches recalculation. After the update, `python tools/summarize.py --check`, `python tools/check_failure_evidence.py`, `python -m unittest discover -s tests -v` (four tests) and `python tools/verify_manifest.py` passed. A scan of the tracked files found no broken relative links among 110, no unparsable JSON among 19, no Japanese text outside the original synthetic inputs, and no new private-path or identifier pattern matches. The fork repository and the DeepSeek model page returned HTTP 200 on 30 November; that confirms availability, not equivalence with the historical builds.

For the disclosure changes (C65–C85), a separate read-only reviewer, using a different model from the writer, compared the changed text with the cited source lines. It found four issues: an inferred profile date stated as fact, an unattributed Qwen package name, an O03 wording broader than its sources and an unexpanded abbreviation. They were corrected, and the reviewer accepted the revised changes. For the added entries (A16–O29, C86–C204), the same reviewer opened cited lines for many of the rows, not all, and found seven issues, mostly wording broader than its sources and two omissions from the candidate list; they were corrected and the reviewer checked the corrections. The reviewer did not rerun the checks or recompute hashes.

## Correction status

The subsequent remaining-entry review corrected additional source subjects, conditions and run/version boundaries. Its changes are individually listed in the [correction account](research/publication-corrections.md#further-source-correspondence-corrections), with selected-source hashes and line ranges in the correction catalog. The earlier review approvals below remain historical; they do not certify this later revision. No new model experiment was run, and the original measurements and executable examples are unchanged.

A subsequent source review found chronology and execution-boundary errors (BC17 and BC28), an input-key proposal described too strongly (S24), omitted conditions, and Strata cases incorrectly placed in the Episodic repository. The corrected cases remain Strata research. Earlier review approvals below are historical and did not establish exhaustive coverage. This collection rests on selected-source review; the archive has not been exhaustively read, and omissions may remain.

For the correction, the publication scan found no matching sensitive-data patterns, syntax errors, missing relative links or non-English narrative. The table check and selected failure-evidence checks passed. Source hashes were recalculated for the correction catalog. These checks do not establish full source coverage or rerun historical model experiments. The executable examples, tests and original measurement files were not changed.

## Earlier expanded archive revision

The expanded register restores the original finding set and adds archive-derived context. It keeps historical results, reports, CPU fixtures, static inspection and unrun designs separate. The earlier studies and executable examples remain intact.

For this revision, `python tools/summarize.py --check`, `python tools/check_failure_evidence.py`, and `python -m unittest discover -s tests -v` passed; the unit suite ran four tests. A private preparation check matched the original finding IDs to public rows, recalculated retained-source hashes and sizes, checked selected A2/A3 arithmetic, and verified that the original source inventory metadata had not changed. Secret-pattern, English-narrative, syntax and relative-link scans also passed on the candidate.

The broader source review used five perspectives: coverage, failures/corrections, evidence, publication mapping and independent challenge. Safe archive members received byte/structure dispositions, and previously unseen Markdown was read directly or compared in full with an already-read representative. Selected native/transport records were reconstructed separately. This is not a claim that all raw code, logs, binary content or image frames were semantically read five times. The known sensitive bundle and private databases remained excluded. No historical inference experiment was rerun.

Separate read-only reviewers accepted the expanded public candidate after corrections to group denominators, duplicate-record wording, test-file changes, handled errors and vision-request counts. They checked the prose against retained evidence and preserved the earlier results. This acceptance covers publication content; GitHub delivery and upstream acceptance are separate checks.

## Reliability case-study update

The README and main report now foreground failure localization, source-only child input and attributed fallback. The earlier memory, timing and document findings remain available. New source entries S21-S24 identify the retained diagnostic and workflow records; `failure-localization.json` exports an allowlist of saved stage-review fields without source bodies or operational identities.

`python tools/check_failure_evidence.py` was run on Windows with Python 3.10.11. It checked the selected content/transport hash relationships and displayed the recorded JSON validity and finish status. Isolated negative checks removed a transport boundary and changed a content hash; both were rejected. These checks did not recompute withheld payload hashes, rerun the historical model or test a current Strata release. Existing table checks and unit tests also passed.

A separate read-only reviewer compared the selected fields with the retained source, checked the source hashes and narrative limits, and confirmed preservation of the earlier research. A missing-transport-boundary check was added following that review. This is publication preparation review, not independent reproduction of the original model experiments or upstream acceptance.

## Checks run for this release

Environment: Windows, Python 3.10.11. No GPU, model, remote API, or live service was started for these checks.

| Check | Result | Scope |
|---|---|---|
| `python -m unittest discover -s tests -v` | 4 passed | Saved-data classifications, pair-record consistency, and generated-table arithmetic |
| `python tools/summarize.py --check` | Passed during publication preparation | Tables match the included historical JSON |
| JSON and Python parsing | Checked by the publication preparation tool | Syntax only; not model correctness |
| Relative documentation links | Checked before publication | Repository-relative file targets |
| Public-tree scan | Checked before publication | Credential patterns, private paths, account/device identifiers, unexpected binaries, and English narrative |

The [test output](validation/unit-tests.txt) is retained. A scan is a scoped check, not proof that every possible secret pattern is detectable. Content review and source comparison are separate.

## Historical checks are separate

The GPU and workflow results in `evidence/` are archived observations, not newly executed experiments. Some raw logs and fixtures are not publicly available. The [home-folder patch](patches/README.md) has its own recorded Windows checks against a named upstream commit; no Linux/macOS or full UI claim is made.

## Independent review

A separate read-only reviewer checked the initial source mapping and numerical tables. It identified operational identifiers to remove, overbroad inventory wording, and omitted negative outcomes. Those findings were addressed in the publication draft. Final review status is recorded below when the final artifact set is checked.

Final artifact review: accepted for publication within the documented scope by the separate read-only reviewer. The review covered the public candidate, source correspondence, tables, failure reporting, privacy boundaries, and attribution. It did not individually audit every retained archive payload, rerun model experiments, or verify the later GitHub push.

## Integrity

`PUBLICATION-MANIFEST.json` records the public files after LF normalization. It excludes itself, `.git`, runtime output, and caches. Run `python tools/verify_manifest.py` to check the listed bytes. A matching hash demonstrates byte identity, not truth of a research claim.
