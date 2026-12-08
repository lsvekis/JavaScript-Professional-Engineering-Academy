# exercise-116-c: Test-first password rules

Type C (build independently) · Lesson 116: Unit testing

## Objective

Implement a function so that a given test suite passes.

## Instructions

1. Write `checkPassword(pw)` above the tests so all four pass.
2. Check the rules in the listed order.
3. Press **Run Tests**.

## Sample input

four passwords

## Expected output

```text
✓ accepts a strong password
✓ reports every problem
✓ rejects common passwords
✓ exactly 10 characters is enough
4 passed, 0 failed
```

## Hints

1. Start with const problems = [];
2. /\d/ finds a number, /[A-Z]/ an upper-case letter.
3. Compare pw.toLowerCase() with the common list.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
