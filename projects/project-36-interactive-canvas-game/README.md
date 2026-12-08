# Project 36: Interactive Canvas Game

Level 4 (Advanced JavaScript) · Browser application · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-36-interactive-canvas-game/

An original arcade game on a canvas: move a basket to catch falling stars and dodge rocks. The rules are pure functions over a state object, the loop uses requestAnimationFrame, and high scores are saved.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | State, drawing and movement | Draw the game state on a canvas and move the basket with the keys. | browser page |
| 2 | The game loop | Spawn, move and catch items frame by frame. | browser page |
| 3 | Levels and high scores | Speed up as the score grows and keep the best scores. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-36-interactive-canvas-game/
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

- **The canvas stays black.** Call draw() after every change; the canvas only shows what you paint.
- **Holding a key does nothing after Pause.** Movement works while paused; the loop only runs while running is true.
- **Every game is identical.** That is the seed. Start a new game with a different seed for variety.

## Extension challenges

1. Add a power-up that widens the basket for 5 seconds.
2. Pause automatically when the page is hidden (visibilitychange).
3. Add touch buttons for phones.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
