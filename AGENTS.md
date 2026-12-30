---
this_file: AGENTS.md
---

# pythonqtside: agent guide

A PySide-style Qt 5 API over FontLab's native PythonQt, with `run_app` for
unchanged PySide2 scripts. No second Qt binding.

## Owner priority: functional progress first (2026-11-15)

Future agents must make large, swift advances in working functionality. Prioritize visible user problems and useful, coherent feature increments. This instruction sets the work order and supersedes older requirements to complete exhaustive testing or build test infrastructure before ordinary implementation.

Keep packages coherent and compatible. Check shared APIs, imports and lazy aliases, data formats, dependency direction, object ownership and lifetime, installers, launchers and examples. Update affected providers and consumers together; preserve existing supported behavior and avoid dependency cycles.

During implementation, use the smallest meaningful smoke checks and focused regression tests for the changed behavior and affected package boundaries. Detailed testing, exhaustive coverage, broad performance studies and full acceptance matrices can follow in a later testing pass. Do not let test harnesses, sandbox/supervisor design, repeated unchanged suites, evidence machinery or review paperwork become the main project. Build such infrastructure only when a concrete functional defect or necessary safety constraint requires it.

Record deferred checks and known limits plainly. Do not call untested native, installed or published behavior verified. Keep existing mandatory delivery hooks, preservation rules, licence/privacy obligations, repository exclusions and explicit native/publication holds intact. When one action is held, continue other authorized functional work instead of expanding unrelated infrastructure.

Choose the next substantial useful feature or shared fix and carry its affected providers and consumers together. Timebox supporting investigation; once focused checks establish a usable increment, continue functionality work. Queue detailed testing for a later pass with its concrete remaining checks instead of letting test infrastructure displace product delivery.

## Layout

`src/pythonqtside/` holds namespace routing and the app runner; the inventory and
adapter generators are in `src/pythonqtside/tooling/`, their JSON output beside the
package. `examples/` holds runnable fixtures, `tests/` covers routing, adapters,
the runner and packaging. `src_docs/md/pythonqt-compatibility.md` states the
limits; the sdist carries that page byte for byte.

## Commands

- Set up the development environment from the README (`pytest>=8` and a matching
  Echopy), then `./test.sh` (`uv run --no-sync python -m pytest`).
- Docs: with the Python 3.13 environment from `src_docs/requirements.txt`,
  `sh src_docs/build.sh`, then `python -m unittest discover -s tests_docs -v`.
  Never edit `docs/` by hand. Check the
  [published site](https://code.fontlab.com/pythonqtside/).

## Rules

- Python 3.11 or later, `fontlab-echopy>=0.1.0`. Native checks use FontLab's
  Python 3.11 (arm64 on Apple Silicon). The offline Python 3.12 environment does
  not prove host behaviour.
- Keep inventories and routing matched to real PythonQt/Echopy captures. Tests
  with standalone PySide6 say nothing about Qt inside FontLab. Never load a second
  Qt binding or create a QApplication in the host.
- Regenerate `_*.json` with the tooling modules; do not edit or reformat them.
- Keep object ownership and the measured QFileDialog behaviour.

## Safety and scope

Read the workspace `AGENTS.md` and `DECISIONS.md` (above this repository) first;
this file adds the repository's own guidance.

- FontRig and TypeRig-Icons are excluded: never read, search, run Git in or
  write to them. TypeRig may be read as a reference; never write to it, and never
  copy its code here without its licence.
- Preserve owner checkouts, branches, indexes, tags, licences, sealed reports,
  archives, recovery data and private data. Never edit, `reset`, `clean`, `stash`,
  pull, rebase or switch an owner's or another agent's checkout. Read Git there
  with `GIT_OPTIONAL_LOCKS=0` and `--no-optional-locks`.
- Do not run a formatter over the repository: some files (such as `install.vfpy`
  and generated data) are pinned by their hash.
- Do not add credentials, private configuration or machine
  paths to the repository.
- Commit, push and tag only when the owner's task asks for it. Never force-push,
  rewrite history or use `--no-verify`.
- The canonical checkout is linked into the owner's FontLab, so a merge there is
  live at the next FontLab start. Work in an isolated clone or worktree. Into the
  FontLab user folder install only released, gated packages, and record the
  previous distribution first so that it can be restored.
- Paused by the owner: Issue 123. Do not restart it. Reconcile the Issue 207
  candidate with later source before promoting it.
- Report FontLab, FontGate, pyfontgate and Proteus defects only as detailed
  issues in [fontlab/fl](https://github.com/fontlab/fl/issues), with suggested code
  changes in the issue. Do not open pull requests there. Never edit the local C++
  source snapshot.

## Live font testing in FontLab (owner instruction, 2026-11-10)

Test, verify and edit in the font that is open in FontLab 9. Don't hold back
because the owner might be working on it. Just work in it. If no font is open,
open a VFJ from `~/Desktop` first (File > Open, or `fontlab.flPackage(path)`
and `flWorkspace.instance().addPackage`). Those VFJs are for agents. Add glyphs,
kerning pairs, elements, contours, masters or anything else the test needs,
and save the files when that helps. This replaces older rules that required an
empty FontLab session or forbade editing open fonts. The serialized
native lock still applies: one native run at a time. Don't quit or restart
FontLab, and don't close fonts from Python, because that has crashed the host.

Never change FontLab preferences, Output folders or global update queues, and do
not clear the Output panel.

## Delivery

Read [PLAN.md](PLAN.md), [TODO.md](TODO.md) and [WORK.md](WORK.md) before work.
Make the smallest complete change for one named task. Find all callers, tests,
fixtures, exports and documentation first. Use graph impact analysis before you
edit a symbol and graph change analysis before you commit; confirm stale or
unknown results against the source. Keep the unchanged 80% coverage gate for each
complete changed production module, and get an independent review before a
milestone commit.

After each round of important changes, integrate it into `main`: fetch
`origin/main`, build on top of it in an isolated branch or worktree, keep both our
work and teammates' work, never discard upstream commits, stage only the reviewed
change, run the checks on the merged result, push, and verify
the remote head and the CI run. A local tracking ref is not proof of delivery.

The workspace `pre-push` hook runs `bash .metaswarm/quality.sh coverage REPO_DIR NAME`
(it sits in the folder that holds the repositories). It refuses uncommitted
changes, looks for new lint errors and runs the tests against the neighbouring
repositories. Keep this and every installed hook active.

Release with `./release.py`: `uvx gitnextver` commits and tags, `./build.py` builds the
tag, then the branch and the tag are pushed together. Every pushed `vX.Y.Z` tag starts
`release.yml`, which makes the GitHub release and publishes to PyPI by trusted publishing.
No PyPI token is needed. `./publish.py` does the same and waits for PyPI; it also repeats a
failed release. The tag is made before the push, so run the gate by hand first. Release
FontLab App before a package that needs a newer App.

Then move verified items from TODO to [CHANGELOG.md](CHANGELOG.md), update PLAN and
continue with the next TODO item until the list is clear; owner pauses stay in force.

Record verified work in [CHANGELOG.md](CHANGELOG.md). [TODO.md](TODO.md) is a
flat list of open checks; [PLAN.md](PLAN.md) holds the larger remaining work.
Keep unrun native and artifact checks open. Before you remove a branch or file,
prove it is integrated, keep unique work recoverable and check for attached
worktrees. `install.vfpy` is shared: keep it byte-identical in every installer
repository.

For delegated work use one writer per worktree and a separate read-only reviewer
(`superpowers:subagent-driven-development`); `codex-delegate` suits bounded tasks.
Delegates never commit, push or tag.
