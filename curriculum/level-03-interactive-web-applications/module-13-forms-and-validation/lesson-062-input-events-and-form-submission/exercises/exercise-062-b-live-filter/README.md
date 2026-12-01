# exercise-062-b: Live filter

Type B (complete the implementation) · Lesson 62: Input events and form submission

## Objective

React to every keystroke with input.

## Instructions

1. Add an `input` listener to `#filter`.
2. Hide (with `hidden`) each li whose text does not include the filter text, ignoring case. Show the others.
3. Press **Run Tests**.

## Sample input

ap

## Expected output

```text
Apple, Apricot
```

## Hints

1. const q = filter.value.toLowerCase();
2. li.hidden = !li.textContent.toLowerCase().includes(q);
3. Loop over items inside the listener.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
