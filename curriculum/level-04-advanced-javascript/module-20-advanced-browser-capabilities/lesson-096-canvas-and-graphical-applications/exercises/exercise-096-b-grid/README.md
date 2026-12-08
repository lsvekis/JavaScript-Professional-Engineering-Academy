# exercise-096-b: Draw a grid

Type B (complete the implementation) · Lesson 96: Canvas and graphical applications

## Objective

Use loops and coordinates to draw lines.

## Instructions

1. Write `drawGrid(ctx, size)` using `ctx.canvas.width` and `ctx.canvas.height`.
2. Draw each line on a half pixel (`x + 0.5`) so it is crisp, and count the lines.
3. Press **Run Tests**.

## Sample input

size 40 on 200x120

## Expected output

```text
{vertical: 4, horizontal: 2}
```

## Hints

1. for (let x = size; x < width; x += size) { ... }
2. ctx.beginPath(); ctx.moveTo(x + 0.5, 0); ctx.lineTo(x + 0.5, height); ctx.stroke();
3. Count lines in two variables and return them.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
