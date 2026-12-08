// Validates the repository: identifiers, references, files, example outputs and exercise tests.
// Usage: node scripts/validate.mjs [--json report.json]
import { createRequire } from "node:module";
import fs from "node:fs";
import { loadAll, exists, ROOT } from "./lib/content.mjs";
const require = createRequire(import.meta.url);
const engine = require("./lib/engine.cjs");
const domEngine = require("./lib/dom-engine.cjs");
// DOM items run in headless Chromium (null when Playwright is not installed: reported as skipped).
const runAny = (item, code, opts = {}) => item.env === "dom" ? domEngine.run(code, { ...opts, html: item.html || "", css: item.css || "" }) : engine.run(code, opts);
const skipped = [];

const { man, lessons, debugging, projects } = loadAll();
const problems = [], checks = [];
const ok = (name) => checks.push({ name, pass: true });
const bad = (name, detail) => { checks.push({ name, pass: false, detail }); problems.push(name + ": " + detail); };

// identifiers
const ids = new Map();
const addId = (id, where) => { if (ids.has(id)) bad("duplicate id " + id, where + " and " + ids.get(id)); else ids.set(id, where); };
man.lessons.forEach((l) => addId(l.id, "manifest lesson")); man.projects.forEach((p) => addId(p.id, "manifest project"));
man.modules.forEach((m) => addId(m.id, "manifest module")); man.learningObjects.forEach((o) => addId(o.id, "manifest object"));
if (man.lessons.length !== 150) bad("lesson count", man.lessons.length); else ok("manifest lists 150 lessons");
if (man.projects.length !== 60) bad("project count", man.projects.length); else ok("manifest lists 60 projects");
const debugIds = new Set(debugging.map((d) => d.id));
for (const L of lessons) {
  const m = man.lessons.find((x) => x.id === L.id);
  if (!m) { bad("lesson id " + L.id, "not in manifest"); continue; }
  if (!/^lesson-\d{3}$/.test(L.id)) bad("lesson id format", L.id);
  for (const k of ["openingQuestion", "objective", "prerequisites", "beginner", "professional", "definitions", "visual", "examples", "exercises", "prediction", "debugging", "scenario", "quiz", "summary", "relatedProject", "next", "prompts"]) if ((L[k] == null && !(k === "next" && L.number === man.lessons.length)) || (Array.isArray(L[k]) && !L[k].length)) bad(L.id + " section " + k, "missing");
  if (L.examples.length < 4) bad(L.id + " examples", "fewer than 4");
  if (L.exercises.length < 3) bad(L.id + " exercises", "fewer than 3");
  if (L.debugging && !debugIds.has(L.debugging)) bad(L.id + " debugging ref", L.debugging + " not found");
  if (L.relatedProject && !man.projects.find((p) => p.id === L.relatedProject)) bad(L.id + " project ref", L.relatedProject);
  if (L.next && !man.lessons.find((x) => x.id === L.next)) bad(L.id + " next ref", L.next);
  (L.prerequisites || []).filter((p) => /^lesson-/.test(p)).forEach((p) => { if (!man.lessons.find((x) => x.id === p)) bad(L.id + " prerequisite", p); });
  L.examples.forEach((e) => { addId(e.id, L.id); Object.values(e.files).forEach((f) => { if (!exists(L.path + "/" + f)) bad("missing file", L.path + "/" + f); }); });
  L.exerciseData.forEach((x) => { addId(x.id, L.id); if (x.missing) bad("missing exercise folder", x.id); else ["README.md"].forEach((f) => { if (!exists(x.dir + "/" + f)) bad("missing file", x.dir + "/" + f); }); if (!x.missing && (!x.hints || x.hints.length !== 3)) bad(x.id + " hints", "needs exactly 3"); });
  L.quiz.forEach((q) => { addId(q.id, L.id); if (q.answer < 0 || q.answer >= q.options.length) bad(q.id, "answer index out of range"); if (!q.explanations || q.explanations.length !== q.options.length) bad(q.id, "needs one explanation per option"); });
  if (!exists(L.path + "/README.md")) bad("missing file", L.path + "/README.md");
}
debugging.forEach((d) => addId(d.id, "debugging"));

