# exercise-147-a: The empty screen

Type A (explore and modify) · Lesson 147: Building a complete application

## Objective

Show a loading state while data loads.

## Instructions

1. Predict, then run.
2. Add a `loading` variable (true at first) and render `Loading…` while it is true; set it to false when data arrives.
3. Press **Run Tests**.

## Sample input

one load

## Expected output

```text
["Loading…", "Yoga, Spin"]
```

## Hints

1. let loading = true;
2. Check loading first in render.
3. Set loading = false before the second render.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
