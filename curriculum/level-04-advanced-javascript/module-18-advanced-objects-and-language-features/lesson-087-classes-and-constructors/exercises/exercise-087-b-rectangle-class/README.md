# exercise-087-b: A Rectangle class

Type B (complete the implementation) · Lesson 87: Classes and constructors

## Objective

Write a class with a getter and a static method.

## Instructions

1. Define `Rectangle` above the test lines.
2. Use `get area()` (a getter, not a method) and `static square(side)`.
3. Press **Run Tests**.

## Sample input

3x4

## Expected output

```text
3x4 12
6x8 48
5x5 25
```

## Hints

1. class Rectangle { constructor(width, height) { ... } }
2. get area() { return this.width * this.height; }
3. static square(side) { return new Rectangle(side, side); }

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
