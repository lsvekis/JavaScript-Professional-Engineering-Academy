# Project 31: Weather Data Dashboard

Level 4 (Advanced JavaScript) · browser+external-api · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-31-weather-data-dashboard/

A weather dashboard that requests several cities at once, shows a card per city, survives a city that fails, switches units and remembers your cities.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Build the requests | Build correct request URLs and show them as you type. | browser page |
| 2 | Fetch cities in parallel | Fetch every city at once and keep going when one fails. | browser page |
| 3 | Summary, units and storage | Summarize the load, switch units and remember the cities. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-31-weather-data-dashboard/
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

- **Every card says 'Failed to fetch'.** On the website only https://api.example.com is reachable. Check API_BASE and the path /weather.
- **One bad city hides all the others.** Promise.all rejects on the first failure. Use Promise.allSettled and map each outcome.
- **The error message is 'Request failed with status 404'.** Read the body first: the API puts its explanation in data.error.

## Extension challenges

1. Cache each reading for 60 seconds so switching units back is instant.
2. Add a Remove button to each card.
3. Show a five-day forecast from a second endpoint you design.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
