# exercise-081-c: An API health report

Type C (build independently) · Lesson 81: HTTP fundamentals

## Objective

Send requests and summarise responses.

## Instructions

1. Write `checkEndpoints(paths)` as an async function returning an array of `path -> status statusText` lines.
2. Print each line, then `<n> of <total> succeeded` counting `res.ok`.
3. Press **Run Tests**.

## Sample input

four paths

## Expected output

```text
/products/1 -> 200 OK
/products/99 -> 404 Not Found
/weather -> 400 Bad Request
/users -> 200 OK
2 of 4 succeeded
```

## Hints

1. for (const path of paths) { const res = await fetch("https://api.example.com" + path); ... }
2. Keep a count of res.ok responses.
3. Return { lines, ok } or count from the lines.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
