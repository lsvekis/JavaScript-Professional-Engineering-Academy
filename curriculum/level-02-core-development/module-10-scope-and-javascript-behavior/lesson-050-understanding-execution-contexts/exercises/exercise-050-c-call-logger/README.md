# exercise-050-c: Call logger

Type C (build independently) · Lesson 50: Understanding execution contexts

## Objective

Wrap functions to show nesting depth like a call stack.

## Instructions

1. Create `const log = []` and `traced(name, fn)`, which returns a new function that pushes `"  ".repeat(depth) + "> " + name` before calling fn and `"  ".repeat(depth) + "< " + name` after it, increasing depth during the call.
2. The wrapper returns fn's result and passes all arguments through.
3. Wrap `const double = traced("double", (n) => n * 2)` and `const quad = traced("quad", (n) => double(double(n)))`, print `quad(3)` and then `log.join("|")`.
4. Press **Run Tests**.

## Sample input

quad(3)

## Expected output

```text
12
> quad|  > double|  < double|  > double|  < double|< quad
```

## Hints

1. Keep let depth = 0 next to log.
2. Push the enter line, depth++, call, depth--, push the leave line.
3. Use ...args to pass arguments through.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
