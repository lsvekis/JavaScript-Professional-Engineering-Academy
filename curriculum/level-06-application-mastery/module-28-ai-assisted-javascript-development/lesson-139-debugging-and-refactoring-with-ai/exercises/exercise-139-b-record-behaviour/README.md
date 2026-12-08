# exercise-139-b: Record and compare behaviour

Type B (complete the implementation) · Lesson 139: Debugging and refactoring with AI

## Objective

Write a helper that records outputs of old code and compares a refactor.

## Instructions

1. Write `compareBehaviour`.
2. Press **Run Tests**.

## Sample input

four inputs

## Expected output

```text
[{input: ["7"], before: {error: "TypeError"}, after: "$7.00"}, {input: [null], before: {error: "TypeError"}, after: "$0.00"}]
```

## Hints

1. Write a run(fn, args) helper with try/catch.
2. Compare JSON.stringify(before) and JSON.stringify(after).
3. Return only the differences.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
