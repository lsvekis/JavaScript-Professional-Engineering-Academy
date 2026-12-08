# exercise-086-b: Own and inherited keys

Type B (complete the implementation) · Lesson 86: Prototypes and inheritance

## Objective

Separate own properties from inherited ones.

## Instructions

1. Complete `splitKeys(obj)`.
2. Loop with `for...in`; put keys that are own properties in `own`, the rest in `inherited`.
3. A key that is both own and on the prototype counts once, as own. Press **Run Tests**.

## Sample input

shirt

## Expected output

```text
{own: ["size", "price"], inherited: ["color"]}
```

## Hints

1. for (const key in obj) visits own keys first, then inherited ones.
2. Shadowed keys appear only once.
3. Object.hasOwn(obj, key) ? own.push(key) : inherited.push(key)

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
