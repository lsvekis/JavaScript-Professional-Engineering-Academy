# exercise-146-a: The project that cannot finish

Type A (explore and modify) · Lesson 146: Selecting a portfolio project

## Objective

See how scope exceeds the time available and cut it.

## Instructions

1. Predict, then run.
2. Remove features (keep catalogue and cart) until needed is at most 20, and print `fits` on a new line when it does.
3. Press **Run Tests**.

## Sample input

six features

## Expected output

```text
need 18 days, have 20
fits
```

## Hints

1. Payments and recommendations are the biggest.
2. Keep auth, catalogue, cart and reviews: 18 days.
3. if (needed <= 20) console.log("fits");

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
