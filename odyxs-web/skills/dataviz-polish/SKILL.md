---
name: dataviz-polish
description: >
  Resilient charts and dashboards: one-point and empty data, several entries on
  one date, orphan grid cells, empty carousels. Use when building or fixing
  progress charts, analytics or admin dashboards.
metadata:
  author: ODYXS
  version: "1.0"
license: MIT
---

# Dataviz polish

## Test these datasets first
0 items, 1 item, 2 items, several on the same day, all equal values, 500 items.

## Rules
- [ ] **MUST** 0 items: an empty state saying what will appear and how. Carousels and lists too.
- [ ] **MUST** 1 point: a stat or milestone card, not a line chart with a lone dot.
- [ ] **MUST** Same date: aggregate (state the rule: last, average or sum) or space by time of day. No vertical drop-offs.
- [ ] **MUST** No orphan grid cell: change the column count or let the last card span the row.
- [ ] **MUST** Axis starts at 0 for bars; a fixed 0-100 for percentages.
- [ ] **MUST** Series differ by more than colour; values readable without hover (touch).
- [ ] **SHOULD** `font-variant-numeric: tabular-nums` on figures; legible in light and dark at 390px.

## Report
Screenshot each test dataset. `Dataset | Problem | Fix`.
