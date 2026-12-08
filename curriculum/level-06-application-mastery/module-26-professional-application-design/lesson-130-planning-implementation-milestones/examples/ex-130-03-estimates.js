const tasks = [{ id: "booking API", b: 3, m: 5, w: 10 }, { id: "payments", b: 4, m: 6, w: 15 }, { id: "emails", b: 1, m: 2, w: 3 }];
let expected = 0, variance = 0;
for (const t of tasks) {
  const e = (t.b + 4 * t.m + t.w) / 6, sd = (t.w - t.b) / 6;
  expected += e; variance += sd * sd;
  console.log(t.id.padEnd(12), "expected", e.toFixed(1), "days");
}
const sd = Math.sqrt(variance);
console.log("total", expected.toFixed(1), "days; likely range", (expected - sd).toFixed(1), "to", (expected + sd).toFixed(1));
console.log("sum of 'likely' guesses only:", tasks.reduce((s, t) => s + t.m, 0), "days");
