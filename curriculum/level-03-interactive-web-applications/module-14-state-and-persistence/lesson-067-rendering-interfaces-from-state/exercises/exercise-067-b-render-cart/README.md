# exercise-067-b: Render a cart

Type B (complete the implementation) · Lesson 67: Rendering interfaces from state

## Objective

Render rows and a derived total.

## Instructions

1. Complete `render()`: one row per line with the name and the line total, and `#total` showing `Total: $` plus the sum.
2. Use textContent, not innerHTML.
3. Press **Run Tests**.

## Sample input

two lines

## Expected output

```text
2 Total: $75
```

## Hints

1. Create tr and td elements in a map.
2. tr.append(td1, td2)
3. reduce for the sum.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
