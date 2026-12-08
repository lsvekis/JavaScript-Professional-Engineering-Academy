# exercise-116-b: Write the tests

Type B (complete the implementation) · Lesson 116: Unit testing

## Objective

Write unit tests that pin down a function's behaviour, including edge cases.

## Instructions

1. Add the four tests with `t.test(name, fn)` before `t.run()`.
2. Use assert.equal in each.
3. Press **Run Tests**.

## Sample input

four titles

## Expected output

```text
✓ lower-cases and joins words
✓ removes accents
✓ collapses symbols and spaces
✓ empty title gives empty slug
4 passed, 0 failed
```

## Hints

1. t.test("lower-cases and joins words", () => ...);
2. Each test calls slugify once.
3. assert.equal(slugify("Hello World"), "hello-world")

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
