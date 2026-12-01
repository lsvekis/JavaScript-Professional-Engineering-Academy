# exercise-058-c: Close when clicking outside

Type C (build independently) · Lesson 58: Event bubbling and capturing

## Objective

Use target checks instead of stopPropagation.

## Instructions

1. Keep `let closed = false;`.
2. Add a click listener to `#overlay` that sets `closed = true` only when `event.target === event.currentTarget`.
3. Do not use stopPropagation. Click `#inside`, log `closed`, click the overlay, log `closed` again, then press **Run Tests**.

## Sample input

click inside, then outside

## Expected output

```text
false
true
```

## Hints

1. Clicks inside the panel bubble to the overlay with a different target.
2. Compare target with currentTarget.
3. if (event.target === event.currentTarget) closed = true;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
