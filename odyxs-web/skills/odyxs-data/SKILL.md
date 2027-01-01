---
name: odyxs-data
description: >-
  Charts, dashboards and outside data: empty and one-point data, readable values, provider fallbacks, cache lifetimes, stale feeds, missing values, AI extraction accuracy. Use for charts, stats, admin dashboards, APIs, feeds, crons, caches, imports, and for "graphique", "tableau de bord", "statistiques", "pas à jour", "données obsolètes", "stale", "not available". Not for auth or deployment (odyxs-cf-supabase).
metadata:
  author: ODYXS
  version: "3.0"
license: MIT
---

# Data and dataviz

Read the guide for the task before you act; read more than one when the task spans them.

| Task | Read |
|---|---|
| Charts, progress curves, stats, dashboards, empty states | `charts/GUIDE.md` |
| External API, feed, cron, cache, import, AI parser; data old, wrong or missing | `integrity/GUIDE.md` |

Paths inside a guide (`scripts/`, `references/`, `<this skill>`, `<skill>`) are relative to that part folder, not to this one.

## Always, even if no guide is read
- Never invent a value. Missing data is shown as "Not available", or labelled as an estimate with its basis.
- A fallback or stale feed is labelled as such, never passed off as fresh.
- Data checks are read-only by default: no deploy or config change without being asked.
- Private inputs of AI extraction are not stored or logged.
