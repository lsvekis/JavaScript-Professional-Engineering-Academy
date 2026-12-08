# exercise-108-b: Total size of a folder

Type B (complete the implementation) · Lesson 108: Working with files and directories

## Objective

Walk a folder tree recursively and add up file sizes.

## Instructions

1. Write `async function folderSize(fs, dir)`.
2. Use readdir with withFileTypes, stat for files and recursion for folders.
3. Press **Run Tests**.

## Sample input

site folder

## Expected output

```text
site: 23 bytes
```

## Hints

1. For each entry, build its path with academy.path.join(dir, entry.name).
2. If entry.isDirectory(), add await folderSize(fs, full).
3. Otherwise add (await fs.stat(full)).size.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
