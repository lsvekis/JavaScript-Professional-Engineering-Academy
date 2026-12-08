# exercise-128-c: Find dependency cycles

Type C (build independently) · Lesson 128: Designing application architecture

## Objective

Detect circular imports, which make modules hard to change and test.

## Instructions

1. Write `findCycle(graph)` with depth-first search and a stack of the current path.
2. Press **Run Tests**.

## Sample input

a graph with a cycle

## Expected output

```text
orders -> billing -> customers -> orders
null
```

## Hints

1. Keep `path` (current chain) and `done` (fully explored) sets.
2. If you reach a module already in path, slice the path from its first position.
3. Return the cycle joined with " -> " plus the repeated module.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
