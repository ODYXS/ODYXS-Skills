---
name: revision-hub-design
description: Rebuild a website in the Revision Hub design (liquid glass, Night / Day, Geist only). Use when the user gives a website link, or a page's content, and asks for a copy, a redesign or a version "with my design" / "in the Revision Hub style". Read the link, then rebuild its structure and content with this design system.
license: MIT
---

# Revision Hub design

The look of https://revision-hub.fr/, made by its author: liquid glass over a deep Night room or a pale Day room, one typeface,
one scale for everything. This skill turns another site into that look. Files here: `design.css` (the whole stylesheet: tokens,
glass, pills, docks, the Night / Day switch, dialogs) and `design.js` (the Night / Day choice and the glass lens). Copy them into
the new site (inline them, one self-contained page is the house style) and build on their classes.

## Workflow when given a link

1. **Read the site.** With the browser tools: open the link, take the page text and structure (`get_page_text`, `read_page`), and
   screenshots at 1280 and 390 px wide. List the pages or sections, the navigation, every component (hero, cards, forms, tables,
   tabs, dialogs), the interactions and the content. Look at every page the user names, or the main ones if none.
2. **Map, do not trace.** Keep the structure, the information, the features and the behaviour. Drop the source's colours, fonts,
   radii, shadows and layout habits: those come from this design. Match each part to one below (a nav bar is a glass dock,
   buttons are pills, a card is glass or content glass, a switch is the segmented control, a modal is the dialog).
3. **Build** plain HTML, CSS and vanilla JS, no framework, no CDN. The only outside request is Google Fonts for Geist
   (`family=Geist:wght@300..700`). Put `design.css` and `design.js` in, then the page's own CSS written on the tokens.
4. **Check** at 360, 390 and 1280 px, in Night and in Day: no sideways scroll, readable text, visible focus, nothing clipped.
5. **Say what was copied and what was changed.** Mention anything you could not reproduce.

**Rights.** A copy of someone else's site is for the user's own site, or with the owner's permission, or for a private mockup.
Reproduce the structure and function, but write your own wording or placeholders and use the user's own images and logo; never
carry over another party's logo, brand name, artwork or long text unless the user says it is theirs. If it is not clear whose
site it is, ask once.

## The system (all of it is in `design.css`; use the tokens, never new numbers)

- **Typeface:** Geist only. Hierarchy from weight (300 light, 400 regular, 500 medium, 600 semibold, 700 bold, `--w-*`), size,
  letter spacing (headings about -0.02 to -0.03em, small caps labels +0.06em) and line height (body 1.55, headings 1.05 to 1.2).
  Figures use tabular numerals. No second face, no monospace. Body 16 px; titles large and tight (the hub's is 79 px).
- **Rooms:** Night `--rh-room #0a0d1a`, ink `#f1f3fb`, muted `#a3abc6`. Day room `#e6e9f1`, ink `#10152a`, muted `#4f5873`.
  Both always work (`<html class="rh" data-mood="night|day">`, `design.js` sets it). One accent, `--accent #0f9d6b` (green), or the
  colour of the section; filled buttons use `--accent-fill` with white text. The iridescent rim colours (`--iris`) mark only the
  main action. Semantic colours (good, bad) stay separate from the accent.
- **Radii:** `--r-xs 6`, `--r-sm 10`, `--r-md 14`, `--r-lg 20`, `--r-xl 28`, `--r-pill 999`. Controls and bars are pills; cards
  20 to 28. Nested shapes are concentric (inner radius = outer radius - padding).
- **Borders:** `--bw 1px` hairline, `--bw-strong 2px`, `--bw-rim 1.2px` for the glass rim. Focus ring: 2.5 px, `--ink`, offset 3.
- **Spacing:** `--sp-1..6` = 4, 8, 12, 16, 24, 32 px, used for gaps. Card padding 20 px, air over a card's button 16 px.
- **Motion:** `--dur-1..4` = .2, .4, .7, 1.1 s. Easings: `--ease` (settle), `--spring`, `--soft-spring`, `--glide`. Hover lifts a
  pill 2 px and scales 1.03; press scales .97. Views rise 10 px. A page at rest runs no animation. Respect
  `prefers-reduced-motion`.
- **Icons:** `--ic-sm 14`, `--ic-md 18`, `--ic-lg 20`, stroked (stroke 1.9 to 2, round caps and joins), inheriting the ink.
- **Shadows:** `--shadow-1..3`, soft, tinted by the room (`--sh`).
- **Glass (`.lg`):** about 70% frost and 30% refraction. A 16 px blur with saturation 1.6 keeps text readable (12 px under the
  lens, `.refract`, added by `design.js` on Chromium: a faint turbulence, scale 9). The edge catches light three ways: a bright
  line along the top, a softer reflection along the bottom, a glow just inside the rim, plus the `::before` rim. Text on glass
  stays `--ink` and meets 4.5:1.
- **Parts:** `.pill` (glass button; add `.irid` for the main action), `.dock` (a glass capsule of arrows, dots or tabs),
  `.seg[role=radiogroup]` with a `.thumb` (the Night / Day and language switch: ink thumb sliding under the choice), `.share-ov`
  / `.share-box` (the dialog: nearly opaque glass over a blurred room).
- **Layout rules:** a switch or bar that must sit in the middle is centred mathematically: equal cells either side of it (grid
  `1fr auto 1fr`), so the sides weigh the same. Cards have one padding on top, sides and bottom. Short plain UI copy, real
  `<button>`s and links, aria labels, a first-class phone layout (a side gutter of at least 16 px, no horizontal scroll at 360).

## Starting page

```html
<!doctype html>
<html lang="en" class="rh">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>…</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geist:wght@300..700&display=swap">
<style>/* paste design.css, then the page's own CSS on the tokens */</style>
<script>/* paste design.js */</script>
</head>
<body>
  <nav class="dock lg" aria-label="Site"><a class="pill" href="#">Home</a></nav>
  <main>…</main>
</body>
</html>
```
