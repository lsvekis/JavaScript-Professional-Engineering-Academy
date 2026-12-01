# exercise-017-c: PIN attempts with a guard

Type C (build independently) · Lesson 17: While and do-while loops

## Objective

Combine a sentinel condition with a maximum attempt guard.

## Instructions

1. Loop through `typed` with a counter `attempts` until the PIN is correct or `MAX_ATTEMPTS` is reached.
2. Set `unlocked` to true when the correct PIN is found.
3. Print `Unlocked after 3 attempts`.
4. Press **Run Tests**.

## Sample input

three attempts

## Expected output

```text
Unlocked after 3 attempts
```

## Hints

1. Two conditions: not unlocked AND attempts below the maximum.
2. Inside the loop compare typed[attempts] with correctPin, then add 1 to attempts.
3. while (!unlocked && attempts < MAX_ATTEMPTS) { unlocked = typed[attempts] === correctPin; attempts++; }

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
