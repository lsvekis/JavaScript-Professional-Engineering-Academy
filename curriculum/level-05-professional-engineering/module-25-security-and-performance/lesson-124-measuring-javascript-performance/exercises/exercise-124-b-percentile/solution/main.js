function percentile(values, p) {
  if (!values.length) return null;
  const sorted = [...values].sort((a, b) => a - b);
  const rank = Math.max(1, Math.ceil((p / 100) * sorted.length));
  return sorted[rank - 1];
}
const latencies = [120, 85, 95, 300, 110, 90, 105, 100, 98, 1500];
console.log(percentile(latencies, 50), percentile(latencies, 90), percentile(latencies, 99), percentile([], 50));
