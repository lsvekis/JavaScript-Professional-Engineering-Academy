# exercise-102-c: A switchable debug logger

Type C (build independently) · Lesson 102: Browser developer tools

## Objective

Write logging you can leave in the code safely.

## Instructions

1. Write `createLogger(namespace, enabled)`.
2. Join arguments with spaces (use `args.join(" ")`).
3. Press **Run Tests**.

## Sample input

two loggers

## Expected output

```text
[api] GET /products 200
[cart] stock is low
[api] timeout after 5000 ms
```

## Hints

1. const fmt = (args) => "[" + namespace + "] " + args.join(" ");
2. debug: (...args) => { if (!enabled) return null; const m = fmt(args); console.log(m); return m; }
3. warn and error always print.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
