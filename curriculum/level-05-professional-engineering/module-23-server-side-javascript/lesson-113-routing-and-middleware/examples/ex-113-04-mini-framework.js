function createApp() {
  const middleware = [], routes = [];
  const app = {
    use: (fn) => { middleware.push(fn); return app; },
    route: (method, pattern, handler) => { const keys = []; const re = new RegExp("^" + pattern.replace(/:(\w+)/g, (_, k) => (keys.push(k), "([^/]+)")) + "$"); routes.push({ method, re, keys, handler }); return app; },
    server: () => academy.createServer(async (req, res) => {
      const ctx = { req, method: req.method, path: new URL(req.url, "http://x").pathname, status: 404, body: { error: "Not found" }, params: {} };
      const router = async () => {
        const hits = routes.filter((r) => r.re.test(ctx.path));
        const r = hits.find((h) => h.method === ctx.method);
        if (!r) { if (hits.length) { ctx.status = 405; ctx.body = { error: "Method not allowed" }; } return; }
        r.keys.forEach((k, i) => (ctx.params[k] = ctx.path.match(r.re)[i + 1]));
        ctx.status = 200; await r.handler(ctx);
      };
      const chain = [...middleware, router];
      const dispatch = (i) => chain[i] ? Promise.resolve(chain[i](ctx, () => dispatch(i + 1))) : Promise.resolve();
      await dispatch(0);
      res.statusCode = ctx.status; res.setHeader("Content-Type", "application/json"); res.end(JSON.stringify(ctx.body));
    })
  };
  return app;
}
const log = [];
const app = createApp()
  .use(async (ctx, next) => { try { await next(); } catch (e) { ctx.status = 500; ctx.body = { error: "Internal error" }; log.push("logged: " + e.message); } })
  .use(async (ctx, next) => { await next(); log.push(ctx.method + " " + ctx.path + " " + ctx.status); })
  .route("GET", "/products/:id", (ctx) => { ctx.body = { id: Number(ctx.params.id) }; })
  .route("GET", "/boom", () => { throw new Error("database offline"); });
const server = app.server();
(async () => {
  for (const [m, u] of [["GET", "/products/5"], ["POST", "/products/5"], ["GET", "/nope"], ["GET", "/boom"]]) { const r = await server.request(m, u); console.log(r.status, r.body); }
  console.log(log.join(" | "));
})();
