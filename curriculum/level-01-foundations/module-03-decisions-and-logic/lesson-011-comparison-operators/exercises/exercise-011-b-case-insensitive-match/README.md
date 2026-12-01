# exercise-011-b: Case-insensitive match

Type B (complete the implementation) · Lesson 11: Comparison operators

## Objective

Normalise strings before comparing them.

## Instructions

1. Use `trim()` and `toLowerCase()` on both sides.
2. The program must print `Same email: true`.
3. Press **Run Tests**.

## Sample input

two spellings of one email

## Expected output

```text
Same email: true
```

## Hints

1. The emails differ only in capitals and spaces.
2. Clean both values the same way before ===.
3. saved.trim().toLowerCase() === typed.trim().toLowerCase()

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
