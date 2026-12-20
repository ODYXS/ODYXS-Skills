# ODYXS-Architecture pointer

This file is used only when the ODYXS-Architecture skill is installed.

Not a copy. The Design style section of a refined prompt must send the agent to the ODYXS-Architecture skill (`~/.claude/skills/ODYXS-Architecture/SKILL.md`). Use the points below to name the right file.

## Visual identity

Point the agent to `SKILL.md` ("Identity in five rules") and `design.css`. The five rules:
- Glass over a room: glass (`.lg`) floats over a Night or Day room, plain or fluted.
- Night and Day, both, always: every new visual works in both moods.
- One typeface: Geist, weights 300 to 700. No second face, no monospace.
- One scale of tokens: radii, spacing, motion, icons, shadows. No new numbers.
- Nothing runs at rest: animation plays on a change only, and respects `prefers-reduced-motion`.

For picking components, point to `COMPONENT-LIBRARY-LIST.md` first, then `COMPONENTS.md`.

## Colors and tokens

Point the agent to `tokens.css` and `TOKENS.md` (colors for Night and Day, radii, spacing, motion, shadows, z-index, breakpoints). A project overrides tokens only, never the kit files.

## Typography

Point the agent to `design.css` (Geist, `--w-*` weights) and `TOKENS.md`. Hierarchy from weight, size and letter spacing; tabular numerals for figures.

## Motion and transitions

Point the agent to `design.css` (`--dur-*`, easings), `PATTERNS.md` (page transitions, fold cards, overlays) and `BUILD.md` section 7 (reduced motion).

## Signature components and features

Point the agent to `COMPONENT-LIBRARY-LIST.md` and `COMPONENTS.md` for pills, docks, top bar, glass card, Night / Day switch and dialogs; `PATTERNS.md` for a full site layer; `LOGO.md` for a logo; `BUILD.md` for build, test and deploy (plain HTML, CSS and vanilla JS, one self-contained file per page).

## Never do

Point the agent to the "Don't" list in `SKILL.md`:
- Do not edit the kit files (`design.css`, `design.js`, `flute.js`) or build output.
- Do not reuse another project's logo or name for a new project.
- Do not put the rainbow rim (`.irid`) on every control; it is for the main action.
- Do not fade a container that holds glass (the blur inside is lost).
- Do not run animation at rest or skip `prefers-reduced-motion`.
- Do not add a framework, a bundler, a CDN (except the Geist font link) or a second typeface.
- Do not copy another party's logo, brand name, artwork or long text.
