---
name: odyxs-coding
description: >-
  Language or framework design help. Open only the guide for the stack in front of you: JavaScript or Node, TypeScript types, Python 3.11+, React, Next.js, or Vue and Nuxt. Skip routine edits that follow the project's own patterns, and skip tests (odyxs-testing). Financial Hub is React, Vite and TypeScript, not Next.js. Revision Hub is vanilla JS.
license: MIT
metadata:
  author: https://github.com/Jeffallan
---

# Coding

This skill is the only trigger. A guide below does not trigger on its own. Open only the guide for the language or framework in the project. Open a second guide only when the task also matches that stack.

| Open this guide only when | Read |
|---|---|
| The project is JavaScript or Node, and the task is a real async, module, or performance problem | `javascript/GUIDE.md` |
| The task is a TypeScript type-design problem or a hard compiler error | `typescript/GUIDE.md` |
| The task builds or refactors a Python 3.11+ application or library | `python/GUIDE.md` |
| The project is React, and the task is a real hook, rendering, or state problem | `react/GUIDE.md` |
| The project depends on Next.js, or the user asked for Next.js | `nextjs/GUIDE.md` |
| The project depends on Vue 3 or Nuxt 3 | `vue/GUIDE.md` |

Do not open `nextjs/GUIDE.md` for Financial Hub or a Vite app. Do not open `python/GUIDE.md` for Revision Hub `build_site.py` or `tests/run_all.py`. Do not open a guide for a routine edit that follows the project's own pattern.

Paths inside a guide (`references/`) are relative to that guide's folder.

## Authority
The project wins over these guides:
1. The project's `CLAUDE.md` or `AGENTS.md`.
2. Then the `odyxs-core` and `odyxs-web` project skills.
3. Then this skill.

- Revision Hub: vanilla JS, IIFE, `window.RH`, `python tests/run_all.py`, `python build_site.py`.
- Financial Hub: React 18 + Vite + TypeScript, `npm run check` (Vitest), Cloudflare. No React 19, server components or Next.js there.
