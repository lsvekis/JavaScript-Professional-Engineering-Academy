# exercise-105-b: Validate a package.json

Type B (complete the implementation) · Lesson 105: npm, package.json and project dependencies

## Objective

Check package.json fields before publishing.

## Instructions

1. Write `validatePackage(pkg)`.
2. Handle missing objects safely (`pkg.dependencies ?? {}`).
3. Press **Run Tests**.

## Sample input

two packages

## Expected output

```text
[]
["name must be lowercase with no spaces", "version must be MAJOR.MINOR.PATCH", "missing test script", "eslint belongs in devDependencies"]
```

## Hints

1. /^(@[a-z0-9-._]+\/)?[a-z0-9-._]+$/.test(pkg.name)
2. /^\d+\.\d+\.\d+$/.test(pkg.version)
3. "eslint" in (pkg.dependencies ?? {})

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
