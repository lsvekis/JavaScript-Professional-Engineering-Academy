# exercise-039-b: Immutable nested update

Type B (complete the implementation) · Lesson 39: Object copying and reference behavior

## Objective

Copy only the path that changes.

## Instructions

1. Create `next` with spread: a new outer object and a new user object.
2. Expected: `light dark true` (the cart array can be shared because it did not change).
3. Press **Run Tests**.

## Sample input

one state

## Expected output

```text
light dark true
```

## Hints

1. Spread the outer object, then replace user.
2. The new user must also be a copy.
3. const next = { ...state, user: { ...state.user, theme: "dark" } };

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
