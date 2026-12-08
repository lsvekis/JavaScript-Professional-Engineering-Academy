# exercise-137-a: Only the first placeholder

Type A (explore and modify) · Lesson 137: Creating precise development prompts

## Objective

Spot why a template still contains a placeholder after filling.

## Instructions

1. Predict, then run.
2. Replace every {name}.
3. Press **Run Tests**.

## Sample input

a template

## Expected output

```text
Write sum(list). Test sum(list) with 3 cases.
```

## Hints

1. Which method replaces all matches of a string?
2. replaceAll
3. template.replaceAll("{name}", "sum(list)")

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
