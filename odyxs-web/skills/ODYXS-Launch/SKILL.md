---
name: ODYXS-Launch
description: >-
  Pre-launch checks for a public page or route. Open for SEO, titles, link previews, sitemap, robots, a real 404, alt text and labels; for page weight, images, fonts and scripts; or for claims, estimates, disclaimers and help bubbles. Skip for viewport QA (ODYXS-Testing). Not legal advice.
metadata:
  author: ODYXS
  version: "3.1"
license: MIT
---

# Launch gates

This skill is the only trigger. A guide below does not trigger on its own. Open a guide only when its row matches. Open more than one guide only when the task matches more than one row.

| Open this guide only when | Read |
|---|---|
| A site or route is about to ship, or the task is SEO, titles, previews, sitemap, robots, 404, alt text, or labels | `seo/GUIDE.md` |
| Images, fonts, audio, or scripts are added, or the page is heavy or slow | `assets/GUIDE.md` |
| The page adds or changes a projection, estimate, recommendation, disclaimer, or help (i) bubble | `claims/GUIDE.md` |

Do not open all three guides just because a page is shipping. Open `claims/GUIDE.md` only when a claim or disclaimer is involved.

Paths inside a guide (`scripts/`, `references/`, `<this skill>`, `<skill>`) are relative to that part folder, not to this one.

## Always, even if no guide is read
- Never rewrite user-facing or legal text on your own: propose wording, apply only after the user accepts. This is not legal advice.
- No wording that promises an outcome or tells the user to buy or sell.
- Report only measured numbers.
