# exercise-026-b: Update the scoreboard

Type B (complete the implementation) · Lesson 26: Creating and accessing arrays

## Objective

Change elements by index.

## Instructions

1. Add 5 to the element at index 1.
2. Set the last element to 12 using length.
3. The program prints `[10, 19, 12]`.
4. Press **Run Tests**.

## Sample input

[10, 14, 9]

## Expected output

```text
[10, 19, 12]
```

## Hints

1. Index 1 is the second element.
2. scores[1] += 5 changes it in place.
3. scores[scores.length - 1] = 12;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
