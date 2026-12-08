# exercise-104-c: A three-way merge

Type C (build independently) · Lesson 104: GitHub repositories and collaboration

## Objective

Merge two versions of a config file with a common ancestor.

## Instructions

1. Write `merge(base, ours, theirs)`.
2. Visit keys in the order they first appear in base, then ours, then theirs.
3. Press **Run Tests**.

## Sample input

three versions

## Expected output

```text
{result: {theme: "dark", pageSize: 50, lang: "en", beta: true}, conflicts: ["lang"]}
```

## Hints

1. const keys = [...new Set([...Object.keys(base), ...Object.keys(ours), ...Object.keys(theirs)])];
2. if (o === t) take o; else if (o === b) take t; else if (t === b) take o; else conflict.
3. Missing keys are undefined, so the same rules handle added keys.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
