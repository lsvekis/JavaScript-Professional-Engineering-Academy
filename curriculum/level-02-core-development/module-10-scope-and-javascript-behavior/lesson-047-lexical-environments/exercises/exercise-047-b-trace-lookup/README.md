# exercise-047-b: Trace the lookup

Type B (complete the implementation) · Lesson 47: Lexical environments

## Objective

Predict which variable each name refers to.

## Instructions

1. Without changing a or b, set `result` to the value `a()` returns by calling it.
2. Before running, write down what you expect. Expected output: `global`.
3. Press **Run Tests**.

## Sample input

None

## Expected output

```text
global
```

## Hints

1. Where is b written?
2. b's outer scope is the global scope.
3. const result = a();

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
