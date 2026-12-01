# exercise-060-c: A quantity stepper component

Type C (build independently) · Lesson 60: Building interactive components

## Objective

Build a reusable component with limits and an API.

## Instructions

1. Write `createStepper(root)`. The value starts at `data-min`.
2. One delegated listener reads `data-step` and changes the value, clamped between `data-min` and `data-max`. Update the output and return an object with a `value` getter.
3. Create `const stepper = createStepper(document.querySelector(".stepper"))`, click + four times, log `stepper.value`, then press **Run Tests**.

## Sample input

+ four times

## Expected output

```text
3
```

## Hints

1. Number(root.dataset.min)
2. Math.min(max, Math.max(min, value + step))
3. return { get value() { return value; } };

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
