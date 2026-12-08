# Secure Form Processing Application: requirements

## Problem

Forms are the front door of an application, and attackers try every door. Input can contain script tags, passwords end up in logs, bots hammer the submit button and other sites try to post on a user's behalf. The defences are well known: validate everything, encode output, limit attempts, check a token that only your page knows, and redact secrets before logging.

## User stories

- As a user, I want to know exactly which field is wrong.
- As a security reviewer, I want no user input to become HTML.
- As an operator, I want logs I can share without leaking secrets.

## Functional requirements

1. Validate name (2–60), email, password (strength Good or better), matching confirmation and age (whole number 13–120), with a message per field linked by aria-describedby and aria-invalid.
2. Password strength 0–4 from length ≥ 12, mixed case, a digit and a symbol; common passwords are 'Too common'.
3. Comments are cleaned (control characters removed, at most two blank lines, 280 characters) and always shown with textContent; an escaped HTML view shows what encoding does.
4. At most 3 attempts per minute: 'Too many attempts. Try again in n s.'
5. A hidden CSRF token from crypto.getRandomValues must match, or 'This form has expired. Reload the page and try again.'
6. The log shows the submission with passwords redacted and the email masked.

## Acceptance criteria

- [ ] 'password' shows 'Too common'.
- [ ] A comment '<img src=x onerror=alert(1)>' appears as text and creates no image.
- [ ] The fourth attempt within a minute is refused.
- [ ] The log shows "password": "[redacted]" and "email": "d***@example.com".
