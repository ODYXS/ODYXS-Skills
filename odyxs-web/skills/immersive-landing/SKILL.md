---
name: immersive-landing
description: >
  Design playbook for expressive, sensory showcase sites: full-viewport world,
  two fonts, rhythm of dark, warm and light bands, restrained 60fps motion. Use
  when designing or redesigning a brand, product, portfolio or storytelling
  landing page. Not for dashboards or app screens.
metadata:
  author: ODYXS
  version: "1.0"
license: MIT
---

# Immersive landing

## Before code
Write three lines: the subject, the one feeling, the signature element (a texture, photo, object or motion that only this subject would have). Ask for real photography and copy; mark placeholders visibly if none.

## Rules
- [ ] **MUST** First viewport (`min-height: 100svh`) shows the subject: full-bleed photo, texture or atmosphere. No cramped banner, no generic card grid.
- [ ] **MUST** At most 2 font families: one expressive display, one clean body face. **NEVER** script or novelty faces for body, nav or labels.
- [ ] **MUST** Sections alternate dark, warm and light bands with varied density. **NEVER** one uniform white scroll.
- [ ] **MUST** Motion uses `transform` and `opacity`, holds 60fps on a phone, and stops under `prefers-reduced-motion`. Content is visible without JS.
- [ ] **MUST** Text over imagery reaches 4.5:1 (scrim if needed).
- [ ] **MUST** Real working forms and links; zero typos; story specific to the subject.
- [ ] **SHOULD** Images in AVIF or WebP with dimensions; the first one preloaded, not lazy.

## Finish
Screenshot 390 and 1440 wide, run `viewport-qa`, then remove one decorative element that serves nothing.
