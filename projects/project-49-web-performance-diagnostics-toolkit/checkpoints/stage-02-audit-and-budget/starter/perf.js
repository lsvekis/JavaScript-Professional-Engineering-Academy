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
  // TODO (stage 2): totalKB, requests, byType (KB per type), slowest (3 names by durationMs) and issues: for each resource in order, check blocking script, script > 250 KB, image > 200 KB, duration > 1000 ms
  return { totalKB: 0, requests: 0, byType: {}, slowest: [], issues: [] };
}

// Compares the analysis with a budget.
function checkBudget(a, budget) {
  // TODO (stage 2): four rows: Total size, JavaScript (byType.script), Images (byType.image), Requests; each { metric, actual, limit, unit, ok: actual <= limit }
  return [];
}

// Times fn several times with the clock it is given.
function benchmark(fn, { iterations = 30, now = () => performance.now() } = {}) {
  // TODO (stage 3): run fn once to warm up, then iterations times: t0 = now(); fn(); push now() − t0
  return [];
}

// Which of two timing lists is faster, by median.
function compare(nameA, a, nameB, b) {
  // TODO (stage 3): compare medians: within 10% → 'No clear difference between A and B'; otherwise '<faster> is n.n× faster than <slower>'
  return "";
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { RESOURCES, r2, stats, formatMs, analyzeResources, checkBudget, benchmark, compare };
}
