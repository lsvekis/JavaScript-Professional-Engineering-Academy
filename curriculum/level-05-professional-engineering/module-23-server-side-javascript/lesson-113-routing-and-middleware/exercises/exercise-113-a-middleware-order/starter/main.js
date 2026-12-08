const parseJson = (ctx, next) => { ctx.body = JSON.parse(ctx.raw); return next(); };
const createOrder = (ctx, next) => { ctx.result = "order for " + (ctx.body ? ctx.body.item : "nothing"); return next(); };
const chain = [createOrder, parseJson];
function run(chain, ctx) { const go = (i) => chain[i] ? chain[i](ctx, () => go(i + 1)) : undefined; go(0); return ctx; }
console.log(run(chain, { raw: '{"item":"lamp"}' }).result);
