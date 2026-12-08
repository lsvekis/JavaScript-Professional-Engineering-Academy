# exercise-140-c: A robust AI client

Type C (build independently) · Lesson 140: Integrating AI into JavaScript applications

## Objective

Write a client for the practice endpoint with validation, error mapping, caching and a fallback.

## Instructions

1. Write `createAiClient`.
2. Press **Run Tests**.

## Sample input

five calls

## Expected output

```text
positive
positive
invalid-input
negative
needs-review
{requests: 2, cacheHits: 1, fallbacks: 0} {requests: 1, cacheHits: 0, fallbacks: 1}
```

## Hints

1. Keep a Map cache and three counters in the closure.
2. Count a request before the fetch.
3. Wrap the fetch in try/catch so network errors also use the fallback.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
