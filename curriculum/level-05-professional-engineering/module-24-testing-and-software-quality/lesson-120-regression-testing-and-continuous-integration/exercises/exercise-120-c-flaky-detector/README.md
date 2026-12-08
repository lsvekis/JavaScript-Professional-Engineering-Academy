# exercise-120-c: A flaky test detector

Type C (build independently) · Lesson 120: Regression testing and continuous integration

## Objective

Run each test several times and classify it as passing, failing or flaky.

## Instructions

1. Write `async function detectFlaky(tests, runs)`.
2. A test returning false counts as a failure too.
3. Press **Run Tests**.

## Sample input

three tests, 6 runs

## Expected output

```text
{"stable":"pass","broken":"fail","timing":"flaky (4/6)"}
```

## Hints

1. For each [name, fn] count passes in a loop of runs.
2. try { if (await fn()) passes++; } catch {}
3. passes === runs ? "pass" : passes === 0 ? "fail" : `flaky (${passes}/${runs})`

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
