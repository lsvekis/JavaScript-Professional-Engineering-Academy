# exercise-106-c: A file statistics script

Type C (build independently) · Lesson 106: Understanding Node.js

## Objective

Write a small Node-style script that reads a file and reports statistics.

## Instructions

1. Write `async function stats(fs, file)`.
2. Print the report line for poem.txt.
3. Press **Run Tests**.

## Sample input

poem.txt

## Expected output

```text
poem.txt: 2 lines, 6 words, 31 chars
```

## Hints

1. const text = await fs.readFile(file, "utf8");
2. Remove one trailing newline before counting lines; an empty file has 0 lines.
3. words: text.split(/\s+/).filter(Boolean).length

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
