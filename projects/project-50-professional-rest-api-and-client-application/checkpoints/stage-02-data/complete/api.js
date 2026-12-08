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
  // TODO (stage 3): routes with their own middleware; a router (404 / 405 + Allow); a pipeline compose([errorBoundary, logger, parseBody, router]); return { handle(req), log }
  return { log: [], handle: () => reply(501, { error: "createApp is not written yet." }) };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { USERS, ROLE_RANK, STATUSES, SEED, reply, matchPath, compose, authenticate, requireRole, validateProject, createProjectStore, createApp };
}
