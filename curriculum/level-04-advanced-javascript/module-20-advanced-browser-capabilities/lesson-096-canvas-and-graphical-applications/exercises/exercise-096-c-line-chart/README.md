# exercise-096-c: A line chart with points

Type C (build independently) · Lesson 96: Canvas and graphical applications

## Objective

Scale data into canvas coordinates and draw a chart.

## Instructions

1. Write `toPoints` (pure: no drawing) and a `drawChart(ctx, points)` function.
2. Use `padding = 10` on the 200x120 canvas and round x and y to whole numbers.
3. Print the points with `console.log(points.map((p) => p.x + "," + p.y).join(" "))`. Press **Run Tests**.

## Sample input

[3, 8, 5, 10, 6]

## Expected output

```text
10,80 55,30 100,60 145,10 190,50
```

## Hints

1. step = (width - 2 * padding) / (values.length - 1)
2. y = height - padding - (v / max) * (height - 2 * padding)
3. moveTo the first point, lineTo the rest, stroke; then an arc per point.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
