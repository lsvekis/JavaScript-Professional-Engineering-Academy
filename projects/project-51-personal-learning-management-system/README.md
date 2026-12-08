# Project 51: Personal Learning Management System

Level 6 (Application Development Mastery) · Browser application · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-51-personal-learning-management-system/

A personal learning platform: enrol in courses, complete lessons, take a graded quiz and earn a certificate. An LMS service owns the rules and announces events (enrolled, lesson completed, quiz graded, course completed) that the page listens to.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Event bus and progress | Model progress and build the event bus the rest of the app will use. | browser page |
| 2 | The LMS service | Put the rules in a service that announces every change. | browser page |
| 3 | Certificates and storage | React to course completion and keep progress between visits. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-51-personal-learning-management-system/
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

- **The certificate appears twice.** Emit course:completed only when the course was not complete before the action.
- **Cards do not update after a click.** Re-render in the bus handlers; the click handler only calls the service.
- **Progress is lost after a reload.** Save lms.state in a handler for every event.

## Extension challenges

1. Add a third course loaded from JSON.
2. Track time spent per lesson.
3. Send a reminder notice when a course has not been opened for 7 days (inject the date).

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
