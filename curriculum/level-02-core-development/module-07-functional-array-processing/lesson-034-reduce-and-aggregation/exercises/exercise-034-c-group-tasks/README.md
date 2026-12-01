# exercise-034-c: Group tasks by owner

Type C (build independently) · Lesson 34: reduce and aggregation

## Objective

Reduce to an object of arrays.

## Instructions

1. Write `groupBy(list, key)` with reduce, returning an object whose properties are arrays of titles: `{ Ada: ["Design", "Test"], ... }`.
2. Print `Ada: Design, Test`, `Linus: Build`, `Grace: Ship`.
3. Press **Run Tests**.

## Sample input

four tasks

## Expected output

```text
Ada: Design, Test
Linus: Build
Grace: Ship
```

## Hints

1. The initial value is {}.
2. Create the array the first time a key appears.
3. (acc[t[key]] ||= []).push(t.title); return acc;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
