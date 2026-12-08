# exercise-097-b: Wrap a worker in a promise

Type B (complete the implementation) · Lesson 97: Web Workers

## Objective

Turn a message round trip into an awaitable function.

## Instructions

1. Create the worker once, outside `countWords`.
2. `countWords(text)` posts the text and resolves with `event.data` from the next message (use `{ once: true }`).
3. Press **Run Tests**.

## Sample input

The cat and the hat. The end!

## Expected output

```text
3 1 5
```

## Hints

1. const worker = new Worker(URL.createObjectURL(new Blob([source], { type: "text/javascript" })));
2. return new Promise((resolve) => { worker.addEventListener("message", (e) => resolve(e.data), { once: true }); worker.postMessage(text); });
3. Await countWords as in the test line.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
