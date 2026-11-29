# Publication validation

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
