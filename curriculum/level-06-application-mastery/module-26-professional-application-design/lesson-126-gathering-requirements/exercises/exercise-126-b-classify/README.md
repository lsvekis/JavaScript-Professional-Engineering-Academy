# exercise-126-b: Classify requirements

Type B (complete the implementation) · Lesson 126: Gathering requirements

## Objective

Sort requirements into functional and non-functional by their wording.

## Instructions

1. Write `classify(text)`.
2. Press **Run Tests**.

## Sample input

five requirements

## Expected output

```text
functional      A member can cancel a booking
non-functional  Pages meet WCAG 2.2 AA
non-functional  The API is available 99.9% of the month
functional      Staff can print the day's class list
non-functional  Search responds within 300 ms
```

## Hints

1. Build one regular expression with alternatives.
2. Use the i flag.
3. /seconds|\bms\b|available|uptime|accessible|wcag|encrypted|concurrent|per cent|%/i

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
