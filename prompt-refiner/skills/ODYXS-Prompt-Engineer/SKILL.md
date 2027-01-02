---
name: ODYXS-Prompt-Engineer
description: >-
  Prompts, both kinds. Refine: rewrite the user's rough request (French, franglais, typos) into a precise English prompt and route it to skills, without doing the task; used by /refine and the prompt-refiner mod. Feature: write and evaluate prompts an application sends to a model (system prompts, structured output, few-shot, evals). Use for "/refine", "rewrite my prompt", "system prompt", "prompt engineering".
license: MIT
metadata:
  author: ODYXS; feature guide by https://github.com/Jeffallan
---

# Prompt engineering

| Task | Read |
|---|---|
| Refine the user's own request into a better prompt (`/refine`) | `refine/GUIDE.md` |
| Design, improve or test a prompt that an application sends to a model | `feature/GUIDE.md` |

Paths inside a guide (`reference/`, `references/`) are relative to that guide's folder.

## Always, even if no guide is read
- When refining, rewrite only: never do the task in the prompt.
