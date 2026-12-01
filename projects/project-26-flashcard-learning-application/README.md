# Project 26: Flashcard Learning Application

Level 3 (Interactive Web Applications) · Browser application · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-26-flashcard-learning-application/

A flashcard trainer that uses Leitner boxes: cards you know move to a higher box, cards you miss go back to box 1, and the weakest cards come first. Works fully from the keyboard.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Show and flip a card | Pick the study order and show one card that flips. | browser page |
| 2 | Answers, boxes and the keyboard | Record answers, move cards between boxes and add keyboard shortcuts. | browser page |
| 3 | Add cards and save progress | Add your own cards and keep every box between visits. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-26-flashcard-learning-application/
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

- **Pressing N while typing a card marks an answer.** Return early from the keydown listener when event.target is inside an input.
- **The same card keeps coming back.** Increase index after each answer; the order is fixed at the start of a session.
- **A card shows undefined.** order holds ids. Find the card with cards.find((c) => c.id === order[index]).

## Extension challenges

1. Add a fourth box and only show box 3 cards every other session.
2. Shuffle cards that share a box.
3. Edit or delete a card.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
