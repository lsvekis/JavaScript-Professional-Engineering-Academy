// percentile(values, p) uses the nearest-rank method:
//   sort ascending; rank = Math.ceil(p / 100 * n); return sorted[rank - 1] (rank at least 1)
//   an empty array returns null; do not change the input array
const latencies = [120, 85, 95, 300, 110, 90, 105, 100, 98, 1500];
console.log(percentile(latencies, 50), percentile(latencies, 90), percentile(latencies, 99), percentile([], 50));
