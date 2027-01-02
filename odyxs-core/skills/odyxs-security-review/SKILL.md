---
name: odyxs-security-review
description: Use when a task touches authentication, login, accounts, user input, forms, API endpoints, serverless functions, secrets, API keys, environment variables, storage, rate limiting, or anything exposed to visitors. Keywords: auth, input validation, secrets, injection, XSS, endpoint, CORS, rate limit, Supabase, Groq, Cloudflare. Checklist-style review for the author's projects; rate each finding for a full audit.
license: MIT
---

# Security review checklist

Run on the diff and on every file it reaches. Report findings as `file:line, issue, fix`. For a full audit, add a severity (critical, high, medium, low) to each finding.

## Which project
| | Revision Hub | Financial Hub (`ODYXS/ODYXS`) |
|---|---|---|
| Signed-in user check | `acct/auth.mjs`, `currentUser` | `functions/_lib/supabaseAuth.ts`: `bearerToken`, then `verifyUser` or `fetchUser` |
| Public Supabase key | `SUPABASE_KEY` | `SUPABASE_ANON_KEY`; the Worker acts with the caller's JWT, never a service key |
| Data access | D1, parameterized | Supabase row level security, `supabase/migrations/` |

Financial Hub extras:
- [ ] Publishing the brief (`POST /api/brief`, `functions/api/brief.ts`) is owner-only: `isOwner` plus row level security. The only other door is the bot's `BRIEF_INGEST_TOKEN`, a host secret.
- [ ] Screenshot upload (`functions/api/positions/parse-screenshot.ts`): same origin, signed in before the body is read, per-IP and per-user limits, 8 MB cap (`SHOT_MAX_BYTES`), PNG, JPEG or WebP proven by the first bytes, at most 25 rows. The image and the answer are never stored or logged, and the model's answer is untrusted.

## Secrets
- [ ] No key, token or password in files, commits, logs, test data or chat. `GROQ_API_KEY` lives as a host secret (Cloudflare: Settings, Variables and Secrets), never in the repo.
- [ ] Supabase: only the publishable key (`SUPABASE_KEY`) is allowed client-side. The secret key is never used or committed.
- [ ] `grep -rniE "(api[_-]?key|secret|token|password)\s*[:=]" ` on changed files, excluding `node_modules`.
- [ ] No `process.env` in a shared module. Env access stays in the function layer for each host.
- [ ] `.env` and local stores (`dev/.d1-data/`, `dev/.blobs-data/`) stay ignored by git.

## Authentication and authorization
- [ ] The user check lives in one place (see "Which project"). New endpoints call it, they do not re-implement it.
- [ ] Every endpoint that reads or writes per-user data checks the user id from the verified session, never from the request body or query string.
- [ ] Logged-out and wrong-user requests get 401 or 403 and no data.
- [ ] Google sign-in and password reset go through Supabase Auth only. No custom password handling.

## Input validation
- [ ] Treat every request field, URL parameter, `localStorage` value and imported JSON as untrusted. Validate type, length and allowed values on the server side.
- [ ] Reject unknown fields rather than storing them.
- [ ] Reviews and free-text stores: cap length, strip or escape on output.
- [ ] File names and paths from input never reach the filesystem unchecked.

## Injection and output
- [ ] No `innerHTML`, `insertAdjacentHTML` or `document.write` with data you did not author. Use `textContent`, or escape. LaTeX or markdown from the AI is rendered through the safe path only.
- [ ] No `eval`, `new Function`, or inline event strings built from data.
- [ ] SQL (D1): parameterized statements only (`.bind(...)`), never string concatenation.
- [ ] URLs built from input use `encodeURIComponent`. Redirect targets are allowlisted.

## Endpoints and abuse
- [ ] Ask AI and other paid or limited calls are rate limited (429 over the limit). New endpoints get a limit too.
- [ ] Error responses do not leak stack traces, keys or internal ids.
- [ ] CORS and headers: no wildcard origin on endpoints that carry credentials.
- [ ] Free-tier limits (D1 writes and lists per day) are not blown by a new loop or a polling call.

## Cloudflare deployment
<!-- Adapted from cloudflare/security-audit-skill, Copyright (c) 2025-2026 Cloudflare, Inc., MIT: see NOTICE.md -->
- [ ] `workers.dev`, `pages.dev` preview and branch URLs run the same code and are public unless Access covers them. Previews must not bind production data.
- [ ] `_headers` and `_redirects` do not apply to Pages Functions or Worker responses: the code sets those headers.
- [ ] A path excluded in `_routes.json` skips Functions, so `_middleware` authentication does not run on it.
- [ ] One isolate serves many users: no request data in module-level variables. `cache.put` is keyed on the URL: never cache a per-user response.
- [ ] A finding needs a concrete victim, resource and outcome. Code that only lets a user affect their own data is not one.

## Dependencies and assets
- [ ] No new dependency without need. Pin versions like the existing `package.json`. Vendored libraries stay vendored, no CDN swap.
- [ ] No third-party script added that loads at runtime from an unknown host.

## Privacy and legal (this project)
- [ ] The legal notice, terms and data text must stay true to what the code does. A new data field or tracker means updating `#legal`.
- [ ] Do not log personal data (emails, user ids) to the console or analytics.

## Stop and ask when
- [ ] The fix needs a new secret, permission or host setting: tell the user which one, do not create it.
- [ ] A finding is already live in production: report it before changing anything.
