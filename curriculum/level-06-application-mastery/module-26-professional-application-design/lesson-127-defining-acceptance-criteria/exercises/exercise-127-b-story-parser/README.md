# exercise-127-b: Parse user stories

Type B (complete the implementation) · Lesson 127: Defining acceptance criteria

## Objective

Turn story text into objects and report missing parts.

## Instructions

1. Write `parseStory(text)` with one regular expression.
2. Press **Run Tests**.

## Sample input

three lines

## Expected output

```text
{"who":"member","what":"to rate a class","why":"instructors get feedback"}
{"who":"owner","what":"a weekly summary","why":null}
null
```

## Hints

1. /^As an? (.+?), I want (.+?)(?:, so that (.+?))?\.?$/i
2. m[3] ?? null for the why.
3. Return null when match fails.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
