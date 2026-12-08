# exercise-096-a: Every circle turns red

Type A (explore and modify) · Lesson 96: Canvas and graphical applications

## Objective

Start a new path for each shape.

## Instructions

1. Predict, then run.
2. Start a new path for each dot so every dot keeps its own colour.
3. Press **Run Tests**.

## Sample input

three dots

## Expected output

```text
37,99,235 | 220,38,38
```

## Hints

1. Look at the preview: are the colours right?
2. One path is reused for every circle.
3. Call ctx.beginPath() at the start of each loop iteration.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
