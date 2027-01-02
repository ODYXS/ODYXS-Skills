---
name: ODYXS-UI-Rules&Design
description: >
  Numeric, code-checkable UI craft rules for alignment rails, optical vs
  geometric centering, 4/8px spacing rhythm, concentric radii, hairline borders,
  CSS subgrid, tabular-nums, text-wrap, 45-75ch measure and hit-target sizes
  (24px WCAG AA, 44px Apple, 48dp Material). Use whenever you build or style UI,
  write CSS, fix layout or alignment, review or audit frontend code, or when the
  task mentions spacing, radius, polish, craft or AI-generated look. Also for
  animations, transitions, motion, 60 FPS, jank, lag or "animation pas fluide".
metadata:
  author: ODYXS
  version: "1.0"
license: MIT
---

# UI Craft

Build and audit interfaces that read as designed, not generated. Every rule below is checkable in CSS or the DOM.

Source of truth for all numbers, CSS patterns, support tables and URLs: the research brief behind `references/`. Browser-support facts were checked 2026-12-21. Re-check `text-box-*` and `hanging-punctuation` before freezing a support matrix.

## Workflow

1. **Find the host system first.** Look for CSS custom properties, a Tailwind or theme config, or a tokens file. Use its spacing, radius, colour and type tokens. Use the fallback numbers in this skill only where the host defines nothing.
2. **Pick before you write.** Choose one density tier (`references/rhythm-radius.md`), the spacing scale, and the text rail for each column.
3. **Build** with the rules below. Load only the reference for the area you touch (table at the end).
4. **Audit before finishing any UI task.** Walk the checklist. Fix every MUST and NEVER failure. Report SHOULD failures you left.
5. **Report an audit** as a table: `Check | Status | Exact fix (CSS)`. Show the before/after CSS for each failure.

## Fallback tokens

Use when the host has none. Reference them by name everywhere else.

```css
:root {
  /* spacing scale: 4 8 12 16 24 32 48 64 96 */
  --s-1: 4px;  --s-2: 8px;  --s-3: 12px; --s-4: 16px; --s-5: 24px;
  --s-6: 32px; --s-7: 48px; --s-8: 64px; --s-9: 96px;

  --hairline: rgba(0, 0, 0, 0.08);          /* light surfaces */
  --hairline-dark: rgba(255, 255, 255, 0.08); /* dark surfaces */
  --shadow-border: 0 0 0 1px var(--hairline);
  --shadow-ambient: 0 1px 2px rgba(0, 0, 0, 0.04);
  --shadow-direct: 0 4px 12px rgba(0, 0, 0, 0.06);
}
```

Radius scale (dp/px): `0, 4, 8, 12, 16, 20, 28, 32, 48, full`.

## Rules and audit checklist

Tags: **MUST** fails the audit. **SHOULD** is reported when skipped. **NEVER** fails the audit.

Run this first, then judge the exceptions: `python <this skill>/scripts/ui_craft_scan.py <src>`. It judges literal values only (spacing not a multiple of 4, radii, 24px targets, outline, numeric tables, zoom); everything else on this list, and `var()`/`rem` values, stays manual.

### 1. Alignment rails (`references/alignment-rails.md`)
- [ ] **MUST** One primary text x-origin per column. A second rail only for a trailing action column. A third axis only if it is a documented grid column.
- [ ] **MUST** Flush-left by default. Center only short display blocks (hero, empty state).
- [ ] **MUST** Hover, active and focus chrome hangs outward 4-12px (negative margin, or `::before`/`::after`). Text and values stay on the rail.
- [ ] **SHOULD** Bullets, leading icons and opening quotes hang outside the text rail. Ship the `text-indent` fallback: `hanging-punctuation` is Safari-only.
- [ ] **SHOULD** Hairline grids are 1px at 6-10% ink (`--hairline`), structural, never boxing every card.
- [ ] **NEVER** Center forms, tables or settings. NEVER mix center and left alignment in one band without a grid reason.
- [ ] **NEVER** `text-align: justify` on UI copy. NEVER draw a grid overlay on `100vw` when content sits in a max-width column.

