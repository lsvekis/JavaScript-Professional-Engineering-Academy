# exercise-071-c: A layered unit converter

Type C (build independently) · Lesson 71: Separating data, logic and presentation

## Objective

Build a small app with clear layers.

## Instructions

1. Write the logic functions `kmToMiles` and `parseKm`, the view function `showResult`, and a submit handler that connects them.
2. Show `5 km = 3.11 mi` for valid input and `Enter a distance` otherwise.
3. Submit `5`, then `-1`, log `#result` after each, and press **Run Tests**.

## Sample input

5, then -1

## Expected output

```text
5 km = 3.11 mi
Enter a distance
```

## Hints

1. Math.round(km * 0.621371 * 100) / 100
2. const n = Number(text); return text.trim() !== "" && n >= 0 ? n : null;
3. The handler is the only place that touches both.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
