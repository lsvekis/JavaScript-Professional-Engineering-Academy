# exercise-150-c: A portfolio summary generator

Type C (build independently) · Lesson 150: Presenting and extending the finished application

## Objective

Produce the summary card for a finished project from its data, with checks a reviewer would make.

## Instructions

1. Write `portfolioCard(p)`.
2. Press **Run Tests**.

## Sample input

one project

## Expected output

```text
ClassBook: Book fitness classes from your phone
Demo: https://example.github.io/classbook/ | Code: https://github.com/example/classbook
Built with: JavaScript · Node test runner · GitHub Actions
Quality: 64 tests · accessibility 96/100 · 48 KB JavaScript
Stories:
- Double bookings on slow Wi-Fi: fixed with a pending state and a unique constraint
Warnings: none
```

## Hints

1. Build an array of lines and push stories with map.
2. Collect warnings in a separate array in the listed order.
3. warnings.join(", ") || "none".

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
