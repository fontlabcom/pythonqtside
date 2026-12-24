---
this_file: PLAN.md
---

## Issue 271 installer qualification

Get an independent review of the shared installer. Qualify ordinary provider
resolution and dependent scripts and extensions on macOS and
Windows. Preserve package contracts,
owner files and the existing native and paused-work limits.

# Forward plan

## Functional work order — 2026-11-14

Prioritize concrete namespace, overload and dialog adaptation failures seen by App/Glyport consumers. Keep inventories aligned with matching Echopy captures and native PythonQt; preserve object ownership and the measured QFileDialog behavior without adding another Qt binding.

Use small smoke checks and focused regressions for changed behavior and package boundaries. Keep the detailed acceptance tasks for a later testing pass. The pre-push gate runs the repository tests and a lint check.

Issue 123 implementation remains paused; its acceptance backlog below is preserved, not resumed. Keep qualified Issue 207 candidates distinct from canonical source, ordinary installed artifacts, native acceptance and publication. Issue 210 defines the future plugin split; Issue 211 retains follow-up checks.

## Native compatibility

Verify current inventory/routing against the supported FontLab PythonQt binding. Keep actual overloads, properties, virtuals, enums, ownership and callbacks host/build-specific. Standalone Qt6/PySide6 tests do not add a Qt6 backend inside FontLab. Never load a second Qt binding or create QApplication in the host.

Qualify the QFileDialog adapter with a real selection in
`examples/pyside2_dialog.py` with one native run at a time. Verify the
selected path and empty filter. Repeat the applicable widget checks in the
FontLab light theme and qualify the Windows fixture path.

## Artifact and cohort acceptance

Qualify clean genuine wheel/sdist builds, ordinary dependency resolution and installed origins with matching Echopy. Keep the scoped portability/licence change distinct from owner installation, actual PythonQt behavior and release/publication. The offline Python3.12 development environment does not qualify host-targeted arm64 Python3.11 behavior.

## Development checks

Use the README development environment for `./test.sh`. Qualify native runtime
and installed package origins in FontLab's Python 3.11, with arm64 on Apple Silicon.

## Review, integration and cleanup

Use the detailed open tasks in [TODO.md](TODO.md) as the acceptance checklist. Complete one scoped MVP, then run the exact repository checks and unchanged 80% gate for each complete changed production module. Keep source, genuine artifacts, ordinary origins and native behavior separate. Obtain independent review before a milestone commit/push and verify the actual remote head. Reconcile concurrent source and all callers before main integration. Preserve recovery/unique work and fresh owner/worktree attachments before obsolete branch/file cleanup. Update TODO/PLAN and record only scoped verified results in CHANGELOG. Do not drive the owner's FontLab or install into its user folder from this proposal.

## Published documentation checks

Check the light-theme menu and footer on the [published site](https://code.fontlab.com/pythonqtside/).
