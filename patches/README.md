# Home-folder expansion error handling

This focused patch was prepared against upstream Strata commit `8db8753d55850a1e36cf61db19faf8f08fa90f30`.

`Path.expanduser()` can raise `RuntimeError` when a home directory cannot be resolved. The patch converts that error into the folder-validation function's existing user-guidance result, without creating or downloading anything. It includes regression cases for an unresolvable named home, missing Windows home variables, and a normal writable home.

- [Patch](strata-home-folder.patch)
- [Upstream MIT license](STRATA-LICENSE)

Earlier checks in this publication project used Windows build 22621 and Python 3.10.11. The unmodified source passed the normal case and failed both error cases. The changed source passed all three new cases. The folder suite ran 13 cases: 12 passed and one POSIX-only case was skipped. A clean-source `git apply --check` also passed. These are the recorded earlier checks, not a new GPU, Linux, macOS, or full-UI validation.

The patch has not been submitted or accepted upstream as part of this publication. Inspect the current upstream file before applying it to a different revision. Retain the upstream license and authorship when redistributing the affected source.
