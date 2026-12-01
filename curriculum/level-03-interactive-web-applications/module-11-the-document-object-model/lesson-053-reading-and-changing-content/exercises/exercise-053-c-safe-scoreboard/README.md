# exercise-053-c: Safe scoreboard

Type C (build independently) · Lesson 53: Reading and changing content

## Objective

Write untrusted text safely.

## Instructions

1. `renderScore(el, name, score)` sets el's text to `"NAME: SCORE pts"` and returns el.
2. The name may contain HTML typed by a visitor: it must appear as plain text and never create elements.
3. Create two li elements inside `#board` with `document.createElement("li")` and `append`, render `("Ada", 90)` and `("<b>Eve</b>", 75)`, and print each li's textContent.
4. Press **Run Tests**.

## Sample input

two players

## Expected output

```text
Ada: 90 pts
<b>Eve</b>: 75 pts
```

## Hints

1. Use textContent, not innerHTML.
2. Return the element so calls can be chained.
3. const li = document.createElement("li"); board.append(li); renderScore(li, name, score);

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
