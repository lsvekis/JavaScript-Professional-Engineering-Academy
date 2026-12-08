const tokens = { "token-ada": { name: "Ada", role: "admin" }, "token-sam": { name: "Sam", role: "staff" } };
const requireUser = (ctx, next) => {
  const token = (ctx.headers.authorization || "").replace(/^Bearer /, "");
  ctx.user = tokens[token];
  if (!ctx.user) { ctx.status = 401; ctx.body = "Sign in first"; return; }
  return next();
};
const requireRole = (role) => (ctx, next) => {
  if (ctx.user.role !== role) { ctx.status = 403; ctx.body = "Admins only"; return; }
  return next();
};
const handler = (ctx) => { ctx.status = 200; ctx.body = "Report for " + ctx.user.name; };
function run(chain, ctx) { const go = (i) => chain[i] && chain[i](ctx, () => go(i + 1)); go(0); return ctx.status + " " + ctx.body; }
for (const auth of [undefined, "Bearer token-sam", "Bearer token-ada"]) console.log(run([requireUser, requireRole("admin"), handler], { headers: { authorization: auth } }));
