async function runPipeline(middleware, ctx) {
  const dispatch = async (i) => { if (i < middleware.length) await middleware[i](ctx, () => dispatch(i + 1)); };
  await dispatch(0);
  return ctx;
}
const steps = [];
const timer = async (ctx, next) => { steps.push("timer start"); await next(); steps.push("timer end"); ctx.headers["x-response-time"] = "3ms"; };
const logger = async (ctx, next) => { steps.push("log " + ctx.method + " " + ctx.path); await next(); steps.push("log status " + ctx.status); };
const handler = async (ctx) => { steps.push("handler"); ctx.status = 200; ctx.body = "ok"; };
runPipeline([timer, logger, handler], { method: "GET", path: "/", headers: {} }).then((ctx) => {
  console.log(steps.join(" → "));
  console.log(ctx.headers);
});
