function sloReport(requests, { availabilityTarget, latencyTargetMs, latencyPercentile }) {
  const total = requests.length;
  const good = requests.filter((r) => r.status < 500).length;
  const bad = total - good;
  const availabilityPct = (good / total) * 100;
  const sorted = requests.map((r) => r.ms).sort((a, b) => a - b);
  const latency = sorted[Math.ceil((latencyPercentile / 100) * total) - 1];
  const allowed = (1 - availabilityTarget / 100) * total;
  const failing = [];
  if (availabilityPct < availabilityTarget) failing.push("availability");
  if (latency > latencyTargetMs) failing.push("latency");
  return {
    availability: availabilityPct.toFixed(2) + "%",
    latency,
    errorBudget: "used " + bad + " of " + allowed.toFixed(1) + " (" + Math.round((bad / allowed) * 100) + "%)",
    status: failing.length ? "breach: " + failing.join(" and ") : "ok"
  };
}
const requests = [];
for (let i = 0; i < 400; i++) requests.push({ status: i % 100 === 0 ? 503 : 200, ms: 40 + (i % 20) * 10 });
console.log(sloReport(requests, { availabilityTarget: 99.5, latencyTargetMs: 250, latencyPercentile: 95 }));
console.log(sloReport(requests, { availabilityTarget: 99.5, latencyTargetMs: 200, latencyPercentile: 95 }).status);
