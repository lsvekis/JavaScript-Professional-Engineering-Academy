# exercise-141-b: Check a palette

Type B (complete the implementation) · Lesson 141: Accessibility engineering

## Objective

Write a contrast checker and apply WCAG thresholds.

## Instructions

1. Write `ratio` and `grade`.
2. Press **Run Tests**.

## Sample input

four pairs

## Expected output

```text
#595959 #ffffff normal AAA
#767676 #ffffff normal AA
#949494 #ffffff large AA
#ffffff #2da44e normal fail
```

## Hints

1. Convert each channel: c / 255, then c <= 0.03928 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4.
2. L = 0.2126 R + 0.7152 G + 0.0722 B; ratio = (lighter + 0.05) / (darker + 0.05).
3. For large text the thresholds are 4.5 (AAA) and 3 (AA).

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
