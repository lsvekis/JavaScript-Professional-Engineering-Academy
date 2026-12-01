# exercise-012-b: Can the shopper check out?

Type B (complete the implementation) · Lesson 12: Logical operators

## Objective

Combine several conditions with && and !.

## Instructions

1. Replace `false` with one expression using `>`, `&&` and `!`.
2. The output must be `Can check out: true`.
3. Press **Run Tests**.

## Sample input

3 items, address yes, declined no

## Expected output

```text
Can check out: true
```

## Hints

1. Three conditions joined by &&.
2. "NOT declined" is !paymentDeclined.
3. itemCount > 0 && hasAddress && !paymentDeclined

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
