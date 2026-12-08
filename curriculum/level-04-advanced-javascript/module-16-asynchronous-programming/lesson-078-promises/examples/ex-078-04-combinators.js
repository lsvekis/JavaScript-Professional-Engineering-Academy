const ok = (ms, v) => new Promise((r) => setTimeout(() => r(v), ms));
const fail = (ms, msg) => new Promise((_, j) => setTimeout(() => j(new Error(msg)), ms));
const values = await Promise.all([ok(20, "A"), ok(10, "B")]);
console.log("all:", values.join(","));
await Promise.all([ok(20, "A"), fail(10, "server down")]).catch((e) => console.log("all failed:", e.message));
const report = await Promise.allSettled([ok(10, "A"), fail(5, "timeout")]);
console.log("allSettled:", report.map((r) => r.status).join(","));
console.log("race:", await Promise.race([ok(30, "slow"), ok(5, "fast")]));
console.log("any:", await Promise.any([fail(5, "x"), ok(15, "backup")]));
