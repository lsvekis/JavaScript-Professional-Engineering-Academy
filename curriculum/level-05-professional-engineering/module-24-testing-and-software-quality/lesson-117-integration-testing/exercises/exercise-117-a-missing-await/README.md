# exercise-117-a: The test that passes too easily

Type A (explore and modify) · Lesson 117: Integration testing

## Objective

Await asynchronous work so the assertion actually runs before the test ends.

## Instructions

1. Predict, then run.
2. Make the test async and await the request so the failure is reported.
3. Then the runner should report the failure: that is the correct result for a broken server.
4. Press **Run Tests**.

## Sample input

a server that returns 500

## Expected output

```text
✗ health check returns 200 -> Expected 500 to equal 200
0 passed, 1 failed
```

## Hints

1. When does the .then callback run compared with the end of the test?
2. Return or await the promise.
3. t.test("...", async () => { const r = await server.request("GET", "/health"); assert.equal(r.status, 200); });

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
