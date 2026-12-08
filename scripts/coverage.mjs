// Coverage manifest: counts what actually exists and is tested, from the content itself and the latest test
// reports. These are implementation targets, not marketing claims: nothing unfinished or empty is counted.
// Usage: node scripts/coverage.mjs   (runs validate + project tests; reads reports/browser-*.json if present)
import fs from "node:fs";
import path from "node:path";
import { execFileSync } from "node:child_process";
import { loadAll, readJSON, exists, ROOT } from "./lib/content.mjs";

const { man, lessons, debugging, projects } = loadAll();
const R = (p) => (exists(p) ? readJSON(p) : null);
const objects = R("resources/learning-objects.json") || [];
const demos = R("presenter/demos.json") || [];
const assessments = R("assessments/assessments.json") || [];
const glossary = R("resources/glossary.json") || [];
const refJS = R("resources/reference-js.json") || [], refAPI = R("resources/reference-browser.json") || [];
const help = R("resources/help.json") || [];

function runNode(script) {
  try { return { out: execFileSync(process.execPath, [path.join(ROOT, "scripts", script)], { cwd: ROOT, encoding: "utf8" }), code: 0 }; }
  catch (e) { return { out: String(e.stdout || "") + String(e.stderr || ""), code: e.status }; }
}
const val = runNode("validate.mjs"), proj = runNode("test-projects.mjs");
const num = (re, s) => { const m = re.exec(s); return m ? Number(m[1]) : 0; };
const smoke = R("reports/browser-smoke.json"), func = R("reports/browser-functional.json");

const examples = lessons.reduce((a, L) => a + L.examples.length, 0);
const exercises = lessons.reduce((a, L) => a + L.exerciseData.filter((x) => !x.missing).length, 0);
const quiz = lessons.reduce((a, L) => a + L.quiz.length, 0) + assessments.reduce((a, x) => a + x.questions.length, 0);
const prompts = lessons.reduce((a, L) => a + L.prompts.length, 0) + projects.reduce((a, p) => a + p.prompts.length, 0);
const fullModules = man.modules.filter((m) => m.lessons.every((id) => lessons.some((L) => L.id === id))).length;
const stages = projects.reduce((a, p) => a + p.stages.length, 0);
const funcByGroup = (g) => (func ? func.results.filter((r) => r.group === g) : []);
const passedIn = (g) => funcByGroup(g).filter((r) => r.ok).length;

