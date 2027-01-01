---
name: odyxs-claims
description: >
  Checks user-facing claims and disclaimers: one disclaimer per surface placed consistently,
  estimates and projections labelled as such with their basis, no promissory or advice wording,
  and help (i) bubbles only where they add information. Use when adding or changing projections,
  estimates, recommendations, AI-generated text, prices, results or legal text, and for
  "disclaimer", "not financial advice", "estimation", "prévision", "bulles (i)".
metadata:
  author: ODYXS
  version: "1.0"
license: MIT
---

# Claims and disclaimers

Boundaries: wording style follows `ODYXS-Unslop-Writing` when asked; translations follow `ODYXS-I18n-FR-EN`; legal text must match what the code does (`ODYXS-Security-Review`, privacy).

This skill proposes wording. It never rewrites user-facing or legal text on its own: apply a change only after the user accepts it. It is not legal advice and does not replace a lawyer.

## Rules
- [ ] Each surface that shows a projection, recommendation or AI output has exactly one visible disclaimer, in the same place and wording as the others.
- [ ] The legal page says the same thing as the in-app disclaimers.
- [ ] Estimated, inferred or derived values carry a visible "estimated" label and what they were worked out from.
- [ ] No wording that promises an outcome or tells the user to buy or sell.
- [ ] A help bubble exists only if it explains something not already visible. Count bubbles per screen and report screens with more than the project limit (default 2 per screen; a project may set its own).
- [ ] Numbers, currencies and percentages use one format per site.

## Project notes
- Financial Hub: `references/financial-hub.md`.

## Report
`Screen | Text | Problem | Suggested wording`
