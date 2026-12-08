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
  const p = pattern.split("/").filter(Boolean);
  const s = path.split("/").filter(Boolean);
  if (p.length !== s.length) return null;
  const params = {};
  for (let i = 0; i < p.length; i++) {
    if (p[i].startsWith(":")) params[p[i].slice(1)] = decodeURIComponent(s[i]);
    else if (p[i] !== s[i]) return null;
  }
  return params;
}

// Finds the route for a method and path.
function matchRoute(routes, method, path) {
  const hits = routes.map((r) => ({ r, params: matchPath(r.pattern, path) })).filter((h) => h.params);
  if (hits.length === 0) return { status: 404 };
  const hit = hits.find((h) => h.r.method === method);
  return hit ? { status: 200, name: hit.r.name, params: hit.params } : { status: 405, allow: hits.map((h) => h.r.method).join(", ") };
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
