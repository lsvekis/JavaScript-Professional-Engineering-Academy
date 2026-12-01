# exercise-041-b: Unpack coordinates

Type B (complete the implementation) · Lesson 41: Destructuring

## Objective

Use array destructuring with skipping and defaults.

## Instructions

1. Destructure `x`, `y` and `z` from `point`, with `z` defaulting to 0.
2. Expected output: `12 40 0`.
3. Press **Run Tests**.

## Sample input

[12, 40]

## Expected output

```text
12 40 0
```

## Hints

1. Use square brackets on the left.
2. Defaults use =.
3. const [x, y, z = 0] = point;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
