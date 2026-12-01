# Project 30: Personal Workspace Application

Level 3 (Interactive Web Applications) · Browser application · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-30-personal-workspace-application/

The Level 3 capstone: a personal workspace with notes, tasks and links in accessible tabs, a small store with subscribe, search across everything, persistence, and JSON export and import.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | The store and accessible tabs | Create a store with subscribe and drive keyboard-friendly tabs from it. | browser page |
| 2 | Notes, tasks and links | Add, tick and delete items in every tab with clear errors. | browser page |
| 3 | Search across everything | Search every list and jump to the right tab. | browser page |
| 4 | Persistence, export and import | Save the workspace and back it up as JSON. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-30-personal-workspace-application/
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

- **The page does not update after a change.** Change the state only with store.setState and subscribe render to the store.
- **Arrow keys scroll the page.** Call event.preventDefault() in the tablist keydown listener.
- **Tab moves focus to every tab button.** Only the selected tab has tabindex 0; the others have -1, so Tab goes into the panel.
- **Import works but new items get duplicate ids.** Set nextId to the highest imported id + 1.

## Extension challenges

1. Edit an item in place.
2. Download the export as a file with a Blob and an <a download> link.
3. Add an undo button by keeping the previous states in the store.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
