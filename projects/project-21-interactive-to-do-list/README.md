# Project 21: Interactive To-Do List

Level 3 (Interactive Web Applications) · Browser application · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-21-interactive-to-do-list/

A to-do list rendered from state: add, complete and delete tasks with event delegation, filter them, and keep them in localStorage.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | State and rendering | Write the state functions and draw the list from state. | browser page |
| 2 | Events | Add, tick and delete tasks with a form and delegated listeners. | browser page |
| 3 | Filters and storage | Filter the list and keep it between visits. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-21-interactive-to-do-list/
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

- **Clicking a new task's checkbox does nothing.** Listeners added to each <li> are lost when render() rebuilds the list. Listen once on the <ul> and use event.target.
- **The page reloads when I press Add.** Call event.preventDefault() in the submit listener.
- **A task with < in it breaks the page.** Set textContent, not innerHTML.

## Extension challenges

1. Double-click a task to edit its text.
2. Add a Clear completed button.
3. Show the number of tasks per filter on the buttons.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
