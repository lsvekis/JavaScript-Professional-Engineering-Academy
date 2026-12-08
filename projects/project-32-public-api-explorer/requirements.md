# Public API Explorer: requirements

## Problem

Before using an API in an application you explore it: which parameters does it accept, what does a 404 look like, which headers come back? This explorer makes those answers visible for the practice API, the way tools such as the Network panel or an API client do.

## User stories

- As a developer, I want to see exactly what an endpoint returns before I write code for it.
- As a learner, I want error responses explained in words.
- As a developer, I want to repeat a recent request with one click.

## Functional requirements

1. Build the URL from a path and a query string with URL and URLSearchParams, ignoring empty keys.
2. Explain a status code: '200 OK · success', '404 · client error', '503 · server error'.
3. Send the request, then show status, the X-Total-Count header when present, and the body as formatted JSON.
4. A network failure shows status 0 and the error message instead of crashing.
5. Describe the body's shape: 'Array of 2 items', 'Object with 4 keys' ('1 key') or 'Text (27 characters)'.
6. Keep the five most recent requests (no duplicates, newest first); clicking one loads it back into the form.

## Acceptance criteria

- [ ] /products with category=office&sort=price shows '200 OK · success', 'x-total-count: 2' and 'Array of 2 items'.
- [ ] /users/9 shows '404 · client error' and the API's error message.
- [ ] Sending the same URL twice keeps one history entry.
