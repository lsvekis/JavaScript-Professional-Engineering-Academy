# exercise-098-c: Clean a file and offer a download

Type C (build independently) · Lesson 98: File and Blob APIs

## Objective

Read, transform and export a file.

## Instructions

1. Create `let done; const finished = new Promise((r) => (done = r));` and call `done()` at the end of the handler.
2. Count removed lines as duplicates plus empty lines.
3. Press **Run Tests**.

## Sample input

list.csv with duplicates

## Expected output

```text
3 lines kept, 3 removed
clean-list.csv false true
"a,1\nb,2\nc,3\n"
```

## Hints

1. const lines = text.split("\n").map((l) => l.trim());
2. Use a Set to keep only the first copy of each non-empty line.
3. removed = lines.length - kept.length (count the final empty line from the trailing newline too, then check your numbers against the expected output).

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
