> Guide of `ODYXS-Testing`. This file is not a skill and does not trigger on its own.
>
> **Open when** something is broken, failing, throwing, flaky, crashing, or behaving differently than expected, including "ça marche pas".
>
> **Skip when** the task is a planned refactor, a review nobody asked for, or a new feature with no failure.
>
> **Also open** `code/testing/GUIDE.md` before claiming the fix is verified.


# Debugging protocol

Do the steps in order. Do not edit code before step 1 produces a repro.

## 1. Reproduce
- [ ] Get the exact symptom: message, input, page, width, language, theme (Night or Day).
- [ ] Reproduce it yourself with a command, a failing test, or a Playwright/browser step. Write the repro down.
- [ ] Cannot reproduce: stop and ask for missing info. Do not guess a fix.
- [ ] Turn the repro into a failing test when the project has a runner (see the `ODYXS-Testing` skill). If a test is impractical (visual glitch), keep the exact manual repro steps.

## 2. Isolate
- [ ] Read the error and the real trace first. Do not assume.
- [ ] Narrow: which file, function, input, commit. `git log -p -- <file>` and `git bisect` when it used to work.
- [ ] Grep every caller of the suspect function before deciding where the root cause is.
- [ ] State one hypothesis, then test it with a log or an assert. Remove temporary logging after.
- [ ] For deep traces, read every frame and correlate logs by timestamp before guessing.

- [ ] Find a similar path in the codebase that works and list every difference from the broken one.
- [ ] Several layers (page, Cloudflare Function, Supabase): log what enters and leaves each one, run once, and see where it breaks. Print secrets and env vars as SET or UNSET, never their value.
<!-- The two items above are adapted from obra/superpowers by Jesse Vincent, MIT: see NOTICE.md -->

## Geometry and 3D model bugs
- [ ] Reproduce the defect as a script check (measured gap, overlap, clearance), not a screenshot alone.
- [ ] Inspect geometry before materials or textures.
- [ ] Mechanical checks belong to `odyxs-engineering:ODYXS-Mechanical` (checks) when installed.

## 3. Fix
- [ ] Fix the root cause once, in the shared code, not each symptom.
- [ ] Smallest diff that fixes it (ponytail). No drive-by refactors.
- [ ] Keep error handling and validation when moving code.
- [ ] Never rename saved-progress keys or change stored data shapes to fix a display bug.

## 4. Verify
- [ ] The failing test or repro now passes.
- [ ] Nearby suites still pass (run the filtered suite, then the full one before "done").
- [ ] Project-specific: rebuild (`python build_site.py`) before testing the website; test 360, 390, 1280 px and French if the text changed.
- [ ] Report: root cause in one line, what changed, the command that proves it.

The full width matrix belongs to `ODYXS-Testing`: run it before calling UI work done. The widths named here are the minimum for a tiny copy change.

## Stop and ask when
- [ ] Two different fixes failed for the same repro: the model of the bug is wrong, re-isolate.
- [ ] The cause is an environment issue (missing dependency, network, permissions, credentials): report it, do not work around it.
- [ ] The fix would change behavior users rely on, or touch production, a migration or a push to `main`.

## Report format
```
REPRO: <command or steps>
ROOT CAUSE: <one line>
FIX: <files and what changed>
VERIFIED: <command and result>
```
