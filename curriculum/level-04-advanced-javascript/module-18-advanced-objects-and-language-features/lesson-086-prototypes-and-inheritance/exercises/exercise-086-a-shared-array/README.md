# exercise-086-a: Every player shares one inventory

Type A (explore and modify) · Lesson 86: Prototypes and inheritance

## Objective

Keep per-object data off the prototype.

## Instructions

1. Predict, then run.
2. Give every player its own `items` array so the inventories are separate.
3. Press **Run Tests**.

## Sample input

two players

## Expected output

```text
Ana: sword
Bo: map
```

## Hints

1. Where does this.items live?
2. On playerProto, which every player shares.
3. Set p.items = [] inside makePlayer.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
