// sloReport(requests, { availabilityTarget, latencyTargetMs, latencyPercentile })
//   requests: [{ status, ms }]; a request is "good" when status < 500.
//   availability = good / total, as a percentage with 2 decimals (e.g. "99.50%")
//   latency = the latencyPercentile (e.g. 95) value of ms using the nearest-rank method:
//     sorted[ceil(p / 100 * n) - 1]
//   errorBudget: allowed bad = (1 - availabilityTarget / 100) * total;
//     "used <bad> of <allowed rounded to 1 decimal> (<percent used, whole number>%)"
//   status: "ok" when availability >= target and latency <= latencyTargetMs, otherwise "breach: " + the failing parts
//     joined with " and " ("availability", "latency").
const requests = [];
for (let i = 0; i < 400; i++) requests.push({ status: i % 100 === 0 ? 503 : 200, ms: 40 + (i % 20) * 10 });
console.log(sloReport(requests, { availabilityTarget: 99.5, latencyTargetMs: 250, latencyPercentile: 95 }));
console.log(sloReport(requests, { availabilityTarget: 99.5, latencyTargetMs: 200, latencyPercentile: 95 }).status);
