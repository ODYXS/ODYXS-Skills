---
name: ODYXS-Viewport-QA
description: >-
  Browser QA across viewports, Night/Day and FR/EN, and fixes for colliding floating UI: overflow, clipped text, contrast, phone vs PC parity, modals, toasts, cookie banner, docks, sheets. Use before calling frontend work done, or for "compare PC to phone", "sur téléphone", "vérifie le site", "can't click", "ça passe derrière", "ça cache". Not for Playwright test suites (ODYXS-Playwright) or 3D geometry.
metadata:
  author: ODYXS
  version: "4.0"
license: MIT
---

# Viewport QA and overlay guard

Read the guide for the task before you act; read more than one when the task spans them.

| Task | Read |
|---|---|
| Check a page across viewports, themes and languages; phone vs PC parity; audit a live site | `qa/GUIDE.md` |
| Modals, dialogs, cookie banner, prompts, docks, sheets, sticky bars; overlap, dead clicks, trapped focus (the hit test uses the `qa` script) | `overlays/GUIDE.md` |

Paths inside a guide (`scripts/`, `references/`, `<this skill>`, `<skill>`) are relative to that part folder, not to this one.

## Always, even if no guide is read
- Never claim a pass for a state you did not open. Report what was not checked.
- Stacking values come from the project z-index scale; never add literals such as `9999`.
- Never auto-open a prompt on the login view, during a quiz or exam, or right after a failing score.
