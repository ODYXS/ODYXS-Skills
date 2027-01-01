# Class to Modern React Migration Guide

Look these up in the official documentation (check the version the project uses):

- https://react.dev/reference/react/Component
- https://react.dev/

Topics: Lifecycle to Hooks Concept Map; Pattern 1: Constructor and State → useState; Pattern 2: Lifecycle Methods → useEffect; Pattern 3: shouldComponentUpdate → React.memo; Pattern 4: Complex State → useReducer; Pattern 5: Refs Migration; Pattern 6: HOC → Custom Hooks; Pattern 7: Render Props → Custom Hooks; Pattern 8: Context Migration; Server Components Migration; Common Pitfalls; Gradual Migration Strategy.

## When to migrate

**Migrate when:**
- Adopting React 18+ features (concurrent rendering, Suspense)
- Improving code reusability and composition
- Reducing bundle size (hooks generally smaller)
- Enabling Server Components in Next.js 13+
- Team standardizing on modern patterns
- Performance optimization opportunities exist
- Testing complexity needs reduction

**Do NOT migrate when:**
- Error boundaries (still require class components)
- Legacy codebase with no maintenance budget
- Component works perfectly and isn't changing
- Team lacks hooks expertise
- Third-party library requires class inheritance
- Migration risk exceeds benefit

**Migration Priority:**
1. New features (write with hooks)
2. Frequently modified components
3. Components with reusable logic
4. Performance bottlenecks
5. Stable, working components (lowest priority)

## Traps

- Stale closures: use functional state updates.
- Missing effect dependencies; cancel stale async results in the cleanup.
- Over-memoization: measure first, memoize expensive work and callbacks passed to memoized children only.

## Migration checklist

**Before Migration:**
- [ ] Add tests to current class component
- [ ] Identify all lifecycle methods used
- [ ] Document props, state, and behavior
- [ ] Check for error boundary requirements
- [ ] Verify no third-party class inheritance

**During Migration:**
- [ ] Convert constructor/state to useState
- [ ] Map lifecycle methods to useEffect
- [ ] Convert methods to functions or useCallback
- [ ] Replace this.setState with state setters
- [ ] Update ref usage to useRef
- [ ] Add proper effect dependencies
- [ ] Add cleanup functions where needed

**After Migration:**
- [ ] All tests pass
- [ ] No eslint-disable comments added
- [ ] Performance equivalent or better
- [ ] TypeScript types complete
- [ ] Code review completed
- [ ] Documentation updated

**Never:**
- Don't migrate everything at once
- Don't migrate stable code unnecessarily
- Don't break working features for purity
