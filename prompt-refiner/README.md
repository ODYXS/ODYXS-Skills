# prompt-refiner

Claude Code plugin that rewrites a rough prompt (casual French, franglais, typos, missing design vocabulary) into a precise professional English prompt for an AI coding agent. It never does the task, it only rewrites.

## Install

Needs Claude Code 2.1.292 or newer (the mods need 2.1.287+, the prompt caching blocks need 2.1.292+).

```
claude plugin marketplace add ODYXS/ODYXS-Skills
claude plugin install prompt-refiner@odyxs-skills --scope user
```

(The old `local-mods` instructions were for a local folder only.)

## Always-on mod

A mod runs the refiner on every prompt you send.
- It rewrites each prompt; the chat keeps only the refined text.
- The refiner adds a `Skills:` line naming the ODYXS skills that fit the request.
- Haiku handles short or plain prompts, Sonnet handles long or design prompts.
- Bypass: start with `raw:` (the prefix is removed, the rest is sent as is), or with `skip:` (sent as is, the prefix is kept on purpose so a project rule that reads `skip:` still works). Slash commands and prompts under 25 characters also bypass it.
- On failure, or if it takes more than 60 s, your original prompt goes through unchanged.
- Commands:
  - `/refiner on` / `/refiner off`: enable or disable the mod. A `/ODYXS` command also turns it on.
  - `/refiner last`: show the last refinement.
  - `/refiner original`: put the last original prompt back in the composer.
  - `/refiner copy`: copy the last refined prompt.
  - `/refiner stats`: counts, latency and cache hit rate. Stored locally, never sent anywhere.

Context the model receives besides your prompt:
- Design style: `.claude/design-system.md` in the project, else the ODYXS-Architecture skill if installed, else none. Optional markers `<!-- refiner:style-start -->` ... `<!-- refiner:style-end -->` pick the part to use.
- A one-line project fingerprint from `package.json` (dependency names only).
- For follow-ups, the end of Claude's last reply, as data only.

## Manual: /refine

```
/refine ajoute un bouton export csv dans la page admin
/refine --for cursor <rough prompt>
```

Unchanged. Returns the refined prompt in one code block and asks at most 3 questions if something essential is missing. `--for cursor|grok|codex` gives a plain task prompt for that tool.

## Customize

- Vocabulary: edit `skills/odyxs-prompt-engineer/refine/reference/glossary.md` (term mappings from casual wording to expert terms). Engineering, 3D and render terms live in `glossary-engineering.md`, sent only when the prompt names that kind of work.
- Design rule: `skills/odyxs-prompt-engineer/refine/reference/odyxs-architecture.md` is a pointer to the ODYXS-Architecture skill, not a copy. Edit it to change which files and rules the refiner names.
- Behavior: `skills/odyxs-prompt-engineer/refine/GUIDE.md`. The mod uses it as the system prompt.

## Examples

`skills/odyxs-prompt-engineer/refine/reference/examples.md` holds the before and after pairs. They are checked by `node evals/check-examples.mjs` (add `--json` for machine output).

## Cursor, Grok Build and Codex

Only the `odyxs-prompt-engineer` skill runs there: `/odyxs-prompt-engineer --for cursor <prompt>`, `--for grok`, or `--for codex`. In Codex, mention the skill as `$odyxs-prompt-engineer`. The hook, the chip, model routing and `/refiner` are Claude Code only.
