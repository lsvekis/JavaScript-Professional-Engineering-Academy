# Project 42: File Organization Utility

Level 5 (Professional JavaScript Engineering) · node · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-42-file-organization-utility/

A Node.js utility that tidies a folder: plan shows where every file would go, apply moves them into images, documents, audio and archives folders without overwriting anything, and undo puts them back from a log.

> Runs in Node.js 18 or later: `node cli.js plan ./Downloads`. Try it on a copy of a folder first.

## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Plan the moves | Decide where each file belongs without touching the disk. | browser page |
| 2 | Move files safely | Read a folder and move files without ever overwriting. | browser page |
| 3 | Commands and undo | Wire plan, apply and undo, with a log file. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-42-file-organization-utility/
  README.md            this file
  requirements.md      problem, user stories, requirements, acceptance criteria
  architecture.md      layers, files and data flow
  prompts.md           AI development prompts
  project.json         canonical metadata (the website is built from it)
  starter/             where you begin
  checkpoints/         stage-NN-*/starter, complete, tests.json
  solution/            the finished application
  tests/               Node.js unit tests (node --test)
  sample-data/         fictional data used by the project
```

## Troubleshooting

- **A file vanished.** Never rename onto an existing path: stat the target first and skip it.
- **rename fails with ENOENT.** Create the target folder first with mkdir(..., { recursive: true }).
- **undo puts files in the wrong order.** Undo in reverse order of the moves.

## Extension challenges

1. Add a --by-date option that sorts into YYYY-MM folders using stat().mtime.
2. Read extra categories from organize.config.json.
3. Rename clashing files to name (2).ext instead of skipping.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
