# exercise-050-b: Record the call order

Type B (complete the implementation) · Lesson 50: Understanding execution contexts

## Objective

Trace pushes and pops on the call stack.

## Instructions

1. Call `load()` and set `order` to the expected order as an array literal (not by copying trace).
2. Expected output: `load in, parse, load out`.
3. Press **Run Tests**.

## Sample input

None

## Expected output

```text
load in, parse, load out
```

## Hints

1. load runs first, then pauses for parse.
2. After parse returns, load continues.
3. ["load in", "parse", "load out"]

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
