# Server Actions

Look these up in the official documentation (check the version the project uses):

- https://nextjs.org/docs

Topics: Basic Server Action; Form with Server Action; Server Action with Validation; Client Component with Server Action; Server Action with Redirect; Optimistic Updates; Server Action with Authentication; Inline Server Action; Programmatic Server Action Call; Revalidation Strategies; Server Action with File Upload; Error Handling; Server Action with Cookies; Rate Limiting.

## Best practices

1. **Always validate** - Use Zod/TypeBox for type-safe validation
2. **Revalidate** - Call revalidatePath() after mutations
3. **Handle errors** - Return error objects instead of throwing
4. **Auth checks** - Verify session before mutations
5. **Rate limiting** - Protect against abuse
6. **Type safety** - Define input/output types
7. **Optimistic updates** - Use useOptimistic for better UX

Cookies that hold session data are `httpOnly` and `secure` in production.
