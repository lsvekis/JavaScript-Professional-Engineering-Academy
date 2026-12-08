# exercise-107-b: Resolve an import

Type B (complete the implementation) · Lesson 107: Node.js modules and runtime behavior

## Objective

Classify import specifiers the way Node's resolver does.

## Instructions

1. Write `kind(specifier)`.
2. Press **Run Tests**.

## Sample input

six specifiers

## Expected output

```text
node:fs       builtin
./util.js     relative
../lib/db.js  relative
/srv/app.js   absolute
express       package
@acme/ui      package
```

## Hints

1. Check the prefixes in order.
2. startsWith("./") || startsWith("../") is relative.
3. if (s.startsWith("node:")) return "builtin";

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
