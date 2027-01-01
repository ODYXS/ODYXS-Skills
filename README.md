# ODYXS-Skills

44 agent skills in five packs, for Claude Code, Cursor and Grok Build. The agent loads a skill by itself when its description matches the task. With `odyxs-refine` (in the `prompt-refiner` plugin) and `ODYXS-Architecture` (installed separately), that makes 46 usable skills. 4 more are archived.

## Install

Works in Claude Code, Cursor and Grok Build (Terminal and Agents Window) from the same skill folders. Claude Code:

```
claude plugin marketplace add ODYXS/ODYXS-Skills
claude plugin install odyxs-core@odyxs-skills --scope user
claude plugin install odyxs-web@odyxs-skills --scope user
claude plugin install odyxs-media@odyxs-skills --scope user
claude plugin install odyxs-extras@odyxs-skills --scope user
claude plugin install odyxs-engineering@odyxs-skills --scope user
claude plugin install prompt-refiner@odyxs-skills --scope user
```

Cursor: Customize, **From GitHub Repository**. Grok Build Terminal reads the Claude Code install; the Agents Window reads `~/.agents/skills/`. Every host and the link recipe: [INSTALL.md](INSTALL.md).

Install every pack: that is the intended setup. Each skill adds its description to every session (all packs: about 4,000 to 5,000 tokens), which is the price of having the full catalog on hand.

**Names changed on 2027-01-01.** Every skill now starts with `odyxs-`: see [the map](docs/rename-2027-01.md). Coming from `skills-pack`: run `claude plugin uninstall skills-pack@odyxs-skills` first.

`debugging-wizard`, `security-reviewer` and `test-master` overlapped `odyxs-debugging`, `odyxs-security-review` and `odyxs-testing`, and `revision-hub-design` duplicated `ODYXS-Architecture`. All four are kept in `archive/` and no pack loads them.

Some protocols (`odyxs-code-style`, `odyxs-debugging`, `odyxs-refactor-safety`, `odyxs-security-review`, `odyxs-testing`) name conventions from one project; adapt them to yours.

## Core protocols: `odyxs-core` (7)

| Skill | License | What it is for |
|---|---|---|
| `odyxs-code-style` | MIT | Use before writing or editing any code, HTML, CSS, JS or Python, in a new feature, a rename, a bugfix or boilerplate. |
| `odyxs-debugging` | MIT | Use when something is broken, failing, throwing, flaky or behaving differently than expected: bug, error, stack trace, failing test,... |
| `odyxs-prompt-engineer` | MIT | Writes, refactors, and evaluates prompts for LLMs — generating optimized prompt templates, structured output schemas, evaluation... |
| `odyxs-refactor-safety` | MIT | Use for any refactor, rename, move, extract, split or cleanup that must not change behavior. |
| `odyxs-security-review` | MIT | Use when a task touches authentication, login, accounts, user input, forms, API endpoints, serverless functions, secrets, API keys,... |
| `odyxs-testing` | MIT | Use when adding or changing behavior, fixing a bug, or before saying a task is done. |
| `odyxs-unslop-writing` | not stated | Cuts AI tells from text that people will read. |

## Web: `odyxs-web` (15)

| Skill | License | What it is for |
|---|---|---|
| `odyxs-asset-diet` | MIT | Page weight budget: no large inline base64, WebP/AVIF with dimensions and lazy loading, HTML size budget, unused fonts and scripts. |
| `odyxs-cf-supabase` | MIT | Conventions for a Cloudflare Workers or Pages Functions backend with Supabase Auth: token checks, keys, RLS, real 404s, robots and... |
| `odyxs-claims` | MIT | Checks disclaimers, estimate labels, promise or advice wording and help bubbles. Not legal advice. |
| `odyxs-data-integrity` | MIT | Outside data kept correct and current: fallback order, timeouts, cache lifetimes, stale feeds, missing values, AI extraction accuracy. |
| `odyxs-dataviz` | MIT | Resilient charts and dashboards: one-point and empty data, several entries on one date, orphan grid cells, empty carousels. |
| `odyxs-i18n-fr-en` | MIT | Keeps bilingual French/English sites consistent: untranslated leaks, tu/vous register, key parity, protected version numbers and code,... |
| `odyxs-immersive-landing` | MIT | Design playbook for expressive, sensory showcase sites: full-viewport world, two fonts, rhythm of dark, warm and light bands, restrained... |
| `odyxs-overlay-guard` | MIT | Rules against floating UI collisions, trapped popups, hidden CTAs and dead clicks: one z-index scale, one prompt queue, safe auto-trigger moments,... |
| `odyxs-patch-notes` | MIT | Release notes from git history and diffs, in the project's own format: patch notes in French and English, or a "What's new" page. |
| `odyxs-pwa-push` | MIT | Reliable service workers, manifests and safe Web Push: cache versioning, permission timing, confirm before broadcast, maskable icons. |
| `odyxs-review-loop` | MIT | Checks each item of a review or fix spec on the current build, then locks every fix with a regression check and a ledger entry. |
| `odyxs-seo-launch` | MIT | Pre-launch gate for SEO, social previews and basic accessibility: one h1, unique title and description, canonical, Open Graph, hreflang,... |
| `odyxs-study-content` | MIT | Turns course notes or PDFs into structured revision content: chapters, sections, MCQs with explanations, French and English, cheat sheets. |
| `odyxs-ui-craft` | MIT | Numeric, code-checkable UI craft rules for alignment rails, optical vs geometric centering, 4/8px spacing rhythm, concentric radii, motion,... |
| `odyxs-viewport-qa` | MIT | Pre-deploy Playwright QA across real viewports, Day and Night, each locale: overflow, clipped controls, contrast, occlusion, phone vs PC parity,... |

