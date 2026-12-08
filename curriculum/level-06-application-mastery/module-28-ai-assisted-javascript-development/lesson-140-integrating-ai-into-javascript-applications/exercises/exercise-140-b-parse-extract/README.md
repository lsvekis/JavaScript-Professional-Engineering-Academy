# exercise-140-b: Parse structured output safely

Type B (complete the implementation) · Lesson 140: Integrating AI into JavaScript applications

## Objective

Parse the model's JSON reply and validate its shape before using it.

## Instructions

1. Write `parseExtraction(reply)`.
2. Press **Run Tests**.

## Sample input

three replies

## Expected output

```text
{ok: true, emails: ["ada@example.com"], numbers: [3, 12.5]}
{ok: false, error: "not JSON"}
{ok: false, error: "wrong shape"}
```

## Hints

1. try { data = JSON.parse(reply) } catch { ... }
2. Array.isArray(x) && x.every((v) => typeof v === "string")
3. Check data is an object first.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
