---
name: ODYXS-Testing
description: >-
  All checking: code tests, debugging (bug, crash, "ça marche pas"), safe refactors, Playwright, PR or diff review when asked, visual pages (phone/PC, Night/Day, FR/EN, colliding modals and docks), review-fix follow-up, and audio you cannot hear. Use for "test", "E2E", "refactorisation", "vérifie le site", "sur téléphone", "can't click", "did the fixes land", "écoute", LUFS. Not for producing sound (ODYXS-Sound).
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
| Something broken, failing or flaky: reproduce, isolate, fix, verify | `code/debugging/GUIDE.md` |
| Review a pull request or a diff, only when asked | `code/code-review/GUIDE.md` |
| Playwright Test suites: fixtures, reporters, flaky tests, CI | `code/playwright/GUIDE.md` |
| Refactor, rename, move, extract, split, cleanup (read `testing` too for the runner) | `code/refactor/GUIDE.md` |

## Visual testing

| Task | Read |
|---|---|
| Check a page across viewports, themes and languages; phone vs PC parity; audit a live site | `visual/qa/GUIDE.md` |
| Modals, dialogs, cookie banner, prompts, docks, sheets, sticky bars; overlap, dead clicks, trapped focus (the hit test uses the `qa` script) | `visual/overlays/GUIDE.md` |

Paths inside a guide (`scripts/`, `references/`, `<this skill>`, `<skill>`) are relative to that guide's folder, not to this one.

## Review follow-up

| Task | Read |
|---|---|
| Check that each item of a review or fix spec landed, and lock it with a regression check | `review/GUIDE.md` |

## Audio testing

| Task | Read |
|---|---|
| Listen, measure, compare or critique sound and a video's audio | `audio/GUIDE.md` |

## Always, even if no guide is read
- Never claim "tests pass" without running them in this turn. Tests not run: say so.
- Never claim a visual pass for a state you did not open. Report what was not checked.
- A refactor changes structure, never behavior. Baseline the tests first; red baseline: stop and report.
- Grep every usage before renaming or moving. Never rename a saved-progress key (`rh-hub-v1`, `bs-word-v1`, `rh-history-v1`).
- Stop and ask before renaming a public URL, storage key, API route or Supabase schema object.
- Stacking values come from the project z-index scale; never add literals such as `9999`.
- Never auto-open a prompt on the login view, during a quiz or exam, or right after a failing score.
- Never say how audio sounds without measuring it. Sending audio to an outside model needs the user's explicit consent.
- No fix without a repro or failing test first.
- Review a pull request or diff only when asked.
