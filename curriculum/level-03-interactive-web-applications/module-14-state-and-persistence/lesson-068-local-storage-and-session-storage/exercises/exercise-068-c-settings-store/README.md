# exercise-068-c: A settings helper

Type C (build independently) · Lesson 68: Local storage and session storage

## Objective

Wrap storage with defaults, conversion and safety.

## Instructions

1. Write `createSettings(prefix, defaults)` as described in the starter.
2. Create `const s = createSettings("app:", { volume: 5, muted: false, lang: "en" })`, set volume to 8 and muted to true, then log `s.get("volume") + 1`, `s.get("muted")` and `s.get("lang")`.
3. Press **Run Tests**.

## Sample input

volume 8, muted true

## Expected output

```text
9 true en
```

## Hints

1. const raw = localStorage.getItem(prefix + name); if (raw === null) return defaults[name];
2. typeof defaults[name] tells you how to convert.
3. For booleans: raw === "true"

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
