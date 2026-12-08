# Project 48: Secure Form Processing Application

Level 5 (Professional JavaScript Engineering) · Browser application · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-48-secure-form-processing-application/

A sign-up form and comment box that handle hostile input safely: every field validated with an accessible message, a password strength meter that rejects common passwords, comments shown as text (never HTML), a rate limit on attempts, a CSRF token check and logs that never contain a password.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Validate and encode | Check every field, rate passwords and show accessible errors. | browser page |
| 2 | Untrusted text and rate limits | Show user text safely and slow down repeated attempts. | browser page |
| 3 | Tokens and safe logs | Check a CSRF token and log submissions without secrets. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-48-secure-form-processing-application/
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

- **The comment preview runs script.** Never assign user text to innerHTML; use textContent.
- **The password appears in the log.** Log redact(data), never data.
- **Screen readers do not announce errors.** Link each error with aria-describedby and set aria-invalid on the input.

## Extension challenges

1. Check passwords against a larger list loaded from a file.
2. Show the remaining wait time counting down.
3. Add a honeypot field that bots fill in and people never see.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
