const later = (ms, v, fail) => new Promise((res, rej) => setTimeout(() => (fail ? rej(new Error(v)) : res(v)), ms));
const loadSales = () => later(20, 1200);
const loadVisitors = () => later(10, 350);
const loadAlerts = () => later(15, "alerts service unavailable", true);
function loadDashboard() {
  const val = (r) => (r.status === "fulfilled" ? r.value : null);
  return Promise.allSettled([loadSales(), loadVisitors(), loadAlerts()])
    .then(([s, v, a]) => ({ sales: val(s), visitors: val(v), alerts: val(a) }));
}
const d = await loadDashboard();
console.log("sales " + d.sales + " | visitors " + d.visitors + " | alerts " + (d.alerts ?? "n/a"));
