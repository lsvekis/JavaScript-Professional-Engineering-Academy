# exercise-116-a: The test that always fails

Type A (explore and modify) · Lesson 116: Unit testing

## Objective

Use deepEqual to compare arrays.

## Instructions

1. Predict, then run.
2. Change the assertion so it compares contents.
3. Press **Run Tests**.

## Sample input

[1, 2, 3, 4]

## Expected output

```text
✓ keeps even numbers
1 passed, 0 failed
```

## Hints

1. Is the function wrong, or the test?
2. equal uses Object.is.
3. assert.deepEqual(evens([1, 2, 3, 4]), [2, 4])

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
