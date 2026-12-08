# Developer Productivity Toolkit: requirements

## Problem

Small tools are easy; a toolkit that keeps growing is not. If every tool is wired into the page by hand, each new one means new HTML, new event code and new bugs. A registry where each tool describes its options and exposes one run(input, options) function lets the page, the history, pipelines and share codes work for every tool, including ones added later.

## User stories

- As a developer, I want quick conversions without pasting code into a console.
- As a developer, I want to chain conversions I do often.
- As a toolkit maintainer, I want to add a tool without touching the page code.

## Functional requirements

1. A registry that refuses bad or duplicate tools and turns tool errors into { ok: false, error }.
2. Case conversion splits camelCase, acronyms, spaces, dashes and underscores into words.
3. Base64 works for any UTF-8 text and rejects invalid input.
4. JSON can be formatted, minified or sorted, with a clear message for invalid JSON.
5. The regex tester lists every match with its position and groups; the line diff marks removed and added lines.
6. Pipelines run tools in order and stop at the first failure; share codes reopen a tool with its input and options; the last runs are kept as history.

## Acceptance criteria

- [ ] 'Hello world from the toolkit' in snake case is 'hello_world_from_the_toolkit'.
- [ ] 'héllo' encodes to 'aMOpbGxv'.
- [ ] Invalid JSON shows 'Invalid JSON: check quotes, commas and brackets.'
- [ ] The pipeline 'case:kebab > base64:encode' turns 'parseHTTPResponse' into 'cGFyc2UtaHR0cC1yZXNwb25zZQ=='.
