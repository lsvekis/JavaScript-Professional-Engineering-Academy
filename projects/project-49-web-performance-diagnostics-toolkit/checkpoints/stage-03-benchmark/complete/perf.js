// perf.js · performance analysis. Statistics for timings, a resource audit with concrete advice, a budget check and a micro-benchmark whose clock is passed in.

// A fictional page load: every file the browser requested.
const RESOURCES = [
  {
    "name": "index.html",
    "type": "document",
    "sizeKB": 18,
    "durationMs": 120,
    "renderBlocking": false
  },
  {
    "name": "styles.css",
    "type": "css",
    "sizeKB": 64,
    "durationMs": 210,
    "renderBlocking": true
  },
  {
    "name": "app-vendor.js",
    "type": "script",
    "sizeKB": 310,
    "durationMs": 640,
    "renderBlocking": true
  },
  {
    "name": "app.js",
    "type": "script",
    "sizeKB": 95,
    "durationMs": 180,
    "renderBlocking": false
  },
  {
    "name": "hero.jpg",
    "type": "image",
    "sizeKB": 480,
    "durationMs": 900,
    "renderBlocking": false
  },
  {
    "name": "logo.svg",
    "type": "image",
    "sizeKB": 6,
    "durationMs": 40,
    "renderBlocking": false
  },
  {
    "name": "inter.woff2",
    "type": "font",
    "sizeKB": 48,
    "durationMs": 160,
    "renderBlocking": false
  },
  {
    "name": "analytics.js",
    "type": "script",
    "sizeKB": 42,
    "durationMs": 1240,
    "renderBlocking": false
  }
];
const r2 = (n) => Math.round(n * 100) / 100;

// Summary statistics for a list of timings (ms).
function stats(samples) {
  if (samples.length === 0) return null;
  const s = [...samples].sort((a, b) => a - b);
  const n = s.length;
  const median = n % 2 ? s[(n - 1) / 2] : (s[n / 2 - 1] + s[n / 2]) / 2;
  return { count: n, min: s[0], max: s[n - 1], mean: r2(s.reduce((a, b) => a + b, 0) / n), median, p95: s[Math.ceil(0.95 * n) - 1] };
}

// 0.42 ms, 195.0 ms, 1.24 s
function formatMs(ms) {
  if (ms < 1) return ms.toFixed(2) + " ms";
  if (ms < 1000) return ms.toFixed(1) + " ms";
  return (ms / 1000).toFixed(2) + " s";
}

// Audits the resources and returns numbers plus concrete advice.
function analyzeResources(list) {
  const byType = {};
  const issues = [];
  for (const r of list) {
    byType[r.type] = (byType[r.type] || 0) + r.sizeKB;
    if (r.type === "script" && r.renderBlocking) issues.push("Load " + r.name + " with defer or async (it blocks rendering).");
    if (r.type === "script" && r.sizeKB > 250) issues.push("Split " + r.name + " (" + r.sizeKB + " KB); scripts over 250 KB delay interaction.");
    if (r.type === "image" && r.sizeKB > 200) issues.push("Compress " + r.name + " (" + r.sizeKB + " KB).");
    if (r.durationMs > 1000) issues.push(r.name + " took " + r.durationMs.toLocaleString("en-US") + " ms. Load it later or remove it.");
  }
  const slowest = [...list].sort((a, b) => b.durationMs - a.durationMs).slice(0, 3).map((r) => r.name);
  return { totalKB: list.reduce((s, r) => s + r.sizeKB, 0), requests: list.length, byType, slowest, issues };
}

// Compares the analysis with a budget.
function checkBudget(a, budget) {
  const rows = [
    ["Total size", a.totalKB, budget.totalKB, "KB"],
    ["JavaScript", a.byType.script || 0, budget.scriptKB, "KB"],
    ["Images", a.byType.image || 0, budget.imageKB, "KB"],
    ["Requests", a.requests, budget.requests, ""],
  ];
  return rows.map(([metric, actual, limit, unit]) => ({ metric, actual, limit, unit, ok: actual <= limit }));
}

// Times fn several times with the clock it is given.
function benchmark(fn, { iterations = 30, now = () => performance.now() } = {}) {
  fn();
  const samples = [];
  for (let i = 0; i < iterations; i++) {
    const t0 = now();
    fn();
    samples.push(now() - t0);
  }
  return samples;
}

// Which of two timing lists is faster, by median.
function compare(nameA, a, nameB, b) {
  const ma = stats(a).median;
  const mb = stats(b).median;
  const ratio = Math.max(ma, mb) / Math.max(Math.min(ma, mb), 1e-9);
  if (ratio < 1.1) return "No clear difference between " + nameA + " and " + nameB;
  return ma < mb ? nameA + " is " + ratio.toFixed(1) + "× faster than " + nameB : nameB + " is " + ratio.toFixed(1) + "× faster than " + nameA;
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { RESOURCES, r2, stats, formatMs, analyzeResources, checkBudget, benchmark, compare };
}
