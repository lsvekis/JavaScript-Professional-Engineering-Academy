# exercise-127-c: A tiny scenario runner

Type C (build independently) · Lesson 127: Defining acceptance criteria

## Objective

Run Given/When/Then text against step definitions, like Cucumber.

## Instructions

1. Write `runScenario(text, steps)`.
2. Strip the first word (Given/When/Then/And) before matching.
3. Press **Run Tests**.

## Sample input

four steps, the last fails

## Expected output

```text
✓ Given a cart with 2 items costing 50
✓ When I apply the code "SAVE10"
✓ Then the total is 40
✗ And the total is 45 -> Expected 40 to equal 45
```

## Hints

1. const world = {};
2. const body = line.replace(/^(Given|When|Then|And)\s+/, "");
3. const m = body.match(step.re); step.fn(world, ...m.slice(1));

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
