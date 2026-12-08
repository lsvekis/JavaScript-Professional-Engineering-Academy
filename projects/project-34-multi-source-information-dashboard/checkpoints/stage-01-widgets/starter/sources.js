// sources.js · dashboard sources. Turns API data into widgets, fetches with a timeout and reports which sources are up.

const SOURCES = [
  { id: "weather", title: "Weather", path: "/weather?city=Toronto" },
  { id: "stock", title: "Stock", path: "/products?inStock=true&sort=price" },
  { id: "team", title: "Team", path: "/users" },
  { id: "tasks", title: "Tasks", path: "/todos" },
];

// Turns one source's JSON into { headline, detail }.
function toWidget(id, data) {
  // TODO (stage 1): weather → '<temp> °<units>' / '<city>, <condition>'; stock → '<n> in stock' / 'Cheapest: <name> ($<price 2dp>)'; team → '<n> people' / '1 admin, 1 editor, 1 viewer'; tasks → '<open> open' / '<done> of <n> done'; unknown id → throw
  return { headline: "?", detail: "Not written yet." };
}

// Fetches JSON with a time limit.
async function fetchJson(url, { fetchFn = apiFetch, timeoutMs = 2000 } = {}) {
  // TODO (stage 2): AbortController + setTimeout(abort, timeoutMs); await fetchFn(url, { signal }); !res.ok → Error('HTTP <status>'); AbortError → Error('Timed out after <ms> ms'); always clearTimeout
  return null;
}

// Loads every source; each result is ok or error on its own.
async function loadAll(sources, options = {}) {
  // TODO (stage 2): Promise.allSettled over the sources (fetchJson then toWidget); map to { id, title, state: 'ok', headline, detail } or { id, title, state: 'error', message }
  return [];
}

// Points one source at a failing endpoint.
function withOutage(sources, id) {
  // TODO (stage 3): a copy where the source with this id has path '/status/503' (no id → unchanged copy)
  return sources;
}

// One line about the dashboard's health.
function healthLine(results) {
  // TODO (stage 3): '<up> of <n> sources up' plus ' · down: <titles joined by ', '>' when any failed
  return "";
}

// The refresh time, in UTC so it reads the same everywhere.
function updatedLabel(date) {
  // TODO (stage 3): 'Updated hh:mm:ss UTC' using date.toISOString()
  return "";
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { SOURCES, toWidget, fetchJson, loadAll, withOutage, healthLine, updatedLabel };
}