## Media: `odyxs-media` (4)

| Skill | License | What it is for |
|---|---|---|
| `odyxs-brag-video` | MIT | Writes a 15-30 second shot list for a product launch video (hook, live UI, feature, call to action) with timestamps, on-screen text... |
| `odyxs-earshot` | not stated | Listen with earshot whenever you must judge, choose, trim, verify or compare sound you cannot hear - picking a sound effect, music or... |
| `odyxs-real-sfx` | not stated | Sound design for motion videos with REAL recorded sounds from the user's own libraries (a sorted main pack of whooshes, hits, risers,... |
| `odyxs-real-sound` | not stated | Build premium, realistic soundtracks for code-made videos and animations from real licensed recordings - launch films, product and... |

## Extras: `odyxs-extras` (13)

| Skill | License | What it is for |
|---|---|---|
| `odyxs-code-review` | MIT | Use only when asked to review a pull request or a diff. |
| `odyxs-graphify` | not stated | Use when asked to map, graph or explore a codebase, or when graphify-out/ exists and the question is about structure. |
| `odyxs-javascript` | MIT | Writes, debugs, and refactors JavaScript code using modern ES2023+ features, async/await patterns, ESM module systems, and Node.js APIs. |
| `odyxs-legacy-modernizer` | MIT | Designs incremental migration strategies, identifies service boundaries, produces dependency maps and migration roadmaps, and generates... |
| `odyxs-mcp` | MIT | Use when building, debugging, or extending MCP servers or clients that connect AI systems with external tools and data sources. |
| `odyxs-nextjs` | MIT | Use when building Next.js 14+ applications with App Router, server components, or server actions. |
| `odyxs-playwright` | MIT | Use when writing E2E tests with Playwright, setting up test infrastructure, or debugging flaky browser tests. |
| `odyxs-ponytail` | MIT | Lazy senior dev mode: the smallest change that fully solves the task, and a reply a busy human understands in one read. |
| `odyxs-python` | MIT | Use when building Python 3.11+ applications requiring type safety, async programming, or robust error handling. |
| `odyxs-react` | MIT | Use when building React 18+ applications in .jsx or .tsx files, Next.js App Router projects, or create-react-app setups. |
| `odyxs-spec-miner` | MIT | Reverse-engineering specialist that extracts specifications from existing codebases. |
| `odyxs-typescript` | MIT | Implements advanced TypeScript type systems, creates custom type guards, utility types, and branded types, and configures tRPC for... |
| `odyxs-vue` | MIT | Builds Vue 3 components with Composition API patterns, configures Nuxt 3 SSR/SSG projects, sets up Pinia stores, scaffolds... |

## Engineering: `odyxs-engineering` (5)

For concept models built for visualisation (engines, mechanical assemblies). Nothing here is a design to build or fire. Install it only where you model.

| Skill | License | What it is for |
|---|---|---|
| `odyxs-propulsion-review` | MIT | Specs from the built model, physics checks with calculations shown, P&ID and sequences. |
| `odyxs-part-design` | MIT | Every part has a function, a plausible method, joints that could exist, a spec card. |
| `odyxs-model-checks` | MIT | Scripts: pipes on ports, connection graph, clashes, clearance, gimbal range, floating parts. |
| `odyxs-blender-build` | MIT | Gated parametric rebuild of an existing model in Blender. |
| `odyxs-technical-render` | MIT | Hardware materials, lighting, methalox ignition and proof shots. |

## Licenses

See `NOTICE.md`. The work by ODYXS is MIT (`LICENSE`). Skills that state no license are included as found; their authors keep their rights.

## Prompt refiner (separate plugin)

Rewrites each rough prompt (casual French, franglais, typos) into a precise English prompt before the chat sees it, so the conversation only holds the refined text. Haiku for short prompts, Sonnet for long or design prompts. A chip above the prompt shows when it works.

```
claude plugin marketplace add ODYXS/ODYXS-Skills
claude plugin install prompt-refiner@odyxs-skills --scope user
```

Commands: `/refiner on|off|last`, `/refine <prompt>` for a manual rewrite. Prefix a prompt with `raw:` to skip it. Details in `prompt-refiner/README.md`.
