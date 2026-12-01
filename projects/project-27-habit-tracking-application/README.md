# Project 27: Habit Tracking Application

Level 3 (Interactive Web Applications) · Browser application · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-27-habit-tracking-application/

A habit tracker with a 7-day grid of toggle buttons, streaks, completion rates and a daily summary, saved in localStorage.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | The 7-day grid | Work with date strings and draw a grid of toggle buttons. | browser page |
| 2 | Streaks and toggling | Tick days, count streaks and rates, and delete habits. | browser page |
| 3 | Add habits and save | Add habits safely and keep everything between visits. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-27-habit-tracking-application/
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

- **Dates are one day off.** Build dates with 'T00:00:00Z' and use the UTC methods, so your time zone does not shift them.
- **The streak is 0 although yesterday was ticked.** When today is not ticked yet, start counting from yesterday.
- **A click on a ✓ does nothing after the first change.** renderGrid replaces the buttons; keep one listener on the table and use event.target.closest('button').

## Extension challenges

1. Use the real date: new Date().toISOString().slice(0, 10).
2. Show the longest streak ever as well as the current one.
3. Let the user choose 7, 14 or 30 days.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
