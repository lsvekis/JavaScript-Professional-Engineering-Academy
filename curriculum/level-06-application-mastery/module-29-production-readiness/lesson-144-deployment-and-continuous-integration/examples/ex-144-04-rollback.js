function decide(stable, canary, { minRequests = 200, maxRatio = 2, maxRate = 0.02 } = {}) {
  if (canary.requests < minRequests) return "wait: not enough traffic (" + canary.requests + ")";
  const s = stable.errors / stable.requests, c = canary.errors / canary.requests;
  if (c > maxRate || c > s * maxRatio) return "rollback: canary " + (c * 100).toFixed(1) + "% vs stable " + (s * 100).toFixed(1) + "%";
  return "promote: canary " + (c * 100).toFixed(1) + "% errors";
}
const stable = { requests: 20000, errors: 60 };
console.log(decide(stable, { requests: 120, errors: 0 }));
console.log(decide(stable, { requests: 1000, errors: 4 }));
console.log(decide(stable, { requests: 1000, errors: 12 }));
