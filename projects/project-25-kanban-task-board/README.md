# Project 25: Kanban Task Board

Level 3 (Interactive Web Applications) · Browser application · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-25-kanban-task-board/

A three-column Kanban board rendered from state: add cards, move them with keyboard-friendly buttons, respect a work-in-progress limit and save the board.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Render the board | Draw three columns and their cards from state. | browser page |
| 2 | Add, move, delete | Change the board through buttons and announce every result. | browser page |
| 3 | Save the board | Keep the board between visits. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-25-kanban-task-board/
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

- **Moving a card duplicates it.** Remove it from the old column and add it to the new one in the same new board object.
- **Keyboard focus disappears after a move.** render() rebuilds the buttons; the live region tells screen-reader users what happened. An extension moves focus to the moved card.
- **The WIP limit lets a fourth card in.** Check the target column's length before moving.

## Extension challenges

1. Move focus to the moved card's button after render.
2. Add drag and drop as well as the buttons.
3. Let the user change the WIP limit.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
