---
name: cf-supabase-stack
description: >
  Conventions for a Cloudflare Workers or Pages Functions backend with Supabase
  Auth: token checks, keys, RLS, real 404s, robots and sitemap, guest-to-account
  progress merge. Use when building or changing Worker routes, auth flows,
  database tables or client calls to Supabase.
metadata:
  author: ODYXS
  version: "1.0"
license: MIT
---

# Cloudflare + Supabase

Read the project's `wrangler` config and server code first. Its storage (Supabase Postgres, D1, KV) decides which rules apply.

## Auth
- [ ] **MUST** Email/password and Google sign-in both work. On `invalid_credentials`, show an inline error and offer Google (the account may have been created with it).
- [ ] **MUST** The server identifies the caller only from the Bearer token, verified with Supabase (`GET <project>/auth/v1/user` with the publishable key as `apikey`, or JWT signature verification). Never trust a user id or email sent in the body.
- [ ] **MUST** Admin routes check the verified identity server-side. Hiding a button is not a check.

## Secrets and data
- [ ] **NEVER** A `service_role` or secret key in client code, the repo or build output. Only the publishable key is public.
- [ ] **MUST** RLS on every Supabase table holding user data, with policies scoped to the owner:
  ```sql
  alter table public.progress enable row level security;
  create policy "own rows" on public.progress for all to authenticated
    using ((select auth.uid()) = user_id) with check ((select auth.uid()) = user_id);
  ```
- [ ] **MUST** For D1 or KV (no RLS), every query filters by the verified user id and uses bound parameters.
- [ ] **MUST** Mutating routes check `Origin`, validate type and length of every field, and answer JSON errors with a real status.

## HTTP
- [ ] **MUST** Unknown addresses answer 404. Cloudflare Pages without a top-level `404.html` treats the site as a single-page app and answers 200.
- [ ] **MUST** `/robots.txt` as `text/plain`, `/sitemap.xml` as `application/xml`.
- [ ] **SHOULD** API responses with user data send `cache-control: no-store`.
- [ ] **SHOULD** Count subrequests per invocation against the plan's limit (check current Cloudflare docs); batch loops that fan out.

## Sync
- [ ] **MUST** On sign-in, merge guest `localStorage` with server state; never overwrite one with the other. Define the rule per field (newest timestamp, max, union), and make the merge safe to run twice.

## Check
`curl -sI` an unknown route, `/robots.txt`, `/sitemap.xml`. Call a protected route with no token and with another user's id. `rg -n "service_role|sb_secret"` over source and build.
SQL and dashboard changes are the owner's to apply unless asked: list them as manual steps.
