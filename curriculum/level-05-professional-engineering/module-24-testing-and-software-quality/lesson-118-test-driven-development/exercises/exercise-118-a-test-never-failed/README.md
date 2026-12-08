# exercise-118-a: A test that can never fail

Type A (explore and modify) · Lesson 118: Test-driven development

## Objective

Spot and fix a test that passes no matter what the code does.

## Instructions

1. Predict, then run.
2. Use assert.equal so the test fails (red) for the buggy code.
3. Then fix vat (multiply by 1.2) so it passes (green).
4. Press **Run Tests**.

## Sample input

vat(100)

## Expected output

```text
✓ adds 20% VAT
1 passed, 0 failed
```

## Hints

1. What does assert.ok check?
2. Use the assertion that compares two values.
3. assert.equal(vat(100), 120); and return amount * 1.2

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
