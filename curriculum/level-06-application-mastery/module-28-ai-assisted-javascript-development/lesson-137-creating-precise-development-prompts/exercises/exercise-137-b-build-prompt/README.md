# exercise-137-b: Build a precise prompt

Type B (complete the implementation) · Lesson 137: Creating precise development prompts

## Objective

Assemble a development prompt from structured parts and reject incomplete ones.

## Instructions

1. Write `buildPrompt`.
2. Press **Run Tests**.

## Sample input

a structured request

## Expected output

```text
Goal: Write parsePrice(text)
Context: Prices come from a CSV export like '£1,234.50'
Constraints: no libraries; return a number of pence
Examples:
- '£1,234.50' -> 123450
- '' -> null
Output: only the function
Missing context
```

## Hints

1. Check the required fields in a loop first.
2. Push lines into an array and join with \n.
3. examples.map(([i, o]) => "- " + i + " -> " + o)

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
