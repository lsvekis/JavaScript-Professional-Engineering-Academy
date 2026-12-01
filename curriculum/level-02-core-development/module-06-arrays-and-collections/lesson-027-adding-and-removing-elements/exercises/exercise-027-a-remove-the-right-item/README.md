# exercise-027-a: Remove the right item

Type A (explore and modify) · Lesson 27: Adding and removing elements

## Objective

Use splice with an index and a count.

## Instructions

1. Predict, then run.
2. Change the call so only "Drive" is removed.
3. Press **Run Tests**.

## Sample input

four songs

## Expected output

```text
["Intro", "Sunrise", "Outro"]
```

## Hints

1. The second argument of splice is how many to remove.
2. Without it, splice removes to the end.
3. playlist.splice(2, 1);

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
