# React Server Components

Look these up in the official documentation (check the version the project uses):

- https://nextjs.org/docs
- https://react.dev/

Topics: Server Components (Default); Benefits of Server Components; Client Components; Composition Pattern; Streaming with Suspense; Parallel Data Fetching; Sequential Data Fetching; Preloading Data; Server Component Patterns; Context in Server/Client Components; Third-Party Components; Edge Runtime.

## Best practices

1. **Default to Server Components** - Only use 'use client' when needed
2. **Move Client Components down** - Push them to leaves of component tree
3. **Pass data down** - Fetch in Server Components, pass to Client Components
4. **Use composition** - Nest Server Components inside Client Components via children
5. **Cache expensive operations** - Use React cache() for deduplication
