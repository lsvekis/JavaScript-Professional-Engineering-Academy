# exercise-123-b: Is the installed version vulnerable?

Type B (complete the implementation) · Lesson 123: Secrets, permissions and dependency security

## Objective

Compare semantic versions against an advisory's vulnerable range.

## Instructions

1. Write `compare` and `isVulnerable`.
2. Compare numbers, not strings ("4.10.0" > "4.9.0").
3. Press **Run Tests**.

## Sample input

five versions

## Expected output

```text
3.10.1 false
4.0.0 true
4.17.20 true
4.17.21 false
4.18.0 false
```

## Hints

1. Split on "." and map to Number.
2. Loop over the three parts and return the first non-zero difference.
3. compare(installed, introduced) >= 0 && compare(installed, fixed) < 0

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
