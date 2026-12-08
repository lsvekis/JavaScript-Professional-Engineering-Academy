function rateLimit({ limit, windowMs, now }) {
  const clients = new Map();
  return (ctx, next) => {
    const t = now();
    let entry = clients.get(ctx.ip);
    if (!entry || t - entry.start >= windowMs) { entry = { start: t, count: 0 }; clients.set(ctx.ip, entry); }
    if (entry.count >= limit) {
      ctx.status = 429; ctx.body = "Too many requests";
      ctx.headers["retry-after"] = String(Math.ceil((entry.start + windowMs - t) / 1000));
      return;
    }
    entry.count++;
    ctx.headers["x-ratelimit-remaining"] = String(limit - entry.count);
    return next();
  };
}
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
