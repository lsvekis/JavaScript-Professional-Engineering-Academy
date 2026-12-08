# exercise-132-c: A validator factory

Type C (build independently) · Lesson 132: Strategy and factory patterns

## Objective

Build validators from a configuration array with a factory and a registry of rule strategies.

## Instructions

1. Fill in `rules` and write `createValidator(config)`.
2. Build the rule functions when createValidator runs, so unknown rules fail early.
3. Press **Run Tests**.

## Sample input

two objects

## Expected output

```text
["name must be at least 2 characters", "email must be an email address"]
[]
Unknown rule: between
```

## Hints

1. Loop Object.entries(config), then Object.entries of each field's rules.
2. checks.push({ field, check: rules[name](option) }).
3. validate maps checks to messages and filters out null.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
