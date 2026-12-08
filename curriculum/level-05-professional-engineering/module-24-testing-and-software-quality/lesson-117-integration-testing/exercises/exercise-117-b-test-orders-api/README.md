# exercise-117-b: Integration tests for an orders API

Type B (complete the implementation) · Lesson 117: Integration testing

## Objective

Write integration tests that call an API and check status and body.

## Instructions

1. Write the three tests as async functions.
2. Check status codes and bodies with assert.
3. Press **Run Tests**.

## Sample input

orders API

## Expected output

```text
✓ creates an order
✓ rejects a zero quantity
✓ lists created orders
3 passed, 0 failed
```

## Hints

1. const app = buildApp(); inside each test.
2. const r = await app.request("POST", "/orders", { body: { item: "pen", qty: 2 } });
3. assert.deepEqual(r.json(), { id: 1, item: "pen", qty: 2 })

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
