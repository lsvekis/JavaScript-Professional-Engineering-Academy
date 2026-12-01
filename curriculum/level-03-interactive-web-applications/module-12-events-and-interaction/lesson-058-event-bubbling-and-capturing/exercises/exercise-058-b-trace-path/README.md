# exercise-058-b: Trace the path

Type B (complete the implementation) · Lesson 58: Event bubbling and capturing

## Objective

Record capture and bubble order.

## Instructions

1. For each element, add a capture listener that pushes `id + ":down"` and a bubble listener that pushes `id + ":up"`.
2. Add the capture listener first.
3. Press **Run Tests**.

## Sample input

click c

## Expected output

```text
a:down b:down c:down c:up b:up a:up
```

## Hints

1. Pass { capture: true } as the third argument for the capture listener.
2. On the target itself, listeners run in the order they were added.
3. el.addEventListener("click", () => path.push(id + ":down"), { capture: true });

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
