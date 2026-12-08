# Interactive Code Review Dashboard: requirements

## Problem

Reviews go faster when the routine checks are automatic and the reviewer can focus on design. That needs a parser that knows which line number each added line will have, rules that are easy to add, a score that ranks pull requests by risk, and a record of why a finding was dismissed. It is also a reminder that AI-written and human-written code get the same review.

## User stories

- As a reviewer, I want the routine problems listed with their line numbers.
- As a reviewer, I want to dismiss a false alarm and say why.
- As a lead, I want a risk score to decide which pull request to review first.

## Functional requirements

1. Parse files, hunks, added lines (with their new line numbers) and removed lines from a unified diff.
2. Rules are made by one factory and run only on added lines.
3. Findings are sorted errors first, then warnings, then notes, then by file and line.
4. Risk = 10 per error + 3 per warning + 1 per note + 1 per 50 added lines, capped at 100: low under 10, medium under 30, high otherwise.
5. Dismissing a finding needs a reason of at least 5 characters; dismissals are saved.
6. The decision is Request changes with open errors, Comment with open warnings, otherwise Approve, and is written as Markdown.

## Acceptance criteria

- [ ] The dashboard shows '3 files · +14 −3' and 'Risk 37/100 (high)'.
- [ ] src/api.js:2 is flagged 'Possible secret in code.'
- [ ] The decision is 'Request changes: 3 errors must be fixed.'
- [ ] Dismissing without a reason shows 'Explain why this finding can be dismissed (5+ characters).'
