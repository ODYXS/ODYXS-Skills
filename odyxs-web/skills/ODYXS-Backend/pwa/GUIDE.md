> Guide of `ODYXS-Backend`. This file is not a skill and does not trigger on its own.
>
> **Open when** the task edits `sw.js`, the manifest, icons, an install prompt, notification permission, push subscriptions, or a broadcast, or the user says "notifications", "installer l'app", or "hors ligne".
>
> **Skip when** the task is only login, a table, or an API route with no service worker or push.
>
> **Also open** `backend/GUIDE.md` when push or install also needs an API route or stored subscription.


# PWA and push

Boundaries: prompt timing and collisions follow `ODYXS-Testing` (overlays) too; when both apply, load this one first for push logic, then `ODYXS-Testing` (overlays) for placement.

## Which project
| | Revision Hub | Financial Hub (`ODYXS/ODYXS`) |
|---|---|---|
| Worker | `hub/sw.js`, push only, no caching | `public/sw.js`, **caches** the shell and static files; no push |
| Manifest and icons | `hub/manifest.webmanifest`, `hub/icons/` | `public/manifest.webmanifest`; `public/icon-192.png`, `icon-512.png`, `icon-512-maskable.png`, `apple-touch-icon.png` |
| Registration | | `src/app/pwa.ts` (production builds only; theme colour, offline line) |
| Check | `python build_site.py`, `python tests/run_all.py` | `tests/pwa.test.ts`, `npm run check` |

## Financial Hub worker
- [ ] **MUST** Keep it away from `/api/*`, other origins, non-GET requests and requests with an `Authorization` header.
- [ ] **MUST** Pages stay network-first (saved shell only offline), `/assets/` cache-first, other static files stale-while-revalidate.
- [ ] **MUST** Change `VERSION` when the caching rules change, so old caches are deleted.
- The push, permission and broadcast rules below apply only if push is asked for there.

## Where things live (Revision Hub)
- `hub/sw.js` is copied to `/sw.js`. **It is push-only: no caching, no offline mode, by design.** Do not add caching unless asked.
- `hub/manifest.webmanifest` and `hub/icons/` copied to `/manifest.webmanifest` and `/icons/`: 192, 512, maskable 512 with the mark in the central 70%, 180 Apple icon. `start_url` and `scope` stay `/`.
- `acct/push.mjs` (`/api/push`, wrapped by `host/cloudflare/api/push.mjs`), D1 tables `push` and `pushmsg`. VAPID: public key `VAPID_PUBLIC` in `build_site.py`, private JWK secret `VAPID_PRIVATE`; sending also needs `STATS_ADMIN_EMAIL`.
- The push payload is empty: the worker fetches the text from `GET /api/push?latest`.
- Opt-in pop-up on the hub main screen, 6 s in, only after the cookie choice and while no review card or dialog is up, once; answer in `rh-push-v1`.

## Service worker
- [ ] **MUST** Keep `event.waitUntil` around all async work in `push` and `notificationclick`.
- [ ] **MUST** `notificationclick` opens only same-origin paths (reject `//host` and absolute URLs), focuses an open tab or opens one.
- [ ] **MUST** If the text fetch fails, show the default message, never nothing.
- If caching is ever requested: version every cache name, delete old caches in `activate`, network-first for navigations, stale-while-revalidate for static assets, never cache HTML cache-first or API responses with user data. Warn that installed users can be stuck on stale pages.

## Permission
- [ ] **NEVER** Call `Notification.requestPermission()` on page load. Only from a click or the decided opt-in moment.
- [ ] **MUST** Handle `denied` and unsupported browsers with a plain message. On iOS/iPadOS, push works only when the site is added to the Home Screen.

## Broadcast
- [ ] **MUST** Every send action opens a confirmation showing the exact subscriber count, title and body. Send only on confirm.
- [ ] **MUST** The send route checks the admin server-side, limits title and body length, and deletes subscriptions answering 404 or 410.
- [ ] **NEVER** Send a real broadcast while testing. Use the dev server's local store or a test subscription.

## Manifest
- [ ] **MUST** `name`, `start_url`, `scope`, `display: standalone`, `theme_color`, `background_color`, icons 192, 512 and maskable 512; every icon URL answers 200.

## Check (Revision Hub)
1. `python build_site.py`; confirm `public/sw.js` and `public/manifest.webmanifest` match the sources.
2. In Chromium DevTools > Application: manifest has no errors, worker is activated.
3. Trigger a test push locally; click the notification; check the opened URL is same-origin.
4. `python tests/run_all.py`.

## Report
`Check | Status | File:line | Fix`.
