> Guide of `ODYXS-Launch`. This file is not a skill and does not trigger on its own.
>
> **Open when** images, fonts, audio, or scripts are being added, the page is heavy or slow, or the user says "trop lourd", "lent", or "optimise les images".
>
> **Skip when** the task is only SEO metadata, or only disclaimer wording.
>
> **Also open** `seo/GUIDE.md` when the same change is a public page about to ship.


# Asset diet

## Where things live (Revision Hub)
- `build_site.py` inlines CSS and JS into **one self-contained HTML per page** on purpose. Do not split it into separate files unasked; report the trade-off instead.
- Measure the built files: `website/revision-hub/public/*.html` and their assets (`audio/`, `icons/`, `sheets/`, `vendor/`).
- The tab icon is inlined as a data URL (`{{ICON}}`) on purpose; it is small.

## Budgets
- [ ] **MUST** No inline base64 image over 4 KB in HTML or CSS, except deliberate tiny icons.
- [ ] **MUST** Raster images in WebP or AVIF, with `width` and `height`; `loading="lazy"` below the fold only; the hero image is not lazy.
- [ ] **SHOULD** HTML document <= 100 KB uncompressed; warn above 150 KB. Also report gzip transfer size.
- [ ] **SHOULD** No font file, weight or script that nothing uses. Revision Hub uses Geist weights 300-700 only.
- [ ] **SHOULD** Audio and video are not preloaded unless played on load.

## Measure
Run this, then judge the exceptions (what is below the fold, the hero, unused weights and scripts):
~~~
python <this skill>/scripts/asset_diet.py website/revision-hub/public
~~~
In the browser: `performance.getEntriesByType('resource').map(r => [r.name, r.transferSize])`, and `[...document.fonts].map(f => [f.family, f.weight, f.status])`.

## Report
`Asset | Size before | Fix | Size after`. Only measured numbers.
