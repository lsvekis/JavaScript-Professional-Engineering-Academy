# exercise-097-c: A grayscale filter in a worker

Type C (build independently) · Lesson 97: Web Workers

## Objective

Process canvas pixels on a background thread.

## Instructions

1. Write the worker source and `async function grayscale(ctx)`.
2. Transfer the buffer both ways (`postMessage(buffer, [buffer])`).
3. Print `77,77,77` and `28,28,28`. Press **Run Tests**.

## Sample input

red and blue halves

## Expected output

```text
77,77,77
28,28,28
```

## Hints

1. const image = ctx.getImageData(0, 0, w, h); send image.data.buffer.
2. In the worker: const px = new Uint8ClampedArray(e.data); loop i += 4.
3. Back on the page: new ImageData(new Uint8ClampedArray(buffer), w, h) then ctx.putImageData(image, 0, 0).

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
