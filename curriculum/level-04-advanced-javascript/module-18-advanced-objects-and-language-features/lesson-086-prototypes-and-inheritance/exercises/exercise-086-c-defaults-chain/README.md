# exercise-086-c: Layered settings

Type C (build independently) · Lesson 86: Prototypes and inheritance

## Objective

Use a prototype chain for layered defaults.

## Instructions

1. Create the three layers with `Object.create`.
2. Write `describe(settings)` that finds, for each key of appDefaults, the layer that owns it by walking `Object.getPrototypeOf`.
3. Print `describe(userSettings)`. Press **Run Tests**.

## Sample input

three layers

## Expected output

```text
theme=light (app), fontSize=18 (user), language=fr (team)
```

## Hints

1. Keep a list of [object, label] pairs, or a Map from layer to label.
2. Start at settings and move up with Object.getPrototypeOf until Object.hasOwn is true.
3. Join the parts with ", ".

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
