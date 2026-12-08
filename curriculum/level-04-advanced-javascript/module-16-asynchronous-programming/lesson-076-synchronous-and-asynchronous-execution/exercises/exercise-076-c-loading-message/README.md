# exercise-076-c: Loading, then the result

Type C (build independently) · Lesson 76: Synchronous and asynchronous execution

## Objective

Show a loading state while waiting for asynchronous data.

## Instructions

1. Call `loadScore` with a callback.
2. Print `Loading score...` immediately and `Score: 87 (pass)` when the score arrives (`fail` below 50).
3. Write the pass/fail rule as a function `verdict(score)` and press **Run Tests**.

## Sample input

87

## Expected output

```text
Loading score...
Score: 87 (pass)
```

## Hints

1. console.log("Loading score...") goes before or after the call; either way it prints first.
2. loadScore((score) => console.log("Score: " + score + " (" + verdict(score) + ")"));
3. const verdict = (s) => (s >= 50 ? "pass" : "fail");

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
