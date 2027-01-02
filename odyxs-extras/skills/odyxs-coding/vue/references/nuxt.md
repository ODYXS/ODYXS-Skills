# Nuxt 3

Look these up in the official documentation (check the version the project uses):

- https://nuxt.com/docs
- https://fastify.dev/docs/latest/

Topics: Project Structure; File-based Routing; Layouts; Data Fetching; Server API Routes; Middleware; Composables; Plugins; Configuration; SEO and Meta Tags; Custom SSR with Fastify (Non-Nuxt); Hydration Patterns.

- `runtimeConfig` root keys are server-only; anything under `public` reaches the client, so no secrets there.
- Validate request bodies in server routes.
- Session cookies are `httpOnly`, `secure`, `sameSite`.
- Avoid hydration mismatches for client-only values.
