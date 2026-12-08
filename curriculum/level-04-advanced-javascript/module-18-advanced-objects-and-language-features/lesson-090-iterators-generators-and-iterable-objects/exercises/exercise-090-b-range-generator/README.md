# exercise-090-b: A range generator

Type B (complete the implementation) · Lesson 90: Iterators, generators and iterable objects

## Objective

Write a generator with parameters.

## Instructions

1. Write `function* range(start, end, step = 1)` above the test lines.
2. Throw the RangeError when step is 0 (it is fine for the error to appear when iteration starts).
3. Press **Run Tests**.

## Sample input

three ranges

## Expected output

```text
[0, 1, 2, 3, 4]
[10, 7, 4, 1]
[2, 2.5]
```

## Hints

1. if (step === 0) throw new RangeError("step cannot be 0");
2. Choose the condition by the sign of step.
3. for (let n = start; step > 0 ? n < end : n > end; n += step) yield n;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
