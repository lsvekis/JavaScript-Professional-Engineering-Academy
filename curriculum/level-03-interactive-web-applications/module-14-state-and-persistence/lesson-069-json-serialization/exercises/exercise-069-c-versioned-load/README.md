# exercise-069-c: Load with validation

Type C (build independently) · Lesson 69: JSON serialization

## Objective

Parse safely and check the shape.

## Instructions

1. Write `loadSettings()` as described in the starter, using try/catch around `JSON.parse`.
2. Test it with three stored values: `not json`, `{"version":1,"theme":"dark"}` and `{"version":2,"theme":"dark"}`, logging the theme each time.
3. Press **Run Tests**.

## Sample input

three stored values

## Expected output

```text
light
light
dark
```

## Hints

1. let data; try { data = JSON.parse(text); } catch { return defaults; }
2. data && typeof data === "object"
3. data.version === 2 && typeof data.theme === "string"

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
