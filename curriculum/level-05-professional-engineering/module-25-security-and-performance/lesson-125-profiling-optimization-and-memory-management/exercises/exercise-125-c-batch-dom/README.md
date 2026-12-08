# exercise-125-c: Avoid layout thrashing

Type C (build independently) · Lesson 125: Profiling, optimization and memory management

## Objective

Rewrite a loop that alternates DOM reads and writes so it reads first, then writes.

## Instructions

1. Rewrite `equalise` so it reads every width once, then writes every width.
2. Use the provided read and write helpers.
3. Press **Run Tests**.

## Sample input

four bars

## Expected output

```text
120px 120px 120px 120px
switches between read and write: 1
```

## Hints

1. Read all widths into an array first.
2. Compute the maximum once.
3. Then loop again to write.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
