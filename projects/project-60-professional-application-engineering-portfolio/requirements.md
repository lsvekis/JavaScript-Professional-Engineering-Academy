# Professional Application Engineering Portfolio: requirements

## Problem

A portfolio is judged on evidence: working code, tests, accessibility, a clear explanation of the problem and what you learned. Collecting that by hand is easy to get wrong. This project treats the portfolio as data with rules (validation, a readiness score, a skills matrix) and generates the published text from it, so the README always matches the evidence.

## User stories

- As a graduate, I want to know which entries still need work before I share them.
- As a graduate, I want a README generated from my entries.
- As a reviewer, I want to see which skills each project demonstrates.

## Functional requirements

1. Entries are validated: title, a 40–280 character summary, known skills, an https:// code link (optional), whole-number tests and one entry per project.
2. Readiness gives 20 points each for a full summary, a code link, 10+ tests, an accessibility check and 2+ skills, and lists what is missing.
3. A skills matrix lists every skill with the projects that show it, and the gaps.
4. Entries sort by readiness, level or title.
5. The portfolio is written as a Markdown README, and each entry as a case study.
6. Portfolios export to JSON and import with validation; the portfolio is saved.

## Acceptance criteria

- [ ] The summary reads '5 entries · 2 ready · average readiness 88% · levels 3, 4, 5, 6 · gaps: Performance'.
- [ ] Weather Data Dashboard shows 80% and 'Add at least 10 tests.'
- [ ] The matrix row for Testing lists projects 50, 54 and 59.
- [ ] Adding an entry with a 10-character summary shows 'Summary must be 40–280 characters.'
