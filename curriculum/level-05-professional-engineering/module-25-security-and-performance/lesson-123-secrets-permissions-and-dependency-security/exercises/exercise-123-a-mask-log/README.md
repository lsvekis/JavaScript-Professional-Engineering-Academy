# exercise-123-a: Keep secrets out of logs

Type A (explore and modify) · Lesson 123: Secrets, permissions and dependency security

## Objective

Redact secrets before logging a request.

## Instructions

1. Predict, then run.
2. Replace the values of authorization and cookie headers with `[redacted]`.
3. Press **Run Tests**.

## Sample input

a request with credentials

## Expected output

```text
{"method":"GET","url":"/orders","headers":{"authorization":"[redacted]","accept":"application/json","cookie":"[redacted]"}}
```

## Hints

1. Which headers carry credentials?
2. Build a new headers object; do not change the original.
3. Object.fromEntries(Object.entries(h).map(([k, v]) => [k, SENSITIVE.includes(k) ? "[redacted]" : v]))

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
