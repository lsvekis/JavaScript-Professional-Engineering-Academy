// Node checks for projects: worker stages and logic tests run with the academy engine;
// DOM stages are checked by the browser suite (tests/browser/*.cjs).
import { createRequire } from "node:module";
import fs from "node:fs";
import path from "node:path";
import { loadAll, ROOT } from "./lib/content.mjs";
const require = createRequire(import.meta.url);
const engine = require("./lib/engine.cjs");
const domEngine = require("./lib/dom-engine.cjs");
const ONLY = process.argv.slice(2).filter((a) => /^project-\d+$/.test(a));
const { projects } = loadAll();
let pass = 0, fail = 0; const lines = [];
const rd = (p) => fs.readFileSync(path.join(ROOT, p), "utf8");
const say = (ok, msg) => { ok ? pass++ : fail++; lines.push((ok ? "  ✓ " : "  ✗ ") + msg); };
for (const p of projects) {
  if (ONLY.length && !ONLY.includes(p.id)) continue;
  for (const s of p.stages || []) {
    const t = JSON.parse(rd(p.path + "/" + s.dir + "/tests.json"));
    const files = (kind) => (s.scripts || ["main.js"]).map((f) => rd(p.path + "/" + s.dir + "/" + kind + "/" + f)).join("\n");
    if (s.env === "worker") {
      const c = await engine.run(files("complete"), { tests: t.tests });
      const st = await engine.run(files("starter"), { tests: t.tests });
      say(c.tests.every((x) => x.pass), `${p.id} stage ${s.n} complete passes (${c.tests.filter((x) => x.pass).length}/${c.tests.length})` + (c.tests.every((x) => x.pass) ? "" : " " + JSON.stringify(c.tests.filter((x) => !x.pass).map((x) => x.name + ": " + x.actual))));
      say(st.tests.some((x) => !x.pass), `${p.id} stage ${s.n} starter does not already pass`);
    }
    if (s.env === "dom" && t.tests && t.tests.length) {
      // page (acceptance) tests in headless Chromium with the site's sandbox code: complete passes, starter does not
      const page = (kind) => { const doc = rd(p.path + "/" + s.dir + "/" + kind + "/index.html"); const body = (/<body[^>]*>([\s\S]*)<\/body>/i.exec(doc) || [null, doc])[1].replace(/<script\b[^>]*>[\s\S]*?<\/script>/gi, ""); return { html: body, css: rd(p.path + "/" + s.dir + "/" + kind + "/style.css"), js: files(kind) }; };
      const c = page("complete"), sp = page("starter");
      const rc = await domEngine.run(c.js, { tests: t.tests, html: c.html, css: c.css });
      if (rc) {
        say(rc.tests.every((x) => x.pass) && !rc.error, `${p.id} stage ${s.n} page tests pass on complete (${rc.tests.filter((x) => x.pass).length}/${rc.tests.length})` + (rc.tests.every((x) => x.pass) && !rc.error ? "" : " " + JSON.stringify(rc.tests.filter((x) => !x.pass).map((x) => x.name + ": " + x.actual)) + (rc.error ? " error: " + rc.error.message : "")));
        const logicFiles = (s.scripts || []).filter((f) => f !== "app.js");
        const logicSame = logicFiles.every((f) => rd(p.path + "/" + s.dir + "/starter/" + f) === rd(p.path + "/" + s.dir + "/complete/" + f));
        if (!t.logicTests || !t.logicTests.length || logicSame) { const rs = await domEngine.run(sp.js, { tests: t.tests, html: sp.html, css: sp.css }); say(rs.tests.some((x) => !x.pass), `${p.id} stage ${s.n} page tests catch the starter`); }
      }
    }
    if (t.logicTests) {
      const logic = (s.scripts || []).filter((f) => f !== "app.js");
      const code = (kind) => logic.map((f) => rd(p.path + "/" + s.dir + "/" + kind + "/" + f)).join("\n");
      const c = await engine.run(code("complete"), { tests: t.logicTests });
      say(c.tests.every((x) => x.pass), `${p.id} stage ${s.n} logic tests pass on complete (${c.tests.filter((x) => x.pass).length}/${c.tests.length})` + (c.tests.every((x) => x.pass) ? "" : " " + JSON.stringify(c.tests.filter((x) => !x.pass).map((x) => x.name + ": " + x.actual))));
      const st = await engine.run(code("starter"), { tests: t.logicTests });
      if (code("starter") !== code("complete")) say(st.tests.some((x) => !x.pass), `${p.id} stage ${s.n} logic tests catch the starter's missing rules`);
    }
  }
  // solution must equal the final checkpoint (one source, no hand-edited copies)
  const last = (p.stages || []).at(-1);
  if (last) for (const f of last.completeFiles) say(rd(p.path + "/solution/" + f) === rd(p.path + "/" + last.dir + "/complete/" + f), `${p.id} solution/${f} matches the final checkpoint`);
  const first = (p.stages || [])[0];
  if (first) for (const f of first.starterFiles) say(rd(p.path + "/starter/" + f) === rd(p.path + "/" + first.dir + "/starter/" + f), `${p.id} starter/${f} matches stage 1 starter`);
  // checkpoints must build progressively towards the solution: count final logic tests passing per stage
  const lastT = last ? JSON.parse(rd(p.path + "/" + last.dir + "/tests.json")) : null;
  if (lastT && lastT.logicTests) {
    const counts = [];
    for (const s of p.stages) { const code = (s.scripts || []).filter((f) => f !== "app.js").map((f) => rd(p.path + "/" + s.dir + "/complete/" + f)).join("\n"); const r = await engine.run(code, { tests: lastT.logicTests }); counts.push(r.tests.filter((x) => x.pass).length); }
    say(counts.every((n, i) => i === 0 || n >= counts[i - 1]) && counts.at(-1) === lastT.logicTests.length, `${p.id} checkpoints build progressively toward the solution (final logic tests passing per stage: ${counts.join(" → ")} of ${lastT.logicTests.length})`);
  }
  if (p.checkpoints) for (const cp of p.checkpoints) {
    const t = JSON.parse(rd(p.path + "/tests/logic.tests.json"));
    const code = cp.logicFiles.map((f) => rd(cp.dir + "/" + f)).join("\n");
    const r = await engine.run(code, { tests: t.tests });
    const n = r.tests.filter((x) => x.pass).length;
    say(n >= cp.expectPassing && (cp.final ? n === r.tests.length : true), `${p.id} ${cp.id}: ${n}/${r.tests.length} logic tests pass (expected at least ${cp.expectPassing})`);
    cp._n = n;
  }
  if (p.checkpoints) { const ns = p.checkpoints.map((c) => c._n); say(ns.every((n, i) => i === 0 || n >= ns[i - 1]), `${p.id} checkpoints build progressively (${ns.join(" → ")})`); }
}
await domEngine.stop();
console.log(lines.join("\n"));
console.log(`Projects: ${pass} passed, ${fail} failed.`);
process.exit(fail ? 1 : 0);
