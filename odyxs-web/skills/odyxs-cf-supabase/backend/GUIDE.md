---
name: odyxs-cf-supabase
description: >
  Backend conventions for the author's Cloudflare + Supabase projects: Revision Hub (Cloudflare
  Pages Functions, D1 storage, Supabase Auth only) and the financial hub (Cloudflare Worker,
  React/Vite, Supabase Postgres with RLS). Token checks, secrets, per-user data, real 404s,
  robots and sitemap, guest-to-account merge. Use when building or changing API routes, functions,
  auth, login, accounts, database tables, migrations, or client calls to the backend, and for
  "connexion", "compte", "base de données", "fonction".
metadata:
  author: ODYXS
  version: "2.0"
license: MIT
---

# Cloudflare + Supabase

Boundaries: secret scanning and wider security review follow `odyxs-security-review`. Metadata quality follows `odyxs-launch` (seo); this skill owns the HTTP status and content type of robots, sitemap and 404.

## First: identify the project
| | Revision Hub (`revision-hub-source`) | Financial hub (`ODYXS/ODYXS`) |
|---|---|---|
| Host | Cloudflare **Pages**, publishes committed `website/revision-hub/public` | Cloudflare **Worker** `functions/entry.ts`, `/api/*` only, assets from `dist` with SPA fallback |
| Server code | Host-neutral modules `ask/*.mjs`, `acct/*.mjs`, `fb/*.mjs` using web APIs only; wrapped by `host/cloudflare/api/<name>.mjs` (`onRequest({ request, env })`); stores and `limit()` in `host/cloudflare/d1.mjs` | `functions/api/*.ts`, shared code in `functions/_lib/` |
| Data | **D1** `revision-hub` bound as `DB`: `reviews`, `progress (uid, doc, t)`, `hits`, `push`, `pushmsg` | **Supabase Postgres**, `supabase/migrations/*.sql` |
| Auth | **Supabase Auth** (email/password, Google, shared with Nexus), via `RH.auth` in `base/progress.js`; server check `currentUser(request, env)` in `acct/auth.mjs` | Supabase Auth |
| Config | `website/revision-hub/wrangler.toml` is the source of truth; secrets in the dashboard: `GEMINI_API_KEY`, `GROQ_API_KEY`, `REVIEWS_ADMIN_KEY`, `VAPID_PRIVATE` | `wrangler.toml`, `keep_vars = true` |
| Local | `node dev/devserver.mjs` (http://localhost:8766), `RH_AUTH_URL`/`RH_AUTH_KEY` relay to real Supabase | `npm run dev` |
| Tests | `python tests/run_all.py` | `npm run check` |

## Rules for both
- [ ] **MUST** Settings and secrets come from `env` (Pages `context.env` / Worker `env`). **NEVER** `process.env` in a shared module.
- [ ] **MUST** The server identifies the caller only from the Bearer token, verified with Supabase (`GET <project>/auth/v1/user` with the publishable key as `apikey`, or JWT verification). Never trust a user id or email from the body or query.
- [ ] **MUST** Admin routes check the verified identity server-side (admin key or `STATS_ADMIN_EMAIL`). Hiding a button is not a check.
- [ ] **NEVER** A `service_role` or `sb_secret` key in client code, the repo or build output. Only the publishable key is public.
- [ ] **MUST** Mutating routes check `Origin`, validate type and length of every field, and answer JSON errors with a real status.
- [ ] **SHOULD** Responses with user data send `cache-control: no-store`.
- [ ] **MUST** Email/password and Google sign-in both work. On `invalid_credentials`, show an inline error and offer Google.
- [ ] **MUST** On sign-in, merge guest `localStorage` progress with server state; never overwrite one with the other. Define the rule per field (newest timestamp, max, union) and make the merge safe to run twice.
- [ ] **NEVER** Rename a versioned localStorage key (`macro-lab-v1`, `pol-lab-v1`, `it4u-ledger-lab-v1`, `bs-word-v1`, `bs-excel-v1`, `spa-lab-v1`, `rh-history-v1`, `rh-auth-v1`…): students lose progress. Add fields with defaults.

## Revision Hub (Pages + D1)
- [ ] **MUST** Every D1 query filters by the verified user id and uses bound parameters (`prepare().bind()`). D1 has no RLS.
- [ ] **MUST** Keep tables created on first use (`CREATE TABLE IF NOT EXISTS`) compatible: add columns, never repurpose them.
- [ ] **MUST** Keep heavy work out of the request path: free-plan Pages Functions get about 10 ms CPU per request. Ask AI's index is built at build time (`ask/kb_build.js`).
- [ ] **MUST** Keep D1 rather than KV for data that must appear at once or be counted atomically.
- [ ] **MUST** Unknown addresses answer 404: the build writes `404.html` into `public/`. Without a top-level `404.html`, Pages answers 200 with the home page.
- [ ] **MUST** A new page is added to the sitemap list in `build_site.py`.
- [ ] **NEVER** Deploy by Cloudflare drag-and-drop upload: it does not run Functions. A push to `main` that changes `website/revision-hub/` is a production deploy: ask first.

## Financial hub (Worker + Supabase Postgres)
- [ ] **MUST** RLS enabled on every table holding user data, policies scoped to the owner: `using ((select auth.uid()) = user_id)` with the same `with check`.
- [ ] **MUST** Schema changes are new numbered files in `supabase/migrations/`.
- [ ] The SPA fallback (`not_found_handling = "single-page-application"`) returns 200 for unknown paths by design; do not "fix" it without asking.

## Check
- `curl -sI <base>/does-not-exist`, `/robots.txt`, `/sitemap.xml`: status and `Content-Type`.
- Call a protected route with no token, a bad token, and another user's id: expect 401/403, never another user's data.
- `rg -n "service_role|sb_secret|process\.env"` over source and build output.
- Run the project's tests.
- SQL, migrations applied to the live database, and dashboard secrets are the owner's steps unless asked: list them as manual steps.

## Report
`Route/Table | Rule | Status | File:line | Fix | Manual step?`
