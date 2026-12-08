# exercise-120-a: Turn a bug report into a test

Type A (explore and modify) · Lesson 120: Regression testing and continuous integration

## Objective

Write a failing regression test, then fix the bug.

## Instructions

1. Predict, then add a test named `regression #88: keeps apostrophes` expecting `Hello, O'Neil!`.
2. Run it and watch it fail (red).
3. Fix greet so both tests pass: only collapse runs of whitespace.
4. Press **Run Tests**.

## Sample input

O'Neil

## Expected output

```text
✓ greets a simple name
✓ regression #88: keeps apostrophes
2 passed, 0 failed
```

## Hints

1. Write the test before touching greet.
2. Names can contain apostrophes and hyphens.
3. name.trim().split(/\s+/).join(" ")

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
