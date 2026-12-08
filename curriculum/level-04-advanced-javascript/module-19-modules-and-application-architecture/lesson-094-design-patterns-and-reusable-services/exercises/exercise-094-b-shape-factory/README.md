# exercise-094-b: A shape factory

Type B (complete the implementation) · Lesson 94: Design patterns and reusable services

## Objective

Use a factory with a registry of creators.

## Instructions

1. Write `creators` and `createShape(spec)`.
2. Adding a new shape must only need a new entry in `creators`.
3. Press **Run Tests**.

## Sample input

three specs

## Expected output

```text
circle area 12.57
square area 9
rect area 10
```

## Hints

1. const creators = { circle: (s) => Math.PI * s.r ** 2, ... } can return the raw area.
2. createShape looks up creators[spec.type] and throws when missing.
3. Round with Math.round(x * 100) / 100.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
