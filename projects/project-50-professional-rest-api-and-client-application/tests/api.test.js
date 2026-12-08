// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const lib = Object.assign({}, require(path.join(__dirname, "../solution/api.js")));
const { ROLE_RANK, SEED, STATUSES, USERS, authenticate, compose, createApp, createProjectStore, matchPath, reply, requireRole, validateProject } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: compose runs middleware in order", () => {
  same((() => { const ctx = { trail: [] }; const r = compose([(c, next) => { c.trail.push('a'); const res = next(); c.trail.push('a2'); return res; }, (c) => { c.trail.push('b'); return reply(200, 'ok'); }])(ctx); return [r.status, ctx.trail, compose([])({}).status]; })(), [200, ["a", "b", "a2"], 404]);
});
test("Stage 1: authenticate", () => {
  same((() => { const ok = { req: { headers: { authorization: 'Bearer token-cy' } } }; const r1 = authenticate(ok, () => 'next'); const r2 = authenticate({ req: { headers: {} } }, () => 'next'); const r3 = authenticate({ req: { headers: { authorization: 'Bearer nope' } } }, () => 'next'); return [r1, ok.user.name, r2.status, r2.headers['WWW-Authenticate'], r3.body.error]; })(), ["next", "Cy Moreau", 401, "Bearer", "Sign in with a valid token."]);
});
test("Stage 1: requireRole", () => {
  same([requireRole('editor')({ user: { role: 'admin' } }, () => 'next'), requireRole('admin')({ user: { role: 'editor' } }, () => 'next').body.error], ["next", "Your role (editor) cannot do this."]);
});
test("Stage 2: Validating projects", () => {
  same([validateProject({ name: ' Docs site ' }), validateProject({ name: 'Go', status: 'later' }).errors, validateProject({ status: 'done' }, { partial: true }), validateProject(null).ok], [{"ok": true, "value": {"name": "Docs site", "status": "active"}}, {"name": "Name must be 3–80 characters.", "status": "Status must be active, paused or done."}, {"ok": true, "value": {"status": "done"}}, false]);
});
test("Stage 2: The project store", () => {
  same((() => { const s = createProjectStore(SEED); const p = s.create({ name: 'Docs', status: 'done', owner: 'Ben Ito' }); s.update(1, { status: 'done' }); return [p.id, s.list({ status: 'done' }).map((x) => x.id), s.remove(2), s.remove(2), s.update(9, {}), SEED[0].status]; })(), [3, [1, 3], true, false, null, "active"]);
});
test("Stage 3: Authentication and roles end to end", () => {
  same((() => { const app = createApp({ store: createProjectStore(SEED) }); const as = (token, method, url, body) => app.handle({ method, url, headers: token ? { authorization: 'Bearer ' + token } : {}, body: body === undefined ? null : JSON.stringify(body) }); return [as(null, 'GET', '/api/health').status, as(null, 'GET', '/api/projects').status, as('token-cy', 'GET', '/api/projects?status=paused').body.length, as('token-cy', 'POST', '/api/projects', { name: 'Docs' }).status, as('token-ben', 'POST', '/api/projects', { name: 'Docs' }).body, as('token-ben', 'DELETE', '/api/projects/3').status, as('token-ada', 'DELETE', '/api/projects/3').status]; })(), [200, 401, 1, 403, {"id": 3, "name": "Docs", "status": "active", "owner": "Ben Ito"}, 403, 204]);
});
test("Stage 3: Errors: 400, 404, 405, 422 and the log", () => {
  same((() => { const app = createApp({ store: createProjectStore(SEED) }); const h = { authorization: 'Bearer token-ada' }; const r = [app.handle({ method: 'POST', url: '/api/projects', headers: h, body: '{' }).status, app.handle({ method: 'PATCH', url: '/api/projects/1', headers: h, body: '{"status":"later"}' }).status, app.handle({ method: 'GET', url: '/api/nothing', headers: h }).status, app.handle({ method: 'PUT', url: '/api/projects/1', headers: h }).headers.Allow, app.handle({ method: 'DELETE', url: '/api/projects/7', headers: h }).body.error]; return [r, app.log.at(-1)]; })(), [[400, 422, 404, "PATCH, DELETE", "Project 7 not found"], {"method": "DELETE", "path": "/api/projects/7", "status": 404, "user": "Ada Park"}]);
});
test("Stage 3: A crash becomes a safe 500", () => {
  same((() => { const app = createApp({ store: { list() { throw new Error('disk on fire'); } } }); const r = app.handle({ method: 'GET', url: '/api/projects', headers: { authorization: 'Bearer token-ada' } }); return [r.status, r.body.error.includes('disk'), app.log[0].error]; })(), [500, false, "disk on fire"]);
});
