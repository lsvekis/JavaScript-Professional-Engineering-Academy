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
  // TODO (stage 1): return (ctx) => run(0) where run(i) calls middleware[i](ctx, () => run(i + 1)); past the end answer 404
  return () => reply(501, { error: "compose is not written yet." });
}

// Who is calling? Sets ctx.user or answers 401.
function authenticate(ctx, next) {
  // TODO (stage 1): match /^Bearer (\S+)$/ on ctx.req.headers.authorization; unknown → 401 { error: 'Sign in with a valid token.' } with WWW-Authenticate: Bearer; otherwise set ctx.user and return next()
  return next();
}

// Only users with at least this role may continue.
function requireRole(role) {
  // TODO (stage 1): return middleware that calls next() when ROLE_RANK of ctx.user.role >= ROLE_RANK[role], otherwise 403 'Your role (<role>) cannot do this.'
  return (ctx, next) => next();
}

// Checks project data. partial: true checks only the fields sent (PATCH).
function validateProject(input, { partial = false } = {}) {
  // TODO (stage 2): input must be an object; name 3–80 characters after trim; status one of STATUSES (default 'active' unless partial); return { ok, value } or { ok: false, errors }
  return { ok: false, errors: { body: "Not written yet." } };
}

// In-memory project storage. Returns copies.
function createProjectStore(seed) {
  // TODO (stage 2): private items and nextId; list({ status }) copies; get; create(data) with the next id; update(id, data) or null; remove(id) true/false
  return null;
}

// The whole API. handle({ method, url, headers, body }) → { status, headers, body }.
function createApp({ store, log = [] }) {
  // TODO (stage 3): routes with their own middleware; a router (404 / 405 + Allow); a pipeline compose([errorBoundary, logger, parseBody, router]); return { handle(req), log }
  return { log: [], handle: () => reply(501, { error: "createApp is not written yet." }) };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { USERS, ROLE_RANK, STATUSES, SEED, reply, matchPath, compose, authenticate, requireRole, validateProject, createProjectStore, createApp };
}
