# exercise-148-a: The test that cannot fail

Type A (explore and modify) · Lesson 148: Testing and reviewing the implementation

## Objective

Spot a test without an assertion and add one.

## Instructions

1. Predict, then run.
2. Make the test throw `Error("got <result>")` unless slugify("Hello World") === "hello-world".
3. Press **Run Tests**.

## Sample input

one test

## Expected output

```text
✓ slugify works
```

## Hints

1. Store the result.
2. if (got !== "hello-world") throw new Error("got " + got);
3. Try breaking slugify to see the test fail.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
