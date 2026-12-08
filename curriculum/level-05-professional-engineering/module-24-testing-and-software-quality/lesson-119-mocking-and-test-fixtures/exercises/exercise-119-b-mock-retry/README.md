# exercise-119-b: Test a retry with a mock

Type B (complete the implementation) · Lesson 119: Mocking and test fixtures

## Objective

Use mock functions to test that a call is retried until it succeeds.

## Instructions

1. Write the two tests with academy.fn mocks.
2. Use assert.rejects for the failure case.
3. Press **Run Tests**.

## Sample input

two mocks

## Expected output

```text
✓ retries until success
✓ gives up after 3 attempts
2 passed, 0 failed
```

## Hints

1. const task = fn(async () => { ... });
2. assert.equal(await withRetry(task), "ok"); assert.equal(task.callCount, 3);
3. await assert.rejects(withRetry(task), /down/);

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
