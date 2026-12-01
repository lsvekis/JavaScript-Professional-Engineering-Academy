# exercise-043-b: First tag or none

Type B (complete the implementation) · Lesson 43: Optional chaining

## Objective

Combine optional indexing and a fallback.

## Instructions

1. Return `post.tags[0]` safely, or `"untagged"` when there are no tags.
2. Expected output: `news` then `untagged`.
3. Press **Run Tests**.

## Sample input

two posts

## Expected output

```text
news
untagged
```

## Hints

1. tags may be missing.
2. Use ?.[0].
3. return post.tags?.[0] ?? "untagged";

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
