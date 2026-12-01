# exercise-025-c: Mini tip calculator

Type C (build independently) · Lesson 25: Combining functions into applications

## Objective

Assemble an application from validated, tested functions.

## Instructions

1. Write `parseInputs(raw)` returning numbers for bill, percent and people.
2. Write `validate(values)` returning `{ ok: true }` or `{ ok: false, error }` with errors `Bill must be a number` and `People must be at least 1`.
3. Write `calculate(values)` returning `{ tip, total, each }` and `formatResult(result)` returning `Tip $15.12, total $99.12, each $24.78`.
4. Loop over `inputs` and print either the formatted result or `Error: <message>`.
5. Press **Run Tests**.

## Sample input

three sets of inputs

## Expected output

```text
Tip $15.12, total $99.12, each $24.78
Error: Bill must be a number
Error: People must be at least 1
```

## Hints

1. Keep each function to one job and return values; only the loop prints.
2. Use Number.isNaN(values.bill) and values.people < 1 in validate.
3. tip = bill * percent / 100; total = bill + tip; each = total / people; format each with toFixed(2).

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
