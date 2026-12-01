# exercise-057-c: Confirm external links

Type C (build independently) · Lesson 57: Event objects

## Objective

Cancel a default action conditionally.

## Instructions

1. Write `guard(link)`, which adds a click listener to the link.
2. If the link has a `data-external` attribute, call `preventDefault()` and log `Blocked: ` followed by its href attribute.
3. Guard both links, click each from code with a cancelable MouseEvent, then press **Run Tests**.

## Sample input

click Home, click Example

## Expected output

```text
Blocked: https://example.com
```

## Hints

1. link.hasAttribute("data-external")
2. Create events with new MouseEvent("click", { cancelable: true }).
3. Only call preventDefault inside the if.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
