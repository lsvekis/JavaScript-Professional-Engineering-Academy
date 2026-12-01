# Project 6: Number Guessing Game

Level 1 (JavaScript Foundations) · Browser application · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-06-number-guessing-game/

A guessing game with hints, a shrinking range, limited attempts and a score, built from small tested rule functions.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Check guesses | Compare a guess with the secret and reject invalid guesses. | browser page |
| 2 | Hints and range | Give closeness hints and narrow the possible range. | browser page |
| 3 | Status and score | Decide when the game ends and score a win. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-06-number-guessing-game/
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

- **An invalid guess used an attempt.** app.js only counts a guess after parseGuess returns ok; check that parseGuess rejects it.
- **The range shows 1 to 101.** narrowHigh must use guess − 1 and Math.min so the range never grows.
- **Every game is won with a score of 0.** score needs the status string 'won' from gameStatus.

## Extension challenges

1. Add difficulty levels with ranges of 1–50, 1–100 and 1–1000.
2. Keep the best score for the session.
3. Warn when a guess is outside the narrowed range and do not count it.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
