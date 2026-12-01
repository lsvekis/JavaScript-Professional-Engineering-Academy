# exercise-059-c: A star rating

Type C (build independently) · Lesson 59: Event delegation

## Objective

Delegate clicks and render from a value.

## Instructions

1. Keep `let rating = 0;`.
2. Add one delegated listener on `#stars` that sets `rating` from the clicked star's `data-value` (as a number) and updates every star: `★` up to the rating, `☆` after it.
3. Click star 3, log the stars' text joined, then press **Run Tests**.

## Sample input

click star 3

## Expected output

```text
★★★☆☆
```

## Hints

1. Number(button.dataset.value)
2. Loop over all buttons and compare their value with rating.
3. star.textContent = Number(star.dataset.value) <= rating ? "★" : "☆";

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
