# Project 8: Interactive Quiz Game

Level 1 (JavaScript Foundations) · Browser application · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-08-interactive-quiz-game/

A five-question JavaScript quiz with streak bonuses, progress, a final percentage and a message, built from tested rule functions.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Answers and points | Check answers and score them with a streak bonus. | browser page |
| 2 | Progress | Show progress, track the best streak and move through the questions. | browser page |
| 3 | Results | Score the whole quiz and give a message. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-08-interactive-quiz-game/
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

- **The score jumps by 20 on the first answer.** The bonus uses the streak before the answer: call pointsFor before streakAfter.
- **The quiz never ends.** nextIndex must return -1 after the last question.
- **100% is never reached.** maxScore must add the same bonus the player can earn, so reuse pointsFor.

## Extension challenges

1. Add five questions to questions.js and check the data test still passes.
2. Shuffle the order of the options and keep the answer correct.
3. Show a review of wrong answers on the results screen.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
