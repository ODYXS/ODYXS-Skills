---
name: odyxs-ui-rules-design
description: >-
  UI craft numbers, and showcase landing pages. Open craft when building, styling, or auditing UI or CSS, including spacing, radii, hit targets, and motion. Open landing only for a brand, product, restaurant, portfolio, or storytelling page. Skip landing for dashboards, app screens, and the ODYXS liquid-glass style.
metadata:
  author: ODYXS
  version: "3.1"
license: MIT
---

# UI craft

This skill is the only trigger. A guide below does not trigger on its own. Open a guide only when its row matches.

| Open this guide only when | Read |
|---|---|
| The task builds, styles, or audits UI or CSS: spacing, rails, radii, hit targets, AI-looking UI, motion, or jank | `craft/GUIDE.md` |
| The task designs or redesigns a brand, product, restaurant, portfolio, or storytelling page | `landing/GUIDE.md` |

A landing page also opens `craft/GUIDE.md` for the numbers. A dashboard or app screen opens `craft/GUIDE.md` only, never `landing/GUIDE.md`. If the request says "in the ODYXS style", "with my design", or "Revision Hub style", ODYXS-Architecture wins and `landing/GUIDE.md` stays closed.

Paths inside a guide (`scripts/`, `references/`, `<this skill>`, `<skill>`) are relative to that part folder, not to this one.

## Always, even if no guide is read
- The host design system and tokens win. "In the ODYXS style", "with my design" or "Revision Hub style": ODYXS-Architecture wins.
- Never disable zoom, never a bare `outline: none`, and motion stops under `prefers-reduced-motion`.
- Never invent facts, prices or reviews for a page: use visibly marked placeholders.
