# Lesson 98: File and Blob APIs

Level 4 (Advanced JavaScript) · Module 20: Advanced Browser Capabilities · about 50 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-098-file-and-blob-apis/

## Objective

Work with File and Blob objects: read files from inputs, check type and size, read text and bytes, slice large files, and create downloads with object URLs.

## Prerequisites

- Lesson 79: Async and await
- Lesson 62: Input events and form submission

## Summary

- Files are Blobs with names, read with text() and arrayBuffer().
- Read input.files in a change handler.
- Validate size and content before trusting a file.
- Create downloads with Blob, object URLs and the download attribute.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-098-01 | Reading a chosen file | browser page | `examples/ex-098-01-input-change.js`, `examples/ex-098-01-input-change.html` |
| ex-098-02 | Checking files before reading | browser page | `examples/ex-098-02-validate.js`, `examples/ex-098-02-validate.html` |
| ex-098-03 | Bytes and slices | browser page | `examples/ex-098-03-bytes-slice.js`, `examples/ex-098-03-bytes-slice.html` |
| ex-098-04 | Creating a download | browser page | `examples/ex-098-04-download.js`, `examples/ex-098-04-download.html` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-098-a** (type A): The file name is a fake path · `exercises/exercise-098-a-input-value-path/`
- **exercise-098-b** (type B): Parse a CSV file · `exercises/exercise-098-b-csv-to-objects/`
- **exercise-098-c** (type C): Clean a file and offer a download · `exercises/exercise-098-c-clean-and-download/`

## Debugging investigation

`debugging/debug-098-missing-await-text/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
