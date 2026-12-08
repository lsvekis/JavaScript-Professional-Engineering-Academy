# exercise-149-c: A pre-publish checklist

Type C (build independently) · Lesson 149: Documenting and publishing the project

## Objective

Combine repository checks into a publish decision.

## Instructions

1. Write `prepublish(repo)`.
2. Press **Run Tests**.

## Sample input

one repository

## Expected output

```text
false
✓ README present
✗ licence present: no LICENSE file
✓ .env not published
✗ example config present: add .env.example
✗ no secrets in files: src/pay.js
✗ demo URL uses https: http://example.github.io/app/
✓ tests passing
```

## Hints

1. Write a small check(name, ok, detail) helper that pushes the right string.
2. Non-ignored files: Object.keys(files).filter((p) => !gitignore.includes(p)).
3. ready = items.every((i) => i.startsWith("✓")).

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
