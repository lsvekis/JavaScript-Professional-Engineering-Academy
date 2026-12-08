# exercise-076-a: The total is always zero

Type A (explore and modify) · Lesson 76: Synchronous and asynchronous execution

## Objective

Use an asynchronously produced value at the right time.

## Instructions

1. Predict, then run.
2. Change the code so it prints `Total: 42`, using the value once it exists.
3. Press **Run Tests**.

## Sample input

None

## Expected output

```text
Total: 42
```

## Hints

1. Where is total set?
2. Code that needs total must run after it is set.
3. Move the console.log inside the timer callback.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
