# exercise-113-c: Rate-limiting middleware

Type C (build independently) · Lesson 113: Routing and middleware

## Objective

Write middleware that limits each client to a number of requests per time window.

## Instructions

1. Write `rateLimit(options)`.
2. Keep a Map from ip to { start, count }.
3. Press **Run Tests**.

## Sample input

five requests from two clients

## Expected output

```text
200 {"x-ratelimit-remaining":"1"}
200 {"x-ratelimit-remaining":"0"}
429 {"retry-after":"6"}
200 {"x-ratelimit-remaining":"1"}
200 {"x-ratelimit-remaining":"1"}
```

## Hints

1. If there is no entry or now() - entry.start >= windowMs, start a new window.
2. Header values are strings: String(n).
3. Math.ceil((entry.start + windowMs - now()) / 1000) gives retry-after.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
