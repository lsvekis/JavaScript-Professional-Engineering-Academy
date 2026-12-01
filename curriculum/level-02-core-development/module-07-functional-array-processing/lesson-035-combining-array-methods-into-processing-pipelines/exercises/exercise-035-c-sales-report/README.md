# exercise-035-c: Regional sales report

Type C (build independently) · Lesson 35: Combining array methods into processing pipelines

## Objective

Combine several pipelines into a small report.

## Instructions

1. Ignore rows with 0 units.
2. Write `revenueByRegion(rows)` returning `{ North: 270, South: 240, East: 240 }` (filter + reduce).
3. Write `bestRegion(rows)` returning the region with the highest revenue (`North`).
4. Print `North 270 | South 240 | East 240` and `Best: North`.
5. Press **Run Tests**.

## Sample input

five rows

## Expected output

```text
North 270 | South 240 | East 240
Best: North
```

## Hints

1. Revenue of a row is units × price.
2. Use Object.entries on the totals object, then map to "Region value" strings.
3. bestRegion: sort the entries by value descending and take [0][0].

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
