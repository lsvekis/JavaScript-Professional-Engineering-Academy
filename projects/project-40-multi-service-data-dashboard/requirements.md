# Multi-Service Data Dashboard: requirements

## Problem

Real applications talk to services that are slow, flaky or briefly down. Instead of scattering fetch calls, professional code puts that knowledge in one client: it knows how long to wait, which errors are worth retrying, how long an answer stays fresh, and it records what happened so problems can be diagnosed. This capstone brings together promises, async/await, error handling, classes with private fields and the separation of logic from the page.

## User stories

- As a user, I want the dashboard to ride out a brief outage.
- As a developer, I want one place that decides about timeouts, retries and caching.
- As a support engineer, I want a log that explains where each answer came from.

## Functional requirements

1. requestJson(path) returns parsed JSON; a non-OK response throws an HttpError with status and the API's message; a timeout throws an error named TimeoutError.
2. withRetry retries only timeouts and 5xx errors, up to a limit, waiting delay × 2^(attempt − 1) and reporting each retry.
3. createCache(ttl, now) forgets entries older than ttl; the clock is passed in so tests control time.
4. ApiClient keeps its cache and log in private fields and logs network, retry, cache and error entries.
5. The dashboard shows the products table, stock statistics and the team.
6. A service check calls a flaky endpoint and lists every retry; Refresh shows cache hits in the request log.

## Acceptance criteria

- [ ] The stats read '6 products · 5 in stock · stock value $674.38'.
- [ ] Check service lists two retries and ends with 'Service OK after 3 attempts'.
- [ ] After Refresh the log adds 'cache /products' and 'cache /users'.
- [ ] A 404 is not retried.
