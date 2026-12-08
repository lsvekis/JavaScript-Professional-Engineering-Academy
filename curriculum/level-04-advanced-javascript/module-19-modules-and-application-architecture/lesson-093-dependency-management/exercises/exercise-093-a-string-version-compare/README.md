# exercise-093-a: The newest version is wrong

Type A (explore and modify) · Lesson 93: Dependency management

## Objective

Compare versions numerically.

## Instructions

1. Predict, then run.
2. Sort the versions numerically by major, then minor, then patch, so `1.10.0` is the newest.
3. Press **Run Tests**.

## Sample input

three versions

## Expected output

```text
newest: 1.10.0
```

## Hints

1. Split each version into numbers.
2. Compare major, then minor, then patch.
3. sort((a, b) => { const x = a.split(".").map(Number), y = ...; return x[0] - y[0] || x[1] - y[1] || x[2] - y[2]; })

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
