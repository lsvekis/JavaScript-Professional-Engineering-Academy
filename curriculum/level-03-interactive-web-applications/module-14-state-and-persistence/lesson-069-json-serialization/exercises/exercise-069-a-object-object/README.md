# exercise-069-a: "[object Object]" in storage

Type A (explore and modify) · Lesson 69: JSON serialization

## Objective

Serialize before saving.

## Instructions

1. Predict, then run.
2. Save the profile as JSON so it can be loaded back.
3. Press **Run Tests**.

## Sample input

the profile object

## Expected output

```text
{"name":"Ada","langs":["js","py"]}
```

## Hints

1. Storage only keeps strings.
2. Convert with JSON.stringify first.
3. localStorage.setItem("profile", JSON.stringify(profile));

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
