# exercise-007-b: Build a product code

Type B (complete the implementation) · Lesson 7: Strings and template literals

## Objective

Use slice, toUpperCase and length to transform text.

## Instructions

1. Complete TODO 1 with `trim()`.
2. Complete TODO 2 with `slice(0, 3)` and `toUpperCase()`.
3. The output must be `Code: WIR` and `Name length: 14`.
4. Press **Run Tests**.

## Sample input

"  wireless mouse "

## Expected output

```text
Code: WIR
Name length: 14
```

## Hints

1. trim removes spaces at the start and end only.
2. Methods can be chained: the result of one is the input of the next.
3. const code = clean.slice(0, 3).toUpperCase();

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
