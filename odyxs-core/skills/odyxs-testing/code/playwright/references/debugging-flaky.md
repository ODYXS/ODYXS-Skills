# Debugging & Flaky Tests

Look these up in the official documentation (check the version the project uses):

- https://playwright.dev/docs/debug
- https://playwright.dev/docs/trace-viewer

Topics: Debugging Tools; Trace Viewer; Common Flaky Test Causes; Proper Waiting; Retry Strategies; Debugging Output.

- No `waitForTimeout`: wait on locators, assertions or `waitForResponse`.
- Tests share no state.

| Fix | Flaky Cause |
|-----|-------------|
| Auto-wait locators | Race conditions |
| `waitForResponse` | Network timing |
| Test isolation | Shared state |
| Increase timeout | Slow operations |
