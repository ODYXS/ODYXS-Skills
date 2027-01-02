> Guide of `ODYXS-UI-Rules&Design`. This file is not a skill and does not trigger on its own.
>
> **Open when** the task designs or redesigns a brand, product, restaurant, portfolio, or storytelling page, or the user says "page vitrine", "site immersif", or "landing".
>
> **Skip when** the page is a dashboard, an app screen, or the ODYXS liquid-glass style. ODYXS-Architecture wins for that style.
>
> **Also open** `craft/GUIDE.md` for spacing, radii, and hit targets.


# Immersive landing

Boundaries: if the request says "in the ODYXS style", "with my design" or "Revision Hub style", ODYXS-Architecture wins. Numeric craft (spacing, radii, hit targets) follows `../craft/GUIDE.md`. Image weight follows `ODYXS-Launch` (assets).

## Stack default
Plain HTML, CSS and vanilla JS, one self-contained page, unless the project already uses something else. No framework or bundler added unasked.

## Before code
Write three lines and show them: the subject, the one feeling, the signature element (a texture, photo, object or motion only this subject would have). Ask for real photography and copy; if none, use visibly marked placeholders, never invented facts, prices or reviews.

## Rules
- [ ] **MUST** First viewport (`min-height: 100svh`) shows the subject: full-bleed photo, texture or atmosphere. No cramped banner, no generic card grid.
- [ ] **MUST** At most 2 font families: one expressive display, one clean body face. **NEVER** script or novelty faces for body, nav or labels.
- [ ] **MUST** Sections alternate dark, warm and light bands with varied density. **NEVER** one uniform white scroll.
- [ ] **MUST** Motion uses `transform` and `opacity` only, holds 60fps on a phone (no layout-triggering animation, no scroll handlers doing layout reads per frame without `requestAnimationFrame`), and stops under `prefers-reduced-motion`. Content is visible without JS.
- [ ] **MUST** Text over imagery reaches 4.5:1 (add a scrim if needed).
- [ ] **MUST** Real working forms and links; zero typos; story specific to the subject.
- [ ] **MUST** Works at 360, 390, 768 and 1280 wide; tap targets at least 44px; no horizontal overflow.
- [ ] **SHOULD** Images in AVIF or WebP with `width`/`height`; the hero image preloaded, not lazy; everything below the fold lazy.

The full width matrix belongs to `ODYXS-Testing`: run it before calling UI work done. The widths named here are the minimum for a tiny copy change.

## Finish
1. Screenshot 360, 390 and 1440 wide, and with reduced motion emulated.
2. Run `ODYXS-Testing` and `ODYXS-Launch` (seo).
3. Remove one decorative element that serves nothing, and say which.
