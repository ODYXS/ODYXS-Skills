---
name: ODYXS-Software
description: >-
  Desktop software work. Open Blender for a Blender rebuild or photoreal render. Open one Excel guide for a financial-model task. Open one finance guide for statements, variance, reconciliation, journal entries, close, audit, or SOX. Skip web charts (ODYXS-Data).
license: MIT
metadata:
  author: ODYXS; Excel guides by https://github.com/andreworia/claude-excel-skills
---

# Software

This skill is the only trigger. A guide below does not trigger on its own. Open a guide only when its row matches. Open a second guide only when the task names that second job.

Paths inside a guide are relative to that guide's folder.

## Blender

Open `blender/GUIDE.md` only when the task rebuilds a model in Blender or renders it there. That guide then opens `build` or `render`. Geometry checks come from `ODYXS-Mechanical` (`odyxs-engineering` pack).

## Finance and accounting

| Open this guide only when | Read |
|---|---|
| The task prepares an income statement, balance sheet, or cash-flow statement | `finance/financial-statements/GUIDE.md` |
| The task explains a budget or period variance | `finance/variance-analysis/GUIDE.md` |
| The task reconciles a GL balance to a bank, subledger, or third party | `finance/reconciliation/GUIDE.md` |
| The task prepares one named journal entry | `finance/journal-entry/GUIDE.md` |
| The task needs entry types, documentation, and review checks for journal entries | `finance/journal-entry-prep/GUIDE.md` |
| The task is a month-end close calendar or checklist | `finance/close-management/GUIDE.md` |
| The task is audit testing, a sample, or a workpaper | `finance/audit-support/GUIDE.md` |
| The task is SOX control testing | `finance/sox-testing/GUIDE.md` |

Apache-2.0, from Anthropic's finance plugin: see `finance/LICENSE` and `finance/CHANGES.md`. Not professional accounting advice: a qualified person reviews the output.

## Excel

| Open this guide only when | Read |
|---|---|
| A new model needs tabs, naming, colours, number formats, and print setup | `excel/model-architecture-template/GUIDE.md` |
| Inputs, calculations, and outputs must be split onto separate tabs | `excel/inputs-calcs-outputs-design/GUIDE.md` |
| Assumptions must be registered with source, Bull/Bear values, and an owner | `excel/assumption-registry-builder/GUIDE.md` |
| Pasted or exported data has mixed formats, blanks, or duplicates | `excel/data-cleaning-for-excel/GUIDE.md` |
| Formulas must be audited for hardcodes, circular references, or errors | `excel/formula-audit-checker/GUIDE.md` |
| The task builds a pivot table from flat data | `excel/pivot-table-builder/GUIDE.md` |
| Revenue must be built bottom-up from drivers | `excel/revenue-build/GUIDE.md` |
| The task is unit economics or cohorts | `excel/unit-economics/GUIDE.md` |
| The model needs a Base, Bull, and Bear switch | `excel/scenario-manager/GUIDE.md` |
| The task builds a one-variable or two-variable data table | `excel/sensitivity-tables/GUIDE.md` |
| Sensitivities must be ranked in a tornado chart | `excel/sensitivity-tornado/GUIDE.md` |
| A finished model needs an executive summary tab | `excel/output-summary-tab/GUIDE.md` |

The Excel guides are MIT licensed by their author: see `excel/LICENSE`.
