# prompt-refiner

Claude Code plugin that rewrites a rough prompt (casual French, franglais, typos, missing design vocabulary) into a precise professional English prompt for an AI coding agent. It never does the task, it only rewrites.

It lives in the local-mods marketplace and also in the ODYXS-Skills repo.

## Install

```
claude plugin marketplace add <path>
claude plugin install prompt-refiner@local-mods --scope user
```

## Always-on mod

A mod runs the refiner on every prompt you send.
- It rewrites each prompt; the chat keeps only the refined text.
- Haiku handles short or plain prompts, Sonnet handles long or design prompts.
- Bypass: start with `raw:`, send a slash command, or send a prompt under 25 characters.
- On failure, or if it takes more than 60 s, your original prompt goes through unchanged.
- Control it with `/refiner on`, `/refiner off`, `/refiner last` (show the last refinement).

## Manual: /refine

```
/refine ajoute un bouton export csv dans la page admin
/refine --for cursor <rough prompt>
```

Returns the refined prompt in one code block and asks at most 3 questions if something essential is missing. `--for cursor|grok` gives a plain task prompt for that tool.

## Customize

- Vocabulary: edit `skills/refine/reference/glossary.md` (term mappings from casual wording to expert terms).
- Design rule: `skills/refine/reference/odyxs-architecture.md` is a pointer to the ODYXS-Architecture skill, not a copy. Edit it to change which files and rules the refiner names.
- Behavior: `skills/refine/SKILL.md`. The mod uses it as the system prompt.

## Examples

`skills/refine/reference/examples.md` has six before and after pairs (coding, UI, motion, debugging). They also serve as tests.
