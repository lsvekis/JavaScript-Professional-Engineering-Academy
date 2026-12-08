# exercise-088-a: The score can be cheated

Type A (explore and modify) · Lesson 88: Private fields and encapsulation

## Objective

Use a private field so the score only changes through the rules.

## Instructions

1. Predict, then run.
2. Store the points in a private `#points` field so outside code cannot change them. The assignment to `_points` must have no effect on `points`.
3. Press **Run Tests**.

## Sample input

add 5, then cheat

## Expected output

```text
5
```

## Hints

1. Replace this._points with a private field.
2. Declare #points = 0; at the top of the class.
3. Use this.#points in add and in the getter.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
