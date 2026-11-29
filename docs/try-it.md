# Try the published evidence without a GPU

This walkthrough checks saved data and calculations. It does not rerun the historical model experiments or establish that their conclusions hold on your machine.

## Get a separate copy

Install Git and Python 3.10 or later. The checks use only Python's standard library. In a terminal:

```sh
git clone https://github.com/ninja0427/strata-llm-lab.git
cd strata-llm-lab
git rev-parse HEAD
python --version
```

If Python is named `python3` on your system, use that name for the Python commands below. Keep the commit and Python version for your report. No model download, provider account, GPU, or API key is needed. The clone needs network access; the checks below do not.

## Check the saved results

```sh
python tools/summarize.py --check
python tools/check_failure_evidence.py
python -m unittest discover -s tests -v
python tools/verify_manifest.py
```

The summary check should print `PASS: tables match archived evidence and rate arithmetic`. The tests should end with `OK`, and the manifest check should report that the listed files match. A mismatch is useful evidence: keep the error and the tested commit rather than editing the tables until the check passes.

The failure-evidence check displays the recorded JSON validity and completion status, then checks the selected hash relationships. It does not recompute hashes of withheld original payloads or reproduce the model failure. Read the [reliability case studies](../research/reliability-case-studies.md) alongside this output.

Read [measurement tables](../research/measurement-tables.md) alongside the [measurement protocol](../research/measurement-protocol.md). Choose one result and check whether its timer, cache state, success condition, and limits are clear enough to interpret. An unclear explanation is worth reporting even when every command passes.

## Share the result

- Use the [reproduction report](https://github.com/ninja0427/strata-llm-lab/issues/new?template=reproduction-report.md) for these checks, an unsuccessful attempt, or a separate model experiment. State which kind of work you performed.
- Use the [usage report](https://github.com/ninja0427/strata-llm-lab/issues/new?template=usage-report.md) if a protocol, tool, or finding helped with a real task. Explain the task and what changed; an intended use is different from an observed result.

Include the commit, OS, Python version, commands, expected result, and observed result. Share only redacted excerpts. Do not upload credentials, personal paths, private prompts, customer data, or model weights. A GitHub account is needed to open an issue.

If you run a new model experiment, label it as your own measurement and include your model/version, engine version, hardware, settings, and success criteria. Different conditions are a comparison, not an exact reproduction. Do not change a live service or erase existing work just to match the historical setup.

The [maintainer walkthrough check](../validation/walkthrough.md) records the environment in which these instructions were checked. Your report should name your own tested environment.
