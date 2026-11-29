# Maintainer walkthrough check

Checked on 2026-11-29 with Windows and Python 3.10.11, using the documented [CPU-only walkthrough](../docs/try-it.md).

- `python tools/summarize.py --check`: passed; the saved tables matched the published evidence and arithmetic.
- `python -m unittest discover -s tests -v`: all four saved-data tests passed.
- No model experiment, GPU workload, provider API, or live service was run.

This is an author-side check of the instructions, not a report of external adoption. Existing historical measurements and their limitations remain unchanged. Hash verification is available through `python tools/verify_manifest.py` after publication.
