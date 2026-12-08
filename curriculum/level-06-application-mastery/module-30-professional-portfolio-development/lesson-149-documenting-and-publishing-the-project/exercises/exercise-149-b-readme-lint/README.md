# exercise-149-b: Lint a README

Type B (complete the implementation) · Lesson 149: Documenting and publishing the project

## Objective

Check a README for the sections and facts reviewers look for.

## Instructions

1. Write `lintReadme(md)`.
2. Press **Run Tests**.

## Sample input

a short README

## Expected output

```text
["missing section: Testing", "no live demo link", "no screenshot", "secret-looking value"]
```

## Hints

1. Split into lines for the title and demo checks.
2. new RegExp("^## " + name + "\\s*$", "m")
3. /!\[[^\]]*\]\([^)]+\)/ for images.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
