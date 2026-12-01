# exercise-003-b: Switch off the debug lines

Type B (complete the implementation) · Lesson 3: Statements, expressions and comments

## Objective

Use comments to disable code without deleting it.

## Instructions

1. Turn the two lines that start with `DEBUG` into comments. Do not delete them.
2. The output must be exactly `Order received` and `Order total: 75`.
3. Press **Run Tests**.

## Sample input

None

## Expected output

```text
Order received
Order total: 75
```

## Hints

1. JavaScript skips anything after // on a line.
2. Put // at the very start of each DEBUG line.
3. console.log("Order received");
// console.log("DEBUG: raw quantity = 3");

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
