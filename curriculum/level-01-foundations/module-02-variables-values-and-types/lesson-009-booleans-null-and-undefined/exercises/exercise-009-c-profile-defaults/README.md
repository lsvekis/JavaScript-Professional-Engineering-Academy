# exercise-009-c: Profile defaults

Type C (build independently) · Lesson 9: Booleans, null and undefined

## Objective

Use ?? to supply defaults without losing valid zero values.

## Instructions

1. Create `theme` (default "light"), `fontSize` (default 16) and `language` (default "en") from the saved values using `??`.
2. Print `light 0 en`.
3. Press **Run Tests**.

## Sample input

savedTheme null, savedFontSize 0, savedLanguage undefined

## Expected output

```text
light 0 en
```

## Hints

1. ?? keeps the left value unless it is null or undefined.
2. || would wrongly replace 0 with 16.
3. const fontSize = savedFontSize ?? 16;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
