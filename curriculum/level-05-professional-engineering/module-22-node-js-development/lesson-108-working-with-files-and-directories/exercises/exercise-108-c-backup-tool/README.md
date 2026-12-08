# exercise-108-c: A backup command

Type C (build independently) · Lesson 108: Working with files and directories

## Objective

Copy changed text files into a dated backup folder and report what happened.

## Instructions

1. Write `async function backup(fs, srcDir, destDir)`.
2. Compare contents with readFile before copying.
3. Press **Run Tests**.

## Sample input

notes folder

## Expected output

```text
{"copied":["b.txt"],"skipped":["a.md"]}
```

## Hints

1. await fs.mkdir(destDir, { recursive: true });
2. Read the destination in try/catch: ENOENT means it is not there yet.
3. Filter names with /\.(txt|md)$/.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
