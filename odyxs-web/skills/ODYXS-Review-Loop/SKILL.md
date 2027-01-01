---
name: ODYXS-Review-Loop
description: >
  Closes the loop on a review or fix spec (.md): checks each requested item on the current build
  (Shipped / Partial / Missing / Regressed), then turns every fixed item into a permanent
  regression check and records it in a ledger. Use after applying a review, when asked "did the
  fixes land", "check the new build", "verify the review", "make sure it doesn't come back",
  "vérifie les corrections", or when the same issue appears in several review rounds.
metadata:
  author: ODYXS
  version: "1.0"
license: MIT
---

# Review loop

Boundaries: `ODYXS-Viewport-QA` runs the browser checks, `ODYXS-Viewport-QA` (overlays) fixes floating UI, `ODYXS-Testing` runs the project's suites, `ODYXS-Debugging` finds root causes. This skill decides what to check and records the result.

For a 3D or engineering review the verdicts and ledger work the same way; the guards are the engineering check scripts (`check_pipes.py`, `check_clash.py`, see `odyxs-engineering:ODYXS-Mechanical`).

## Inputs
- One or more review or spec `.md` files (checklist, priorities, acceptance criteria).
- The build to check: live URL, or local dev server.
- The ledger `docs/regressions.md` in the project, if it exists. Create it on the first locked item.

## 1. List the items
- Extract every requested fix with its acceptance check: page, state, viewport, selector, expected value.
- If an item has no measurable check, write one before testing. Mark it "check inferred".

## 2. Verify
- Run the project's checks (see Project notes).
- Run `ODYXS-Viewport-QA` on the states the spec names, and follow its overlays guide for overlay items. Where their scripts have no parity mode or hit test for a case, script that check with Playwright.
- Give each item one verdict: Shipped, Partial, Missing, Regressed. Include the measured value and a screenshot path. Never mark Shipped without opening that state.

## 3. Lock
- For each Shipped item, add a regression check where it fits: the project's geometry or QA script, a Vitest or Playwright test, or a unit test for logic.
- Add or update a ledger row: `ID | Finding | First seen (round/date) | Fixed (round/date) | Guard (file:test) | Status`.
- Run the guards. A guard that fails on an item marked fixed earlier is a Regressed item.

## Project notes

| Project | Run it | Checks | Where guards go |
|---|---|---|---|
| Financial Hub | `npx vite --port 5199`; signed-in views at `/dev/dashboard` and `/dev/newsletter` (development only) | `npm run check` (prints `ALL GREEN`); `python scripts/geometry_audit.py` with the dev server running (1440x900, 820x1180, 390x844; it answers `/api` itself) | `scripts/geometry_audit.py` for alignment and overlap, `tests/*.test.ts(x)` for logic and views |
| Revision Hub | `python build_site.py`, then `node dev/devserver.mjs` (port 8766) | `python tests/run_all.py` (prints `ALL GREEN`) | `tests/*_test.py` or `tests/*_test.js`, listed in `tests/run_all.py` |

Test the dev-only views on the dev server: they are not in a production build.

## Report
`Item | Priority | Verdict | Evidence | Guard added`, with the Regressed items listed first.
