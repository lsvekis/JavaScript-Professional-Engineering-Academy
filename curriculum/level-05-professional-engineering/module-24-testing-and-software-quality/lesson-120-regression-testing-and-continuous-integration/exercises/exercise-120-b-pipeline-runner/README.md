# exercise-120-b: A CI pipeline runner

Type B (complete the implementation) · Lesson 120: Regression testing and continuous integration

## Objective

Run pipeline steps in order and stop at the first failure.

## Instructions

1. Write `async function runPipeline(steps)`.
2. Treat a rejection the same as false.
3. Press **Run Tests**.

## Sample input

four steps, test fails

## Expected output

```text
{"ok":false,"ran":["install","lint","test"],"failed":"test"}
```

## Hints

1. Loop with for...of and await each run().
2. Wrap the call in try/catch.
3. Return early with failed: step.name.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
