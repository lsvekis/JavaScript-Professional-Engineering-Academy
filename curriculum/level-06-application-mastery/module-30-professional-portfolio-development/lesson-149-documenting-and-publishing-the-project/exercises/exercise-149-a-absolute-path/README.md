# exercise-149-a: The demo that loads nothing

Type A (explore and modify) · Lesson 149: Documenting and publishing the project

## Objective

Fix an absolute asset path for a sub-path deployment.

## Instructions

1. Predict, then run.
2. Change the script path so it resolves inside /shiftmate/.
3. Press **Run Tests**.

## Sample input

a GitHub Pages URL

## Expected output

```text
https://example.github.io/shiftmate/main.js
```

## Hints

1. Relative paths resolve from the page's folder.
2. Remove the leading slash.
3. "./main.js" or "main.js"

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
