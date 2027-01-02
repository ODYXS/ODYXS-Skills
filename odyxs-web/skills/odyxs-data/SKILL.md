---
name: odyxs-data
description: >-
  Charts and outside data. Open for charts, progress curves, stats and dashboards, including empty or one-point data; or for an external API, feed, cron, cache, import or AI parser, and for data that is old, wrong or missing. Skip for login and deploys (odyxs-backend).
metadata:
  author: ODYXS
  version: "3.1"
license: MIT
---

# Data and dataviz

This skill is the only trigger. A guide below does not trigger on its own. Open a guide only when its row matches. Open both when a chart reads an outside source.

| Open this guide only when | Read |
|---|---|
| The task builds or fixes a chart, progress curve, stats view, or dashboard | `charts/GUIDE.md` |
| The task adds or changes an external API, feed, cron, cache, import, or AI parser, or data is old, wrong, or missing | `integrity/GUIDE.md` |

Paths inside a guide (`scripts/`, `references/`, `<this skill>`, `<skill>`) are relative to that part folder, not to this one.

## Always, even if no guide is read
- Never invent a value. Missing data is shown as "Not available", or labelled as an estimate with its basis.
- A fallback or stale feed is labelled as such, never passed off as fresh.
- Data checks are read-only by default: no deploy or config change without being asked.
- Private inputs of AI extraction are not stored or logged.
