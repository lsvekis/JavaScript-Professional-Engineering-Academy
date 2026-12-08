# exercise-105-c: Run scripts like npm

Type C (build independently) · Lesson 105: npm, package.json and project dependencies

## Objective

Expand script references and pre/post hooks.

## Instructions

1. Write `runScript(scripts, name)` recursively.
2. Treat `npm test` and `npm start` as `npm run test` and `npm run start`.
3. Press **Run Tests**.

## Sample input

check

## Expected output

```text
["eslint .", "node --test", "vite build"]
```

## Hints

1. Split each command on " && ".
2. Match /^npm (?:run )?(\w[\w:-]*)$/ to find references.
3. Collect pre, main and post in a helper that returns an array, and flatten.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
