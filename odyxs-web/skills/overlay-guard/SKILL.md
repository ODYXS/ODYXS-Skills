---
name: overlay-guard
description: >
  Rules for floating UI that must never collide, trap focus or hide content: the ODYXS z-index
  tokens, one prompt queue, safe auto-trigger moments, viewport-centred dialogs, bottom clearance,
  a dock that never pushes page content. Use when adding or editing modals, dialogs, toasts, the
  cookie banner, notification or review prompts, the study dock (mallette), Find bar, Ask AI button,
  sticky bars, or when something covers, overlaps or shifts another element ("ça passe derrière",
  "ça décale", "ça cache", "superposé").
metadata:
  author: ODYXS
  version: "2.0"
license: MIT
---

# Overlay guard

Boundaries: `viewport-qa` detects collisions across viewports; this skill decides the fix. Visual styling of glass surfaces follows ODYXS-Architecture.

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

## Rules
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

## Known failure modes (check each when touching overlays)
1. First visit on mobile: cookie banner over "Leave a review" or "Review & Contact".
2. Mobile Learn with Find open: cookie banner over lesson text.
3. Exercises on mobile: expanded dock over MCQ options or the "Submit" bar.
4. Desktop/tablet Learn: footer jumps left when the dock opens.
5. Mobile dock expanded: Ask AI circle sticking out of the capsule.

## Check
1. `rg -n "z-index:\s*[0-9]{2,}" --glob '*.css'` and list every literal outside the tokens.
2. `python build_site.py`, serve with `node dev/devserver.mjs`, then run `viewport-qa` including the open states.
3. At 360, 390, 820 and 1440 wide, in each state: occlusion check with `elementFromPoint`; compare footer centre before and after opening the dock (difference must be 0, unless `.dk-up`).
4. Fresh context reload: count non-critical popups visible at once (must be <= 1).
5. Open each dialog after scrolling far down: its rect lies inside the viewport.
6. `python tests/run_all.py`.

## Report
`Overlay | State | Viewport | Rule broken | File:line | Fix`.
