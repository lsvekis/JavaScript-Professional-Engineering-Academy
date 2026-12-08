// api.js · the Project Tracker API: middleware (error boundary, logging, body parsing, authentication, roles), validation, a store and a router. A pure handle(request) function that server.js serves over HTTP.

// Fictional practice tokens. A real API issues tokens at sign-in and stores only their hashes.
const USERS = {
  "token-ada": { id: 1, name: "Ada Park", role: "admin" },
  "token-ben": { id: 2, name: "Ben Ito", role: "editor" },
  "token-cy": { id: 3, name: "Cy Moreau", role: "viewer" },
};
const ROLE_RANK = { viewer: 1, editor: 2, admin: 3 };
const STATUSES = ["active", "paused", "done"];
const SEED = [
  { id: 1, name: "Website refresh", status: "active", owner: "Ada Park" },
  { id: 2, name: "Mobile app", status: "paused", owner: "Ben Ito" },
];
const reply = (status, body, headers = {}) => ({ status, headers, body });
// "/api/projects/:id" against "/api/projects/7" → { id: "7" } or null (from Project 45).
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

// Chains middleware: each one gets (ctx, next) and either answers or returns next().
function compose(middleware) {
  return (ctx) => {
    const run = (i) => (i < middleware.length ? middleware[i](ctx, () => run(i + 1)) : reply(404, { error: "Not found" }));
    return run(0);
  };
}

// Who is calling? Sets ctx.user or answers 401.
function authenticate(ctx, next) {
  const m = /^Bearer (\S+)$/.exec((ctx.req.headers && ctx.req.headers.authorization) || "");
  const user = m && USERS[m[1]];
  if (!user) return reply(401, { error: "Sign in with a valid token." }, { "WWW-Authenticate": "Bearer" });
  ctx.user = user;
  return next();
}

// Only users with at least this role may continue.
function requireRole(role) {
  return (ctx, next) => (ROLE_RANK[ctx.user.role] >= ROLE_RANK[role] ? next() : reply(403, { error: "Your role (" + ctx.user.role + ") cannot do this." }));
}

// Checks project data. partial: true checks only the fields sent (PATCH).
function validateProject(input, { partial = false } = {}) {
  if (!input || typeof input !== "object" || Array.isArray(input)) return { ok: false, errors: { body: "Send a JSON object." } };
  const errors = {};
  const value = {};
  if (input.name !== undefined || !partial) {
    const name = typeof input.name === "string" ? input.name.trim() : "";
    if (name.length < 3 || name.length > 80) errors.name = "Name must be 3–80 characters.";
    else value.name = name;
  }
  if (input.status !== undefined) {
    if (!STATUSES.includes(input.status)) errors.status = "Status must be active, paused or done.";
    else value.status = input.status;
  } else if (!partial) value.status = "active";
  return Object.keys(errors).length ? { ok: false, errors } : { ok: true, value };
}

// In-memory project storage. Returns copies.
function createProjectStore(seed) {
  let items = seed.map((p) => ({ ...p }));
  let nextId = items.reduce((m, p) => Math.max(m, p.id), 0) + 1;
  return {
    list({ status } = {}) {
      return items.filter((p) => !status || p.status === status).map((p) => ({ ...p }));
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
      const n = items.length;
      items = items.filter((x) => x.id !== id);
      return items.length < n;
    },
  };
}

// The whole API. handle({ method, url, headers, body }) → { status, headers, body }.
function createApp({ store, log = [] }) {
  const notFound = (ctx) => reply(404, { error: "Project " + ctx.params.id + " not found" });
  const routes = [
    ["GET", "/api/health", [], () => reply(200, { status: "ok" })],
    ["GET", "/api/me", [authenticate], (ctx) => reply(200, ctx.user)],
    ["GET", "/api/projects", [authenticate], (ctx) => reply(200, store.list({ status: ctx.query.status }))],
    ["POST", "/api/projects", [authenticate, requireRole("editor")], (ctx) => {
      const v = validateProject(ctx.body);
      if (!v.ok) return reply(422, { error: "Validation failed", fields: v.errors });
      const p = store.create({ ...v.value, owner: ctx.user.name });
      return reply(201, p, { Location: "/api/projects/" + p.id });
    }],
    ["PATCH", "/api/projects/:id", [authenticate, requireRole("editor")], (ctx) => {
      if (!store.get(Number(ctx.params.id))) return notFound(ctx);
      const v = validateProject(ctx.body, { partial: true });
      if (!v.ok) return reply(422, { error: "Validation failed", fields: v.errors });
      return reply(200, store.update(Number(ctx.params.id), v.value));
    }],
    ["DELETE", "/api/projects/:id", [authenticate, requireRole("admin")], (ctx) => (store.remove(Number(ctx.params.id)) ? reply(204, undefined) : notFound(ctx))],
  ];
  const router = (ctx) => {
    const path = ctx.url.pathname.replace(/\/+$/, "");
    const hits = routes.map((r) => [r, matchPath(r[1], path)]).filter(([, params]) => params);
    if (hits.length === 0) return reply(404, { error: "No route for " + path });
    const hit = hits.find(([r]) => r[0] === ctx.req.method);
    if (!hit) return reply(405, { error: ctx.req.method + " is not allowed on " + path }, { Allow: hits.map(([r]) => r[0]).join(", ") });
    ctx.params = hit[1];
    return compose([...hit[0][2], hit[0][3]])(ctx);
  };
  const parseBody = (ctx, next) => {
    if (ctx.req.method === "POST" || ctx.req.method === "PATCH") {
      try {
        ctx.body = JSON.parse(ctx.req.body || "");
      } catch (e) {
        return reply(400, { error: "The body must be valid JSON." });
      }
    }
    return next();
  };
  const logger = (ctx, next) => {
    const res = next();
    log.push({ method: ctx.req.method, path: ctx.url.pathname, status: res.status, user: ctx.user ? ctx.user.name : null });
    return res;
  };
  const errorBoundary = (ctx, next) => {
    try {
      return next();
    } catch (e) {
      log.push({ method: ctx.req.method, path: ctx.url.pathname, status: 500, user: null, error: e.message });
      return reply(500, { error: "Something went wrong. Please try again later." });
    }
  };
  const pipeline = compose([errorBoundary, logger, parseBody, router]);
  return {
    log,
    handle(req) {
      const url = new URL(req.url, "http://localhost");
      return pipeline({ req: { headers: {}, ...req }, url, query: Object.fromEntries(url.searchParams), params: {} });
    },
  };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { USERS, ROLE_RANK, STATUSES, SEED, reply, matchPath, compose, authenticate, requireRole, validateProject, createProjectStore, createApp };
}
