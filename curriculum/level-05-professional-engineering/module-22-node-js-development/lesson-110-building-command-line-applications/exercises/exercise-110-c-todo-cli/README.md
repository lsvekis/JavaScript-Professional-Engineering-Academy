# exercise-110-c: A task-list CLI

Type C (build independently) · Lesson 110: Building command-line applications

## Objective

Build a tested CLI core with add, list and done commands that saves to a JSON file.

## Instructions

1. Write `async function runCli(args, fs)`.
2. Load tasks with a helper that treats ENOENT as [] and save after every change.
3. Press **Run Tests**.

## Sample input

four commands

## Expected output

```text
0 Added 3: Call Sam
0 Done: Buy milk
0 1. [x] Buy milk | 2. [ ] Pay rent | 3. [ ] Call Sam
1 No task 9
```

## Hints

1. async function load(fs) { try { return JSON.parse(await fs.readFile("tasks.json", "utf8")); } catch (e) { if (e.code === "ENOENT") return []; throw e; } }
2. Validate done with Number.isInteger(n) && n >= 1 && n <= tasks.length.
3. Save with fs.writeFile("tasks.json", JSON.stringify(tasks)).

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
