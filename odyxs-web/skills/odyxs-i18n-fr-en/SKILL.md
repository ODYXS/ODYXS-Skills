---
name: odyxs-i18n-fr-en
description: >
  Keeps bilingual French/English sites consistent: the english||français dictionary, untranslated
  leaks, the "tu" register, placeholders, longer French strings, French typography. Use when adding
  or changing any visible text, translating, adding UI controls, or auditing a FR/EN site, and for
  "en français", "traduction", "traduis", "langue", "bilingue".
metadata:
  author: ODYXS
  version: "2.0"
license: MIT
---

# FR / EN consistency

Boundaries: course content translation also follows `odyxs-study-content`; release-note translation follows `odyxs-patch-notes`. Both defer to this skill for language rules.

## Where things live (Revision Hub)
- Dictionary source: `i18n/fr/*.txt`, one `english||français` pair per line. Files: `10_core.txt` (hub, accounts, patch notes), `12_shared.txt` (strings shown by two areas), `20`-`60` Accounting, `70`-`73` Word/Excel, `80_macro.txt`, `85_pol.txt`.
- The build merges them in name order into `public/i18n/fr.json` and splits parts (`fr-core.json`, `fr-fa.json`, `fr-bs.json`, `fr-macro.json`, `fr-pol.json`). Never edit `public/`.
- Runtime: `i18n/i18n.js`; language in `localStorage['ui-lang']`, or `?lang=fr`; sets `<html lang>`.
- Checks: `node i18n/validate.cjs` and `python tests/run_all.py`. A project `CLAUDE.md` may still name a French UI test that was removed: run these two, then check the French screens yourself.

## Rules
- [ ] **MUST** Every new or changed English string gets its French line in the right `.txt` file. A string shown by two areas goes in `12_shared.txt`; patterns with `{0}` live in core.
- [ ] **MUST** No English in FR mode and no French in EN mode, including `placeholder`, `alt`, `aria-label`, `title`, toasts, error messages and strings built in JS.
- [ ] **MUST** French register is **tu** ("Ta progression te suit"). Course quotations may keep their own wording.
- [ ] **MUST** Placeholders (`{0}`, `{1}`) appear in both languages, same set. Avoid loose patterns such as `{0} of {1}`: a pattern matches whole texts and can grab an unrelated sentence.
- [ ] **NEVER** Read translated text back in code. Compare values (`data-o` on MCQ options, `select.value`), not `textContent`.
- [ ] **MUST** Text drawn outside the DOM (hub WebGL cards) uses `window.uiT(english)` and repaints on `i18n:ready`. CSS `content:` text gets its own `html[lang="fr"]` rule. `[data-noi18n]` keeps an element in English on purpose.
- [ ] **NEVER** Run a locale number formatter on version strings (`v2.0` stays `v2.0`), identifiers or URLs. Keep amounts in English format in the dictionary; the page reformats them (French shows `1 234,50 €`, `25 %`).
- [ ] **MUST** French fits: about 15-30% longer. No ellipsis or clipping in pills, tabs, buttons or placeholders at 360 and 390px.
- [ ] **SHOULD** French typography: non-breaking space before `: ; ! ?` and before `€`/`%`.

The full width matrix belongs to `odyxs-viewport-qa`: run it before calling UI work done. The widths named here are the minimum for a tiny copy change.

## Check
1. `python build_site.py`, then `node i18n/validate.cjs` and `python tests/run_all.py`.
2. `rg -n "^[^#]*\\|\\|$|^\\|\\|" i18n/fr` finds empty translations.
3. `rg -n -i "\b(vous|votre|vos)\b" i18n/fr` and review each hit (quotation or slip?).
4. Load with `?lang=fr` at 360 and 390 wide, Night and Day; screenshot; then EN.

## Report
`String (EN) | File:line | Page | Problem | Fix (FR)`.
