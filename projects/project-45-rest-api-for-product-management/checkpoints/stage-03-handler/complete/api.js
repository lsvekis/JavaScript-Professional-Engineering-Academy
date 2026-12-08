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
  if (!input || typeof input !== "object" || Array.isArray(input)) return { ok: false, errors: { body: "Send a JSON object." } };
  const errors = {};
  const value = {};
  const has = (k) => input[k] !== undefined;
  if (has("name") || !partial) {
    const name = typeof input.name === "string" ? input.name.trim() : "";
    if (name.length < 1 || name.length > 60) errors.name = "Name is required (1–60 characters).";
    else value.name = name;
  }
  if (has("price") || !partial) {
    if (typeof input.price !== "number" || !(input.price >= 0)) errors.price = "Price must be a number of at least 0.";
    else value.price = input.price;
  }
  if (has("stock") || !partial) {
    if (!Number.isInteger(input.stock) || input.stock < 0) errors.stock = "Stock must be a whole number of at least 0.";
    else value.stock = input.stock;
  }
  if (has("category")) {
    if (typeof input.category !== "string" || !input.category.trim()) errors.category = "Category must be text.";
    else value.category = input.category.trim();
  } else if (!partial) value.category = "other";
  return Object.keys(errors).length ? { ok: false, errors } : { ok: true, value };
}

// An in-memory store. Each call returns copies so callers cannot change the stored items.
function createStore(seed) {
  let items = seed.map((p) => ({ ...p }));
  let nextId = items.reduce((max, p) => Math.max(max, p.id), 0) + 1;
  return {
    list({ category, limit, page = 1 } = {}) {
      const all = items.filter((p) => !category || p.category === category);
      const shown = limit ? all.slice((page - 1) * limit, page * limit) : all;
      return { items: shown.map((p) => ({ ...p })), total: all.length };
    },
    get(id) {
      const p = items.find((x) => x.id === id);
      return p ? { ...p } : null;
    },
    create(data) {
      const p = { id: nextId++, ...data };
      items.push(p);
      return { ...p };
    },
    update(id, data) {
      const p = items.find((x) => x.id === id);
      if (!p) return null;
      Object.assign(p, data, { id });
      return { ...p };
    },
    remove(id) {
      const before = items.length;
      items = items.filter((x) => x.id !== id);
      return items.length < before;
    },
  };
}

// The whole API: { method, url, body } → { status, headers, body }.
function handle(req, store) {
  const url = new URL(req.url, "http://localhost");
  const path = url.pathname.replace(/\/+$/, "") || "/";
  const m = matchRoute(ROUTES, req.method, path);
  if (m.status === 404) return reply(404, { error: "No route for " + path });
  if (m.status === 405) return reply(405, { error: req.method + " is not allowed on " + path }, { Allow: m.allow });
  const id = Number(m.params.id);
  const notFound = () => reply(404, { error: "Product " + m.params.id + " not found" });
  let body = null;
  if (req.method === "POST" || req.method === "PATCH") {
    try {
      body = JSON.parse(req.body || "");
    } catch (e) {
      return reply(400, { error: "The body must be valid JSON." });
    }
  }
  if (m.name === "health") return reply(200, { status: "ok" });
  if (m.name === "list") {
    const limit = url.searchParams.has("limit") ? Number(url.searchParams.get("limit")) : undefined;
    if (limit !== undefined && !(Number.isInteger(limit) && limit > 0)) return reply(400, { error: "limit must be a positive whole number." });
    const { items, total } = store.list({ category: url.searchParams.get("category") || undefined, limit, page: Number(url.searchParams.get("page")) || 1 });
    return reply(200, items, { "X-Total-Count": String(total) });
  }
  if (m.name === "read") return store.get(id) ? reply(200, store.get(id)) : notFound();
  if (m.name === "create") {
    const v = validateProduct(body);
    if (!v.ok) return reply(422, { error: "Validation failed", fields: v.errors });
    const p = store.create(v.value);
    return reply(201, p, { Location: "/products/" + p.id });
  }
  if (m.name === "update") {
    if (!store.get(id)) return notFound();
    const v = validateProduct(body, { partial: true });
    if (!v.ok) return reply(422, { error: "Validation failed", fields: v.errors });
    return reply(200, store.update(id, v.value));
  }
  return store.remove(id) ? reply(204, undefined) : notFound();
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { ROUTES, SEED, reply, matchPath, matchRoute, validateProduct, createStore, handle };
}
