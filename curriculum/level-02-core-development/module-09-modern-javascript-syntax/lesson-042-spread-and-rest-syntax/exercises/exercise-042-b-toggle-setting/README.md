# exercise-042-b: Toggle a setting immutably

Type B (complete the implementation) · Lesson 42: Spread and rest syntax

## Objective

Create an updated copy instead of mutating.

## Instructions

1. Create `next` with spread so `settings` is unchanged.
2. Expected output: `light dark`.
3. Press **Run Tests**.

## Sample input

one settings object

## Expected output

```text
light dark
```

## Hints

1. Start with { ...settings }.
2. Add theme after the spread.
3. const next = { ...settings, theme: "dark" };

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
