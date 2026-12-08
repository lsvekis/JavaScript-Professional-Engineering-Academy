const trace = [];
setTimeout(() => trace.push("task"), 0);
trace.push("sync");
Promise.resolve().then(() => trace.push("micro"));
async function run() {
  trace.push("async start");
  await null;
  trace.push("async end");
}
run();
await new Promise((r) => setTimeout(r, 10));
console.log(trace.join(", "));
