---
name: asset-diet
description: >
  Page weight budget: no large inline base64, WebP/AVIF with dimensions and lazy
  loading, HTML size budget, unused fonts and scripts. Use when adding images,
  fonts or scripts, when a page is slow, or before shipping.
metadata:
  author: ODYXS
  version: "1.0"
license: MIT
---

# Asset diet

## Budgets
- [ ] **MUST** No inline base64 image over 4 KB in HTML or CSS.
- [ ] **MUST** Raster images in WebP or AVIF, with `width` and `height`; `loading="lazy"` below the fold only.
- [ ] **SHOULD** HTML document <= 100 KB uncompressed; warn above 150 KB.
- [ ] **SHOULD** No font file, weight or script that nothing uses.

A project may inline on purpose (one self-contained page per site). Report the size and the trade-off; do not restructure it unasked.

## Measure
- Base64: `rg -o "data:image/[^;]+;base64,[A-Za-z0-9+/=]{5500,}" -l` (about 4 KB decoded).
- Size: `wc -c` on each built HTML, and `gzip -c file.html | wc -c` for transfer size.
- Unused: in a browser, compare `performance.getEntriesByType('resource')` with what the page uses; `document.fonts` shows faces never loaded.

## Report
`Asset | Size before | Fix | Size after`. Only measured numbers.
