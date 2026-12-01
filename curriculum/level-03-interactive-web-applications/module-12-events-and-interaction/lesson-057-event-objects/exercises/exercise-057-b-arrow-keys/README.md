# exercise-057-b: Move with the arrow keys

Type B (complete the implementation) · Lesson 57: Event objects

## Objective

Branch on event.key.

## Instructions

1. Inside the listener, add 1 to x for `ArrowRight` and subtract 1 for `ArrowLeft`.
2. Ignore every other key.
3. Press **Run Tests**.

## Sample input

Right, Right, a, Left, Right

## Expected output

```text
x = 2
```

## Hints

1. Compare event.key with the exact key names.
2. Use if / else if.
3. if (event.key === "ArrowRight") x++;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
