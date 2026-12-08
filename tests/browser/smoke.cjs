// Loads every built page, waits for hydration and reports console errors and failed requests.
// Usage: node tests/browser/smoke.cjs [baseUrl]   (serve dist/ first, e.g. python3 -m http.server 8765)
const { chromium } = require("playwright");
const fs = require("fs"), path = require("path");
const BASE = process.argv[2] || "http://localhost:8765/javascript-professional-academy/";
const DIST = path.join(__dirname, "../../dist/javascript-professional-academy");
const pages = [];
(function walk(d, rel) { for (const e of fs.readdirSync(d, { withFileTypes: true })) { if (e.isDirectory()) { if (!["assets", "downloads", "sandbox"].includes(e.name)) walk(path.join(d, e.name), rel + e.name + "/"); } else if (e.name === "index.html") pages.push(rel); } })(DIST, "");
(async () => {
  const browser = await chromium.launch();
  let fail = 0; const results = [];
  for (const p of pages) {
    const ctx = await browser.newContext(); const page = await ctx.newPage(); const errs = [];
    page.on("pageerror", (e) => errs.push("pageerror: " + e.message));
    page.on("console", (m) => { if (m.type() === "error") errs.push("console: " + m.text()); });
    page.on("requestfailed", (r) => errs.push("request failed: " + r.url()));
    page.on("response", (r) => { if (r.status() >= 400) errs.push("HTTP " + r.status() + ": " + r.url()); });
    await page.goto(BASE + p, { waitUntil: "load" });
    let hydrated = true;
    try { await page.waitForFunction(() => document.documentElement.dataset.hydrated === "true", null, { timeout: 15000 }); } catch (e) { hydrated = false; errs.push("not hydrated within 15 s"); }
    await page.waitForTimeout(300);
    const ok = hydrated && !errs.length; if (!ok) fail++;
    results.push({ page: p || "/", ok, errs });
    console.log((ok ? "PASS " : "FAIL ") + (p || "/") + (errs.length ? "\n   " + errs.slice(0, 6).join("\n   ") : ""));
    await ctx.close();
  }
  await browser.close();
  console.log(`\nSmoke: ${pages.length - fail} of ${pages.length} pages load and hydrate without errors.`);
  fs.mkdirSync(path.join(__dirname, "../../reports"), { recursive: true });
  fs.writeFileSync(path.join(__dirname, "../../reports/browser-smoke.json"), JSON.stringify({ when: new Date().toISOString(), pages: pages.length, failed: fail, results }, null, 1));
  process.exit(fail ? 1 : 0);
})();
