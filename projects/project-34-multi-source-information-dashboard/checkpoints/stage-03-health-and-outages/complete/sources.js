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
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), timeoutMs);
  try {
    const res = await fetchFn(url, { signal: controller.signal });
    if (!res.ok) throw new Error("HTTP " + res.status);
    return await res.json();
  } catch (e) {
    if (e.name === "AbortError") throw new Error("Timed out after " + timeoutMs + " ms");
    throw e;
  } finally {
    clearTimeout(timer);
  }
}

// Loads every source; each result is ok or error on its own.
async function loadAll(sources, options = {}) {
  const outcomes = await Promise.allSettled(sources.map((s) => fetchJson(API_BASE + s.path, options).then((data) => toWidget(s.id, data))));
  return outcomes.map((o, i) => {
    const { id, title } = sources[i];
    return o.status === "fulfilled" ? { id, title, state: "ok", ...o.value } : { id, title, state: "error", message: o.reason.message };
  });
}

// Points one source at a failing endpoint.
function withOutage(sources, id) {
  return sources.map((s) => (s.id === id ? { ...s, path: "/status/503" } : s));
}

// One line about the dashboard's health.
function healthLine(results) {
  const down = results.filter((r) => r.state !== "ok").map((r) => r.title);
  return results.length - down.length + " of " + results.length + " sources up" + (down.length ? " · down: " + down.join(", ") : "");
}

// The refresh time, in UTC so it reads the same everywhere.
function updatedLabel(date) {
  return "Updated " + date.toISOString().slice(11, 19) + " UTC";
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { SOURCES, toWidget, fetchJson, loadAll, withOutage, healthLine, updatedLabel };
}
