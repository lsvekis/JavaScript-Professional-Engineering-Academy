# exercise-101-b: Find in Files

Type B (complete the implementation) · Lesson 101: Working with VS Code

## Objective

Search several files and report file:line matches.

## Instructions

1. Write `findInFiles(files, word)` returning an array of strings.
2. Build a RegExp with `\\b` word boundaries from the word.
3. Press **Run Tests**.

## Sample input

two files

## Expected output

```text
src/a.js:1: let total = 0;
src/a.js:2: total += price;
src/b.js:1: export { total };
```

## Hints

1. const re = new RegExp("\\b" + word + "\\b");
2. Split each file's text on \n and keep the line index.
3. hits.push(name + ":" + (i + 1) + ": " + line.trim())

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
