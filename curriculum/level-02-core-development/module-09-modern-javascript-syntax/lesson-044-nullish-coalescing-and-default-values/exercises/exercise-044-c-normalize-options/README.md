# exercise-044-c: Normalise options

Type C (build independently) · Lesson 44: Nullish coalescing and default values

## Objective

Fill in missing options without overwriting valid falsy values.

## Instructions

1. Return a new object with `pageSize` (default 20), `query` (default "") and `showArchived` (default false).
2. Keep values like 0, "" and false that the caller passed; replace only null or undefined. Do not change the input.
3. Print `normalizeOptions({ pageSize: 0, query: null })`.
4. Press **Run Tests**.

## Sample input

{ pageSize: 0, query: null }

## Expected output

```text
{pageSize: 0, query: "", showArchived: false}
```

## Hints

1. Use ?? for each field.
2. Build and return a new object.
3. pageSize: options.pageSize ?? 20

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
