---
name: odyxs-dataviz
description: >
  Resilient charts and dashboards: empty and one-point data, several entries on one date, orphan
  grid cells, empty lists, readable values on touch, Night and Day. Use when building or fixing
  progress charts, the account dashboard, stats, analytics or admin dashboards, and for
  "graphique", "courbe", "tableau de bord", "statistiques".
metadata:
  author: ODYXS
  version: "2.0"
license: MIT
---

# Dataviz polish

## Where things live
- Revision Hub: the logged-in progress dashboard is the Account view (`#account`, `hub/hub.js`, `hub/hub.css`); history in `rh-history-v1`, synced to D1 `progress`. Course progress is shown as a **percentage only, never a count**. Admin stats: `acct/stats.mjs`.
- Financial hub (`ODYXS/ODYXS`): React charts with pure math modules tested by Vitest (`tests/chart-math.test.ts`, `client-portfolio-series.test.ts`, `donut-treemap-math.test.ts`…). Put data shaping in the math module and test it there.

## Test these datasets first
0 items, 1 item, 2 items, several on the same day, all equal values, one extreme outlier, 500 items.

## Rules
- [ ] **MUST** 0 items: an empty state saying what will appear and how. Lists and carousels too.
- [ ] **MUST** 1 point: a stat or milestone card, not a line chart with a lone dot.
- [ ] **MUST** Same date: aggregate (state the rule: last, average or sum) or space by time of day. No vertical drop-offs.
- [ ] **MUST** No orphan grid cell: change the column count or let the last card span the row.
- [ ] **MUST** Axis starts at 0 for bars; fixed 0-100 for percentages; all-equal values do not divide by zero.
- [ ] **MUST** Series differ by more than colour; values readable without hover (touch).
- [ ] **MUST** Legible in Night and Day, at 360 and 390px; labels not clipped in French.
- [ ] **SHOULD** `font-variant-numeric: tabular-nums` on figures; colours from the project's tokens.
<!-- Next three items adapted from Anthropic's data plugin (anthropics/knowledge-work-plugins), Apache-2.0, shortened: see NOTICE.md -->
- [ ] **MUST** No 3D charts. Panels meant to be compared share one scale; a second axis is labelled.
- [ ] **SHOULD** Pie or donut only under 6 categories; otherwise bars sorted by value unless the order is natural (months, stages).
- [ ] **SHOULD** A chart has a text alternative: its main finding in words, or a data table.

The full width matrix belongs to `ODYXS-Testing`: run it before calling UI work done. The widths named here are the minimum for a tiny copy change.

## Check
Render each test dataset (seed localStorage or fixtures), screenshot at 390 and 1280 in Night and Day, run the project's tests.

## Report
`Dataset | Viewport/Theme | Problem | Fix`, with screenshots.
