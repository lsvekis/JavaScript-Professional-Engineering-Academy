# exercise-089-a: Every robot says the same name

Type A (explore and modify) · Lesson 89: Composition versus inheritance

## Objective

Give each composed part the right object.

## Instructions

1. Predict, then run.
2. Make `talk` use each robot's own name, so the output is `I am R1` then `I am R2`.
3. Press **Run Tests**.

## Sample input

two robots

## Expected output

```text
I am R1
I am R2
```

## Hints

1. Which name does talk read?
2. The single outer variable, not the robot's property.
3. Use this.name inside talk (or build talk from a self parameter).

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
