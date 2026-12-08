# exercise-089-b: Compose a character

Type B (complete the implementation) · Lesson 89: Composition versus inheritance

## Objective

Build objects from ability functions.

## Instructions

1. Write `canAttack`, `canHeal` and `createCharacter` above the test lines.
2. Abilities must use the `self` they are given.
3. Press **Run Tests**.

## Sample input

knight and cleric

## Expected output

```text
Knight hits orc for 7
30 Cleric hits bat for 3
undefined
```

## Hints

1. const canHeal = (self) => ({ heal() { self.hp += 10; return self.hp; } });
2. const self = { name, ...stats };
3. for (const a of abilities) Object.assign(self, a(self));

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
