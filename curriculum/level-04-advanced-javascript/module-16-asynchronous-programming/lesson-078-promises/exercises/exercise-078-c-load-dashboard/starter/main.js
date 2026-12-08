// Provided loaders (fictional data):
const later = (ms, v, fail) => new Promise((res, rej) => setTimeout(() => (fail ? rej(new Error(v)) : res(v)), ms));
const loadSales = () => later(20, 1200);
const loadVisitors = () => later(10, 350);
const loadAlerts = () => later(15, "alerts service unavailable", true);
// Write loadDashboard(): run all three at the same time and resolve with
// { sales, visitors, alerts } where a failed part becomes null.
// Then print: "sales 1200 | visitors 350 | alerts n/a"
