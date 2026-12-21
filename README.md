# Skills pack

28 skills for Claude Code, packaged as one plugin. Claude loads a skill by itself when its description matches the task.

## Install

```
claude plugin marketplace add ODYXS/ODYXS-Skills
claude plugin install skills-pack@odyxs-skills --scope user
```

Then restart Claude Code, or run `/reload-plugins` in an open session. Plugin skills carry the plugin's name, for example `skills-pack:python-pro`. To remove the pack: `claude plugin uninstall skills-pack@odyxs-skills`.

Each skill adds a short description to every session's context, so install the pack only if you want most of them. To keep a few, copy those folders from `skills-pack/skills/` into your own `~/.claude/skills/` instead.

## Written for one workflow

These five are protocols (reproduce then fix, test before and after a refactor, a security checklist). They name conventions from one project; adapt them to yours.

| Skill | License | What it is for |
|---|---|---|
| `code-style` | not stated | Use before writing or editing any code, HTML, CSS, JS or Python, in a new feature, a rename, a bugfix or bo... |
| `debugging` | not stated | Use when something is broken, failing, throwing, flaky or behaving differently than expected: bug, error, s... |
| `refactor-safety` | not stated | Use for any refactor, rename, move, extract, split or cleanup that must not change behavior. |
| `security-review` | not stated | Use when a task touches authentication, login, accounts, user input, forms, API endpoints, serverless funct... |
| `testing` | not stated | Use when adding or changing behavior, fixing a bug, or before saying a task is done. |

## Language and engineering experts (MIT, by Jeffallan)

| Skill | License | What it is for |
|---|---|---|
| `code-reviewer` | MIT | Analyzes code diffs and files to identify bugs, security vulnerabilities (SQL injection, XSS, insecure dese... |
| `debugging-wizard` | MIT | Parses error messages, traces execution flow through stack traces, correlates log entries to identify failu... |
| `javascript-pro` | MIT | Writes, debugs, and refactors JavaScript code using modern ES2023+ features, async/await patterns, ESM modu... |
| `legacy-modernizer` | MIT | Designs incremental migration strategies, identifies service boundaries, produces dependency maps and migra... |
| `mcp-developer` | MIT | Use when building, debugging, or extending MCP servers or clients that connect AI systems with external too... |
| `nextjs-developer` | MIT | Use when building Next.js 14+ applications with App Router, server components, or server actions. |
| `playwright-expert` | MIT | Use when writing E2E tests with Playwright, setting up test infrastructure, or debugging flaky browser tests. |
| `prompt-engineer` | MIT | Writes, refactors, and evaluates prompts for LLMs — generating optimized prompt templates, structured outpu... |
| `python-pro` | MIT | Use when building Python 3.11+ applications requiring type safety, async programming, or robust error handl... |
| `react-expert` | MIT | Use when building React 18+ applications in .jsx or .tsx files, Next.js App Router projects, or create-reac... |
| `security-reviewer` | MIT | Identifies security vulnerabilities, generates structured audit reports with severity ratings, and provides... |
| `spec-miner` | MIT | Reverse-engineering specialist that extracts specifications from existing codebases. |
| `test-master` | MIT | Generates test files, creates mocking strategies, analyzes code coverage, designs test architectures, and p... |
| `typescript-pro` | MIT | Implements advanced TypeScript type systems, creates custom type guards, utility types, and branded types,... |
| `vue-expert` | MIT | Builds Vue 3 components with Composition API patterns, configures Nuxt 3 SSR/SSG projects, sets up Pinia st... |

## Other skills

| Skill | License | What it is for |
|---|---|---|
| `earshot` | not stated | Listen with earshot whenever you must judge, choose, trim, verify or compare sound you cannot hear - pickin... |
| `graphify` | not stated | Use for any question about a codebase, its architecture, file relationships, or project content — especiall... |
| `ponytail` | MIT | Lazy senior dev mode: the smallest change that fully solves the task, and a reply a busy human understands... |
| `real-sfx` | not stated | Sound design for motion videos with REAL recorded sounds from the user's own libraries (a sorted main pack... |
| `real-sound` | not stated | Build premium, realistic soundtracks for code-made videos and animations from real licensed recordings - la... |
| `revision-hub-design` | not stated | Rebuild a website in the Revision Hub design (liquid glass, Night / Day, Geist only). |
| `unslop-writing` | not stated | Cut AI tells from any writing. |
| `ui-craft` | not stated | Numeric, code-checkable UI craft rules for alignment, spacing, radii, CSS patterns and hit targets, plus an AI-slop reject... |

## Licenses

See `NOTICE.md`. Skills that state no license are included as found; their authors keep their rights.

## Prompt refiner (separate plugin)

Rewrites each rough prompt (casual French, franglais, typos) into a precise English prompt before the chat sees it, so the conversation only holds the refined text. Haiku for short prompts, Sonnet for long or design prompts. A chip above the prompt shows when it works.

```
claude plugin marketplace add ODYXS/ODYXS-Skills
claude plugin install prompt-refiner@odyxs-skills --scope user
```

Commands: `/refiner on|off|last`, `/refine <prompt>` for a manual rewrite. Prefix a prompt with `raw:` to skip it. Details in `prompt-refiner/README.md`.
