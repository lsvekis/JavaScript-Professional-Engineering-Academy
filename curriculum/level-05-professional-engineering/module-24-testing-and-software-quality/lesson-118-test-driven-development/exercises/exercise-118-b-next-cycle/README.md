# exercise-118-b: The next TDD cycle

Type B (complete the implementation) · Lesson 118: Test-driven development

## Objective

Make new failing tests pass without breaking the existing ones.

## Instructions

1. Run to see which tests are red.
2. Change only `plural` until all six pass.
3. Press **Run Tests**.

## Sample input

six tests

## Expected output

```text
✓ one cat
✓ two cats
✓ zero cats
✓ three cities
✓ two days
✓ irregular
6 passed, 0 failed
```

## Hints

1. Handle n === 1 first, then the irregular map.
2. A word ending in a consonant + y: /[^aeiou]y$/.
3. word.slice(0, -1) + "ies"

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
