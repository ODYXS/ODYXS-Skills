---
name: viewport-qa
description: >
  Pre-deploy Playwright QA across desktop 1440x900, tablet 768x1024 and phone
  390x844, Day and Night, each locale: horizontal overflow, console and HTTP
  errors, clipped controls, text contrast, screenshots. Use before deploying a
  frontend change, when auditing a live site or verifying a responsive fix.
metadata:
  author: ODYXS
  version: "1.0"
license: MIT
---

# Viewport QA

## Matrix (MUST run in full)
| Axis | Values |
|---|---|
| Viewport | desktop 1440x900, tablet 768x1024, phone 390x844 |
| Theme | light and dark, when the site has both |
| Locale | every language the site ships |

## Run the automated part
Needs Python and Playwright (`pip install playwright`, `python -m playwright install chromium`).

```
python <this skill>/scripts/viewport_qa.py http://localhost:8766/ http://localhost:8766/other-page
```

Options:
- `--themes light,dark` (default both, through `prefers-color-scheme`)
- `--locales en-US,fr-FR` (default `en-US`)
- `--init "localStorage.setItem('theme','{theme}')"` for sites that store theme or language themselves. `{theme}` and `{locale}` are replaced. Read the site's code for the real key; do not guess it.
- `--out qa-shots`

Exit code 1 on any failure. A screenshot is saved for every failing state.

## Hard fails
- [ ] `document.documentElement.scrollWidth > window.innerWidth`
- [ ] Any console error or uncaught page error
- [ ] Any HTTP status >= 400 or failed request
- [ ] A visible input, button, tab or badge with `scrollWidth > clientWidth`, or a placeholder wider than its input
- [ ] Visible text under 4.5:1 contrast (3:1 for 24px, or 18.66px bold)

## Smoke tests (by hand or with a site-specific script)
The script cannot know these. Run them in a browser at 390 and 1440 wide:
- [ ] Every menu and submenu opens and stays open while the pointer moves into it
- [ ] Language and theme switchers change the page and open no blank popup
- [ ] Each form and primary CTA is clickable: `document.elementFromPoint` at its centre returns it or its child

## Limits
Text over an image or gradient is counted as `unchecked`, not passed. Look at those screenshots.
`--themes` alone proves nothing on a site that ignores `prefers-color-scheme`: compare the light and dark screenshots.

## Report
A table `Page | Viewport | Theme | Locale | Result | Failures`, then the screenshot paths. Say which smoke tests were not run.
