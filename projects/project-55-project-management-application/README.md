# Project 55: Project Management Application

Level 6 (Application Development Mastery) · Browser application · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-55-project-management-application/

Plan a fictional website launch: tasks with durations, owners and dependencies are put in a valid order, scheduled from a start date, drawn as a timeline with the critical path highlighted, and tracked to completion. Tasks cannot be finished before the work they depend on.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Dependency order | Put tasks in a valid order and explain plans that cannot be ordered. | browser page |
| 2 | Schedule and critical path | Turn durations into dates and find the tasks that decide the end date. | browser page |
| 3 | Track and extend | Track completion safely and add new tasks. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-55-project-management-application/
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

- **topoSort never finishes.** Check for cycles before the loop; a cycle means no task can be placed.
- **Dates are a day off.** Work in UTC: new Date(iso + 'T00:00:00Z') and getUTCDate/setUTCDate.
- **Everything shows as critical.** Latest start must come from the tasks that depend on this one, not from its own dependencies.

## Extension challenges

1. Skip weekends when turning days into dates.
2. Let tasks be edited, and reject edits that create a cycle with findCycle.
3. Show each owner's workload per week.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
