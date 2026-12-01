# exercise-002-b: Minutes to seconds

Type B (complete the implementation) · Lesson 2: Your first JavaScript program

## Objective

Store a calculated value in a constant and print a sentence built from values.

## Instructions

1. Create a constant called `seconds` that holds `minutes` multiplied by 60.
2. Print the sentence `7 minutes = 420 seconds`, built from `minutes` and `seconds`.
3. Press **Run Tests**. An extra case changes nothing in your code; it simply checks the value stored in `seconds`.

## Sample input

minutes = 7

## Expected output

```text
7 minutes = 420 seconds
```

## Hints

1. A constant is created with `const name = value;`. The value can be a calculation.
2. Create `const seconds = minutes * 60;` and then join the pieces of the sentence with +.
3. const seconds = minutes * 60;
console.log(minutes + " minutes = " + ... + " seconds");

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
