# Refine examples

Before and after pairs in AUTO style (plain text). They double as tests: the "after" is what AUTO mode should output for the "before".

## 1. Coding

Before:
```
ajoute un bouton pour exporter les users en csv dans la page admin, genre en haut a droite
```
After:
```
Role: You are a senior full-stack developer working in this repository.

Goal: Add an "Export CSV" button to the admin users page that downloads all users as a CSV file.

Requirements:
- Place the button in the top-right corner of the admin users page header.
- Clicking it downloads a .csv file with one row per user and a header row.
- [TODO: which user fields to include as columns]

Constraints: Reuse the existing admin page styles and components. Do not change the users table or its data loading.

Acceptance criteria:
- The button is visible at the top right of the page.
- The downloaded file opens correctly in a spreadsheet, with commas and quotes in values escaped.

Workflow: Explore the admin users page, propose a short plan, wait for approval, implement, then verify by exporting and opening the file.
```

## 2. Coding

Before:
```
la fonction qui calcule le prix total dans cart.js elle est trop longue, decoupe la en plusieurs petites fonctions
```
After:
```
Goal: Refactor the total price function in cart.js into several small, single-purpose functions without changing its behavior.

Requirements:
- Split the logic into clearly named helpers (for example per-line subtotal, discounts, total).
- Keep the public signature and return value of the original function exactly the same.

Constraints: Do not change any other file or any observable behavior. Do not add dependencies.

Acceptance criteria:
- Existing tests still pass; if none cover this function, add a few that lock in its current outputs before refactoring.
- Each new function does one thing and has a descriptive name.

Workflow: Read cart.js and its callers, plan the split, wait for approval, refactor, run the tests.
```

## 3. UI/design

Before:
```
fais moi une section hero pour ma landing avec un titre gros, un sous titre et un bouton, que ca fasse classe
```
After:
```
Role: You are a senior frontend designer-developer.

Goal: Build a hero section for the landing page with a large headline, a subtitle and one primary call-to-action button.

Requirements:
- Headline with strong typographic hierarchy (large, tight line height), subtitle in a lighter weight, one primary CTA button.
- The button has explicit hover, focus-visible, active and disabled states.
- Responsive: the layout holds at phone, tablet and desktop widths with no horizontal scroll.
- [TODO: headline, subtitle and button label copy]

Design style: Follow the ODYXS-Architecture skill (the owner's design rule for his sites). Key rules: glass over a Night or Day room, both moods working, Geist only, tokens for all sizes and colors, nothing animating at rest and prefers-reduced-motion respected. Use the main-action pill for the CTA.

Deliverables: The hero markup and styles in the existing landing page.

Acceptance criteria:
- Looks correct in Night and Day at 360, 390 and 1280 px.
- Text contrast is at least 4.5:1 and the focus ring is visible.

Workflow: Look at the landing page, plan the section, wait for approval, implement, verify at the listed widths.
```

## 4. UI/design

Before:
```
le menu en haut sur mobile il est moche, fais un truc style burger qui s ouvre bien
```
After:
```
Goal: Redesign the top navigation on mobile as a hamburger menu that opens into a clean, usable panel.

Requirements:
- Under the mobile breakpoint, collapse the nav links behind a hamburger toggle button.
- The panel opens and closes smoothly, closes on link click, on outside click and on Escape.
- Toggle has hover, focus-visible and active states, and an accessible name plus aria-expanded.
- Desktop navigation stays unchanged.

Design style: Follow the ODYXS-Architecture skill (the owner's design rule for his sites): glass panel over the room, Night and Day both working, Geist only, existing tokens for radii, spacing and motion, prefers-reduced-motion respected.

Acceptance criteria:
- Works at 360 and 390 px with no horizontal scroll; keyboard operable end to end.

Workflow: Read the current nav, plan, wait for approval, implement, verify on mobile widths.
```

## 5. Motion

Before:
```
je veux le truc qui bouge quand on scroll sur les cartes, genre elles apparaissent doucement
```
After:
```
Goal: Add a scroll-triggered reveal animation to the cards: each card fades and slides up slightly into place as it enters the viewport.

Requirements:
- Trigger once per card when it enters the viewport (IntersectionObserver), with a small stagger between neighbouring cards.
- Use a soft ease-out; keep the movement subtle.
- Disable the motion under prefers-reduced-motion (cards simply appear).
- Animate only transform and opacity.
- [TODO: which cards or page this applies to]

Design style: Follow the ODYXS-Architecture skill (the owner's design rule for his sites): use its motion tokens (durations and easings), nothing animating at rest, both Night and Day moods unaffected.

Acceptance criteria:
- Cards below the fold reveal as they scroll into view; nothing jumps or shifts layout.
- With reduced motion enabled, no animation plays.
```

## 6. Debugging

Before:
```
qd je clique sur sauvegarder dans le formulaire profil ca marche pas, rien se passe et y a une erreur dans la console
```
After:
```
Goal: Find and fix why clicking "Save" on the profile form does nothing and logs an error in the console.

Context: Clicking Save in the profile form has no visible effect and a console error appears. [TODO: the exact console error message]

Requirements:
- Reproduce the problem first and identify the root cause from the error and the save handler.
- Fix the cause once, in the shared code if it is shared, not with a workaround.

Constraints: Do not change unrelated form behavior or the form's appearance.

Acceptance criteria:
- Clicking Save submits the form, shows the result, and the console shows no error.
- A regression check covers the failing case if the project has tests.

Workflow: Reproduce, read the handler and its callers, explain the root cause, then fix and verify.
```
