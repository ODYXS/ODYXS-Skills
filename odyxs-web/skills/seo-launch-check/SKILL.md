---
name: seo-launch-check
description: >
  Pre-launch gate for SEO, social previews and basic accessibility: one h1,
  unique title and description, canonical, Open Graph, hreflang, alt text,
  labels, robots and sitemap. Use before shipping a site, landing page or new
  route.
metadata:
  author: ODYXS
  version: "1.0"
license: MIT
---

# SEO launch check

Check the served page (after JS runs), every public route.

## Gate
- [ ] **MUST** Exactly one visible `<h1>`; heading levels not skipped.
- [ ] **MUST** `<title>` and `meta description`, unique per route.
- [ ] **MUST** Absolute `canonical`, `og:url`, `og:title`, `og:description`, `og:image`; the image answers 200 (1200x630 recommended).
- [ ] **MUST** Separate URLs per language carry reciprocal `hreflang` plus `x-default`. A client-side language switch on one URL needs none: say so.
- [ ] **MUST** Every `<img>` has `alt` (`alt=""` when decorative); every field has a `label` or `aria-label`; every form `action` is a real endpoint.
- [ ] **MUST** `/robots.txt` and `/sitemap.xml` answer 200 and the sitemap lists exactly the public routes.
- [ ] **MUST** No unintended `noindex`; an unknown route answers 404.

## Check in the page
```js
({ h1: [...document.querySelectorAll('h1')].filter(e => e.checkVisibility()).map(e => e.textContent.trim()),
   title: document.title,
   meta: [...document.querySelectorAll('meta[name=description],meta[name=robots],meta[property^="og:"],link[rel=canonical],link[hreflang]')].map(e => e.outerHTML),
   noAlt: [...document.images].filter(i => !i.hasAttribute('alt')).map(i => i.src),
   noLabel: [...document.querySelectorAll('input:not([type=hidden]),select,textarea')].filter(e => !e.labels.length && !e.ariaLabel && !e.getAttribute('aria-labelledby')).map(e => e.outerHTML) })
```

## Report
`Route | Check | Status | Fix`, then SHIP or BLOCK.
