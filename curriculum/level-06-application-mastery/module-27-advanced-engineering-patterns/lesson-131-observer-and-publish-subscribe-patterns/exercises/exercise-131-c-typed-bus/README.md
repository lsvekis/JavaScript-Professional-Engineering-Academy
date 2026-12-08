# exercise-131-c: A documented event bus

Type C (build independently) · Lesson 131: Observer and publish-subscribe patterns

## Objective

Build a bus that only accepts known event names, checks payloads and isolates listener errors.

## Instructions

1. Write `createBus(schema)`.
2. Press **Run Tests**.

## Sample input

two event types

## Expected output

```text
email Ada
{delivered: 1, failed: 1}
booking:created needs cls
Unknown event: booking:moved
```

## Hints

1. Check `name in schema` (or Object.hasOwn) in both on and emit.
2. schema[name].find((k) => !(k in payload)) gives the first missing key.
3. Wrap each listener call in try/catch and count.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
