---
name: odyxs-testing
description: >-
  Checking only. Open to run or write tests; fix a bug, crash, failing or flaky test; do a behavior-preserving refactor; write a Playwright Test suite; review a PR or diff only when asked; check a visible page across viewports, Night/Day and FR/EN; fix floating UI that overlaps or blocks clicks; verify that a review's fixes landed; or measure audio you cannot hear. Skip for producing sound (odyxs-sound), UI style numbers (odyxs-ui-rules-design), and SEO or page weight (odyxs-launch).
metadata:
  author: ODYXS
  version: "4.1"
license: MIT
---

# Testing

This skill is the only trigger. A guide below does not trigger on its own. Open a guide only when its row matches. Open more than one guide only when the task matches more than one row. If no row matches, open none.

## Code testing

| Open this guide only when | Read |
|---|---|
| The task is to run tests, write or update a test, prove a change, or report a result | `code/testing/GUIDE.md` |
| Something is broken, failing, flaky, or "ça marche pas": reproduce, isolate, fix, verify | `code/debugging/GUIDE.md` |
| The user explicitly asked to review a pull request or a diff | `code/code-review/GUIDE.md` |
| The task writes or fixes a Playwright Test suite (`@playwright/test`) | `code/playwright/GUIDE.md` |
| The task is a refactor, rename, move, extract, split, or cleanup that must not change behavior | `code/refactor/GUIDE.md` |

Do not open `code/code-review/GUIDE.md` because a change was made. Do not open `code/playwright/GUIDE.md` for a project's own Python browser tests or for a one-off page check. A refactor also opens `code/testing/GUIDE.md`.

## Visual testing

| Open this guide only when | Read |
|---|---|
| A visible page must be checked across viewports, themes, or languages, or the user says "vérifie le site" or "sur téléphone" | `visual/qa/GUIDE.md` |
| The task touches a modal, banner, dock, sheet, or sticky bar, or the complaint is overlap, a dead click, or trapped focus | `visual/overlays/GUIDE.md` |

A visible UI change opens `visual/qa/GUIDE.md`. It opens `visual/overlays/GUIDE.md` only when floating UI is involved.

## Review follow-up

| Open this guide only when | Read |
|---|---|
| A review or fix spec was applied, or the user asks whether the fixes landed | `review/GUIDE.md` |

## Audio testing

| Open this guide only when | Read |
|---|---|
| The task is to measure, compare, or critique sound, or to say how audio sounds | `audio/GUIDE.md` |

Paths inside a guide (`scripts/`, `references/`, `<this skill>`, `<skill>`) are relative to that guide's folder, not to this one.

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
