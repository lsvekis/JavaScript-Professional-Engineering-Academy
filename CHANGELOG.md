# Changelog

## 0.9.0 · 2026-12-08 (Projects 31–60 complete: the whole academy is built)

- Projects 31–40 (Level 4): weather dashboard, public API explorer, SVG data visualization studio, multi-source dashboard with timeouts and an outage switch, real-time search with debounce and AbortController, a canvas game, an image processing playground, offline-first notes with an outbox, a component library with private fields, and the Multi-Service Data Dashboard capstone (typed HTTP errors, retries, caching). Network projects use the practice API on the website and an offline copy after download.
- Projects 41–50 (Level 5): command-line task manager, file organizer with undo, CSV/JSON converter, report generator, product REST API, database-backed contacts, a tested shopping cart service, secure form processing, a performance diagnostics toolkit, and the Professional REST API and Client capstone with roles. Each runs in the browser through an in-memory file system and request stand-ins, and with `node cli.js` or `node server.js` after download.
- Projects 51–60 (Level 6): learning management system (event bus), workflow automation designer (strategies and factories), AI-assisted document analysis (injected providers, fallback, summary checks), code review dashboard (diff parser, rules, risk, decisions), project management (dependency order, cycles, critical path), CRM (repositories, pipeline service, forecast, follow-ups with an injected date), e-commerce management (stock, promotions, order state machine, sales report), developer toolkit (tool registry, pipelines, share codes), AI knowledge base (wiki links, TF-IDF search, cited and verified answers) and the Professional Application Engineering Portfolio as the final capstone.
- Every project has three stages with starter and complete code, Node tests, page tests, acceptance criteria, troubleshooting, extensions and AI prompts. All data is fictional; the only keys are the academy's fictional practice keys.
- No page shows a "not built" status any more, and lesson examples no longer use that wording: the projects page, level pages, learning objects, Presenter Mode, coverage report, roadmap and manifest describe what is built, and the few remaining targets are listed honestly in `reports/COVERAGE.md`.

## 0.8.0 · 2026-12-07 (Level 6 complete: all 150 lessons)

- Modules 26–30 (Lessons 126–150): requirements, user stories and acceptance criteria, application architecture, data modeling, planning and estimation; observer and publish-subscribe, strategy and factory, repository and service layers, dependency injection, error boundaries and failure recovery; using AI as a coding partner, precise prompts, verifying AI-generated code, debugging and refactoring with AI, integrating AI into applications; accessibility engineering, responsive interfaces, build tools and bundles, deployment and CI, monitoring, maintenance and documentation; and the portfolio capstone (selecting, building, testing, documenting, publishing and presenting an application). Level 6 · Application Mastery now has all 25 lessons, so every lesson in the curriculum is available.
- 100 new runnable examples, 75 new guided exercises and 25 new debugging investigations (610 examples, 450 exercises, 150 investigations in total).
- Module 28 uses the practice AI endpoint (`POST https://api.example.com/ai/chat`, fictional key `Bearer demo-ai-key`): a deterministic, rule-based stand-in that never contacts a real AI service.
- The last three learning objects (98–100): application architecture designer, AI-generated code verification laboratory and production readiness assessment. The catalogue of 100 objects is complete.
- Mastery assessments for Modules 26–30 with practical tasks (all 30 modules now have one), three new Presenter demonstrations, skills-map titles for every Level 6 skill, and the help page describes the practice AI endpoint.

## 0.7.0 · 2026-12-07 (Level 5 complete)

- Modules 21–25 (Lessons 101–125): editors, DevTools, Git, GitHub collaboration and npm; the Node.js runtime, modules, the file system, configuration and command-line tools; HTTP servers, REST API design, middleware, databases and authentication; unit and integration testing, test-driven development, mocks and continuous integration; input validation, XSS prevention, secrets and dependency safety, performance measurement and optimisation. Level 5 · Professional Engineering now has all 25 lessons.
- 100 new runnable examples, 75 new guided exercises and 25 new debugging investigations (510 examples, 375 exercises, 125 investigations in total).
- An `academy` runtime in the code runner with in-browser stand-ins for Node (`fs`, `path`, `process`), an HTTP server and client, a small SQL database, `assert`, a `tests()` runner and mock functions. Nothing touches a real disk, network or database; a new help topic explains it. A practice AI chat endpoint is available for later lessons.
- Runner fixes: promise-only programs now finish before output is collected, Web Crypto work is awaited, and server guard timers are cleared when a response ends.
- 17 new learning objects (81–97) covering Git, Node, servers, databases, testing, security and performance.
- Mastery assessments for Modules 21–25 with practical tasks, four new Presenter demonstrations (32 in total), and skills-map titles for every Level 5 skill.

