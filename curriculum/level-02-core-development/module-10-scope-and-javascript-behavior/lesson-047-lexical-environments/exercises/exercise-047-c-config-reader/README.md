# exercise-047-c: Configuration reader

Type C (build independently) · Lesson 47: Lexical environments

## Objective

Nest helper functions so they share outer variables safely.

## Instructions

1. `createReader(config)` returns an object with `get(key)` and `describe()`.
2. `get(key)` returns `config[key]`, or throws an Error `"Unknown setting: KEY"` for missing keys. `describe()` returns the keys joined with ", ".
3. Both methods should read `config` from the outer function's scope (no globals).
4. Print `createReader({ theme: "dark", lang: "en" }).describe()` and `createReader({ lang: "fr" }).get("lang")`.
5. Press **Run Tests**.

## Sample input

two configs

## Expected output

```text
theme, lang
fr
```

## Hints

1. Define the methods inside createReader.
2. They can read config through the scope chain.
3. if (!(key in config)) throw new Error(`Unknown setting: ${key}`);

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
