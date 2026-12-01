# exercise-009-a: Predict truthiness

Type A (explore and modify) · Lesson 9: Booleans, null and undefined

## Objective

Explore which values are truthy and falsy.

## Instructions

1. Predict, then run.
2. Add four more console.log lines so all six values are checked, in order.
3. Press **Run Tests**.

## Sample input

None

## Expected output

```text
false
true
false
true
false
true
```

## Hints

1. Index 2 is the empty string, index 4 is null.
2. Copy the pattern: Boolean(values[2]) and so on up to index 5.
3. console.log(Boolean(values[5]));

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