## 0.6.0 · 2026-12-07 (Level 4 complete)

- Modules 16–20 (Lessons 76–100): synchronous and asynchronous code, callbacks and timers, promises, async/await and the event loop; HTTP fundamentals, fetch and JSON, query parameters and headers, POST requests, and failures, cancellation and retries; prototypes, classes, private fields, composition versus inheritance, iterators and generators; ES modules, multi-file organization, dependency management, design patterns and services, refactoring; canvas, Web Workers, the File and Blob APIs, service workers and offline apps, and robust browser applications. Level 4 · Advanced JavaScript now has all 25 lessons.
- 100 new runnable examples, 75 new guided exercises and 25 new debugging investigations.
- A practice API in the code runner: `fetch("https://api.example.com/...")` is answered with fictional products, users, weather, orders, feedback and to-dos, plus test endpoints for status codes, slow, flaky and broken responses. It works offline and never contacts a real server; other hosts are refused. A new help topic lists the endpoints.
- The runner now waits for requestAnimationFrame callbacks and Web Worker replies, and lets blob: and data: URLs through, so canvas, worker and file lessons run and test reliably.
- 25 new learning objects (56–80), from the call stack visualizer and event loop laboratory to the retry explorer, prototype chain visualizer, module dependency graph, canvas coordinate explorer, worker communication explorer, file laboratory and offline cache explorer.
- Mastery assessments for Modules 16–20 with practical tasks, three new Presenter demonstrations (28 in total), and skills-map titles for every Level 4 skill.

## 0.5.0 · 2026-12-01 (Projects 1–30 complete)

- The source is published on GitHub as lsvekis/JavaScript-Professional-Engineering-Academy; repository links on the site, the README and the help page point there.

- Projects 2–8 and 10 (Level 1), 11–20 (Level 2) and 21–30 (Level 3) are now built: 28 new projects, so every project for Levels 1–3 is available in Project Studio and as a download. Each has 3 or 4 staged checkpoints (starter and complete code), stage tests, a solution, Node tests (`node --test`), sample data, a README, requirements, architecture and AI prompts, and a screenshot. Level capstones: Personal Finance Calculator (10), Data Analytics Dashboard (20) and Personal Workspace Application (30).
- Level 3 projects have learners write the page code too: rendering from state, event delegation, accessible forms, tabs and toggle buttons, and validated localStorage loading.
- `tools/project_kit.py` builds a project from a spec (stubs, checkpoints, tests, project.json); `tools/build_projects.py` rebuilds them all.
- The project test runner now checks that page tests catch the starter when a stage only changes app.js.

## 0.4.0 · 2026-12-01 (Level 3 complete, not yet published)

- Modules 11–15 (Lessons 51–75): the DOM tree, selecting elements, changing content, creating and removing elements, attributes and classes; event listeners, event objects, bubbling and capturing, delegation and interactive components; reading form values, input events and submission, native and custom validation, accessible feedback; application state, rendering from state, local and session storage, JSON and IndexedDB; separating data, logic and presentation, reusable components, state-driven rendering, search, filtering and pagination, and maintainable browser applications. Level 3 · Browser Development now has all 25 lessons.
- 100 new runnable browser examples, 75 new guided exercises and 25 new debugging investigations (306 examples, 225 exercises, 75 investigations in total). Every browser exercise and investigation downloads with its own index.html and style.css.
- Validation now runs browser (DOM) content in headless Chromium with the same sandbox code as the site, including lesson starters, practicals and learning-object programs.
- Sandbox: a memory-only IndexedDB stand-in with the same request/transaction API (a sandboxed frame has no real IndexedDB), and a form guard that stops navigation when a form is submitted without preventDefault and explains why. A focus shim reports the element your code focused as document.activeElement, because browsers ignore focus() in an unclicked cross-origin frame. Test runs always start with empty storage.
- 20 new learning objects (36–55): DOM tree inspector, CSS selector explorer, element creation and DOM update laboratories, event listener, propagation and delegation explorers, form data inspector, validation laboratory, application state and rendering explorers, local storage inspector with simulated reloads, JSON laboratory, IndexedDB explorer, list rendering, search and filter, pagination, component lifecycle, accessible interaction and a responsive application preview.
- Mastery assessments for Modules 11–15 with browser practicals. Presenter Mode has 25 demonstrations. Glossary grows to 365 terms; the skills map has titles for every Level 3 skill.

