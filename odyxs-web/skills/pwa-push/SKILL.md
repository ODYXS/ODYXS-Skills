---
name: pwa-push
description: >
  Reliable service workers, manifests and safe Web Push: cache versioning,
  permission timing, confirm before broadcast, maskable icons. Use when editing
  sw.js, manifest.webmanifest, install prompts or push notification sending.
metadata:
  author: ODYXS
  version: "1.0"
license: MIT
---

# PWA and push

## Service worker
Keep it as small as the need. A push-only worker with no caching is valid; do not add offline caching unasked.
When it does cache:
- [ ] **MUST** Version every cache name; delete old caches in `activate`.
- [ ] **MUST** Network-first for navigations, stale-while-revalidate for static assets.
- [ ] **NEVER** Cache-first HTML, or cache API responses holding user data.
- [ ] **MUST** `event.waitUntil` around all async work in `install`, `activate`, `push`, `notificationclick`.
- [ ] **MUST** `notificationclick` opens only same-origin paths.

## Permission
- [ ] **NEVER** Call `Notification.requestPermission()` on page load. Only from a click, after the user has seen value.
- [ ] **MUST** Handle `denied` and unsupported browsers with a plain message. On iOS, push needs the site added to the Home Screen.

## Broadcast
- [ ] **MUST** Every send button opens a confirmation showing exact subscriber count, title and body. Send only on confirm.
- [ ] **MUST** The send route checks the admin server-side, limits title and body length, drops subscriptions answering 404 or 410.
- [ ] **NEVER** Send a real broadcast while testing. Use a local store or a test subscription.

## Manifest
- [ ] **MUST** `name`, `start_url`, `scope`, `display: standalone`, `theme_color`, `background_color`, icons 192, 512 and a 512 `maskable`; every icon URL answers 200.

## Report
`Check | Status | Fix`.
