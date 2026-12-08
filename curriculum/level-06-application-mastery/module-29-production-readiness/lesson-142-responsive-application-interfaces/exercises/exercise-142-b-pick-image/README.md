# exercise-142-b: Choose the image

Type B (complete the implementation) · Lesson 142: Responsive application interfaces

## Objective

Implement srcset selection with sizes.

## Instructions

1. Write `slotWidth` and `pickImage`.
2. Press **Run Tests**.

## Sample input

four devices

## Expected output

```text
375 2 a-800.jpg
800 1 a-400.jpg
1400 2 a-1600.jpg
1400 4 a-1600.jpg
```

## Hints

1. Parse with parseFloat and endsWith("vw").
2. 375 at 100vw × 2 = 750 → a-800.
3. Sort candidates by w and find the first that is big enough.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
