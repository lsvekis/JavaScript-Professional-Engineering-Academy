# exercise-091-a: The formatter is undefined

Type A (explore and modify) · Lesson 91: ES module imports and exports

## Objective

Match the import to the kind of export.

## Instructions

1. Predict, then run.
2. Read the default export correctly (rename `default` to `formatDate` in the destructuring) so the output is `2026-12-02 Wed`.
3. Press **Run Tests**.

## Sample input

2 December 2026

## Expected output

```text
2026-12-02 Wed
```

## Hints

1. Log Object.keys(dates).
2. The default export is stored under the name default.
3. const { default: formatDate, WEEKDAYS } = dates;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
