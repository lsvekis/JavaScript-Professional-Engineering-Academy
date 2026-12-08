# exercise-121-b: Escape for HTML

Type B (complete the implementation) · Lesson 121: Input validation and output encoding

## Objective

Write an HTML escaping function and use it to build safe markup.

## Instructions

1. Write `escapeHtml` and `renderComment`.
2. Escape & first or use a single replace with a lookup table.
3. Press **Run Tests**.

## Sample input

a comment with markup

## Expected output

```text
<li><b>Eve&lt;script&gt;</b>: Click &lt;a href=&quot;x&quot;&gt;here&lt;/a&gt; &amp; win</li>
```

## Hints

1. One regex: /[&<>"']/g with a lookup object.
2. String(value) handles numbers and null.
3. return `<li><b>${escapeHtml(author)}</b>: ${escapeHtml(text)}</li>`;

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
