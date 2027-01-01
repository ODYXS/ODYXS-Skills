---
name: ODYXS-Study-Content
description: >
  Turns course notes, slides or PDFs into Revision Hub course content: chapters, Learn
  sections, MCQs with explanations, French lines, cheat sheets, faithful to the sources. Use when
  adding or updating a course, chapter, session, question bank or fiche, and for "ajoute un
  chapitre", "nouveau cours", "QCM", "fiche de révision", "sessions".
metadata:
  author: ODYXS
  version: "2.0"
license: MIT
---

# Study content pipeline

Boundaries: French lines follow `ODYXS-I18n-FR-EN`.

## Where things live (Revision Hub)
- Sources: `course-material/<course>/sN.txt` (slides text). Cheat-sheet PDFs: `course-sheets/`.
- Macroeconomics: `macro/site/m1_data.js` holds `CHAPTERS` (Learn) and `QUIZ` (MCQ). Political Science: `pol/site/`. Financial Accounting: `fa/site/f1_data.js` (`ACCT` accounts), `f4_cases.js`, `f5_casedata.js`.
- French: `i18n/fr/80_macro.txt`, `85_pol.txt`, `20_fa_learn.txt`…`60_fa_mcq.txt`.
- Build and tests: `python build_site.py`, `python tests/run_all.py`.

## Shapes (copy the file you edit; this is Macro's)
~~~js
const CHAPTERS = [{ id: 'c2', n: 2, title: '', lead: '', sections: [
  { t: 'Section title', p: ['paragraph'], list: ['point'],
    table: { head: ['A', 'B'], rows: [['a', 'b']] },
    f: [['Label', 'formula']],
    ex: { t: 'Worked example', rows: [['step', 'result']], note: '' } } ] }];
// [chapter id, question, RIGHT answer, wrong, wrong, wrong, explanation]; the page shuffles options
const QUIZ = [['c2', 'Question?', 'right', 'wrong 1', 'wrong 2', 'wrong 3', 'why']];
~~~

## Rules
- [ ] **MUST** Every fact comes from the supplied sources in `course-material/`. Add nothing from memory; list gaps and contradictions instead. Macro chapter 1 was not provided: do not write it.
- [ ] **MUST** Keep the slides' notation (Macro: C₀, c, s, Yd, APC, APS, Y_R, k = 1 / (1 − c)).
- [ ] **MUST** Accounting uses only accounts in `ACCT`, named as the slides name them. VAT 20%; revenue and expenses excluding VAT, receivables and payables including VAT; no VAT on salaries, loans, interest or capital; corporate income tax 25% recorded last. Read `CLAUDE.md` "Course rules" before editing Accounting.
- [ ] **MUST** Each question has exactly one right answer checked against the source, three plausible distractors of similar length, and an explanation.
- [ ] **MUST** Recompute every number in examples and answers with code.
- [ ] **MUST** No extraction junk: page numbers, headers, broken hyphenation, stray bullets.
- [ ] **MUST** Keep existing ids. **Append** new sections at the end of a chapter: Learn ticks are keyed `"<chapter id>:<section index>"`, so reordering or inserting shifts students' ticks. Do not reword an existing MCQ question unless asked: weak spots are keyed by a hash of the question text.
- [ ] **MUST** Every new English string gets its French line (`english||français`) in the course's `i18n/fr` file.
- [ ] **SHOULD** One cheat sheet per chapter: definitions, formulas, traps.

## Check
1. Load the data file in Node (`node -e`) or a small script: every `QUIZ` row has 7 fields, 4 distinct options and a known chapter id; chapter ids unique.
2. `python build_site.py` and `python tests/run_all.py`; `node i18n/validate.cjs` for the French lines.
3. Open the chapter in Learn and the MCQ in Exercises, EN and FR, at 390 and 1280.
Course material belongs to its authors: do not publish source files.

The full width matrix belongs to `ODYXS-Viewport-QA`: run it before calling UI work done. The widths named here are the minimum for a tiny copy change.

## Report
What was added (chapters, sections, questions), source used for each, gaps or contradictions found, checks run.
