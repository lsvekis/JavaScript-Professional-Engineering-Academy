# Weather Data Dashboard: requirements

## Problem

A dashboard that calls a weather service has to build correct request URLs, wait for several requests at once, show the cities that worked even when one fails, and explain errors in words. The practice API answers for Toronto, Lisbon and Oslo and returns 404 for other cities, which is exactly the failure the dashboard must handle.

## User stories

- As a traveller, I want to compare several cities on one screen.
- As a user, I want a clear message when a city cannot be found.
- As a user, I want my cities back when I return.

## Functional requirements

1. Build request URLs with URL and URLSearchParams: /weather?city=<name>&units=c|f.
2. Show the request URL as you type.
3. Load all saved cities in parallel with Promise.allSettled; one failure must not hide the others.
4. Turn a non-OK response into an Error that carries the API's message.
5. Label each reading Freezing, Cold, Mild, Warm or Hot (from °C).
6. Show a summary: how many loaded, how many failed and the warmest city.
7. Add a city from the form, refuse empty or duplicate names, switch °C/°F and save the city list.

## Acceptance criteria

- [ ] The dashboard opens with Toronto, Lisbon and Oslo and 'Loaded 3 of 3 cities. Warmest: Lisbon (19 °C).'
- [ ] Adding Paris shows 'No weather for Paris' and keeps the other cards.
- [ ] Switching to °F shows 'Oslo: 27 °F, Snow'.
- [ ] An empty city shows 'Enter a city.'
