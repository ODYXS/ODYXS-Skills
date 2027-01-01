---
name: odyxs-viewport-qa
description: >
  Pre-deploy browser QA across real viewports, Night/Day and FR/EN, including hash views, open
  overlays, first visit and the bottom of the page: overflow, console and network errors, clipped
  controls, contrast, occlusion by floating elements, and phone-vs-PC parity (content, controls or
  layout the phone loses). Use before deploying or saying a frontend change is done, when auditing
  a live site, verifying a responsive, theme or overlay fix, comparing phone and PC ("compare PC to
  phone", "version mobile", "sur téléphone"), or when asked to check mobile, tablette, "en mode
  nuit", "vérifie le site".
metadata:
  author: ODYXS
  version: "3.0"
license: MIT
---

# Viewport QA

Boundaries: this skill **finds** visual and runtime failures. Fixing overlay collisions follows `odyxs-overlay-guard`; spacing, alignment and radii follow `odyxs-ui-craft`; metadata follows `odyxs-seo-launch`.

## Matrix (run in full)
| Axis | Values |
|---|---|
| Viewport | phone 360x800 and 390x844, tablet 768x1024 and 820x1180, desktop 1280x800 and 1440x900 |
| Theme | Night and Day |
| Language | EN and FR (if the site is bilingual) |
| State | page as loaded, plus each view the change touches, plus each overlay open (dock expanded, Find bar, Ask AI, dialogs, cookie panel) |

For a small change, the minimum is `--viewports 360x800,390x844,1280x800`, Night and Day, both languages, in the states the change touches.

## Run the automated part
Needs Python and Playwright (`pip install playwright`, `python -m playwright install chromium`). The script starts no server: serve the page first. Commands per project are under "Project notes".

```
python <this skill>/scripts/viewport_qa.py URL [URL ...] --states states.json --parity
```

| Option | Default | Effect |
|---|---|---|
| `--viewports WxH,WxH` | `360x800,390x844,768x1024,820x1180,1280x800,1440x900` | replaces the matrix |
| `--short-phone` | off | adds 360x740 |
| `--themes` | `light,dark` | sets `color_scheme` |
| `--locales` | `en-US` | sets the browser locale |
| `--init JS` | none | runs before page scripts; `{theme}` and `{locale}` are replaced |
| `--states FILE` | none | named states, run after the page as loaded |
| `--parity` | off | phone-vs-PC comparison |
| `--parity-ignore REGEX` | none | drops matching parity findings; repeatable |
| `--out DIR` | `qa-shots` | screenshots |

Exit code 1 on any failure. A screenshot is saved for every failing matrix state, and side-by-side PC/phone crops (8 at most per state and phone) for parity findings. The run ends with a table `Page | State | Viewport | Theme | Lang | Result | Failures`.

### States file
```json
[
  {"name": "dock open", "steps": [{"click": ".dock-toggle"}]},
  {"name": "dialog closed", "steps": [{"click": "#help"}, {"press": "Escape"}]},
  {"name": "account bottom", "steps": [{"hash": "#account"}, "scroll-bottom"]},
  {"name": "first visit", "steps": ["fresh"]}
]
```
Steps run in order: `click` (CSS selector), `press` (key), `hash`, `scroll-bottom`, and `fresh` (the whole state uses a context without the `--init` script). Each state applies to every URL given, so run URLs with different selectors separately. A step that fails is reported as `state not reached`.

## Script coverage
| Check | Script | Manual |
|---|---|---|
| Horizontal overflow of the page | yes | |
| Console errors, page errors, HTTP >= 400, failed requests | yes | |
| Clipped `input`, `button`, `select`, tab, `.badge`, `.pill`, placeholder (in-flow content only: hidden tooltips and enlarged hit areas are ignored) | yes | other elements |
| Contrast on solid backgrounds | yes | text over images, gradients or blur (counted as `unchecked`) |
| Occlusion of controls and text, on every screen from the top to the bottom of the main scrolling box | yes | inner scrolling panels; covers with `pointer-events: none` |
| Hash views, open overlays, first visit | only those listed in `--states` | the rest |
| Theme really applied | | read `data-mood` or look at the screenshots |
| Layout shift when a floating element opens | | compare bounding boxes (for centring, the project's own audit) |
| Menus that stay open under the pointer, at most one popup on first visit | | yes |
| Phone-vs-PC parity | with `--parity` | judging whether a difference is intentional |

Occlusion rules the script applies:
- Only the part of an element that is on screen and inside its scrolling ancestors is tested, so off-screen elements are not reported.
- Page content passing under a fixed or sticky bar is allowed when scrolling can still free it. It fails once it cannot (first screen under a top bar, last row under a dock).
- A fixed or sticky element whose id, class or `aria-label` contains `cookie` or `consent` gets no such allowance.
- With a modal (`dialog:modal` or `aria-modal="true"`) open, only the modal is tested.
- What an open popup (`aria-expanded="true"` with `aria-controls` on a fixed or absolute box) hides outside itself is intended and not reported.
- A transparent hit layer of the same control, and a stretched link (`::after` over its card) over the card's text, are not covers.

Self-check after editing the script: a temporary page with an overlapped button, a 900px wide block and a block hidden under 600px must fail with `--parity`, and a clean page with a 4 to 2x2 grid and a fixed bottom nav must pass.

## Phone vs PC parity
`--parity` loads each URL and state at 1440x900, 360x800 and 390x844 (first theme, every locale), whatever `--viewports` says. It reports:
- text, values (with the text before a bare number) and controls (by accessible name) present on PC and absent on phone;
- a grid or wrapping flex row with 3 or 4 columns on PC and 1 on phone (expected 2x2), matched by tag, classes and order;
- an ellipsis that cuts a word on phone (`text-overflow: ellipsis`, not line clamp);
- a last line of one short word (8 characters or less) on phone;
- elements the dock or cookie bar hides on phone.

A difference is fine only if it is intentional and listed in the project notes; pass it to `--parity-ignore`. Live values, clocks and different fake data between two loads show up as lost content: use fixed data.

## Project notes

### Revision Hub (`revision-hub-source`)
- Build: `python build_site.py` writes `website/revision-hub/public/`. Always test the **built** output, never the sources.
- Serve: `node dev/devserver.mjs` gives `http://localhost:8766` (functions, fake AI, local store, local accounts).
- Tests: `python tests/run_all.py` (about 7 min; `python tests/run_all.py -j1` runs one suite at a time). `CLAUDE.md` says: build, then run the tests, before saying a change is done.
- Theme: `localStorage['rh-theme-v1']` = `night` | `day`, applied as `data-mood` on `<html class="rh">`. No value means follow the system.
- Language: `localStorage['ui-lang']` = `en` | `fr` (or `?lang=fr`).
- Views are hashes (`#account`, `#patches`, `#legal`, course tabs Overview / Learn / Exercises / Exam). A URL check alone misses them.

```
python <this skill>/scripts/viewport_qa.py \
  http://localhost:8766/ http://localhost:8766/macro.html http://localhost:8766/polsci.html \
  --locales en-US,fr-FR \
  --init "localStorage.setItem('rh-theme-v1','{theme}'==='dark'?'night':'day');localStorage.setItem('ui-lang','{locale}'.slice(0,2));localStorage.setItem('rh-cookies-v1',JSON.stringify({v:1,preferences:false,at:new Date().toISOString()}))"
```

The cookie line marks consent as decided so the first-visit banner does not hide the page. Cover the first visit with a `fresh` state.

### Financial Hub (`ODYXS/ODYXS`, React and Vite)
- Serve: `npx vite --port 5199`. `/dev/dashboard` and `/dev/newsletter` are the signed-in views with fake data and exist only in the dev server.
- `/api` is proxied to `http://localhost:8788`. Without the Worker (`npm run build`, then `npx wrangler dev --port 8788`), API calls fail and are reported as HTTP or request errors.
- Consent key `fh-consent`. Theme key `site-mood` = `night` | `day`, applied as `data-mood` on `<html class="rh">`. No value means follow the system.

```
python <this skill>/scripts/viewport_qa.py \
  http://localhost:5199/ http://localhost:5199/dev/dashboard http://localhost:5199/dev/newsletter \
  --short-phone --parity \
  --init "localStorage.setItem('site-mood','{theme}'==='dark'?'night':'day');localStorage.setItem('fh-consent',JSON.stringify({v:1,preferences:false,at:'2026-01-01T00:00:00Z'}))"
```

- Which script: `viewport_qa.py` for failures and parity; the repo's `python scripts/geometry_audit.py` (Vite on 5199, answers `/api` itself) for centring, pairs and alignment.

## Hard fails
- [ ] `document.documentElement.scrollWidth > window.innerWidth`
- [ ] Any console error, uncaught page error, HTTP status >= 400 or failed request
- [ ] A visible input, button, tab, pill or badge with `scrollWidth > clientWidth`, or a placeholder wider than its input
- [ ] Visible text under 4.5:1 contrast (3:1 for 24px, or 18.66px bold), in Night and in Day
- [ ] **Occlusion:** a visible interactive element or text whose centre or one of four inset corners returns, from `document.elementFromPoint`, something other than the element or a descendant. Typical causes: dock, Ask AI button, cookie bar, review card, sticky bar.
- [ ] **Layout shift on state change** (manual): opening or closing a floating element (dock, panel) moves unrelated content sideways. Compare bounding boxes before and after.

## State checks (do not skip)
Put what you can in the `--states` file; do the rest by hand or with Playwright, at least at 390 and 1280:
1. Every hash view and every course or dashboard tab.
2. Each overlay open: study dock expanded, Find (Ctrl/Cmd+K), Ask AI, each dialog, cookie panel; then closed with Escape.
3. First visit (`fresh`): at most one non-critical popup visible, and it covers no primary CTA.
4. Menus and switchers: every menu opens and stays open while the pointer moves into it; Night/Day and EN/FR switchers change the page and open no blank popup.
5. Confirm the theme really changed: read `document.documentElement.dataset.mood` for both themes. If both read the same, the theme was not applied and the Day/Night result proves nothing.

## Report
The script's table, plus the manual checks done, the screenshot paths, and which state checks were not run. Never claim a pass for a state you did not open.
