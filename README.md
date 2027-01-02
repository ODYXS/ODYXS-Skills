# ODYXS-Skills

19 agent skills in five packs, for Claude Code, Cursor, Grok Build and Codex. This branch uses the lowercase skill names Codex requires. The agent loads a skill by itself when its description matches the task. With `odyxs-prompt-engineer` (in the `prompt-refiner` plugin) and `ODYXS-Architecture` (installed separately), that makes 21 usable skills. 6 more are archived.

## Install

Works in Claude Code, Cursor, Grok Build (Terminal and Agents Window) and Codex from the same skill folders. Claude Code:

```
claude plugin marketplace add ODYXS/ODYXS-Skills
claude plugin install odyxs-core@odyxs-skills --scope user
claude plugin install odyxs-web@odyxs-skills --scope user
claude plugin install odyxs-media@odyxs-skills --scope user
claude plugin install odyxs-extras@odyxs-skills --scope user
claude plugin install odyxs-engineering@odyxs-skills --scope user
claude plugin install prompt-refiner@odyxs-skills --scope user
```

Cursor: Customize, **From GitHub Repository**. Grok Build Terminal reads the Claude Code install; the Agents Window reads `~/.agents/skills/`. Codex: `codex plugin marketplace add ODYXS/ODYXS-Skills --ref cursor/codex-skill-names-9c62`, or link the skill folders into `~/.agents/skills/`. Every host and the link recipe: [INSTALL.md](INSTALL.md).

Install every pack: that is the intended setup. Each skill adds its description to every session (all packs: about 3,000 to 4,000 tokens), which is the price of having the full catalog on hand.

**Skills merged on 2027-01-02.** Related skills are now one skill with a guide per part; nothing was removed ([the map](docs/rename-2027-01.md#merged-on-2027-01-02)). The skill description is the trigger. A guide opens only when that skill's table says the task matches it.

**Names on this branch.** Every skill name is lowercase and matches its folder, which is what Codex requires: see [the map](docs/rename-2027-01.md#lowercase-for-codex). Coming from `skills-pack`: run `claude plugin uninstall skills-pack@odyxs-skills` first.

`debugging-wizard`, `security-reviewer` and `test-master` overlapped `odyxs-security-review` and `odyxs-testing`, and `revision-hub-design` duplicated `ODYXS-Architecture`. `ODYXS-Spec-Miner` and `ODYXS-Legacy-Modernizer` were archived as unused. They have been removed; git history keeps them.

Some protocols (`odyxs-code-style`, `odyxs-security-review`, `odyxs-testing`) name conventions from one project; adapt them to yours.

## Core protocols: `odyxs-core` (4)

| Skill | License | What it is for |
|---|---|---|
| `odyxs-code-style` | MIT | Use before writing or editing any code, HTML, CSS, JS or Python, in a new feature, a rename, a bugfix or boilerplate. |
| `odyxs-security-review` | MIT | Use when a task touches authentication, login, accounts, user input, forms, API endpoints, serverless functions, secrets, API keys,... |
| `odyxs-testing` | MIT | Every check: tests, debugging, safe refactors, Playwright, code review on request, visual QA, review-fix follow-up, audio. |
| `odyxs-unslop-writing` | not stated | Cuts AI tells from text that people will read. |

## Web: `odyxs-web` (6)

| Skill | License | What it is for |
|---|---|---|
| `odyxs-backend` | MIT | Cloudflare and Supabase backend conventions (tokens, keys, RLS, real 404s), plus service workers, manifests and safe Web Push. |
| `odyxs-data` | MIT | Resilient charts and dashboards, and outside data kept correct and current: fallbacks, cache lifetimes, stale feeds, missing values, AI extraction. |
| `odyxs-language` | MIT | Keeps bilingual French/English sites consistent: untranslated leaks, tu/vous register, key parity, protected version numbers and code,... |
| `odyxs-launch` | MIT | Pre-launch gates: SEO, link previews and basic accessibility; page weight and images; claims and disclaimers. Not legal advice. |
| `odyxs-revision-hub` | MIT | Course notes to chapters and MCQs; release notes from git history. |
| `odyxs-ui-rules-design` | MIT | Numeric, code-checkable UI craft rules (rails, rhythm, radii, motion, hit targets) and a playbook for expressive showcase landing pages. |

## Media: `odyxs-media` (2)

| Skill | License | What it is for |
|---|---|---|
| `odyxs-brag-video` | MIT | Writes a 15-30 second shot list for a product launch video (hook, live UI, feature, call to action) with timestamps, on-screen text... |
| `odyxs-sound` | not stated | Sound for videos from real licensed recordings, never synthesized: effects placed on the exact frame, or a full soundtrack with mix, master and credits. |

## Extras: `odyxs-extras` (5)

| Skill | License | What it is for |
|---|---|---|
| `odyxs-graphify` | not stated | Use when asked to map, graph or explore a codebase, or when graphify-out/ exists and the question is about structure. |
| `odyxs-coding` | MIT | JavaScript, TypeScript, Python, React, Next.js and Vue, one guide each. |
| `odyxs-mcp` | MIT | Use when building, debugging, or extending MCP servers or clients that connect AI systems with external tools and data sources. |
| `odyxs-ponytail` | MIT | Lazy senior dev mode: the smallest change that fully solves the task, and a reply a busy human understands in one read. |
| `odyxs-software` | MIT, Apache-2.0 | Excel financial models, finance and accounting close work, Blender rebuild and renders. |

## Engineering: `odyxs-engineering` (2)

For concept models built for visualisation (engines, mechanical assemblies). Nothing here is a design to build or fire. Install it only where you model.

| Skill | License | What it is for |
|---|---|---|
| `odyxs-propulsion-review` | MIT | Specs from the built model, physics checks with calculations shown, P&ID and sequences. |
| `odyxs-mechanical` | MIT | Logical, assemblable parts with spec cards, and scripts that check ports, pipes, clashes, clearance, gimbal range and floating parts. |

## Licenses

See `NOTICE.md`. The work by ODYXS is MIT (`LICENSE`). Skills that state no license are included as found; their authors keep their rights.

## Prompt refiner (separate plugin)

Rewrites each rough prompt (casual French, franglais, typos) into a precise English prompt before the chat sees it, so the conversation only holds the refined text. Haiku for short prompts, Sonnet for long or design prompts. A chip above the prompt shows when it works.

```
claude plugin marketplace add ODYXS/ODYXS-Skills
claude plugin install prompt-refiner@odyxs-skills --scope user
```

Commands: `/refiner on|off|last`, `/refine <prompt>` for a manual rewrite. Prefix a prompt with `raw:` to skip it. Details in `prompt-refiner/README.md`.