## 0.3.0 · 2026-11-30 (Level 2 complete, not yet published)

- Modules 6–10 (Lessons 26–50): creating, changing, searching, sorting and iterating arrays; forEach, map, filter, reduce and pipelines; objects, methods and dynamic keys, nested data, references and copies, data modeling; destructuring, spread and rest, optional chaining, nullish coalescing and defaults, Sets and Maps; scope, lexical environments, closures, hoisting and the temporal dead zone, execution contexts and the call stack. Level 2 · Core JavaScript Development now has all 25 lessons.
- 106 new runnable examples, 75 new guided exercises and 25 new debugging investigations (206 examples, 150 exercises, 50 investigations in total).
- 20 new learning objects (16–35): array operation explorer, indexing visualizer, sorting laboratory, search explorer, map/filter/reduce callback visualizers, pipeline builder, property inspector, nested object explorer, reference and copy laboratories, destructuring and spread/rest explorers, optional chaining and fallback laboratory, Set operations explorer, Map visualizer, scope chain, closure and hoisting explorers.
- Mastery assessments for Modules 6–10, each with a validated practical task. Presenter Mode has 20 demonstrations.
- Glossary grows to 257 terms and the skills map has titles for every Level 2 skill. The sandbox value formatter now shows Maps and Sets.

## 0.2.0 · 2026-11-30 (Level 1 complete, not yet published)

- Modules 2–5 (Lessons 6–25): variables, strings, numbers, booleans and type conversion; comparisons, logical operators, if/else, switch and decision rules; for, while and do...while loops, break and continue, nested loops and loop patterns; function declarations, parameters, return values, arrow functions and composition. Level 1 · Foundations now has all 25 lessons.
- 80 new runnable examples, 60 new guided exercises and 20 new debugging investigations (100 examples, 75 exercises, 25 investigations in total).
- 11 new learning objects: string manipulation laboratory, type conversion explorer, equality laboratory, logical operator explorer, conditional decision tree, switch visualizer, for-loop explorer, while-loop visualizer, nested-loop pattern builder, function argument explorer and return-value visualizer.
- Mastery assessments for Modules 2–5, each with a validated practical task; the diagnostic now recommends Lesson 6 for learners with strong foundations.
- Glossary grows to 162 terms (taken from each lesson's definitions), the skills map covers all 25 lessons, and Presenter Mode has 15 demonstrations.
- Validation now also checks assessment questions and that every practical starter fails and solution passes. Browser tests discover lessons from the build and cover every learning object.

## 0.1.0 · 2026-11-30 (first working vertical slice, not yet published)

- Curriculum manifest: 6 levels, 30 modules, 150 lessons, 60 projects, 100 learning objects and 15 workspaces (items not yet built were marked as such).
- Secure execution: worker inside a sandboxed iframe for JavaScript, sandboxed srcdoc frame for browser pages, time and loop limits, tracing for the visualizer.
- Module 1 (Lessons 1–5): 20 examples, 15 guided exercises with tests and three-level hints, 5 debugging investigations, knowledge checks, predictions and AI prompts.
- Projects: Interactive Tip Calculator (3 stages) and Shopping Cart Price Calculator (10 preserved stages, logic and acceptance tests).
- Workspaces: roadmap, playground, execution visualizer, project studio, portfolio, Help Center, Presenter Mode (10 demonstrations, CSV export), diagnostic and Module 1 mastery assessments.
- Learning objects: variable value explorer, data type inspector, template literal builder, expression evaluator.
- Tooling: content validation, project tests, documentation generator, static site build, Playwright smoke and functional suites, coverage report.
