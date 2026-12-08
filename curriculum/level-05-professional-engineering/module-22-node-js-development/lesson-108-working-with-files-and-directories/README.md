# Lesson 108: Working with files and directories

Level 5 (Professional JavaScript Engineering) · Module 22: Node.js Development · about 55 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-108-working-with-files-and-directories/

## Objective

Read, write, append, list, create, rename and delete files and folders with fs/promises, build portable paths with node:path, and handle file-system errors by code.

## Prerequisites

- Lesson 107: Node.js modules and runtime behavior

## Summary

- Use fs/promises with await and an encoding.
- Build paths with node:path.
- Handle errors by code; ENOENT is common and normal.
- Write atomically and be careful with recursive deletes.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-108-01 | Working with paths | console | `examples/ex-108-01-path-parts.js` |
| ex-108-02 | Handling a missing file | console | `examples/ex-108-02-read-missing.js` |
| ex-108-03 | Organise a downloads folder | console | `examples/ex-108-03-organize.js` |
| ex-108-04 | Write safely with a temporary file | console | `examples/ex-108-04-atomic-write.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-108-a** (type A): Keep the log history · `exercises/exercise-108-a-append-log/`
- **exercise-108-b** (type B): Total size of a folder · `exercises/exercise-108-b-folder-size/`
- **exercise-108-c** (type C): A backup command · `exercises/exercise-108-c-backup-tool/`

## Debugging investigation

`debugging/debug-108-mkdir-missing/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
