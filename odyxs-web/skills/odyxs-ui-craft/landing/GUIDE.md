---
name: odyxs-immersive-landing
description: >
  Design playbook for expressive, sensory showcase and client sites: full-viewport world, two
  fonts, rhythm of dark, warm and light bands, restrained 60fps motion, real photography and copy.
  Use when designing or redesigning a brand, product, restaurant, portfolio or storytelling landing
  page, or for "page vitrine", "site immersif", "landing". Not for
  dashboards, app screens, or sites in the ODYXS liquid-glass style (use ODYXS-Architecture).
metadata:
  author: ODYXS
  version: "2.0"
license: MIT
---

# Immersive landing

Boundaries: if the request says "in the ODYXS style", "with my design" or "Revision Hub style", ODYXS-Architecture wins. Numeric craft (spacing, radii, hit targets) follows `../craft/GUIDE.md`. Image weight follows `odyxs-launch` (assets).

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

The full width matrix belongs to `odyxs-viewport-qa`: run it before calling UI work done. The widths named here are the minimum for a tiny copy change.

## Finish
1. Screenshot 360, 390 and 1440 wide, and with reduced motion emulated.
2. Run `odyxs-viewport-qa` and `odyxs-launch` (seo).
3. Remove one decorative element that serves nothing, and say which.
