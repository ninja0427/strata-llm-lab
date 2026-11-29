# Contributing reports and small improvements

Start with [the walkthrough](docs/try-it.md). A useful contribution can be a calculation check, a confusing instruction, a failed attempt, or a concrete use of a measurement protocol.

## Report the actual result

Search [existing issues](https://github.com/ninja0427/strata-llm-lab/issues) before opening a report. Include the tested commit, environment, exact commands or steps, expected result, observed result, and a minimal public example when possible. Do not rerun silently until a failure disappears; explain any retries. Keep saved-data checks separate from new model measurements.

Disclose whether you are an independent user, a project author, or testing at someone's request. An assisted test can be useful, but it is not evidence of independent adoption. A star, download, bot check, or self-test is not a verified use case.

Reports and unsuccessful outcomes are welcome without an endorsement. Never include credentials, private conversations, personal paths, customer material, or unlicensed fixtures. A link to a public artifact and a redacted excerpt are enough to start.

## Record use and follow-up

The [evidence register](research/community-evidence.md) links to reports and records their verification state. Maintainers should preserve the original report, record corrections separately, and distinguish the reporter's statement from a result independently checked on a named version. Ask for explicit permission before quoting a report as a testimonial; a report is not promotional consent.

For a fix, keep the change focused, explain its link to the report, and test the changed behavior plus relevant existing behavior. A proposed fix, a merged fix, and a reporter-confirmed improvement are separate milestones. Do not rewrite historical observations to match a later implementation.

## Publication manifest

For a documentation or code contribution, identify changed files. Maintainers update `PUBLICATION-MANIFEST.json` after reviewing those files and run `python tools/verify_manifest.py`. A hash match checks file identity, not a research claim.
