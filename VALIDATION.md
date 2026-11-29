# Publication validation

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
