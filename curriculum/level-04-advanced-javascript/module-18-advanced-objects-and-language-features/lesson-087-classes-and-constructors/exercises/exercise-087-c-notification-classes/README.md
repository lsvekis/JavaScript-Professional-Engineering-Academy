# exercise-087-c: Notification types

Type C (build independently) · Lesson 87: Classes and constructors

## Objective

Use extends, super and overriding.

## Instructions

1. Write the three classes; subclasses must call `super(...)` in their constructors.
2. Give each class a `level` getter or field used by `format()` so the subclasses do not repeat the formatting.
3. `Alert.format()` must call `super.format()`. Press **Run Tests**.

## Sample input

three notifications

## Expected output

```text
[info] Saved
[warning] Low disk
[warning] Server down (code 503)
```

## Hints

1. Put format() once in Notification using this.level.
2. get level() { return "info"; } in Notification and "warning" in Warning.
3. Alert: format() { return super.format() + " (code " + this.code + ")"; }

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
