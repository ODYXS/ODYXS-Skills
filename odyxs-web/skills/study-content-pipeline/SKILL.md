---
name: study-content-pipeline
description: >
  Turns course notes or PDFs into structured revision content: chapters,
  sections, MCQs with explanations, French and English, cheat sheets. Use when
  adding or updating a course, chapter or question bank from source material.
metadata:
  author: ODYXS
  version: "1.0"
license: MIT
---

# Study content pipeline

## First
Open an existing course data file in the project and copy its exact shape. The shape below is a default, used only when there is none.

```js
const CHAPTERS = [{ id: 'c1', n: 1, title: '', lead: '', sections: [
  { t: 'Section title', p: ['paragraph'], list: ['point'],
    table: { head: ['A', 'B'], rows: [['a', 'b']] },
    f: [['Label', 'formula']],
    ex: { t: 'Worked example', rows: [['step', 'result']], note: '' },
    key: 'takeaway' } ] }];
// [chapter id, question, RIGHT answer, wrong, wrong, wrong, explanation]; the page shuffles options
const QUIZ = [['c1', 'Question?', 'right', 'wrong 1', 'wrong 2', 'wrong 3', 'why']];
```
Only `t` is required in a section.

## Rules
- [ ] **MUST** Every fact comes from the supplied sources. Add nothing from memory; list gaps and contradictions instead.
- [ ] **MUST** Each question has exactly one right answer, checked against the source, three plausible distractors of similar length, and a reason.
- [ ] **MUST** Recompute every number in examples and answers with code.
- [ ] **MUST** No extraction junk: page numbers, headers, broken hyphenation, stray bullets.
- [ ] **MUST** Translations go in the project's dictionary format (`i18n-fr-en`); formulas without words stay unchanged.
- [ ] **MUST** Keep existing ids. Saved progress and weak-spot lists may key on ids or on question text: changing them drops history.
- [ ] **SHOULD** One cheat sheet per chapter: definitions, formulas, traps.

## Check
Load the data file in Node, assert each question has 7 fields and 4 distinct options and a known chapter id; then build and run the project's tests.
Course material belongs to its authors: do not publish source files.
