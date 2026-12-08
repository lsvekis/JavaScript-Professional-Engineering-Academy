# exercise-121-a: The server must check too

Type A (explore and modify) · Lesson 121: Input validation and output encoding

## Objective

Add server-side validation that does not rely on the browser.

## Instructions

1. Predict, then run.
2. Reject anything that is not a whole number from 1 to 10 with `Invalid quantity`.
3. Press **Run Tests**.

## Sample input

qty 2 and qty -50

## Expected output

```text
Added 2 × pen
Invalid quantity
```

## Hints

1. Who can send this request?
2. Check Number.isInteger and the range.
3. if (!Number.isInteger(qty) || qty < 1 || qty > 10) return "Invalid quantity";

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
