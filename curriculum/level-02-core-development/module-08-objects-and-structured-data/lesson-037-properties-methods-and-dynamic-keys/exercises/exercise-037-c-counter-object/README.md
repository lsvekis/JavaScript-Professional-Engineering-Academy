# exercise-037-c: Counter with methods

Type C (build independently) · Lesson 37: Properties, methods and dynamic keys

## Objective

Write an object with methods that use this.

## Instructions

1. `increment()` adds step to count and returns the new count; `reset()` sets count to 0; `setStep(n)` changes step and returns the counter itself so calls can chain.
2. Run: `counter.increment(); counter.setStep(5).increment();` then print `counter.count` (6).
3. Then reset and print `counter.count` (0).
4. Press **Run Tests**.

## Sample input

increment, setStep(5), increment

## Expected output

```text
6
0
```

## Hints

1. Use method shorthand: increment() { ... }.
2. Read and write this.count and this.step.
3. setStep(n) { this.step = n; return this; }

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
