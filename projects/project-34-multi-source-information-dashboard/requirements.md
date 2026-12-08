# Multi-Source Information Dashboard: requirements

## Problem

Dashboards depend on several services. Each one can be slow or down, and the page must not freeze or go blank when that happens. Every widget needs its own loading state, its own error message and a timeout, and the page should say plainly which sources are up.

## User stories

- As a team lead, I want one screen with the numbers I check every morning.
- As a user, I want the rest of the dashboard to work when one service is down.
- As a developer, I want to simulate an outage without breaking the real services.

## Functional requirements

1. Four sources: /weather?city=Toronto, /products?inStock=true&sort=price, /users and /todos.
2. Turn each source's JSON into a widget with a headline and a detail line.
3. Fetch with an AbortController timeout; report 'Timed out after n ms' or 'HTTP <status>'.
4. Load all sources with Promise.allSettled; each widget shows Loading…, its data or its own error.
5. Show '4 of 4 sources up' or '3 of 4 sources up · down: Tasks', and the time of the last refresh (UTC).
6. An outage menu points one source at /status/503 so you can see a failure; Refresh reloads everything.

## Acceptance criteria

- [ ] The weather widget shows '4 °C' and 'Toronto, Cloudy'.
- [ ] The stock widget shows '5 in stock' and 'Cheapest: Gel pens ($3.25)'.
- [ ] Choosing the Tasks outage and refreshing shows 'HTTP 503' on Tasks only and '3 of 4 sources up · down: Tasks'.
