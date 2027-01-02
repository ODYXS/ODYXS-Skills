# Deployment & Production

Look these up in the official documentation (check the version the project uses):

- https://nextjs.org/docs

Topics: Vercel Deployment (Recommended); Self-Hosting; Docker Deployment; Production Optimization; CDN & Edge; Caching Strategy; Database Connection Pooling; Health Check Endpoint; CI/CD with GitHub Actions; Monitoring & Logging.

## Secrets

- Server secrets stay in uncommitted `.env.local` or the host's secret store. Only `NEXT_PUBLIC_` variables reach the browser: never put a secret in one.
- A revalidation route checks a secret and answers 401 otherwise.
- Set security headers (HSTS, `X-Content-Type-Options`, frame options, referrer policy) and a CSP.

## Production checklist

- [ ] Enable TypeScript strict mode
- [ ] Configure CSP headers
- [ ] Setup error monitoring (Sentry)
- [ ] Configure analytics (Vercel/GA)
- [ ] Optimize images (next/image)
- [ ] Enable compression
- [ ] Setup CDN for static assets
- [ ] Configure database connection pooling
- [ ] Add health check endpoint
- [ ] Setup CI/CD pipeline
- [ ] Configure environment variables
- [ ] Enable ISR/SSG where possible
- [ ] Test Core Web Vitals
- [ ] Setup logging (Datadog/LogRocket)
- [ ] Configure backup strategy
