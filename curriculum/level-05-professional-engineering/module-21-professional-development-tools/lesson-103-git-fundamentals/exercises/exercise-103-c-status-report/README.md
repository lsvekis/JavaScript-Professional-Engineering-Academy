# exercise-103-c: Compute git status

Type C (build independently) · Lesson 103: Git fundamentals

## Objective

Compare three snapshots the way git status does.

## Instructions

1. Write `status(head, index, work)`.
2. Check each file in the sorted union of all names, applying the rules in the order listed.
3. Press **Run Tests**.

## Sample input

three snapshots

## Expected output

```text
modified:   a.js
staged:     b.js
deleted:    c.js
new file:   d.js
untracked:  e.js
```

## Hints

1. const names = [...new Set([...Object.keys(head), ...Object.keys(index), ...Object.keys(work)])].sort();
2. Staged-side checks compare index with head; working-side checks compare work with index.
3. Use `in` to test whether a file exists in a snapshot.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
