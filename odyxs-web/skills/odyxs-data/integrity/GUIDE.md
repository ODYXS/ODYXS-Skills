---
name: odyxs-data-integrity
description: >
  Keeps data that comes from outside sources correct and current: provider fallback order,
  timeouts, cache lifetimes, stale or fallback feeds, missing values shown as "not available"
  instead of invented, and accuracy checks for AI extraction (for example reading a screenshot).
  Use when adding or changing an external API, feed, cron, cache, import or AI parser, when data
  looks old, wrong or missing ("pas à jour", "données obsolètes", "not available", "stale"),
  or before deploy of a data feature.
metadata:
  author: ODYXS
  version: "1.0"
license: MIT
---

# Data integrity

Boundaries: auth, secrets, RLS and deployment follow `odyxs-cf-supabase`; prompts for AI features follow `odyxs-prompt-engineer`; charts of the data follow `../charts/GUIDE.md`.

## Rules
- [ ] Every external call has a timeout and a typed failure. When all providers fail, return an error, never a made-up value.
- [ ] The fallback order is written down in one place and matches the code.
- [ ] Each cached data type has a written lifetime; errors are not cached as if they were data.
- [ ] A missing field is `null` and shown as "Not available", never estimated, unless the UI labels it as an estimate and gives its basis.
- [ ] Every displayed dataset carries its source time; the page label matches the API timestamp.
- [ ] A fallback feed is visible as such (mode or label), never passed off as the fresh source.
- [ ] Scheduled jobs: check the schedule, the last successful run, and where the result is stored.
- [ ] AI extraction: keep a fixture set with expected answers; score each field; inferred values are flagged as estimates; private inputs are not stored or logged.

## Check
Read-only by default: no deploy and no config change without being asked.
1. Read the code first: it wins over the README and over any reference here.
2. Call each data endpoint and record timestamp, mode and missing fields. Stay under the rate limits.
3. Compare with the documented fallback order and lifetimes.
4. For AI extraction, run the fixture set and compare with the previous score. No fixture set: say so, do not report a score.

## Project notes
- Financial Hub: `references/financial-hub.md`.

## Report
`Feed/Endpoint | Timestamp | Mode | Age | Missing fields | Status | Likely cause`
