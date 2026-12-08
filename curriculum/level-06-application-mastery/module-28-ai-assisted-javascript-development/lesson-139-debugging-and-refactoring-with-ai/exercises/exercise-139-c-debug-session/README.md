# exercise-139-c: A debugging session tracker

Type C (build independently) · Lesson 139: Debugging and refactoring with AI

## Objective

Track hypotheses and experiments, and produce the summary you would give an assistant or reviewer.

## Instructions

1. Write `createSession(bug)`.
2. Press **Run Tests**.

## Sample input

three hypotheses

## Expected output

```text
Bug: expected total 30, got total 1020
h1 items list is empty: ruled out
h2 prices are strings: confirmed
h3 tax applied twice: untested
Next: fix prices are strings
```

## Hints

1. Keep hypotheses in an array of { id, text, result }.
2. experiment sets result to true or false.
3. find the first confirmed, else the first with result undefined.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
