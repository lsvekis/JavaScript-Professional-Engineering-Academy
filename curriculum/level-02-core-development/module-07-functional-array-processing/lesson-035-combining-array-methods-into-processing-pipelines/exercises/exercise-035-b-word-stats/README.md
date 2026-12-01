# exercise-035-b: Word statistics

Type B (complete the implementation) · Lesson 35: Combining array methods into processing pipelines

## Objective

Build a pipeline over text.

## Instructions

1. Split the text into words with `split(" ")`.
2. Keep words longer than 3 letters and map them to capitals.
3. Print `QUICK BROWN JUMPS OVER LAZY` and then `5`.
4. Press **Run Tests**.

## Sample input

one sentence

## Expected output

```text
QUICK BROWN JUMPS OVER LAZY
5
```

## Hints

1. split gives an array of words.
2. filter((w) => w.length > 3) then map((w) => w.toUpperCase()).
3. Store the result in long, then print long.join(" ") and long.length.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
