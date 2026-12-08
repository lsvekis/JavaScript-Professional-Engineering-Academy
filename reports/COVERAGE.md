# Coverage report

Generated 2026-12-08T01:40:52.178Z. Targets are implementation targets, not claims. Only working, tested material is counted.

| Item | Target | Implemented | Tested | Note |
| --- | --- | --- | --- | --- |
| Levels with at least one lesson | 6 | 6 | – |  |
| Modules (all lessons complete) | 30 | 30 | – | Module 1: Discovering JavaScript; Module 2: Variables, Values and Types; Module 3: Decisions and Logic; Module 4: Repetition and Problem-Solving; Module 5: Functions and Reusable Logic; Module 6: Arrays and Collections; Module 7: Functional Array Processing; Module 8: Objects and Structured Data; Module 9: Modern JavaScript Syntax; Module 10: Scope and JavaScript Behavior; Module 11: The Document Object Model; Module 12: Events and Interaction; Module 13: Forms and Validation; Module 14: State and Persistence; Module 15: Interactive Application Architecture; Module 16: Asynchronous Programming; Module 17: APIs and Network Communication; Module 18: Advanced Objects and Language Features; Module 19: Modules and Application Architecture; Module 20: Advanced Browser Capabilities; Module 21: Professional Development Tools; Module 22: Node.js Development; Module 23: Server-Side JavaScript; Module 24: Testing and Software Quality; Module 25: Security and Performance; Module 26: Professional Application Design; Module 27: Advanced Engineering Patterns; Module 28: AI-Assisted JavaScript Development; Module 29: Production Readiness; Module 30: Professional Portfolio Development |
| Lessons (all 16 sections) | 150 | 150 | 150 | Lessons 1–150 |
| Runnable code examples | 600 | 610 | 610 | Every example runs in Node during validation; browser-page examples also run in Chromium |
| Guided exercises (A/B/C, tests, 3 hints) | 450 | 450 | 450 | Starter fails and solution passes, in Node and through the browser UI |
| Debugging investigations | 200 | 150 | 150 |  |
| Application projects | 60 | 60 | 60 | Interactive Tip Calculator (3 stages), Temperature Conversion Studio (3 stages), Personal Budget Calculator (3 stages), Grade and Assessment Calculator (3 stages), Unit Conversion Toolkit (3 stages), Number Guessing Game (3 stages), Password Strength Explorer (3 stages), Interactive Quiz Game (3 stages), Shopping Cart Price Calculator (10 stages), Personal Finance Toolkit (4 stages), Contact Management System (3 stages), Product Catalogue Explorer (3 stages), Student Performance Analyzer (3 stages), Expense Categorization Engine (3 stages), Inventory Management System (3 stages), Recipe and Ingredient Organizer (3 stages), Subscription Cost Analyzer (3 stages), Sales Data Processing Engine (3 stages), Survey Results Analyzer (3 stages), Business Data Analytics Toolkit (4 stages), Interactive To-Do List (3 stages), Personal Notes Application (3 stages), Expense Tracking Dashboard (3 stages), Interactive Form Builder (3 stages), Kanban Task Board (3 stages), Flashcard Learning Application (3 stages), Habit Tracking Application (3 stages), Interactive Shopping Cart (3 stages), Personal Productivity Dashboard (3 stages), Personal Workspace Application (4 stages), Weather Data Dashboard (3 stages), Public API Explorer (3 stages), Interactive Data Visualization Studio (3 stages), Multi-Source Information Dashboard (3 stages), Real-Time Search Interface (3 stages), Interactive Canvas Game (3 stages), Image Processing Playground (3 stages), Offline-First Notes Application (3 stages), Modular Component Library (3 stages), Multi-Service Data Dashboard (3 stages), Command-Line Task Manager (3 stages), File Organization Utility (3 stages), CSV and JSON Data Converter (3 stages), Automated Report Generator (3 stages), REST API for Product Management (3 stages), Database-Backed Contact Manager (3 stages), Tested Shopping Cart Service (3 stages), Secure Form Processing Application (3 stages), Web Performance Diagnostics Toolkit (3 stages), Professional REST API and Client Application (3 stages), Personal Learning Management System (3 stages), Workflow Automation Designer (3 stages), AI-Assisted Document Analysis Application (3 stages), Interactive Code Review Dashboard (3 stages), Project Management Application (3 stages), Customer Relationship Management System (3 stages), E-Commerce Management Platform (3 stages), Developer Productivity Toolkit (3 stages), AI-Powered Knowledge Management Application (3 stages), Professional Application Engineering Portfolio (3 stages) |
| Project stages with starter, complete and tests | – | 190 | 190 |  |
| Interactive learning objects (catalogue of 100) | 100 | 100 | 100 | Plus 2 lesson-specific visuals (host sorter, error decoder). Every implemented object has a browser test. |
| Knowledge-check and assessment questions | 500 | 1154 | – |  |
| Glossary terms | 300 | 689 | – |  |
| Reference entries (JavaScript + browser APIs) | – | 21 | – |  |
| Help Center articles | – | 23 | – |  |
| Presenter demonstrations | 50 | 35 | 35 | Every named control is checked against the live page |
| AI learning and development prompts | 500 | 930 | – |  |
| Assessments | 32 | 31 | – | Diagnostic placement + mastery for Modules 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30 (module assessments plus the diagnostic) |
| Interactive workspaces (fully implemented) | 15 | 3 | – | Learning Roadmap, JavaScript Playground, Execution Visualizer. Partial: Guided Exercise Studio, Application Build Studio, Debugging Detective Laboratory, Portfolio (with the Project 60 portfolio builder). Not yet built as separate workspaces: 8 |