### 2. Optical alignment (`references/optical.md`)
- [ ] **SHOULD** Play triangles `translateX(1px)`. Chevrons and arrows balanced within ±1px toward the point. Set the amount per icon, not as a global token.
- [ ] **SHOULD** Circles and pills next to squares get about 1px overshoot or a slight shrink. Badge dots (6-8px) centre on cap height, not the line box.
- [ ] **SHOULD** Icons centre on cap height: `text-box: trim-both cap alphabetic` behind `@supports`, with the fallback from the reference.
- [ ] **MUST** Button padding comes from the spacing scale, never `em`. Inline : block is about 4:3 (16px type: 16px inline, 12px block). Size table in the reference.
- [ ] **NEVER** `place-items: center` on a play icon with no nudge. NEVER use `text-box-trim` without `@supports`.

### 3. Spatial rhythm (`references/rhythm-radius.md`)
- [ ] **MUST** Every gap, padding and margin comes from the scale. No `13px`, `17px`, `22px`.
- [ ] **MUST** Inner gap is strictly smaller than outer gap, by at least one scale step, at every nesting level. Card padding must be smaller than the card-to-card gap.
- [ ] **MUST** Heading space-after : space-before is between 1:2 and 1:4 (example: `margin-block: 32px 8px`). A heading sits closer to what it introduces.
- [ ] **MUST** Adjacent scale values are at least 1.25x apart for values of 12px and up.
- [ ] **SHOULD** One density tier per view. Never size section gaps in `em` of the heading.
- [ ] **NEVER** Stack `margin-bottom` on one element and `margin-top` on the next into unexplained space.

### 4. Radius and edges (`references/rhythm-radius.md`)
- [ ] **MUST** Nested radii are concentric: `r_outer = r_inner + padding`, within 1px. Child radius is at most its parent's.
- [ ] **MUST** One stroke per edge: a border or a shadow ring, not both in the same colour. No `outline` stacked with a ring.
- [ ] **SHOULD** Radii come from the radius scale above. No 7px or 11px except to correct a concentric pair.
- [ ] **SHOULD** Elevated surfaces use layered shadows (`--shadow-border` + ambient + direct).
- [ ] **NEVER** Adjacent `1px` borders that collapse to 2px.
- [ ] **NEVER** One radius for buttons, inputs, cards and modals. NEVER a coloured glow shadow in place of a border. NEVER 2px grey borders "for visibility".

### 5. CSS craft (`references/css-patterns.md`)
- [ ] **MUST** `font-variant-numeric: tabular-nums` on prices, metrics, timestamps, counters and table numbers.
- [ ] **MUST** A visible `:focus-visible` ring. No bare `outline: none`.
- [ ] **SHOULD** Sibling cards align headers, bodies and footers with `grid-template-rows: subgrid` and a matching `grid-row: span N`.
- [ ] **SHOULD** `text-wrap: balance` on headings and short titles. `text-wrap: pretty` on body copy.
- [ ] **SHOULD** Reading columns `max-width` 45-75ch, starting at `66ch`. Never on tables, nav or dashboards.
- [ ] **SHOULD** `align-items: baseline` when one row mixes font sizes. Never baseline-align an icon.
- [ ] **NEVER** Disable zoom (scripted).

### 6. Hit targets (`references/hit-targets.md`)
Three standards, never conflated: **24x24 CSS px** WCAG 2.2 AA minimum, **44x44 pt** Apple HIG (and WCAG AAA), **48x48 dp** Material 3.
- [ ] **MUST** Pointer targets are at least 24x24 CSS px, or meet the 2.5.8 spacing exception.
- [ ] **MUST** Mobile, primary and destructive controls are at least 44x44.
- [ ] **SHOULD** Material or Android-first products use at least 48x48 dp, with 8dp or more between targets.
- [ ] **MUST** Icon-only controls expand the hit area by padding or `::after { inset: -Npx }`. The visual size stays.
- [ ] **MUST** A label and its checkbox or radio share one target. No dead zones.
- [ ] **NEVER** Let expanded hit boxes overlap. Hit area is never smaller than the visible hover background.
- Exempt, do not "fix": inline links in sentences, unmodified user-agent controls, essential map pins.

