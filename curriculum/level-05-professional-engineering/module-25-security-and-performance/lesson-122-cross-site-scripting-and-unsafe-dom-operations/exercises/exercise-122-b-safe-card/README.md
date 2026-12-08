# exercise-122-b: A safe profile card

Type B (complete the implementation) · Lesson 122: Cross-site scripting and unsafe DOM operations

## Objective

Build a profile card from untrusted data with safe DOM APIs.

## Instructions

1. Write `renderCard(profile)`.
2. Validate the website with new URL() inside try/catch.
3. Press **Run Tests**.

## Sample input

two profiles

## Expected output

```text
1 0 Ada <b>L</b>
```

## Hints

1. const card = document.createElement("article"); card.className = "card";
2. new URL(website).protocol === "https:"
3. Append the link only when the check passes.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