## Tests

- Content validation (scripts/validate.mjs): 2047 passed, 0 failed
- Project logic and stages in Node (scripts/test-projects.mjs): 1117 passed, 0 failed
- Node unit tests in project folders (node --test): 514 passed, 0 failed (60 project folders)
- Browser smoke test: every page loads and hydrates (Chromium): 393 passed, 0 failed (2026-12-08T01:28:51.607Z)
- Browser functional tests (Chromium): 2747 passed, 0 failed (2026-12-08T01:39:25.693Z)

## Status

- Sandboxed code execution (worker in sandboxed iframe, DOM in sandboxed srcdoc frame, time and loop limits): **implemented and tested**
- Lessons, examples, exercises, hints, Explain Error, solutions, downloads: **implemented and tested** · 150 of 150 lessons
- Debugging investigations: **implemented and tested** · 150 of 200
- Project Studio with preserved stages, preview, logic and acceptance tests: **implemented and tested**
- Progress and mastery (IndexedDB with fallbacks), export/import, portfolio README: **implemented and tested**
- Three learning modes and beginner/professional explanations: **implemented and tested** · Mode switch changes emphasis; it never resets progress
- Diagnostic and module mastery assessments: **implemented and tested** · 30 of 30 module assessments
- Presenter Mode with CSV export: **implemented and tested** · 35 of 50 demonstrations
- Instructor mode (lesson plans, timing, discussion questions): **not built yet**
- AI features in Projects 53 and 59 (browser+optional-ai runtime): **simulated** · An offline fixture by default and the practice AI on the website, with fallback and output checks. No real AI service is connected; prompts are copy-and-paste.
- Practice API for network lessons (fetch to api.example.com answered with fictional data): **simulated** · Works offline; no real server is contacted
- Node, server, database and testing stand-ins for Level 5 (academy.fs, academy.process, academy.createServer, academy.db, academy.tests): **simulated** · Same API shapes as node:fs/promises, node:http, SQLite drivers and node:test; everything runs in the browser sandbox and resets on each run
- Practice AI chat endpoint for Module 28 (POST api.example.com/ai/chat): **simulated** · Rule-based, deterministic replies; not a real model; 5 requests per run
- Projects 1–60: **implemented and tested** · 60 of 60 projects

## Known limitations

- Client-side tests help learners; they are not secret and cannot prevent tampering. Hidden cases are labelled as extra cases and readable in the downloads.
- The Execution Visualizer is an educational model: tracing calls are added to the code, so it does not show engine internals, and async functions and generators run without appearing on the drawn call stack. Up to 1,500 steps are recorded.
- Learner code runs in sandboxed frames with an opaque origin. A determined learner can still run expensive code; runs are stopped after 5 seconds (worker) or 8 seconds (browser preview).
- Progress is stored only in the learner's browser. Clearing site data removes it; the portfolio page can export and import it.
- Every lesson, project and learning object in the catalogue is built and tested; the counts above show the remaining targets for exercises, investigations, demonstrations and workspaces.
- The companion GitHub repository is published at https://github.com/lsvekis/JavaScript-Professional-Engineering-Academy. No licence has been chosen yet; that waits for the owner's decision.
- Accessibility is checked automatically (labels, names, headings, keyboard entry, 375 px layout, dark mode) but has not yet had a manual screen-reader review.

## Issues

- JSPA-001: Manual screen-reader review (NVDA, VoiceOver) of the editor, tests and dialogs. (open)
- JSPA-002: Choose an open-source licence and publish the companion repository (needs the owner's approval). (waiting for approval)
- JSPA-003: Register the academy in the site's guides.json and sitemap so it appears in the DiscoveryVIP guide library. (open)