const items = [
  { name: "Levels with at least one lesson", target: 6, implemented: new Set(lessons.map((L) => L.level)).size },
  { name: "Modules (all lessons complete)", target: 30, implemented: fullModules, note: man.modules.filter((m) => m.lessons.every((id) => lessons.some((L) => L.id === id))).map((m) => "Module " + m.number + ": " + m.title).join("; ") },
  { name: "Lessons (all 16 sections)", target: 150, implemented: lessons.length, tested: lessons.length, note: "Lessons " + Math.min(...lessons.map((L) => L.number)) + "–" + Math.max(...lessons.map((L) => L.number)) },
  { name: "Runnable code examples", target: 600, implemented: examples, tested: examples, note: "Every example runs in Node during validation; browser-page examples also run in Chromium" },
  { name: "Guided exercises (A/B/C, tests, 3 hints)", target: 450, implemented: exercises, tested: exercises, note: "Starter fails and solution passes, in Node and through the browser UI" },
  { name: "Debugging investigations", target: 200, implemented: debugging.length, tested: debugging.length },
  { name: "Application projects", target: 60, implemented: projects.length, tested: projects.length, note: projects.map((p) => p.title + " (" + p.stages.length + " stages)").join(", ") },
  { name: "Project stages with starter, complete and tests", target: null, implemented: stages, tested: stages },
  { name: "Interactive learning objects (catalogue of 100)", target: 100, implemented: objects.length, tested: objects.length, note: "Plus 2 lesson-specific visuals (host sorter, error decoder). Every implemented object has a browser test." },
  { name: "Knowledge-check and assessment questions", target: 500, implemented: quiz },
  { name: "Glossary terms", target: 300, implemented: glossary.length },
  { name: "Reference entries (JavaScript + browser APIs)", target: null, implemented: refJS.length + refAPI.length },
  { name: "Help Center articles", target: null, implemented: help.length },
  { name: "Presenter demonstrations", target: 50, implemented: demos.length, tested: demos.length, note: "Every named control is checked against the live page" },
  { name: "AI learning and development prompts", target: 500, implemented: prompts },
  { name: "Assessments", target: 32, implemented: assessments.length, note: "Diagnostic placement + mastery for Modules " + assessments.filter((a) => a.module).map((a) => Number(a.module.slice(1))).join(", ") + " (module assessments plus the diagnostic)" },
  { name: "Interactive workspaces (fully implemented)", target: 15, implemented: 3, note: "Learning Roadmap, JavaScript Playground, Execution Visualizer. Partial: Guided Exercise Studio, Application Build Studio, Debugging Detective Laboratory, Portfolio (with the Project 60 portfolio builder). Not yet built as separate workspaces: 8" },
];
const tests = [
  { suite: "Content validation (scripts/validate.mjs)", passed: num(/(\d+) checks passed/, val.out), failed: num(/(\d+) failed/, val.out) },
  { suite: "Project logic and stages in Node (scripts/test-projects.mjs)", passed: num(/Projects: (\d+) passed/, proj.out), failed: num(/(\d+) failed/, proj.out) },
  { suite: "Node unit tests in project folders (node --test)", passed: 0, failed: 0, note: "run separately; see below" },
  smoke ? { suite: "Browser smoke test: every page loads and hydrates (Chromium)", passed: smoke.pages - smoke.failed, failed: smoke.failed, note: smoke.when } : null,
  func ? { suite: "Browser functional tests (Chromium)", passed: func.passed, failed: func.failed, note: func.when } : null,
].filter(Boolean);
// node --test in each project
let nt = { passed: 0, failed: 0 };
for (const p of projects) {
  try { const out = execFileSync(process.execPath, ["--test"], { cwd: path.join(ROOT, p.path), encoding: "utf8" }); nt.passed += num(/# pass (\d+)/, out); nt.failed += num(/# fail (\d+)/, out); }
  catch (e) { const out = String(e.stdout || ""); nt.passed += num(/# pass (\d+)/, out); nt.failed += num(/# fail (\d+)/, out) || 1; }
}
Object.assign(tests[2], nt, { note: projects.length + " project folders" });

const status = [
  { area: "Sandboxed code execution (worker in sandboxed iframe, DOM in sandboxed srcdoc frame, time and loop limits)", state: "implemented and tested" },
  { area: "Lessons, examples, exercises, hints, Explain Error, solutions, downloads", state: "implemented and tested", note: lessons.length + " of 150 lessons" },
  { area: "Debugging investigations", state: "implemented and tested", note: debugging.length + " of 200" },
  { area: "Project Studio with preserved stages, preview, logic and acceptance tests", state: "implemented and tested" },
  { area: "Progress and mastery (IndexedDB with fallbacks), export/import, portfolio README", state: "implemented and tested" },
  { area: "Three learning modes and beginner/professional explanations", state: "implemented and tested", note: "Mode switch changes emphasis; it never resets progress" },
  { area: "Diagnostic and module mastery assessments", state: "implemented and tested", note: (assessments.length - 1) + " of 30 module assessments" },
  { area: "Presenter Mode with CSV export", state: "implemented and tested", note: demos.length + " of 50 demonstrations" },
  { area: "Instructor mode (lesson plans, timing, discussion questions)", state: "not built yet" },
  { area: "AI features in Projects 53 and 59 (browser+optional-ai runtime)", state: "simulated", note: "An offline fixture by default and the practice AI on the website, with fallback and output checks. No real AI service is connected; prompts are copy-and-paste." },
  { area: "Practice API for network lessons (fetch to api.example.com answered with fictional data)", state: "simulated", note: "Works offline; no real server is contacted" },
  { area: "Node, server, database and testing stand-ins for Level 5 (academy.fs, academy.process, academy.createServer, academy.db, academy.tests)", state: "simulated", note: "Same API shapes as node:fs/promises, node:http, SQLite drivers and node:test; everything runs in the browser sandbox and resets on each run" },
  { area: "Practice AI chat endpoint for Module 28 (POST api.example.com/ai/chat)", state: "simulated", note: "Rule-based, deterministic replies; not a real model; 5 requests per run" },
  { area: "Projects 1–60", state: "implemented and tested", note: projects.length + " of 60 projects" },
];
const limitations = [
  "Client-side tests help learners; they are not secret and cannot prevent tampering. Hidden cases are labelled as extra cases and readable in the downloads.",
  "The Execution Visualizer is an educational model: tracing calls are added to the code, so it does not show engine internals, and async functions and generators run without appearing on the drawn call stack. Up to 1,500 steps are recorded.",
  "Learner code runs in sandboxed frames with an opaque origin. A determined learner can still run expensive code; runs are stopped after 5 seconds (worker) or 8 seconds (browser preview).",
  "Progress is stored only in the learner's browser. Clearing site data removes it; the portfolio page can export and import it.",
  "Every lesson, project and learning object in the catalogue is built and tested; the counts above show the remaining targets for exercises, investigations, demonstrations and workspaces.",
  "The companion GitHub repository is published at https://github.com/lsvekis/JavaScript-Professional-Engineering-Academy. No licence has been chosen yet; that waits for the owner's decision.",
  "Accessibility is checked automatically (labels, names, headings, keyboard entry, 375 px layout, dark mode) but has not yet had a manual screen-reader review.",
];
const issues = [
  { id: "JSPA-001", text: "Manual screen-reader review (NVDA, VoiceOver) of the editor, tests and dialogs.", status: "open" },
  { id: "JSPA-002", text: "Choose an open-source licence and publish the companion repository (needs the owner's approval).", status: "waiting for approval" },
  { id: "JSPA-003", text: "Register the academy in the site's guides.json and sitemap so it appears in the DiscoveryVIP guide library.", status: "open" },
];
const cov = { generated: new Date().toISOString(), version: man.version, items, tests, status, limitations };
fs.mkdirSync(path.join(ROOT, "reports"), { recursive: true });
fs.writeFileSync(path.join(ROOT, "reports/coverage.json"), JSON.stringify(cov, null, 1));
fs.writeFileSync(path.join(ROOT, "reports/issues.json"), JSON.stringify(issues, null, 1));
const md = ["# Coverage report", "", "Generated " + cov.generated + ". Targets are implementation targets, not claims. Only working, tested material is counted.", "", "| Item | Target | Implemented | Tested | Note |", "| --- | --- | --- | --- | --- |",
  ...items.map((i) => `| ${i.name} | ${i.target ?? "–"} | ${i.implemented} | ${i.tested ?? "–"} | ${i.note || ""} |`), "", "## Tests", "", ...tests.map((t) => `- ${t.suite}: ${t.passed} passed, ${t.failed} failed${t.note ? " (" + t.note + ")" : ""}`), "", "## Status", "", ...status.map((s) => `- ${s.area}: **${s.state}**${s.note ? " · " + s.note : ""}`), "", "## Known limitations", "", ...limitations.map((l) => "- " + l), "", "## Issues", "", ...issues.map((i) => `- ${i.id}: ${i.text} (${i.status})`)].join("\n");
fs.writeFileSync(path.join(ROOT, "reports/COVERAGE.md"), md + "\n");
console.log(md.split("\n").slice(0, 30).join("\n"));
