# exercise-010-b: Read the measurements

Type B (complete the implementation) · Lesson 10: Type conversion and type checking

## Objective

Choose parseInt or parseFloat for text with units.

## Instructions

1. Complete both TODOs.
2. Use `parseInt(..., 10)` for the width and `parseFloat` for the weight.
3. The output must be `Width 120, weight 2.5` and `number number`.
4. Press **Run Tests**.

## Sample input

"120cm", "2.5kg"

## Expected output

```text
Width 120, weight 2.5
number number
```

## Hints

1. Number("120cm") is NaN because of the letters.
2. parseInt stops at the first letter; parseFloat keeps the decimals.
3. const weight = parseFloat(weightText);

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
