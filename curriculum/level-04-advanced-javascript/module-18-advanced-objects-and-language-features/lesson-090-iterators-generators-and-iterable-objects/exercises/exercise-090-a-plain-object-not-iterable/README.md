# exercise-090-a: The scores cannot be looped

Type A (explore and modify) · Lesson 90: Iterators, generators and iterable objects

## Objective

Make an object iterable.

## Instructions

1. Predict, then run.
2. Add a `[Symbol.iterator]` generator method to `scores` that yields strings like `ana: 7` for each entry (not including the method itself).
3. Press **Run Tests**.

## Sample input

three scores

## Expected output

```text
ana: 7
bo: 9
cy: 4
```

## Hints

1. Add *[Symbol.iterator]() { ... } to the object.
2. Symbol-keyed methods are not listed by Object.entries.
3. for (const [name, n] of Object.entries(this)) yield name + ": " + n;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
