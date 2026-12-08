# exercise-136-b: Redact before you paste

Type B (complete the implementation) · Lesson 136: Using AI as a coding partner

## Objective

Remove secrets and personal data from text before sending it to an assistant.

## Instructions

1. Write `redact(text)` with regular expressions and the g flag.
2. Press **Run Tests**.

## Sample input

a log line

## Expected output

```text
User [email] paid with [card] using [key]; retry for [email] failed
```

## Hints

1. Chain three .replace calls.
2. Emails: /[\w.+-]+@[\w-]+\.[\w.]+/g
3. Keys: /\b(sk|key)_[A-Za-z0-9]{8,}/g; cards: /\b\d{13,16}\b/g

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
