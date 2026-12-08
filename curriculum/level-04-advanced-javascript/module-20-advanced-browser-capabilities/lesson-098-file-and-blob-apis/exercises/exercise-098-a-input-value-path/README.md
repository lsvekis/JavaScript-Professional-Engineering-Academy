# exercise-098-a: The file name is a fake path

Type A (explore and modify) · Lesson 98: File and Blob APIs

## Objective

Read files from input.files.

## Instructions

1. Predict, then run.
2. Use `input.files[0]` and its `name` so the output is `You chose orders.csv (3 bytes)`.
3. Press **Run Tests**.

## Sample input

orders.csv

## Expected output

```text
You chose orders.csv (3 bytes)
```

## Hints

1. Where are the File objects?
2. input.files is a list of File objects.
3. const file = input.files[0]; return file ? "You chose " + file.name + " (" + file.size + " bytes)" : "No file";

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
