---
name: i18n-fr-en
description: >
  Keeps bilingual French/English sites consistent: untranslated leaks, tu/vous
  register, key parity, protected version numbers and code, longer French
  strings. Use when adding copy, translating pages, adding UI controls or
  auditing a FR/EN site.
metadata:
  author: ODYXS
  version: "1.0"
license: MIT
---

# FR / EN consistency

## Find the dictionary first
Read how the project translates (key/value JSON, `english||translation` lines, inline objects) and follow that format. Run its validator if it has one.

## Rules
- [ ] **MUST** Every string has both languages, non-empty, no `TODO` or copied placeholder.
- [ ] **MUST** No English in FR mode, no French in EN mode, including `placeholder`, `alt`, `aria-label`, `title`, toasts, emails, error messages and strings built in JS.
- [ ] **MUST** One French register per site (`tu` or `vous`). Use the one the site already uses; if it has both, list them and ask.
- [ ] **NEVER** Run a locale number formatter on version strings (`v2.0` stays `v2.0`), identifiers or URLs.
- [ ] **MUST** Placeholders (`{0}`, `{name}`) appear in both languages, the same set.
- [ ] **MUST** French fits: it runs about 15-30% longer. No ellipsis or clipping in pills, tabs, buttons or placeholders at 390px.
- [ ] **SHOULD** French typography: non-breaking space before `: ; ! ?`, decimal comma in prose amounts, `&nbsp;€` after the number.
- [ ] **MUST** `<html lang>` follows the current language.

## Check
1. Diff the key sets of both dictionaries.
2. In FR mode, collect visible text and attributes; scan for common English words. Then the reverse in EN mode.
3. `rg -n -i "\b(vous|votre|vos)\b"` and `rg -n -i "\b(tu|ton|ta|tes)\b"` over the French strings.
4. Screenshot both languages at 390px.

## Report
`String | Page | Problem | Fix (EN / FR)`.
