# exercise-119-c: Test a subscription service

Type C (build independently) · Lesson 119: Mocking and test fixtures

## Objective

Design a service with injected dependencies and test it with doubles and a fixed clock.

## Instructions

1. Write `createSubscriptions(deps)`.
2. Write the test with three subscriptions: one due yesterday, one due today, one due tomorrow.
3. Press **Run Tests**.

## Sample input

three subscriptions

## Expected output

```text
✓ renews only due subscriptions
1 passed, 0 failed
```

## Hints

1. const today = now().toISOString().slice(0, 10); compare strings: renewsOn <= today.
2. A fake store: { listActive: async () => subs, extend: fn(async () => {}) }.
3. Check mailer.send.calls and store.extend.callCount.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
