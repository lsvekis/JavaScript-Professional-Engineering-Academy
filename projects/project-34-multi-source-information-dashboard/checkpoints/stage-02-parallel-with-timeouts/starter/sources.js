// sources.js · dashboard sources. Turns API data into widgets, fetches with a timeout and reports which sources are up.

const SOURCES = [
  { id: "weather", title: "Weather", path: "/weather?city=Toronto" },
  { id: "stock", title: "Stock", path: "/products?inStock=true&sort=price" },
  { id: "team", title: "Team", path: "/users" },
  { id: "tasks", title: "Tasks", path: "/todos" },
];

// Turns one source's JSON into { headline, detail }.
function toWidget(id, data) {
  if (id === "weather") return { headline: data.temp + " °" + data.units, detail: data.city + ", " + data.condition };
  if (id === "stock") {
    const cheapest = data[0];
    return { headline: data.length + " in stock", detail: cheapest ? "Cheapest: " + cheapest.name + " ($" + cheapest.price.toFixed(2) + ")" : "Nothing in stock" };
  }
  if (id === "team") {
    const counts = new Map();
    for (const u of data) counts.set(u.role, (counts.get(u.role) || 0) + 1);
    return { headline: data.length + " people", detail: [...counts].map(([role, n]) => n + " " + role).join(", ") };
  }
  if (id === "tasks") {
    const done = data.filter((t) => t.done).length;
    return { headline: data.length - done + " open", detail: done + " of " + data.length + " done" };
  }
  throw new Error("Unknown source " + id);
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
