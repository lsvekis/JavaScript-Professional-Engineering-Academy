# exercise-102-a: The assertion fires for the wrong items

Type A (explore and modify) · Lesson 102: Browser developer tools

## Objective

Use console.assert correctly.

## Instructions

1. Predict, then run.
2. Rewrite the condition so it states what must be true (quantity is not negative), so only Mug is reported.
3. Press **Run Tests**.

## Sample input

three items

## Expected output

```text
Assertion failed: Mug has negative stock
```

## Hints

1. When does console.assert print?
2. When its first argument is falsy.
3. console.assert(item.qty >= 0, ...)

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
