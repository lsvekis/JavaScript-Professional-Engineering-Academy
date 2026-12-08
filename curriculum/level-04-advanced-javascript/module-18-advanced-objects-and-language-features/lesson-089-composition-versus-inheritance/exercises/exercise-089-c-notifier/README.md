# exercise-089-c: A notifier with swappable channels

Type C (build independently) · Lesson 89: Composition versus inheritance

## Objective

Use delegation to swap behaviour.

## Instructions

1. Write the two channel objects and the `Notifier` class.
2. The Notifier must not know about email or SMS: it only calls `send` on each channel.
3. Press **Run Tests**.

## Sample input

two messages

## Expected output

```text
["email: Your order shipped"]
["email: Your order is out for delivery today", "sms: Your order is out fo"]
```

## Hints

1. const smsChannel = { send: (m) => "sms: " + m.slice(0, 20) };
2. Store channels in a private array copy.
3. notify(message) { return this.#channels.map((c) => c.send(message)); }

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
