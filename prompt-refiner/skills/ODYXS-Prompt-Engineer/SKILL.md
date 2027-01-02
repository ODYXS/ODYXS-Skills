---
name: ODYXS-Prompt-Engineer
description: >-
  Prompts only. Open brainstorm when the user wants something new or vague built and has not said what to make. Open refine only for /refine or an explicit request to rewrite their prompt, and do not do the task. Open feature only for a prompt an application sends to a model. Skip when the user already asked you to do a defined task.
license: MIT
metadata:
  author: ODYXS; feature guide by https://github.com/Jeffallan
---

# Prompt engineering and brainstorming

This skill is the only trigger. A guide below does not trigger on its own, except that the always-on prompt-refiner mod reads `refine/GUIDE.md` directly. Open a guide only when its row matches.

| Open this guide only when | Read |
|---|---|
| The user wants something new or vague built, and the request does not already say what to make | `brainstorm/GUIDE.md` |
| The user invoked `/refine`, or explicitly asked to rewrite their prompt | `refine/GUIDE.md` |
| The task designs, improves, or tests a prompt that an application sends to a model | `feature/GUIDE.md` |

Do not open `brainstorm/GUIDE.md` when the user already asked you to do a defined task. Do not open `refine/GUIDE.md` and then do the task in the prompt. Do not open `feature/GUIDE.md` to rewrite the user's own request.

Paths inside a guide (`reference/`, `references/`) are relative to that guide's folder.

## Always, even if no guide is read
- When refining, rewrite only: never do the task in the prompt.