### 7. AI slop (`references/anti-slop.md`)
The host design system wins over this list: ODYXS liquid glass is allowed in projects that use it.

- [ ] **NEVER** Any item on the reject list in `references/anti-slop.md`. Read it before finishing a visual task. The usual hits: purple-indigo gradient hero, three equal icon cards, dual centred CTAs, glow shadows, emoji icons, nested cards, one radius everywhere, bounce on every hover.
- [ ] **SHOULD** Replace a reject with one of the listed positive alternatives. Do not swap into the second-order default (oatmeal canvas, oversized serif, terracotta or sage, mono eyebrows).

### 8. Motion (`references/motion.md`)
Run `python scripts/motion_scan.py <src>` (path from this skill's folder) before finishing motion work.
- [ ] **MUST** Animate only `transform` and `opacity` (and `visibility` switched at the end).
- [ ] **SHOULD** Colour changes are allowed only on small elements, and are reported.
- [ ] **NEVER** Transition `width`, `height`, `top`, `left`, `margin`, `padding`, `box-shadow`, `filter` or `backdrop-filter`. Fade a pseudo-element's `opacity` instead of animating a shadow; keep glass `filter` static.
- [ ] **NEVER** `transition: all`.
- [ ] **MUST** Every animation and transition stops or becomes instant under `prefers-reduced-motion: reduce`.
- [ ] **MUST** Nothing animates at rest (ODYXS-Architecture rule 5).
- [ ] **SHOULD** Tab or view switches cross-fade with opacity plus a small translate, with no jump in container height.
- [ ] **SHOULD** Durations and easings come from the host tokens (`--dur-*`, `--ease`).

### 9. States and surfaces
<!-- Adapted from hzblj/skills (MIT, Jan Blazej) and pbakaus/impeccable (Apache-2.0, Paul Bakaus), reworded and shortened: see NOTICE.md -->
- [ ] **MUST** Each control and data view has its hover, disabled, loading, error and empty states where they can occur.
- [ ] **NEVER** Put a primary action or essential information behind hover only: touch has none.
- [ ] **SHOULD** Tappable buttons give press feedback: `:active { transform: scale(0.96) }`, never below 0.95, off when disabled.
- [ ] **SHOULD** Photos get a neutral 1px edge: `outline: 1px solid rgba(0,0,0,.1); outline-offset: -1px` (white at 10% on dark).
- [ ] **SHOULD** Flex and grid children holding long text or French strings get `min-width: 0` and may wrap.

## Key CSS

The patterns used in nearly every task. Full versions and variants are in the references.

```css
:focus-visible { outline: 2px solid currentColor; outline-offset: 2px; }

@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { animation: none !important; transition: none !important; }
}

button, a, [role="button"] { touch-action: manipulation; }
input, select, textarea { font-size: 16px; } /* stops iOS zoom */

.num, table, .price, .stat { font-variant-numeric: tabular-nums lining-nums; }

h1, h2, h3, figcaption { text-wrap: balance; }
.prose p, .prose li { text-wrap: pretty; }
.prose { max-width: 66ch; }
```

## Reference map

| Touching | Read |
|---|---|
| Rails, hover hang, hanging marks, hairline grids, 12-column grids | `references/alignment-rails.md` |
| Icon nudges, overshoot, cap-height centring, button padding, `text-box-*` | `references/optical.md` |
| Scale, density tiers, heading spacing, radii, rings, double borders | `references/rhythm-radius.md` |
| Subgrid, numerals, baseline, text-wrap, measure | `references/css-patterns.md` |
| Target sizes, hitbox expansion, tests | `references/hit-targets.md` |
| Transitions, keyframes, reduced motion, motion scan | `references/motion.md` |
| Reject list, positive alternatives, craft voices | `references/anti-slop.md` |
| Verified URLs | `references/sources.md` |
