# exercise-085-c: A resilient getJSON

Type C (build independently) · Lesson 85: Network failures, cancellation and retries

## Objective

Combine timeouts, retries and error reporting.

## Instructions

1. Write `resilientGet(path, { retries, timeout })` as described.
2. Print the attempt number from the first call's JSON, then the two error messages.
3. Press **Run Tests**.

## Sample input

three paths

## Expected output

```text
attempt 2
Gave up after 3 attempts
HTTP 404
```

## Hints

1. Loop for attempt = 1..retries + 1.
2. Inside: an AbortController, setTimeout(() => c.abort(), timeout), and clearTimeout in finally.
3. if (res.status === 503 || network error) continue after waiting; else if (!res.ok) throw new Error("HTTP " + res.status);

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
