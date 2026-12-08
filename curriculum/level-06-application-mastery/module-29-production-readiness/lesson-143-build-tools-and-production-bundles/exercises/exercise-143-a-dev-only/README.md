# exercise-143-a: Development code in production

Type A (explore and modify) · Lesson 143: Build tools and production bundles

## Objective

Remove development-only code by replacing an environment value.

## Instructions

1. Predict, then run.
2. Set MODE to "production", as a production build would, so the debug line disappears.
3. Press **Run Tests**.

## Sample input

one record

## Expected output

```text
{id: 1, saved: true}
```

## Hints

1. Only the first line of the file changes.
2. Production output has no [dev] line.
3. const MODE = "production";

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
