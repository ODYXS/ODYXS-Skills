---
name: ODYXS-Testing
description: >-
  Testing and safe refactoring. Use when adding or changing behavior, fixing a bug, before saying a task is done, or for any refactor, rename, move, extract, split or cleanup that must not change behavior. Triggers: test, pytest, playwright, node test, run_all, coverage, regression, verify, ALL GREEN, renommer, refactorisation, nettoyage. Not for finding a root cause (ODYXS-Debugging).
license: MIT
---

# Testing and refactor safety

Read the guide for the task before you act; read more than one when the task spans them.

| Task | Read |
|---|---|
| Run or write tests, prove a change, report a result | `testing/GUIDE.md` |
| Refactor, rename, move, extract, split, cleanup (read `testing` too for the runner) | `refactor/GUIDE.md` |

Paths inside a guide (`scripts/`, `references/`, `<this skill>`, `<skill>`) are relative to that part folder, not to this one.

## Always, even if no guide is read
- Never claim "tests pass" without running them in this turn. Tests not run: say so.
- A refactor changes structure, never behavior. Baseline the tests first; red baseline: stop and report.
- Grep every usage before renaming or moving. Never rename a saved-progress key (`rh-hub-v1`, `bs-word-v1`, `rh-history-v1`).
- Stop and ask before renaming a public URL, storage key, API route or Supabase schema object.
