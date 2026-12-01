# exercise-010-c: Validate an age field

Type C (build independently) · Lesson 10: Type conversion and type checking

## Objective

Convert, then check for NaN and empty input.

## Instructions

1. For each of the four inputs (index 0 to 3), print one line.
2. Empty text → `empty`. Not a number → `not a number`. Otherwise → `age N`.
3. Expected: `age 34`, `empty`, `not a number`, `age 17`.
4. Use Number() and Number.isNaN. (You can repeat the check four times; loops come in Lesson 16.)
5. Press **Run Tests**.

## Sample input

"34", "", "abc", "17"

## Expected output

```text
age 34
empty
not a number
age 17
```

## Hints

1. Check for the empty string first: Number("") is 0, not NaN.
2. Use a conditional expression: `text === "" ? "empty" : ...` (preview of Lesson 14) or if/else (Lesson 13).
3. const t = inputs[0];
console.log(t === "" ? "empty" : Number.isNaN(Number(t)) ? "not a number" : `age ${Number(t)}`);

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
