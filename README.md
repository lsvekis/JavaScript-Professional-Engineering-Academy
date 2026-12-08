# JavaScript Professional Engineering Academy

**Learn, Experiment, Build, Debug and Engineer Professional JavaScript Applications.**

Created by Laurence Svekis for [DiscoveryVIP](https://discoveryvip.com/). The website is generated from this repository and served as static files at
`https://discoveryvip.com/javascript-professional-academy/`.

> Status: version 0.9.0. All 150 lessons and all 60 projects are complete: Level 1 (Modules 1–5, Lessons 1–25), Level 2 (Modules 6–10, Lessons 26–50), Level 3 (Modules 11–15, Lessons 51–75), Level 4 (Modules 16–20, Lessons 76–100), Level 5 (Modules 21–25, Lessons 101–125) and Level 6 (Modules 26–30, Lessons 126–150), with Projects 1–60. The source is on GitHub at [lsvekis/JavaScript-Professional-Engineering-Academy](https://github.com/lsvekis/JavaScript-Professional-Engineering-Academy). **No licence has been chosen yet** (see `LICENSE-PENDING.md`). Coverage is reported honestly in `reports/COVERAGE.md`.

## What works today

| Area | Available |
| --- | --- |
| Level 1 · Foundations (Modules 1–5) | Lessons 1–25, each with 16 sections |
| Level 2 · Core JavaScript Development (Modules 6–10) | Lessons 26–50: arrays, functional array methods, objects, modern syntax, Sets and Maps, scope and closures |
| Level 3 · Browser Development (Modules 11–15) | Lessons 51–75: the DOM, events, forms and validation, state, storage, JSON and IndexedDB, browser application architecture |
| Level 4 · Advanced JavaScript (Modules 16–20) | Lessons 76–100: async code and the event loop, fetch and HTTP (with an offline practice API), classes and prototypes, iterators and generators, modules and architecture, canvas, Web Workers, files, offline apps |
| Level 5 · Professional Engineering (Modules 21–25) | Lessons 101–125: editors, DevTools, Git, GitHub and npm; Node.js runtime, modules, files, configuration and CLIs; HTTP servers, REST design, middleware, databases and authentication; unit, integration and test-driven development, mocks and CI; input validation, XSS, secrets and dependencies, performance measurement and optimisation (with in-browser Node, server, database and test stand-ins) |
| Level 6 · Application Mastery (Modules 26–30) | Lessons 126–150: requirements, user stories, architecture, data modeling and planning; observer, strategy, factory, repository and service layers, dependency injection and failure recovery; AI-assisted development (prompts, verifying generated code, AI debugging, integrating AI with a practice endpoint); accessibility, responsive design, build tools, deployment and CI, monitoring and documentation; the portfolio capstone |
| Code examples | 610, all runnable (browser examples run in a sandboxed page preview) |
| Guided exercises | 450 (types A, B and C), automated tests, three-level hints, Explain Error, solution after an attempt |
| Debugging investigations | 150, broken code fails and the fix passes |
| Projects | All 60 projects (Levels 1–6), each with staged checkpoints, starter and solution code, tests and a README. Capstones: Personal Finance Toolkit (10), Business Data Analytics Toolkit (20), Personal Workspace Application (30), Multi-Service Data Dashboard (40), Professional REST API and Client Application (50) and the Professional Application Engineering Portfolio (60). Node projects (41–47, 50) run in the browser with stand-ins and with `node` after download; Projects 53 and 59 use an offline AI fixture by default and the practice AI on the website. Projects 2–8 and 10–60 are generated from `tools/projects_*.py` with `python3 tools/build_projects.py` |
| Learning objects | 100 (the full catalogue): variables, types, strings, templates, expressions, conversion, equality, logic, decisions, switch, loops, functions, array operations, indexing, sorting, searching, map/filter/reduce, pipelines, objects, nested data, references and copies, destructuring, spread and rest, optional chaining, Sets, Maps, scope, closures and hoisting, DOM tree and selectors, element creation and updates, events, propagation and delegation, form data and validation, state and rendering, local storage, JSON, IndexedDB, list rendering, search and pagination, components, accessibility and a responsive app preview, then Level 4 async, HTTP, class, module, canvas, worker, file and offline explorers and Level 5 Git, Node, server, database, testing, security and performance laboratories, and the Level 6 architecture designer, AI-generated code verification laboratory and production readiness assessment |
| Assessments | Diagnostic placement and mastery assessments for all 30 modules (browser practicals for Modules 11–15 and 25) |
| Workspaces | Roadmap, Playground, Execution Visualizer, Project Studio, Portfolio, Help Center, Presenter Mode, Assessments |

Every lesson, project and learning object listed in `manifest/curriculum.json` is built. Remaining targets (more exercises, investigations and Presenter demonstrations, instructor mode and eight more workspaces) are listed in `reports/COVERAGE.md`.

## Quick start

```bash
npm install                 # only Playwright, for browser tests
npm run check               # generate docs, validate content, test projects, build the site
npm run serve               # http://localhost:8765/javascript-professional-academy/
npm run test:browser        # in a second terminal: smoke + functional tests in Chromium
npm run coverage            # writes reports/coverage.json and reports/COVERAGE.md
```

Node.js 20 or later. No accounts, API keys or back-end services are needed.

## Folder structure

```text
manifest/curriculum.json    levels, modules, lessons, projects, learning objects, workspaces
curriculum/level-NN-*/module-NN-*/lesson-NNN-*/
    lesson.json             all lesson text, quiz, prediction, prompts and example metadata
    examples/               runnable example files (the site reads these)
    exercises/exercise-NNN-x-*/  starter/, solution/, tests/tests.json, exercise.json, README.md
debugging/debug-NNN-*/      broken/, fixed/, tests/, investigation.json
projects/project-NN-*/      README, requirements, architecture, prompts, starter/, checkpoints/, solution/, tests/, sample-data/, screenshots/
resources/                  glossary, reference, Help Center, skills, learning-object catalogue
assessments/                diagnostic and mastery assessments
presenter/demos.json        Presenter Mode scripts (checked against the live UI)
web/                        site assets: CSS, JavaScript components, sandbox runners, vendor (Acorn)
scripts/                    validate, test-projects, generate-docs, build-site, coverage
tools/                      Python authoring sources that write the lesson, project, resource, presenter and assessment files
tests/browser/              Playwright smoke and functional suites
reports/                    coverage and test results
```

## How code runs safely

- Plain JavaScript runs in a Web Worker created inside a hidden `sandbox="allow-scripts"` iframe. The frame has an opaque origin, so learner code cannot read the academy page, its storage or cookies.
- Browser-page code (HTML, CSS, JavaScript) runs in a fresh sandboxed `srcdoc` frame for every run.
- Code is parsed with Acorn and instrumented: loops stop after 2,000,000 iterations, runs stop after 5 seconds (8 seconds for previews), and the visualizer records up to 1,500 steps.
- Tests run beside the learner's code in the same sandbox. They are for learning and are not secret.

## Deploying

Upload the contents of `dist/javascript-professional-academy/` to `/javascript-professional-academy/` on the web server. Every page is a static `index.html`; the included `.htaccess` sets content types and disables directory listings.

## Author

Laurence Svekis: Google Developer Expert, author, AI educator and creator of Vibe Learning. All datasets in this repository are fictional.
