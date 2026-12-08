# exercise-128-b: Enforce dependency rules

Type B (complete the implementation) · Lesson 128: Designing application architecture

## Objective

Check imports against a list of allowed layer dependencies.

## Instructions

1. Write `violations(modules, rules)`.
2. Press **Run Tests**.

## Sample input

five modules

## Expected output

```text
CartPage (ui) may not import cartRepo (data)
Cart (domain) may not import checkout (application)
```

## Hints

1. Loop over Object.entries(modules), then over each imports array.
2. Look up the imported module's layer.
3. Allowed when same layer or rules[from].includes(toLayer).

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
