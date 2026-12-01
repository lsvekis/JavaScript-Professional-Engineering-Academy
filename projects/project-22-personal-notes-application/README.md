# Project 22: Personal Notes Application

Level 3 (Interactive Web Applications) · Browser application · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-22-personal-notes-application/

A two-pane notes app: a searchable list sorted by last edit and an editor that saves as you type, with word counts and localStorage.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Render the notes | Show the sorted list and the selected note. | browser page |
| 2 | Select, create, edit, delete | Make the list and editor interactive. | browser page |
| 3 | Search and save | Search notes and keep them between visits. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-22-personal-notes-application/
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
  screenshots/         captured from the solution by the browser tests
```

## Troubleshooting

- **Typing loses focus after every key.** Only re-render the list while typing; do not rebuild the editor.
- **The newest note is not on top.** Pass now() to updateNote so updated changes, and sort by updated.
- **Deleting leaves the old text in the editor.** Set selectedId to null and call renderEditor().

## Extension challenges

1. Pin notes so they stay at the top.
2. Show 'Saved' with the time of the last change.
3. Export all notes as a .txt download.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
