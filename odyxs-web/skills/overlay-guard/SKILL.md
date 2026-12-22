---
name: overlay-guard
description: >
  Rules against floating UI collisions, trapped popups and hidden CTAs: one
  z-index scale, one prompt queue, safe auto-trigger moments, scroll clearance,
  viewport-centered modals. Use when adding or editing modals, toasts, cookie
  banners, notification or review prompts, sticky headers or floating buttons.
metadata:
  author: ODYXS
  version: "1.0"
license: MIT
---

# Overlay guard

## Rules
- [ ] **MUST** One z-index scale in custom properties. Reuse the host's names if it has them:
  `--z-sticky: 10; --z-fab: 20; --z-drawer: 30; --z-modal: 40; --z-toast: 50;`
- [ ] **NEVER** A literal `z-index` such as `9999` outside that scale.
- [ ] **MUST** One prompt queue for non-critical popups (cookies, notifications, reviews, install). Show one; queue the next until it is dismissed.
- [ ] **NEVER** Auto-open a notification or review prompt on a login or account screen, during a quiz or exam, or right after a failing score.
- [ ] **MUST** At widths <= 1024px with a fixed bottom-corner button, the main container has `padding-bottom` >= 90px (plus `env(safe-area-inset-bottom)`).
- [ ] **MUST** Confirmation modals are `position: fixed` and centered in the viewport. A native `<dialog>` with `showModal()` does both and traps focus.
- [ ] **MUST** No ancestor of a fixed overlay sets `transform`, `filter`, `perspective` or `backdrop-filter`: each makes `fixed` relative to that ancestor. Mount overlays on `body`.
- [ ] **MUST** Escape and a visible close control dismiss every non-blocking overlay; focus returns to the opener.
- [ ] **MUST** Sticky or floating nav covers no heading or filter: `scroll-margin-top` on anchor targets, top padding on the container.

## Check
1. Search: `rg -n "z-index:\s*\d{2,}|position:\s*fixed"`.
2. At 390x844 and 1440x900, scroll to the bottom: every footer link passes `elementFromPoint` at its centre.
3. Open each modal after scrolling far down: its rect lies inside the viewport.
4. Clear storage and reload: count popups visible at once (must be <= 1).

## Report
`Overlay | Rule broken | File:line | Fix`.
