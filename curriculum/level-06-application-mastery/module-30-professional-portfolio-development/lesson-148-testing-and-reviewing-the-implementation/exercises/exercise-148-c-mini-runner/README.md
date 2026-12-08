# exercise-148-c: A mini test runner with coverage of requirements

Type C (build independently) · Lesson 148: Testing and reviewing the implementation

## Objective

Run tests tagged with requirement ids and report which requirements are untested or failing.

## Instructions

1. Write `createRunner(requirements)`.
2. Press **Run Tests**.

## Sample input

three tests, four requirements

## Expected output

```text
✓ totals two items
✓ empty cart is 0
✗ rejects negative qty: negative total
2 passed, 1 failed
untested: R4
failing requirements: R3
```

## Hints

1. Store tests as { name, reqIds, fn }.
2. Collect a Set of covered ids and a Set of failing ids.
3. Filter the requirements array for the two summary lines.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
