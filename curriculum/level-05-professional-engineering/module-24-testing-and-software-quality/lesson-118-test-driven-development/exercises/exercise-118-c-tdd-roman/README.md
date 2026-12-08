# exercise-118-c: Test-drive Roman numerals

Type C (build independently) · Lesson 118: Test-driven development

## Objective

Write the tests first, then the implementation, for a Roman numeral converter.

## Instructions

1. Write the tests first and run them (red).
2. Write `toRoman(n)` (green), then tidy it (refactor).
3. Press **Run Tests**.

## Sample input

1 to 3999

## Expected output

```text
N passed, 0 failed (at least 6 tests)
```

## Hints

1. A table of [value, symbol] pairs from 1000 "M" down to 1 "I", including 900 "CM", 4 "IV" and friends.
2. Subtract the largest value that fits, repeatedly.
3. if (!Number.isInteger(n) || n < 1 || n > 3999) throw new RangeError(...)

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
