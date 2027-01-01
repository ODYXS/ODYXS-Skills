# Data Fetching & Caching

Look these up in the official documentation (check the version the project uses):

- https://nextjs.org/docs

Topics: Extended fetch API; Cache Options; Revalidation Methods; Route Segment Config; Parallel Data Fetching; Sequential Data Fetching; Streaming with Suspense; React cache for Deduplication; Database Queries; Error Handling; Loading States; Client-Side Data Fetching; Preloading Data; Static Generation with Dynamic Routes.

## Best practices

1. **Default to caching** - Use force-cache for static content
2. **Use ISR** - Revalidate periodically for semi-dynamic content
3. **Parallel fetching** - Use Promise.all for independent requests
4. **Deduplicate** - Use React cache() for repeated calls
5. **Stream with Suspense** - Show content progressively
6. **Tag your fetches** - Enable granular revalidation
7. **Handle errors** - Use error.tsx for graceful degradation
