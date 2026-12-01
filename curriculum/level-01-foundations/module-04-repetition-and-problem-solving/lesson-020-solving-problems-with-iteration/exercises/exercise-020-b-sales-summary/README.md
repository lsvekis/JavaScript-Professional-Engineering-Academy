# exercise-020-b: Sales summary

Type B (complete the implementation) · Lesson 20: Solving problems with iteration

## Objective

Combine accumulator, counter and maximum in one loop.

## Instructions

1. Before the loop create `total`, `daysOverTarget` and `bestDay`.
2. In one loop update all three. A day counts when its sales are above TARGET.
3. Print `Total 1660, 3 days over target, best 510`.
4. Press **Run Tests**.

## Sample input

five days

## Expected output

```text
Total 1660, 3 days over target, best 510
```

## Hints

1. total starts at 0, daysOverTarget at 0, bestDay at sales[0].
2. Three separate statements inside the loop.
3. total += s; if (s > TARGET) daysOverTarget++; if (s > bestDay) bestDay = s;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
