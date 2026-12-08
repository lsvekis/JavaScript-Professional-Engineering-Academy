# AI-Assisted Document Analysis Application: requirements

## Problem

Adding AI to an application raises engineering questions, not only prompt questions: the code must work without the AI, a failed or rate-limited request must not break the page, the provider must be swappable for tests, and AI output must be checked before it is shown as fact. This project answers each one with ordinary JavaScript: dependency injection, a fallback runner and a verification function.

## User stories

- As a reader, I want a quick summary and the key facts of a document.
- As a user, I want the page to keep working when the AI is down.
- As an engineer, I want to test the analysis without calling an AI service.

## Functional requirements

1. Local analysis with no AI: words, sentences, reading time, average sentence length, top keywords, emails, dates and amounts.
2. Providers share one interface: { name, complete(task, text) }; the fixture works offline and the practice AI uses fetch with an Authorization header.
3. Prompts are built in one place and long documents are trimmed at a word boundary.
4. runTask tries providers in order and records every failure.
5. Summaries are verified: not empty, shorter than the document, and every number and email in them appears in the document.
6. The page shows which provider answered, the verification result and any fallback, and stays usable while waiting.

## Acceptance criteria

- [ ] The design notes show '45 words · 5 sentences · 1 min read · 9 words per sentence' and the keyword 'onboarding (3)'.
- [ ] The summary says 'By Offline fixture' and 'Checked: every number and email appears in the document.'
- [ ] With the outage switch on, the result says 'Used Offline fixture after: AI service unavailable (simulated).'