// executable checks
const results = { examples: [], exercises: [], debugging: [], projects: [] };
for (const L of lessons) {
  for (const e of L.examples) {
    const r = await runAny(e, e.code);
    if (!r) { skipped.push(e.id); results.examples.push({ id: e.id, status: "skipped", note: "Playwright not installed" }); continue; }
    const got = (r.output || []).map((l) => l.text);
    let pass = JSON.stringify(got) === JSON.stringify(e.expectedOutput || []);
    if (e.expectedError) pass = pass && r.error && r.error.name === e.expectedError.name && (!e.expectedError.line || r.error.line === e.expectedError.line);
    else if (r.error && !(e.expectedOutput || []).some((x) => x.startsWith("Uncaught"))) pass = false;
    results.examples.push({ id: e.id, status: pass ? "pass" : "fail", got, error: r.error });
    if (pass) ok("example " + e.id); else bad("example " + e.id + " output", JSON.stringify(got) + (r.error ? " / " + r.error.name + ": " + r.error.message : "") + " expected " + JSON.stringify(e.expectedOutput));
  }
  if (L.starter.env === "dom") {
    const r = await runAny(L.starter, L.starter.code);
    if (!r) skipped.push(L.id + "-start");
    else if (r.error || (r.output || []).some((l) => /^Uncaught/.test(l.text))) bad("starter " + L.id + " errors", r.error ? r.error.message : r.output.map((l) => l.text).join(" | "));
    else ok("starter " + L.id);
  }
  for (const x of L.exerciseData) {
    if (x.missing) continue;
    const s = await runAny(x, x.solution, { tests: x.tests });
    const st = await runAny(x, x.starter, { tests: x.tests });
    if (!s || !st) { skipped.push(x.id); results.exercises.push({ id: x.id, status: "skipped" }); continue; }
    const solPass = s.tests.length && s.tests.every((t) => t.pass);
    const starterFails = st.tests.some((t) => !t.pass);
    results.exercises.push({ id: x.id, status: solPass && starterFails ? "pass" : "fail", solution: s.tests.map((t) => t.pass), starter: st.tests.map((t) => t.pass) });
    if (solPass) ok("solution passes " + x.id); else bad("solution fails " + x.id, JSON.stringify(s.tests.filter((t) => !t.pass).map((t) => t.name + " → " + t.actual)) + (s.error ? " " + s.error.message : ""));
    if (starterFails) ok("starter does not already pass " + x.id); else bad("starter already passes " + x.id, "tests are too weak");
  }
}
for (const d of debugging) {
  const b = await runAny(d, d.broken, { tests: d.tests }), f = await runAny(d, d.fixed, { tests: d.tests });
  if (!b || !f) { skipped.push(d.id); results.debugging.push({ id: d.id, status: "skipped" }); continue; }
  const fixedPass = f.tests.every((t) => t.pass), brokenFails = b.tests.some((t) => !t.pass);
  results.debugging.push({ id: d.id, status: fixedPass && brokenFails ? "pass" : "fail" });
  if (fixedPass) ok("fixed source passes " + d.id); else bad("fixed source fails " + d.id, JSON.stringify(f.tests.filter((t) => !t.pass)));
  if (brokenFails) ok("broken source fails " + d.id); else bad("broken source passes " + d.id, "verification would accept the bug");
}
// assessments: every question has one explanation per option; practical starters fail and solutions pass
for (const a of JSON.parse(fs.readFileSync(ROOT + "/assessments/assessments.json", "utf8"))) {
  for (const q of a.questions) if (q.explanations.length !== q.options.length || q.answer < 0 || q.answer >= q.options.length) bad(a.id + " " + q.id, "options, answer and explanations do not line up");
  if (!a.practical) continue;
  const s = await runAny(a.practical, a.practical.solution, { tests: a.practical.tests }), st = await runAny(a.practical, a.practical.starter, { tests: a.practical.tests });
  if (!s || !st) { skipped.push(a.id); continue; }
  const sp = !s.error && s.tests.length && s.tests.every((t) => t.pass), stp = !st.error && st.tests.length && st.tests.every((t) => t.pass);
  if (sp) ok("practical solution passes " + a.id); else bad("practical solution fails " + a.id, JSON.stringify(s.tests.filter((t) => !t.pass).map((t) => t.name + " → " + t.actual)) + (s.error ? " " + s.error.message : ""));
  if (!stp) ok("practical starter fails " + a.id); else bad("practical starter already passes " + a.id, "");
}
// browser learning-object programs (Level 3+) must run without errors in the sandboxed page
const objectsFile = ROOT + "/resources/learning-objects.json";
if (fs.existsSync(objectsFile)) for (const o of JSON.parse(fs.readFileSync(objectsFile, "utf8"))) for (const p of o.programs || []) {
  if (p.html == null) continue;
  const r = await domEngine.run(p.js, { html: p.html, css: p.css || "" });
  if (!r) { skipped.push(o.id + " " + p.label); continue; }
  const uncaught = (r.output || []).filter((l) => /^Uncaught/.test(l.text));
  if (r.error || uncaught.length) bad("object program " + o.id + " / " + p.label, r.error ? r.error.name + ": " + r.error.message : uncaught[0].text);
  else ok("object program " + o.id + " / " + p.label);
}
// project checks run through scripts/test-projects.mjs; here only metadata
for (const p of projects) {
  for (const k of ["title", "requirements", "userStories", "stages", "files", "tests", "extensions", "prompts"]) if (!p[k]) bad(p.id + " " + k, "missing");
  for (const f of ["README.md", "requirements.md", "architecture.md"]) if (!exists(p.path + "/" + f)) bad("missing file", p.path + "/" + f);
}

const report = { generated: new Date().toISOString(), passed: checks.filter((c) => c.pass).length, failed: checks.filter((c) => !c.pass).length, problems, results };
const jsonArg = process.argv.indexOf("--json");
if (jsonArg > 0) fs.writeFileSync(process.argv[jsonArg + 1], JSON.stringify(report, null, 2));
await domEngine.stop();
console.log("Validation: " + report.passed + " checks passed, " + report.failed + " failed." + (skipped.length ? " " + skipped.length + " browser (DOM) items skipped: install Playwright (npm install) to check them." : ""));
problems.forEach((p) => console.log("  ✗ " + p));
process.exit(report.failed ? 1 : 0);
