---
name: viewport-qa
description: >
  Pre-deploy browser QA of a web page across real viewports, Night/Day and FR/EN, including hash
  views and open overlays: horizontal overflow, console and network errors, clipped controls,
  contrast, and floating elements covering content. Use before deploying or saying a frontend
  change is done, when auditing a live site, verifying a responsive, theme or overlay fix, or when
  asked to check mobile, tablette, téléphone, "sur mobile", "en mode nuit", "vérifie le site".
metadata:
  author: ODYXS
  version: "2.0"
license: MIT
---

# Viewport QA

Boundaries: this skill **finds** visual and runtime failures. Fixing overlay collisions follows `overlay-guard`; spacing, alignment and radii follow `ui-craft`; metadata follows `seo-launch-check`.

## Where things live (Revision Hub, `revision-hub-source`)
- Build: `python build_site.py` writes `website/revision-hub/public/`. Always test the **built** output, never the sources.
- Serve: `node dev/devserver.mjs` gives `http://localhost:8766` (functions, fake AI, local store, local accounts).
- Tests: `python tests/run_all.py` (about 7 min; `python tests/run_all.py -j1` runs one suite at a time). `CLAUDE.md` says: build, then run the tests, before saying a change is done.
- Theme: `localStorage['rh-theme-v1']` = `night` | `day`, applied as `data-mood` on `<html class="rh">`. No value means follow the system.
- Language: `localStorage['ui-lang']` = `en` | `fr` (or `?lang=fr`).
- Views are hashes (`#account`, `#patches`, `#legal`, course tabs Overview / Learn / Exercises / Exam). A URL check alone misses them.

## Matrix (run in full)
| Axis | Values |
|---|---|
| Viewport | phone 360x800 and 390x844, tablet 768x1024 and 820x1180, desktop 1280x800 and 1440x900 |
| Theme | Night and Day |
| Language | EN and FR (if the site is bilingual) |
| State | page as loaded, plus each view the change touches, plus each overlay open (dock expanded, Find bar, Ask AI, dialogs, cookie panel) |

For a small change, the minimum is 360, 390 and 1280 wide, Night and Day, both languages, in the states the change touches.

## Run the automated part
Needs Python and Playwright (`pip install playwright`, `python -m playwright install chromium`).

~~~
python <this skill>/scripts/viewport_qa.py \
  http://localhost:8766/ http://localhost:8766/macro.html http://localhost:8766/polsci.html \
  --themes light,dark --locales en-US,fr-FR \
  --init "localStorage.setItem('rh-theme-v1','{theme}'==='dark'?'night':'day');localStorage.setItem('ui-lang','{locale}'.slice(0,2));localStorage.setItem('rh-cookies-v1',JSON.stringify({v:1,preferences:false,at:new Date().toISOString()}))" \
  --out qa-shots
~~~

The cookie line marks consent as decided so the first-visit banner does not hide the page. Run one extra pass **without** it to check the first visit.
Exit code 1 on any failure; a screenshot is saved for every failing state.

## Hard fails
- [ ] `document.documentElement.scrollWidth > window.innerWidth`
- [ ] Any console error, uncaught page error, HTTP status >= 400 or failed request
- [ ] A visible input, button, tab, pill or badge with `scrollWidth > clientWidth`, or a placeholder wider than its input
- [ ] Visible text under 4.5:1 contrast (3:1 for 24px, or 18.66px bold), in Night and in Day
- [ ] **Occlusion:** a visible interactive element or text whose centre (and four inset corners) returns a different element from `document.elementFromPoint`. Typical causes: dock, Ask AI button, cookie bar, review card, sticky bar.
- [ ] **Layout shift on state change:** opening or closing a floating element (dock, panel) moves unrelated content sideways. Compare bounding boxes before and after.

## State checks (script them with Playwright; do not skip)
For each page, at 390 and 1280:
1. Open every hash view and every course tab; run the hard fails again.
2. Expand the study dock, open Find (Ctrl/Cmd+K), open Ask AI, open each dialog: run the occlusion check in each state, then close with Escape.
3. Scroll to the very bottom: the last row and every footer link pass `elementFromPoint`.
4. First visit (fresh context): at most one non-critical popup visible, and it covers no primary CTA.
5. Menus and switchers: every menu opens and stays open while the pointer moves into it; Night/Day and EN/FR switchers change the page and open no blank popup.
6. Confirm the theme really changed: read `document.documentElement.dataset.mood` for both themes. If both read the same, the theme was not applied and the Day/Night result proves nothing.

## Limits
Text over an image, gradient or glass blur is counted as `unchecked`: look at those screenshots yourself.

## Report
A table `Page | View/State | Viewport | Theme | Lang | Result | Failures`, the screenshot paths, and which state checks were not run. Never claim a pass for a state you did not open.
