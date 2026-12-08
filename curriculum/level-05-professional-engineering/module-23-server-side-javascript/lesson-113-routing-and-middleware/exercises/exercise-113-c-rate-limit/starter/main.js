// rateLimit({ limit, windowMs, now }) returns middleware (ctx, next).
//   Clients are identified by ctx.ip. now() returns the current time in ms (injected so tests control time).
//   Within a window starting at a client's first request, allow `limit` requests; after that set
//   ctx.status = 429, ctx.body = "Too many requests", ctx.headers["retry-after"] = seconds until the window ends (rounded up)
//   and do not call next(). When the window has passed, start a new one.
//   Allowed requests set ctx.headers["x-ratelimit-remaining"] to the requests left, then call next().
let time = 0;
const limiter = rateLimit({ limit: 2, windowMs: 10000, now: () => time });
const handle = (ip) => { const ctx = { ip, headers: {}, status: 200, body: "ok" }; limiter(ctx, () => {}); return ctx.status + " " + JSON.stringify(ctx.headers); };
console.log(handle("1.1.1.1"));
console.log(handle("1.1.1.1"));
time = 4000;
console.log(handle("1.1.1.1"));
console.log(handle("2.2.2.2"));
time = 10000;
console.log(handle("1.1.1.1"));
