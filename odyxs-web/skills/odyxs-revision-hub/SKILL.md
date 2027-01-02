---
name: odyxs-revision-hub
description: >-
  Revision Hub course content, or release notes for Revision Hub or the Financial Hub updates page. Open for a chapter, MCQ, fiche, or course built from notes; or for patch notes written from git history. Skip for UI styling and for tests.
license: MIT
metadata:
  author: ODYXS
---

# Revision Hub

This skill is the only trigger. A guide below does not trigger on its own. Open a guide only when its row matches.

| Open this guide only when | Read |
|---|---|
| The task adds or updates a course, chapter, session, question bank, or cheat sheet | `study-content/GUIDE.md` |
| The task writes release notes, a changelog, or the Updates page | `patch-notes/GUIDE.md` |

Paths inside a guide are relative to that guide's folder.

## Always, even if no guide is read
- Course content stays faithful to the sources. Course material belongs to its authors: do not publish source files.
- Release notes state only what the git history and diffs show.
