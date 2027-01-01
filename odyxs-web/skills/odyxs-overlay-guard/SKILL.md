---
name: odyxs-overlay-guard
description: >
  Rules and a hit-test script for floating UI that must never collide, trap focus, block clicks or
  hide content: the ODYXS z-index tokens, one prompt queue, safe auto-trigger moments,
  viewport-centred dialogs, bottom clearance, a dock that never pushes page content. Use when adding
  or editing modals, dialogs, toasts, the cookie banner, notification or review prompts, the study
  dock (mallette), the ODYXS bottom dock (Ask AI circle, nav pill, Tools circle), drawers, sheets,
  stock or market panels, Find bar, Ask AI button, sticky bars, or when something covers, overlaps,
  shifts or blocks another element ("can't click", "row doesn't open", "behind the dock", "ça passe
  derrière", "ça décale", "ça cache", "superposé"). Not for 3D model geometry.
metadata:
  author: ODYXS
  version: "3.0"
license: MIT
---

# Overlay guard

Boundaries: `odyxs-viewport-qa` detects collisions across viewports; this skill decides the fix. Visual styling of glass surfaces follows ODYXS-Architecture.

## The real z-index scale (use it, do not invent one)
From ODYXS-Architecture `assets/kit/tokens.css`:
~~~css
--z-under:-1; --z-low:1; --z-rim:2; --z-content:3;   /* layers inside one glass piece */
--z-lifted:20; --z-shell:29; --z-bar:30;             /* top bar, title blob */
--z-dialog:60;                                      /* dialogs and phone menu sheet */
--z-skip:70;                                        /* skip link */
~~~
Revision Hub dock (`dock/dock.css`): `--z-dock:45`, `--z-dock-panel:62`, `--z-modal:66`.
Order that must hold: page < top bar (30) < dock (45) < dialog (60) < dock panels (62) < dock modal (66) < skip link (70). A full-screen transition veil may sit above everything.

## Where things live (Revision Hub)
- Cookie consent: `base/cookies.js`, `base/cookies.css`; choice in `rh-cookies-v1`.
- Study dock, Find bar: `dock/dock.js`, `dock/dock.css`, `dock/find.js`; state in `rh-dock-v1`.
- Ask AI button and panel: `ask/`, positioned with the dock.
- Review card, push opt-in pop-up, Updates bubble `#notifyBubble`: `hub/hub.js`.
- Course footer `.rh-foot` (`dock/dock.css`), hub view footer `.vfoot` (`hub/hub.css`).

## Rules (Revision Hub)
- [ ] **MUST** Every stacking value is a token from the scale above. **NEVER** add a new literal such as `9999` or `2147483000`. Existing literals of that kind (`html:is(.rh-lang-out,.rh-lang-in)::after`, `.rh-pn-ov`, `#introOv`) are known debt: report them, change them only if asked.
- [ ] **MUST** One prompt queue for non-critical popups (cookies, push opt-in, review card, install). Show one; the next waits until it is dismissed. The push pop-up already waits for the cookie choice and for no review card or dialog.
- [ ] **MUST** While any dock tool, Find or Ask AI is open, the undecided cookie question hides, so only one floating surface sits above the dock.
- [ ] **NEVER** Auto-open a notification or review prompt on the account/login view, during a quiz or exam, or right after a failing score. The dock hides during exams and stays closed on Overview.
- [ ] **MUST** A floating dock or button never pushes page content. The course footer stays centred on the page when the dock opens or closes; where the open dock would reach past the middle (about 900-1120px), the footer moves **above** it (`.dk-up`), never sideways.
- [ ] **MUST** At widths <= 1024px with fixed bottom controls, content has bottom clearance at least the control height + its offset + a gap (`--dk-clear`), plus `env(safe-area-inset-bottom)`. The last row of a page ends on the line of the bottom corner buttons, between them.
- [ ] **MUST** Expanded dock on phones is one capsule: Ask AI becomes an item inside it (`seat()` in `dock.js`), with no second circle overhanging.
- [ ] **MUST** Dialogs are `position: fixed`, centred in the viewport, mounted on `body`. No ancestor sets `transform`, `filter`, `perspective`, `backdrop-filter` or `contain`, each of which makes `fixed` relative to that ancestor.
- [ ] **MUST** Escape and a visible close control dismiss every non-blocking overlay; focus returns to the opener.
- [ ] **MUST** Sticky or floating bars cover no heading or anchor target: `scroll-margin-top` on targets.

## Rules for every project
- [ ] **MUST** A cookie bar or card never changes page layout: no `html:has(...)` rule that reorders, hides or resizes content before consent.
- [ ] **MUST** Clearance applies at first paint too, not only at the end of the page, and on short phones (360x800, 360x740).
- [ ] **MUST** A clickable row is clickable across its whole area: no transparent layer or stacking context above it.
- [ ] **MUST** A sheet or panel opens scrolled to its top.

## Where things live (Financial Hub, `ODYXS/ODYXS`)
React and Vite. Paths are from the repo root.
- Frame: `src/app/Layout.tsx` mounts the cookie card, the bubbles, the dock and the toolbar, and sets `data-row` on `<html>` so room is reserved before the first paint.
- Dock: `src/components/Dock.tsx` (nav pill), `src/features/dock/Toolbar.tsx` and `Tools.tsx`, `src/features/dock/dockMath.ts` (which pages have the toolbar), `src/theme/dock.css`. Corner bubbles (`.bub`): `src/theme/shell.css`.
- Phone row (under 768px): Ask AI circle, nav pill, Tools circle; the Tools tray (`.dock-tray`) rises above the row. From 768px: Ask AI bubble bottom left, Tools bubble bottom right opening into a dock. On `/` the row is Updates, nav pill, Cookies.
- One open overlay: `src/features/dock/overlayStore.ts` (Tools or the Account sheet; opening one closes the other and the search panel; the cookie panel and a page change close both).
- Cookie consent: `src/features/cookies/CookieConsent.tsx`, `consentStore.ts`, `src/theme/cookies.css`; key `fh-consent`.
- Sheets: `src/features/stock/SheetShell.tsx` (`?stock=`), `src/features/newsletter/MarketSheet.tsx` (`?market=`).
- Stacking tokens are defined in `src/theme/site.css`: `--z-shell:29`, `--z-bar:30`, `--z-dock:45`, `--z-tray:46`, `--z-dialog:60`, `--z-skip:70`. Order (from `dock.css`): bar < dock < tray and tool panels < dialogs. The Revision Hub values above 60 do not apply here.
- Cases to check, not to copy: `src/theme/account.css:21` raises the dock above dialogs while the account sheet is open (from 768px); `src/theme/search.css:11` raises the search panel to `--z-dialog` over a stock sheet; `src/theme/cookies.css` uses `html:has(...)` to add footer room under the first-visit bar.

## Known failure modes (Financial Hub)
1. Cookie bar over the home bio before consent.
2. Carousel cards behind the dock at 360x800.
3. A watchlist row that does not open (a stacking bug: something above the row took the click).
4. The "after market closes" label over "EPS" in the earnings list, hiding one of them.

## Known failure modes (Revision Hub, check each when touching overlays)
1. First visit on mobile: cookie banner over "Leave a review" or "Review & Contact".
2. Mobile Learn with Find open: cookie banner over lesson text.
3. Exercises on mobile: expanded dock over MCQ options or the "Submit" bar.
4. Desktop/tablet Learn: footer jumps left when the dock opens.
5. Mobile dock expanded: Ask AI circle sticking out of the capsule.

## Hit test (any project)
Needs Python and Playwright. The script starts no server: serve the page first. It takes its viewports, states file and browser setup from `odyxs-viewport-qa`, so install both.

```
python <this skill>/scripts/hit_test.py URL [URL ...] --short-phone --states states.json --src src
```

It checks: centre and four edges of every clickable element with `elementFromPoint` (scrolled to mid-screen first); the gap above fixed bottom controls at first paint and at scroll end; `position: fixed` elements under an ancestor with `transform`, `filter`, `perspective`, `backdrop-filter`, `contain` or `will-change`; in states, a sheet that did not open at its top. With `--src` it lists z-index literals of two digits or more (reported, not failed). Exit code 1 on failure, one screenshot per failing state.

Not covered: what an open popup (`aria-expanded` with `aria-controls`) hides outside itself (intended), covers with `pointer-events: none` (look at the screenshot), layout shift on open, popup count. A `note:` line is content under a bar at first paint that scrolling frees; judge it on one-screen layouts.

Financial Hub: `npx vite --port 5199`, then
```
python <this skill>/scripts/hit_test.py http://localhost:5199/ http://localhost:5199/dev/dashboard http://localhost:5199/dev/newsletter \
  --short-phone --src src --init "localStorage.setItem('fh-consent',JSON.stringify({v:1,preferences:false,at:'2026-01-01T00:00:00Z'}))"
```
Cover the first visit with a `fresh` state.

## Check (Revision Hub)
1. `rg -n "z-index:\s*[0-9]{2,}" --glob '*.css'` and list every literal outside the tokens.
2. `python build_site.py`, serve with `node dev/devserver.mjs`, then run `odyxs-viewport-qa` including the open states.
3. At 360, 390, 820 and 1440 wide, in each state: occlusion check with `elementFromPoint`; compare footer centre before and after opening the dock (difference must be 0, unless `.dk-up`).
4. Fresh context reload: count non-critical popups visible at once (must be <= 1).
5. Open each dialog after scrolling far down: its rect lies inside the viewport.
6. `python tests/run_all.py`.

## Report
`Overlay | State | Viewport | Rule broken | File:line | Fix`.
