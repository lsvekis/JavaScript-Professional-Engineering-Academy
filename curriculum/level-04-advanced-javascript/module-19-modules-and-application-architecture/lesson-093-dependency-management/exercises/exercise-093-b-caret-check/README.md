# exercise-093-b: Does the update fit the range?

Type B (complete the implementation) · Lesson 93: Dependency management

## Objective

Implement caret and tilde ranges.

## Instructions

1. Write `satisfies(version, range)`.
2. Compare versions as numbers, never as strings.
3. Press **Run Tests**.

## Sample input

ranges

## Expected output

```text
[true, true, false, false]
[true, false]
true false true
```

## Hints

1. Write compare(a, b) that returns negative, 0 or positive.
2. The first character of the range tells you the kind.
3. Check the version is not lower than the base before checking major and minor.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
