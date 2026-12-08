// api.js · a REST API as a pure function: handle(request, store) returns { status, headers, body }. A router with :params, validation and an in-memory store.

const ROUTES = [
  { method: "GET", pattern: "/health", name: "health" },
  { method: "GET", pattern: "/products", name: "list" },
  { method: "POST", pattern: "/products", name: "create" },
  { method: "GET", pattern: "/products/:id", name: "read" },
  { method: "PATCH", pattern: "/products/:id", name: "update" },
  { method: "DELETE", pattern: "/products/:id", name: "remove" },
];
// Fictional starting data.
const SEED = [
  { id: 1, name: "Desk lamp", price: 24.99, category: "home", stock: 12 },
  { id: 2, name: "Notebook", price: 4.5, category: "office", stock: 40 },
  { id: 3, name: "Water bottle", price: 12, category: "outdoor", stock: 0 },
];
// A response object.
const reply = (status, body, headers = {}) => ({ status, headers, body });

// Matches "/products/:id" against "/products/7" → { id: "7" }, or null.
function matchPath(pattern, path) {
  // TODO (stage 1): split pattern and path on '/'; same length; ':name' segments capture decodeURIComponent(value); other segments must be equal; return params or null
  return null;
}

// Finds the route for a method and path.
function matchRoute(routes, method, path) {
  // TODO (stage 1): routes whose pattern matches the path; none → { status: 404 }; one with this method → { status: 200, name, params }; otherwise { status: 405, allow: 'GET, PATCH, DELETE' }
  return { status: 404 };
}

// Validates product data. partial: true checks only the fields that are present (for PATCH).
function validateProduct(input, { partial = false } = {}) {
  // TODO (stage 2): input must be an object; check name (string, 1–60 after trim), price (number >= 0), stock (integer >= 0), category (string) — in partial mode only the fields present; return { ok: true, value } or { ok: false, errors }
  return { ok: false, errors: { body: "Not written yet." } };
}

// An in-memory store. Each call returns copies so callers cannot change the stored items.
function createStore(seed) {
  // TODO (stage 2): keep a private copy of the items and nextId; list({ category, limit, page }) → { items, total }; get; create (adds id); update (merges, null when missing); remove (true/false)
  return null;
}

// The whole API: { method, url, body } → { status, headers, body }.
function handle(req, store) {
  // TODO (stage 3): new URL(req.url, 'http://localhost'); route (404 / 405 with Allow); parse JSON for POST/PATCH (400); then health, list (limit must be a positive whole number, X-Total-Count), read, create (422 / 201 + Location), update (404 / 422 / 200), remove (204 / 404)
  return reply(501, { error: "handle is not written yet." });
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { ROUTES, SEED, reply, matchPath, matchRoute, validateProduct, createStore, handle };
}
