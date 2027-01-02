---
name: ODYXS-Software
description: >-
  Work in desktop software: Excel financial models (revenue, unit economics, scenarios, sensitivity, pivots, data cleaning, formula audit), finance and accounting close work (statements, variance, reconciliation, journal entries, audit, SOX), and Blender 3D rebuild and photoreal renders. Use for "Excel", "modèle financier", "clôture", "rapprochement", "reconstruis dans Blender", "rendu réaliste". Not for web charts (ODYXS-Data).
license: MIT
metadata:
  author: ODYXS; Excel guides by https://github.com/andreworia/claude-excel-skills
---

# Software

Paths inside a guide are relative to that guide's folder.

## Blender

Read `blender/GUIDE.md`: it routes to the build and render guides. Geometry checks come from `ODYXS-Mechanical` (`odyxs-engineering` pack).

## Finance and accounting

| Task | Read |
|---|---|
| Income statement, balance sheet, cash flow, with flux analysis | `finance/financial-statements/GUIDE.md` |
| Explain budget or period variances, waterfalls | `finance/variance-analysis/GUIDE.md` |
| Reconcile accounts: GL to bank or subledger | `finance/reconciliation/GUIDE.md` |
| Prepare a journal entry | `finance/journal-entry/GUIDE.md` |
| Journal entries with support and review checks | `finance/journal-entry-prep/GUIDE.md` |
| Month-end close calendar and checklist | `finance/close-management/GUIDE.md` |
| Audit testing, samples, workpapers | `finance/audit-support/GUIDE.md` |
| SOX control testing | `finance/sox-testing/GUIDE.md` |

Apache-2.0, from Anthropic's finance plugin: see `finance/LICENSE` and `finance/CHANGES.md`. Not professional accounting advice: a qualified person reviews the output.

## Excel

Read only the guide for the task.

| Task | Read |
|---|---|
| Plan a model: tabs, naming, colours, number and print formats | `excel/model-architecture-template/GUIDE.md` |
| Split a model into input, calculation and output tabs | `excel/inputs-calcs-outputs-design/GUIDE.md` |
| Register assumptions with source, Bull/Bear values and owner | `excel/assumption-registry-builder/GUIDE.md` |
| Clean pasted or exported data: mixed formats, blanks, duplicates | `excel/data-cleaning-for-excel/GUIDE.md` |
| Audit formulas: hardcodes, circular references, errors | `excel/formula-audit-checker/GUIDE.md` |
| Build a pivot table from flat data | `excel/pivot-table-builder/GUIDE.md` |
| Driver-based revenue forecast | `excel/revenue-build/GUIDE.md` |
| Unit economics and cohorts | `excel/unit-economics/GUIDE.md` |
| Base, Bull and Bear switch | `excel/scenario-manager/GUIDE.md` |
| One- and two-variable data tables | `excel/sensitivity-tables/GUIDE.md` |
| Rank sensitivities in a tornado chart | `excel/sensitivity-tornado/GUIDE.md` |
| Executive summary tab with KPI tiles | `excel/output-summary-tab/GUIDE.md` |

The Excel guides are MIT licensed by their author: see `excel/LICENSE`.
