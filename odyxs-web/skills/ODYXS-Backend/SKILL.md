---
name: ODYXS-Backend
description: >-
  Cloudflare and Supabase backend, plus PWA and Web Push. Open for API routes, auth, accounts, tables, migrations, RLS or D1; or for a service worker, manifest, install prompt, or notifications. Skip for a wider security review (ODYXS-Security-Review) and for chart or feed accuracy (ODYXS-Data).
metadata:
  author: ODYXS
  version: "3.1"
license: MIT
---

# Cloudflare, Supabase and PWA

This skill is the only trigger. A guide below does not trigger on its own. Open a guide only when its row matches. Open both only when the task matches both rows.

| Open this guide only when | Read |
|---|---|
| The task builds or changes an API route, function, auth, login, account, table, migration, or client call to the backend | `backend/GUIDE.md` |
| The task edits a service worker, manifest, icons, install prompt, notification permission, push subscription, or broadcast | `pwa/GUIDE.md` |

Do not open `pwa/GUIDE.md` for a login or database change. Do not open `backend/GUIDE.md` for an install prompt that needs no API route.

Paths inside a guide (`scripts/`, `references/`, `<this skill>`, `<skill>`) are relative to that part folder, not to this one.

## Always, even if no guide is read
- Never put a `service_role` or `sb_secret` key in client code, the repo or build output.
- The server identifies the caller only from the verified Bearer token.
- SQL on the live database, dashboard secrets and production deploys are the owner's steps: ask first.
- Never rename a versioned localStorage key.
- Never send a real push broadcast while testing; every send asks for confirmation with the subscriber count. Never request notification permission on page load.
