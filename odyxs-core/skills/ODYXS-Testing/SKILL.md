---
name: ODYXS-Testing
description: >-
  Code and visual testing. Code: tests, regression, refactor, rename, before saying a task is done. Visual: pages across phone/PC, Night/Day, FR/EN, overflow, contrast, colliding modals, toasts, docks. Use for "test", "run_all", "refactorisation", "compare PC to phone", "sur téléphone", "vérifie le site", "can't click", "ça passe derrière". Not for root causes (ODYXS-Debugging) or Playwright suites (ODYXS-Playwright).
metadata:
  author: ODYXS
  version: "4.0"
license: MIT
---

# Testing

Read the guide for the task before you act; read more than one when the task spans them. A UI change needs both parts.

## Code testing

| Task | Read |
|---|---|
| Run or write tests, prove a change, report a result | `code/testing/GUIDE.md` |
| Refactor, rename, move, extract, split, cleanup (read `testing` too for the runner) | `code/refactor/GUIDE.md` |

## Visual testing

| Task | Read |
|---|---|
| Check a page across viewports, themes and languages; phone vs PC parity; audit a live site | `visual/qa/GUIDE.md` |
| Modals, dialogs, cookie banner, prompts, docks, sheets, sticky bars; overlap, dead clicks, trapped focus (the hit test uses the `qa` script) | `visual/overlays/GUIDE.md` |

Paths inside a guide (`scripts/`, `references/`, `<this skill>`, `<skill>`) are relative to that guide's folder, not to this one.

## Always, even if no guide is read
- Never claim "tests pass" without running them in this turn. Tests not run: say so.
- Never claim a visual pass for a state you did not open. Report what was not checked.
- A refactor changes structure, never behavior. Baseline the tests first; red baseline: stop and report.
- Grep every usage before renaming or moving. Never rename a saved-progress key (`rh-hub-v1`, `bs-word-v1`, `rh-history-v1`).
- Stop and ask before renaming a public URL, storage key, API route or Supabase schema object.
- Stacking values come from the project z-index scale; never add literals such as `9999`.
- Never auto-open a prompt on the login view, during a quiz or exam, or right after a failing score.
