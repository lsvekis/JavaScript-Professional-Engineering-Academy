# exercise-029-b: Numbered list

Type B (complete the implementation) · Lesson 29: Iterating over collections

## Objective

Use entries() for index and value.

## Instructions

1. Loop with `for (const [i, name] of guests.entries())`.
2. Print each guest with a number starting at 1.
3. Press **Run Tests**.

## Sample input

three guests

## Expected output

```text
1. Ada
2. Grace
3. Linus
```

## Hints

1. entries() gives [index, value].
2. The index starts at 0, so add 1.
3. console.log(`${i + 1}. ${name}`);

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
