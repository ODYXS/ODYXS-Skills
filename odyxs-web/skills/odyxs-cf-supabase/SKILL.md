---
name: odyxs-cf-supabase
description: >-
  Cloudflare + Supabase backend conventions and PWA/Web Push: API routes, auth, database, migrations, RLS, D1, service worker, manifest, notifications. Use for "connexion", "compte", "base de données", "fonction", "notifications", "installer l'app", "hors ligne", login or sw.js work. Not for wider security review (odyxs-security-review) or data accuracy (odyxs-data).
metadata:
  author: ODYXS
  version: "3.0"
license: MIT
---

# Cloudflare, Supabase and PWA

Read the guide for the task before you act; read more than one when the task spans them.

| Task | Read |
|---|---|
| API routes, functions, auth, accounts, tables, migrations, client calls to the backend | `backend/GUIDE.md` |
| Service worker, manifest, icons, install prompt, permission, push subscriptions and broadcasts | `pwa/GUIDE.md` |

Paths inside a guide (`scripts/`, `references/`, `<this skill>`, `<skill>`) are relative to that part folder, not to this one.

## Always, even if no guide is read
- Never put a `service_role` or `sb_secret` key in client code, the repo or build output.
- The server identifies the caller only from the verified Bearer token.
- SQL on the live database, dashboard secrets and production deploys are the owner's steps: ask first.
- Never rename a versioned localStorage key.
- Never send a real push broadcast while testing; every send asks for confirmation with the subscriber count. Never request notification permission on page load.
