# exercise-017-b: Doubling followers

Type B (complete the implementation) · Lesson 17: While and do-while loops

## Objective

Count iterations until a condition is met.

## Instructions

1. Write a `while` loop that doubles `followers` and adds 1 to `days` each pass.
2. Stop when followers is at least 1000.
3. Expected: `5 days, 1600 followers`.
4. Press **Run Tests**.

## Sample input

50 followers

## Expected output

```text
5 days, 1600 followers
```

## Hints

1. Loop while followers < 1000.
2. Two changes per pass: followers and days.
3. followers *= 2; days++;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
