# Asynchronous Patterns

Look these up in the official documentation (check the version the project uses):

- https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises
- https://developer.mozilla.org/en-US/docs/Web/API
- https://nodejs.org/docs/latest/api/

Topics: Promise Patterns; Error Handling Strategies; Promise Combinators; Async Generators; Concurrent Queue Management; Event Loop Understanding; AbortController for Cancellation; Stream Processing.

- Handle every rejection (try/catch or `.catch`).
- Independent work runs in parallel (`Promise.all`), sequential only when order matters.
- Do not block the event loop: chunk large loops or use a worker.
- Cancel long requests with `AbortController`.
