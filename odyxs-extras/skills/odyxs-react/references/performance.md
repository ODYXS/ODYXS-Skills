# Performance Optimization

Look these up in the official documentation (check the version the project uses):

- https://react.dev/

Topics: React.memo; Preventing Re-renders; Code Splitting with lazy(); Virtualization; useMemo for Expensive Calculations; useTransition for Non-urgent Updates.

- Measure before optimizing.

| Anti-pattern | Fix |
|--------------|-----|
| Inline objects | Lift out or useMemo |
| Inline functions | useCallback |
| Large bundle | lazy() + Suspense |
| Long lists | Virtualization |
