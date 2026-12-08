const requests = [
  { url: "/api/products", status: 200, ms: 120, kb: 14 },
  { url: "/api/user", status: 401, ms: 40, kb: 1 },
  { url: "/img/hero.jpg", status: 200, ms: 900, kb: 640 },
  { url: "/api/orders", status: 500, ms: 300, kb: 2 },
  { url: "/app.js", status: 200, ms: 200, kb: 180 }
];
function summarize(list) {
  return {
    failed: list.filter((r) => r.status >= 400).map((r) => r.url),
    slowest: list.reduce((a, b) => (b.ms > a.ms ? b : a)).url,
    totalKb: list.reduce((s, r) => s + r.kb, 0)
  };
}
console.log(summarize(requests));
