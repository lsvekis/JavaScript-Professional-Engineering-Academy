# exercise-142-c: A responsive layout report

Type C (build independently) · Lesson 142: Responsive application interfaces

## Objective

Check a screen design against responsive rules at several widths.

## Instructions

1. Write `report(design, widths)`.
2. Press **Run Tests**.

## Sample input

three widths

## Expected output

```text
360px: timetable wider than screen; close icon target too small
800px: close icon target too small
1280px: close icon target too small
800px: single column
```

## Hints

1. Build an array of problems for each width.
2. fixedWidths.filter((f) => f.width > width).
3. Join with "; " or use "ok" when empty.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
