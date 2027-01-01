# ODYXS-Skills handoff for Claude Code

Read this file first. Then implement the work below in this repository.

Repo: [ODYXS/ODYXS-Skills](https://github.com/ODYXS/ODYXS-Skills)  
Base: `main` at `8a63139`  
Date of review: 2027-01-01

This is an implementation brief. Do the work. Do not reopen the “should we uninstall packs?” question.

## Owner constraints

These override earlier review advice.

1. **Keep every live skill.** All five packs stay: `odyxs-core`, `odyxs-web`, `odyxs-media`, `odyxs-extras`, `odyxs-engineering`. Keep `prompt-refiner`. Keep `archive/` unloaded. Do not uninstall packs. Do not make skills opt-in. Do not set `disable-model-invocation: true` just to hide a skill.
2. **Skills must be available and usable on Claude Code, Grok Build, and Cursor.** One skill tree. Three hosts. Do not maintain three copies of each `SKILL.md`.
3. **Do not merge skill bodies** except where this brief says to narrow a description. Keep the pack split.
4. **Do not copy pstack, a three-skill slogan, or an agent org chart** into this repo.
5. Project `CLAUDE.md` / `AGENTS.md` still wins over a skill.
6. **Rename the live skills.** The owner wants new skill names. Keep every skill. Change the folder name and the frontmatter `name` together. Do not drop a skill as part of a rename.

## Goal

Make the full catalog safe to load together, and installable on Claude Code, Grok Build (Terminal and Agents Window), and Cursor.

The catalog is already useful. The failures are coexistence, stale project facts, missing host packaging, and checklists that should be commands.

## Current state

- 44 pack skills + `refine` + separate `ODYXS-Architecture` = 46 usable skills. 4 archived.
- Packaging today is Claude Code only: `.claude-plugin/marketplace.json` and per-pack `.claude-plugin/plugin.json`.
- README still says “44 skills for Claude Code” and “install only what a machine needs.”
- `odyxs-web/skills/ui-craft/README.md` already documents a cross-agent install via `~/.agents/skills/` plus symlinks. The rest of the repo does not.
- `prompt-refiner` is a Claude Code mod. `/refine --for cursor|grok` exists. The always-on hook does not run on Grok Build or Cursor.
- Always-on descriptions if every pack plus refiner is installed: 45 skills, 20,333 characters, about 4,603 `cl100k` tokens.
- Checkout is 8.27 MiB. `odyxs-media/skills/real-sfx/vendor/` is 5.77 MB, mostly 936 MP3s.
- No `.github/` CI in this repo.
- No `.cursor-plugin/` manifests.

## Host packaging to add

Keep the existing Claude Code marketplace. Add the other hosts beside it.

### Shared skill tree

Keep skills where they are:

```
odyxs-core/skills/<name>/SKILL.md
odyxs-web/skills/<name>/SKILL.md
odyxs-media/skills/<name>/SKILL.md
odyxs-extras/skills/<name>/SKILL.md
odyxs-engineering/skills/<name>/SKILL.md
prompt-refiner/skills/refine/SKILL.md
```

Skill folder names are already unique across packs. Keep that. Cursor and Grok identify a skill by folder name.

### Claude Code

Keep:

```
claude plugin marketplace add ODYXS/ODYXS-Skills
claude plugin install odyxs-core@odyxs-skills --scope user
claude plugin install odyxs-web@odyxs-skills --scope user
claude plugin install odyxs-media@odyxs-skills --scope user
claude plugin install odyxs-extras@odyxs-skills --scope user
claude plugin install odyxs-engineering@odyxs-skills --scope user
claude plugin install prompt-refiner@odyxs-skills --scope user
```

Owner wants every pack installed.

### Cursor

Add a Cursor marketplace that points at the same pack folders.

Create:

- `.cursor-plugin/marketplace.json` listing the six plugins
- `odyxs-core/.cursor-plugin/plugin.json`
- `odyxs-web/.cursor-plugin/plugin.json`
- `odyxs-media/.cursor-plugin/plugin.json`
- `odyxs-extras/.cursor-plugin/plugin.json`
- `odyxs-engineering/.cursor-plugin/plugin.json`
- `prompt-refiner/.cursor-plugin/plugin.json`

Each plugin manifest needs at least `name`. Reuse the current pack name, version, description, and author. Point `skills` at `./skills/` if the default discovery is not enough.

Cursor install path: Customize → From GitHub Repository, or `/add-plugin`, then install every pack at user scope.

Also document a fallback: copy or symlink each skill folder into `~/.cursor/skills/` or `~/.agents/skills/`.

### Grok Build

Grok Terminal already reads Claude Code marketplaces, plugins, and skills. After the Claude Code install, Grok Terminal should see the packs with no extra format.

Grok Agents Window reads:

- project: `.agents/skills/` and `.cursor/skills/`
- user: `~/.agents/skills/` and `~/.cursor/skills/`
- also Claude/Codex skill dirs for compatibility

`~/.agents/skills/` is the one user folder both Grok surfaces read. Document this canonical install:

```bash
# after cloning ODYXS/ODYXS-Skills
mkdir -p ~/.agents/skills ~/.claude/skills ~/.grok/skills ~/.cursor/skills
# for each live skill folder, copy or symlink into ~/.agents/skills/<skill-name>
# then symlink the same folder into ~/.claude/skills, ~/.grok/skills, ~/.cursor/skills
```

Do not flatten by copying only `SKILL.md`. Scripts, `references/`, and assets must travel with the skill.

Grok Terminal also reads `~/.grok/skills/` and `./.grok/skills/`.

### Portable skill text

Several skills name Claude Code tools. Make those lines host-neutral, or add a short host map.

Must fix or qualify:

- `prompt-refiner/skills/refine/SKILL.md`: “Claude Code skills”, “Skill tool”, `odyxs-web:viewport-qa` prefixes
- `odyxs-extras/skills/graphify/SKILL.md`: “MUST use the Agent tool”, `subagent_type="general-purpose"`
- `odyxs-media/skills/earshot/SKILL.md`: Claude Code MCP timeout notes
- `odyxs-media/skills/real-sfx/README.md`: Claude Code copy-install only

Rule: name the action, then give host equivalents.

| Action | Claude Code | Cursor / Grok Build Agents Window | Grok Build Terminal |
|---|---|---|---|
| Load a skill | Skill tool, or `/pack:skill` | Read `SKILL.md`, or `/skill` | Read `SKILL.md`, or `/skill` |
| Subagent | `Agent` | Task / subagent for that host | Host subagent if present; otherwise do the work inline |
| Ask the user | `AskUserQuestion` | Host ask tool, else plain text | Plain text |

Do not require a Claude-only tool when the host lacks it. If a host cannot spawn subagents, `graphify` already says to continue inline. Keep that fallback and make it the default wording.

### prompt-refiner on other hosts

Keep the Claude Code always-on mod.

On Cursor and Grok Build:

- The `refine` skill itself must still load and rewrite a prompt.
- `/refine --for cursor` and `/refine --for grok` already exist. Document them as the supported path on those hosts.
- Do not pretend the Claude Code hook, chip, Haiku/Sonnet routing, or `/refiner` commands exist on Cursor or Grok unless you actually port them.
- Routing must use skill names those hosts can load. Prefer `viewport-qa` over only `odyxs-web:viewport-qa`. You may list both.

## Rename

The owner wants the skills renamed. Current names mix project gates (`viewport-qa`) with generic persona labels (`javascript-pro`, `react-expert`, `playwright-expert`). Cursor and Grok identify a skill by folder name, so the new names must stay unique when every pack is installed flat into `~/.agents/skills/`.

### Rules

1. Propose the full old → new map first. Do not rename until the owner confirms that map.
2. Rename the folder and the frontmatter `name` in the same change. They must match.
3. Use lowercase letters, numbers, and hyphens only.
4. Update every reference: README, NOTICE, LICENSE, `refine` catalog and examples, skill “defers to” lines, script docs, and install docs.
5. Keep `archive/` names unchanged unless a live skill still points at an archived name.
6. After the rename, Claude Code slash names become `/pack:new-name`. Cursor and Grok slash names become `/new-name`.

### Recommended map

Use this map unless the owner sends a different one. Prefix `odyxs-` so a flat install does not collide with other catalogs. Drop persona suffixes (`-pro`, `-expert`, `-developer`) where the skill is a language or framework helper.

| Pack | Current name | Recommended name |
|---|---|---|
| core | `code-style` | `odyxs-code-style` |
| core | `debugging` | `odyxs-debugging` |
| core | `prompt-engineer` | `odyxs-prompt-engineer` |
| core | `refactor-safety` | `odyxs-refactor-safety` |
| core | `security-review` | `odyxs-security-review` |
| core | `testing` | `odyxs-testing` |
| core | `unslop-writing` | `odyxs-unslop-writing` |
| web | `asset-diet` | `odyxs-asset-diet` |
| web | `cf-supabase-stack` | `odyxs-cf-supabase` |
| web | `claims-and-disclaimers` | `odyxs-claims` |
| web | `data-integrity` | `odyxs-data-integrity` |
| web | `dataviz-polish` | `odyxs-dataviz` |
| web | `i18n-fr-en` | `odyxs-i18n-fr-en` |
| web | `immersive-landing` | `odyxs-immersive-landing` |
| web | `overlay-guard` | `odyxs-overlay-guard` |
| web | `patch-notes` | `odyxs-patch-notes` |
| web | `pwa-push` | `odyxs-pwa-push` |
| web | `review-loop` | `odyxs-review-loop` |
| web | `seo-launch-check` | `odyxs-seo-launch` |
| web | `study-content-pipeline` | `odyxs-study-content` |
| web | `ui-craft` | `odyxs-ui-craft` |
| web | `viewport-qa` | `odyxs-viewport-qa` |
| media | `brag-video-brief` | `odyxs-brag-video` |
| media | `earshot` | `odyxs-earshot` |
| media | `real-sfx` | `odyxs-real-sfx` |
| media | `real-sound` | `odyxs-real-sound` |
| extras | `code-reviewer` | `odyxs-code-review` |
| extras | `graphify` | `odyxs-graphify` |
| extras | `javascript-pro` | `odyxs-javascript` |
| extras | `legacy-modernizer` | `odyxs-legacy-modernizer` |
| extras | `mcp-developer` | `odyxs-mcp` |
| extras | `nextjs-developer` | `odyxs-nextjs` |
| extras | `playwright-expert` | `odyxs-playwright` |
| extras | `ponytail` | `odyxs-ponytail` |
| extras | `python-pro` | `odyxs-python` |
| extras | `react-expert` | `odyxs-react` |
| extras | `spec-miner` | `odyxs-spec-miner` |
| extras | `typescript-pro` | `odyxs-typescript` |
| extras | `vue-expert` | `odyxs-vue` |
| engineering | `propulsion-review` | `odyxs-propulsion-review` |
| engineering | `engineering-part-design` | `odyxs-part-design` |
| engineering | `mechanical-model-checks` | `odyxs-model-checks` |
| engineering | `blender-engineering-build` | `odyxs-blender-build` |
| engineering | `technical-render` | `odyxs-technical-render` |
| prompt-refiner | `refine` | `odyxs-refine` |

If the owner confirms a different map, use that map and ignore this table.

## Implementation order

Do these in order. One commit series is fine. Do not start a later phase by deleting skills.

### Phase 0 — Rename, after the owner confirms the map

1. Write the confirmed old → new table into the PR.
2. Rename folders and frontmatter `name` fields.
3. Update every cross-reference, including `refine` routing.
4. Do this before or with Phase 3 packaging, so Cursor and Grok never install the old names as the public names.

### Phase 1 — Make the full catalog coexist

1. Add an authority rule to every extras language/framework skill and to `playwright-expert`:
   - Project `CLAUDE.md` / `AGENTS.md` wins.
   - Then `odyxs-core` and `odyxs-web` project skills.
   - Then the extras skill.
   - Revision Hub: vanilla JS, IIFE, `window.RH`, `python tests/run_all.py`, `python build_site.py`.
   - Financial Hub: React 18 + Vite + TypeScript, `npm run check` / Vitest, Cloudflare.
2. Narrow extras descriptions so they still exist and still auto-load, but only for the work they own:
   - `javascript-pro`: modern JS / Node / ESM / performance. Not routine Revision Hub edits.
   - `python-pro`: Python 3.11+ application work. Not `build_site.py` or the custom Revision Hub runner.
   - `react-expert`: React 18+ app work. Not routine Financial Hub edits. Do not introduce React 19 / RSC on Financial Hub.
   - `nextjs-developer`: Next.js only. Financial Hub is Vite, not Next.
   - `vue-expert`: Vue / Nuxt only. Do not steal `pwa-push`.
   - `typescript-pro`: advanced types / tRPC. Not every `.ts` edit.
   - `playwright-expert`: `@playwright/test`, fixtures, reporters, CI. Not Revision Hub `tests/*_test.py`, and not `viewport-qa`.
   - `code-reviewer`: keep “only when asked”. Make the body match the description.
   - `ponytail`: description and body must agree on when it stays on.
3. Narrow media descriptions:
   - `real-sfx`: SFX from the user’s libraries.
   - `real-sound`: full soundtrack, music, licences, credits. Point SFX-only work at `real-sfx`.
   - `earshot`: listen, measure, compare. Remove “give a film its sound effects” from the description. Loop 5 can stay in the body.
4. Shorten essay descriptions. Keep FR/EN triggers and “not for X” lines.
   - Worst now: `real-sfx` (~1,240 chars), `real-sound` (~1,000), `overlay-guard` (~747), `viewport-qa` (~600), `earshot` (~598).
   - Target: trigger + outcome, about 250–400 characters, unless a negative trigger needs the extra length.
5. Update `refine` routing:
   - Do not add extras experts just because a fingerprint mentions JS, React, TypeScript, or Python.
   - Keep “Revision Hub is never routed to react/next/vue”.
   - Route Financial Hub React work to project skills first (`code-style`, `testing`, `viewport-qa`), and add `react-expert` only for real React design work.
   - Emit skill names that Cursor and Grok can load.

### Phase 2 — Fix live contradictions

Fix these in the skill text. Do not leave two live orders.

1. **French UI test.** `odyxs-core/skills/testing/SKILL.md` and `odyxs-core/skills/code-style/SKILL.md` still say `tests/french_ui_test.py` enforces French lines. `odyxs-web/skills/i18n-fr-en/SKILL.md` says that test was removed. Winner: `node i18n/validate.cjs` and `python tests/run_all.py`.
2. **Liquid glass.** `ui-craft` says NEVER use anything on `references/anti-slop.md`, and item 5 rejects glassmorphism. `code-style` says reuse Revision Hub liquid glass. Add one line: host system wins; ODYXS liquid glass is allowed.
3. **SEO 404 vs Financial Hub SPA.** `seo-launch-check` MUST says unknown routes answer 404. `cf-supabase-stack` says Financial Hub SPA fallback returns 200 by design. Make the SEO MUST defer to `cf-supabase-stack` for that host.
4. **Viewport “done” bar.** Many skills list private width sets. `viewport-qa` owns the matrix. Other skills should say “run viewport-qa” and may keep a 360/390/1280 minimum for a tiny copy change.
5. **Sound craft drift.** Align hit-on-cut, typing rate, and true-peak language, or say which skill owns each number. `brag-video-brief` already splits SFX / music / measure. Descriptions must match that split.
6. **`overlay-guard` `html:has`.** MUST forbids layout-changing `html:has`. Financial Hub `cookies.css` already uses it. Say: do not copy it into new work; do not rip out the existing rule unless asked.
7. **Licences.**
   - Root `LICENSE` omits the five engineering skills.
   - `odyxs-engineering/LICENSE` is a copy of the web pack list.
   - `odyxs-core/NOTICE.md` and `odyxs-extras/NOTICE.md` omit the engineering skills.
   - Root `NOTICE.md` already lists them. Make the other files match root NOTICE + skill frontmatter.

### Phase 3 — Cross-host packaging and docs

1. Add the Cursor marketplace and per-pack `.cursor-plugin/plugin.json` files.
2. Rewrite README install for three hosts. Owner wants every pack installed. Keep the always-on description warning, and say the owner still wants the full catalog.
3. Add a short `INSTALL.md` or a README section:
   - Claude Code marketplace
   - Cursor marketplace / Customize
   - Grok Build Terminal via Claude Code compatibility
   - Grok Build Agents Window via `~/.agents/skills/` or Cursor plugin install
   - Canonical symlink recipe, copied from `ui-craft/README.md` and applied to every pack
4. Make skill text host-neutral as described above.
5. Document `prompt-refiner` limits on Cursor and Grok.
6. Keep `ui-craft/README.md` in sync with the repo-wide install.

### Phase 4 — Checks, without removing skills

Skills stay. Add commands they can run.

First scripts:

1. `odyxs-web/skills/seo-launch-check/scripts/seo_launch_check.py` — assert the MUST list, exit 1.
2. `odyxs-web/skills/asset-diet/scripts/asset_diet.py` — budgets, exit 1 on MUST failures.
3. Extend `ui-craft` beyond `motion_scan.py`: spacing scale, concentric radii, hit targets, focus-visible, `tabular-nums`, `user-scalable=no`.

Then, if time remains:

- Ship or vendor the i18n validator named by `i18n-fr-en`.
- `pwa-push` static manifest / service-worker checker.
- Extend `overlay-guard/scripts/hit_test.py` for popup count, Escape/focus, dialog-in-viewport, footer shift.
- Secret / `service_role` scan for `security-review` and `cf-supabase-stack`.
- `study-content-pipeline` QUIZ schema check.
- `propulsion-review` formula runner on `engine_specs.json`.
- `mechanical-model-checks`: add the outward-normals check the skill already requires.
- Run `prompt-refiner/evals/check-examples.mjs` rules on live AUTO output, not only `examples.md`.

After a script exists, shrink the matching skill bullets to “run this, then judge the exceptions.”

### Phase 5 — Size, without dropping skills

1. Stop committing `odyxs-media/skills/real-sfx/vendor/`. Keep licence files and a pin. `setup.py init --uisfx` already exists. Document the setup step for all three hosts.
2. Move `graphify` pipeline code out of the 841-line `SKILL.md` into `references/pipeline.md` or scripts. Keep the honesty, shrink-guard, injection, and “grep is enough” rules in `SKILL.md`.
3. Move `real-sfx` research notes, `earshot` loops 4–5, and `real-sound` per-step command dumps into `references/`.
4. Shrink extras textbook `references/` or replace them with official-doc pointers. Keep project-relevant gates.
5. Deduplicate `prompt-refiner/skills/refine/reference/glossary-engineering.md` and `odyxs-engineering/references/engineering-glossary.md` if both plugins can share one file without breaking install.

Do not shrink safety language: secrets, repro-before-fix, never-synthesize, licence gates, engineering “concept model only”, refine hard rules, `ponytail` “never cut validation, security, accessibility”.

### Phase 6 — Evals

Add seeded-defect evals for skills that claim a check. Pass only if the agent ran the checker and did not mark the task done.

Start with `viewport-qa`, `overlay-guard`, `ui-craft`, `seo-launch-check`, `asset-diet`, `mechanical-model-checks`.

A checker with no eval is still better than a remembered checklist. Add the evals after the scripts exist.

## What not to do

- Do not uninstall packs or hide skills from the model.
- Do not archive `playwright-expert` or the language experts. Narrow them.
- Do not body-merge `real-sfx` + `real-sound` + `earshot`.
- Do not merge `ui-craft` + `immersive-landing` + `overlay-guard`.
- Do not add a second always-on router skill unless the owner asks.
- Do not invent Cursor or Grok features. If a host cannot run the Claude Code refiner hook, say so and keep `/refine`.
- Do not change product repos (Revision Hub, Financial Hub) in this task unless the owner asks. Name the commands those skills should call.
- Do not rename skills until the owner confirms the name map.
- Do not leave a folder name and frontmatter `name` out of sync after a rename.

## Acceptance checks

The work is done when all of these are true:

1. Every current live skill still exists and is still auto-invocable, under its confirmed new name.
2. Claude Code can still install all six plugins from `.claude-plugin/marketplace.json`.
3. Cursor can install the same six plugins from `.cursor-plugin/marketplace.json`.
4. README documents Grok Build Terminal and Agents Window install, including `~/.agents/skills/`.
5. `refine` routing no longer adds extras experts for routine project work.
6. `testing` and `code-style` no longer cite `tests/french_ui_test.py`.
7. `ui-craft` allows ODYXS liquid glass when that is the host system.
8. Root `LICENSE` and `odyxs-engineering/LICENSE` name the five engineering skills.
9. Skill bodies no longer require a Claude-only tool with no fallback.
10. `seo-launch-check` and `asset-diet` have exit-code scripts, or the PR says why a script could not be added.
11. `real-sfx/vendor/` is no longer the install payload, or the PR says why the MP3s must stay in git.
12. A short note in the PR lists what was verified on each host. If a host could not be launched here, say that plainly.
13. The PR includes the confirmed old → new name table, and every live folder name matches its frontmatter `name`.

## Review notes behind this brief

Five read-only reviews produced this brief: Poteto comparison, size, merges, repeats/contradictions, and mechanical enforcement.

Poteto’s current public practice is few judgment skills plus mechanical checks. This repo keeps a larger catalog because the owner wants every skill available. The response is coexistence, shorter descriptions, and scripts, not a smaller install.

Always-on cost with the full catalog is moderate. The harmful part is overlapping triggers and opposite orders, especially extras vs project skills, the three sound skills, the stale French test, and ui-craft vs liquid glass.

Most core, web, and engineering `SKILL.md` files are already short. The large bodies are `graphify`, `real-sfx`, `refine`, `earshot`, and `real-sound`.

Existing checks to keep and reuse: `viewport_qa.py`, `hit_test.py`, `motion_scan.py`, `check_pipes.py`, `check_clash.py`, real-sound `qa.py` / `audit.py`, real-sfx `verify.py` / `critique.py` / `selftest.py`.

## Suggested first PR

If you split the work:

1. Confirm the rename map with the owner, then rename and update references.
2. Contradictions, licence files, authority order, description narrowing, `refine` routing.
3. Cursor + Grok packaging, README/INSTALL, host-neutral tool wording.
4. SEO + asset-diet + ui-craft scripts, then vendor removal.

Keep each PR installable on all three hosts.
