// Builds the static website (dist/javascript-professional-academy/) from the canonical repository content.
// Usage: node scripts/build-site.mjs [--out dir]
// Every code example shown on the site is read from its source file here; nothing is copied by hand.
import fs from "node:fs";
import path from "node:path";
import { loadAll, readJSON, readText, exists, ROOT } from "./lib/content.mjs";
import { makeZip } from "./lib/zip.mjs";

const outArg = process.argv.indexOf("--out");
const OUT = outArg > 0 ? path.resolve(process.argv[outArg + 1]) : path.join(ROOT, "dist/javascript-professional-academy");
const SITE = "https://discoveryvip.com/javascript-professional-academy/";
const NAME = "JavaScript Professional Engineering Academy";
const AUTHOR = "Laurence Svekis";
const REPO_URL = "https://github.com/lsvekis/JavaScript-Professional-Engineering-Academy";
const { man, lessons, debugging, projects } = loadAll();
const R = (p) => readJSON(p);
const glossary = R("resources/glossary.json"), refJS = R("resources/reference-js.json"), refAPI = R("resources/reference-browser.json");
const help = R("resources/help.json"), skills = R("resources/skills.json"), objects = R("resources/learning-objects.json");
const demos = exists("presenter/demos.json") ? R("presenter/demos.json") : [];
const assessments = exists("assessments/assessments.json") ? R("assessments/assessments.json") : [];
const prompts = exists("prompts/prompts.json") ? R("prompts/prompts.json") : [];
const pages = []; // for sitemap

fs.rmSync(OUT, { recursive: true, force: true });
fs.mkdirSync(OUT, { recursive: true });
const write = (rel, content) => { const f = path.join(OUT, rel); fs.mkdirSync(path.dirname(f), { recursive: true }); fs.writeFileSync(f, content); };
function copyDir(src, dst) { for (const e of fs.readdirSync(src, { withFileTypes: true })) { const s = path.join(src, e.name), d = path.join(dst, e.name); if (e.isDirectory()) { fs.mkdirSync(d, { recursive: true }); copyDir(s, d); } else fs.copyFileSync(s, d); } }
copyDir(path.join(ROOT, "web"), OUT);

// ---------- helpers
const esc = (s) => String(s ?? "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
const md = (s) => esc(s).replace(/`([^`]+)`/g, "<code>$1</code>").replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>").replace(/\*([^*]+)\*/g, "<em>$1</em>");
const lessonById = Object.fromEntries(man.lessons.map((l) => [l.id, l]));
const projById = Object.fromEntries(man.projects.map((p) => [p.id, p]));
const modById = Object.fromEntries(man.modules.map((m) => [m.id, m]));
const levelByNum = Object.fromEntries(man.levels.map((l) => [l.number, l]));
const availLessons = new Set(lessons.map((l) => l.id));
const availProjects = new Set(projects.map((p) => p.id));
const lessonUrl = (id) => "lessons/" + lessonById[id].slug + "/";
const projUrl = (id) => "projects/" + projById[id].slug + "/";
const modUrl = (id) => "modules/" + modById[id].slug + "/";
const levelUrl = (n) => "levels/" + levelByNum[n].slug + "/";
const objUrl = (o) => "objects/" + o.slug + "/";
const readyModules = man.modules.filter((m) => m.lessons.length && m.lessons.every((x) => availLessons.has(x)));
const readyNums = lessons.map((L) => L.number).sort((a, b) => a - b);
const readySummary = (readyModules.length === 1 ? "Module " + readyModules[0].number : "Modules " + readyModules[0].number + "–" + readyModules[readyModules.length - 1].number) + " (Lessons " + readyNums[0] + "–" + readyNums[readyNums.length - 1] + ")";
const lessonLink = (rel, id, label) => availLessons.has(id) ? `<a href="${rel}${lessonUrl(id)}">${esc(label || "Lesson " + lessonById[id].number + ": " + lessonById[id].title)}</a>` : `${esc(label || "Lesson " + lessonById[id].number + ": " + lessonById[id].title)} <span class="badge planned">planned</span>`;
const projLink = (rel, id) => availProjects.has(id) ? `<a href="${rel}${projUrl(id)}">Project ${projById[id].number}: ${esc(projById[id].title)}</a>` : `Project ${projById[id].number}: ${esc(projById[id].title)} <span class="badge planned">planned</span>`;
const safeJSON = (o) => JSON.stringify(o).replace(/</g, "\\u003c").replace(/-->/g, "--\\u003e");
const hl = (code) => esc(code); // static code is escaped; the editor highlights it after load

function layout({ rel, url, title, description, crumbs = [], body, data = null, nav = "", jsonld = [], noindex = false, bodyClass = "" }) {
  const canonical = SITE + url;
  if (!noindex) pages.push(canonical);
  const fullTitle = title.includes(NAME) ? title : title + " | JavaScript Professional Academy";
  const bc = [{ name: "DiscoveryVIP", url: "https://discoveryvip.com/" }, { name: "JavaScript Academy", url: SITE }].concat(crumbs.map((c) => ({ name: c[0], url: SITE + c[1] })));
  const ld = [{ "@context": "https://schema.org", "@type": "BreadcrumbList", itemListElement: bc.map((b, i) => ({ "@type": "ListItem", position: i + 1, name: b.name, item: b.url })) }].concat(jsonld);
  const navItems = [["learn/", "Learn"], ["projects/", "Projects"], ["playground/", "Playground"], ["debugging/", "Debugging"], ["reference/", "Reference"], ["help/", "Help"]];
  return `<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>${esc(fullTitle)}</title>
<meta name="description" content="${esc(description)}">
<link rel="canonical" href="${canonical}">
${noindex ? '<meta name="robots" content="noindex">' : ""}
<meta property="og:type" content="website">
<meta property="og:site_name" content="DiscoveryVIP">
<meta property="og:title" content="${esc(title)}">
<meta property="og:description" content="${esc(description)}">
<meta property="og:url" content="${canonical}">
<meta property="og:image" content="https://discoveryvip.com/images/og-default.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="author" content="${AUTHOR}">
<meta name="theme-color" content="#0d1117">
<link rel="icon" href="${rel}assets/img/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="${rel}assets/css/academy.css">
<script>try{var t=localStorage.getItem("jspa-theme");if(t&&t!=="auto")document.documentElement.setAttribute("data-theme",t)}catch(e){}</script>
${ld.map((x) => `<script type="application/ld+json">${safeJSON(x)}</script>`).join("\n")}
</head>
<body class="${bodyClass}">
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap top-in">
<a class="brand" href="${rel}"><span class="mark" aria-hidden="true">JS</span><span>JavaScript Academy<small>Professional Engineering</small></span></a>
<nav class="nav" aria-label="Academy">${navItems.map(([u, l]) => `<a href="${rel}${u}"${nav === u ? ' aria-current="page"' : ""}>${l}</a>`).join("")}</nav>
<div class="tools"><div class="seg" role="group" aria-label="Learning mode"><button type="button" data-set-mode="guided" title="Guided Learning">Guided</button><button type="button" data-set-mode="explore" title="Independent Exploration">Explore</button><button type="button" data-set-mode="professional" title="Professional Engineering">Pro</button></div><button type="button" id="theme-toggle" class="btn-sm">◐ Auto</button></div>
</div></header>
<div class="wrap">${crumbs.length ? `<nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="${rel}">Academy</a></li>${crumbs.map((c, i) => i === crumbs.length - 1 ? `<li aria-current="page">${esc(c[0])}</li>` : `<li><a href="${rel}${c[1]}">${esc(c[0])}</a></li>`).join("")}</ol></nav>` : ""}</div>
<main id="main" class="wrap">
${body}
</main>
<button type="button" id="next-btn" class="btn btn-primary next-fab">What should I do next?</button>
<footer class="foot"><div class="wrap cols">
<div><h2>JavaScript Professional Engineering Academy</h2><p>Created by ${AUTHOR}: Google Developer Expert, author, AI educator and creator of Vibe Learning. Part of <a href="https://discoveryvip.com/">DiscoveryVIP</a>.</p></div>
<div><h2>Learn</h2><ul><li><a href="${rel}learn/">Learning roadmap</a></li><li><a href="${rel}assessments/diagnostic/">Find my level</a></li><li><a href="${rel}examples/">Code examples</a></li><li><a href="${rel}objects/">Learning objects</a></li></ul></div>
<div><h2>Build</h2><ul><li><a href="${rel}projects/">Projects</a></li><li><a href="${rel}playground/">Playground</a></li><li><a href="${rel}visualizer/">Execution visualizer</a></li><li><a href="${rel}portfolio/">Portfolio</a></li></ul></div>
<div><h2>Support</h2><ul><li><a href="${rel}help/">Help Center</a></li><li><a href="${rel}glossary/">Glossary</a></li><li><a href="${rel}prompts/">AI prompts</a></li><li><a href="${rel}presenter/">Presenter Mode</a></li><li><a href="${rel}coverage/">Coverage and limitations</a></li></ul></div>
</div></footer>
${data ? `<script type="application/json" id="page-data">${safeJSON(data)}</script>` : ""}
<script type="module" src="${rel}assets/js/core/page.js"></script>
</body>
</html>
`;
}
const page = (url, html) => write(url + "index.html", html);
const relFor = (url) => "../".repeat(url.split("/").filter(Boolean).length);
const levelTag = (n) => `<span class="lvtag lv-${n}">Level ${n} · ${esc(levelByNum[n].shortTitle)}</span>`;
const zipLink = (rel, file, label) => `<a href="${rel}downloads/${file}" download>${esc(label)}</a>`;

// ---------- downloads
function filesUnder(rel) { const out = []; const walk = (d, pre) => { for (const e of fs.readdirSync(path.join(ROOT, d), { withFileTypes: true })) { if (e.isDirectory()) walk(d + "/" + e.name, pre + e.name + "/"); else out.push({ name: pre + e.name, data: fs.readFileSync(path.join(ROOT, d, e.name)) }); } }; walk(rel, ""); return out; }
const zipDir = (rel, prefix, outName) => { const files = filesUnder(rel).map((f) => ({ name: prefix + "/" + f.name, data: f.data })); write("downloads/" + outName, makeZip(files)); return { file: outName, count: files.length }; };
const downloads = [];

// ---------- runtime curriculum (for roadmap, recommendations and progress)
const exerciseIndex = {};
const runtimeCurriculum = {
  levels: man.levels.map((l) => ({ id: l.id, number: l.number, title: l.title, shortTitle: l.shortTitle, modules: l.modules, projects: l.projects, url: levelUrl(l.number) })),
  modules: man.modules.map((m) => ({ id: m.id, number: m.number, level: m.level, title: m.title, lessons: m.lessons, available: m.lessons.some((x) => availLessons.has(x)), url: modUrl(m.id) })),
  lessons: man.lessons.map((l) => { const L = lessons.find((x) => x.id === l.id); return { id: l.id, number: l.number, title: l.title, module: l.module, level: l.level, available: !!L, url: lessonUrl(l.id), exercises: L ? L.exercises : [], quiz: L ? L.quiz.map((q) => q.id) : [], debug: L ? L.debugging : null, examples: L ? L.examples.map((e) => e.id) : [], prerequisites: L ? L.prerequisites.filter((p) => /^lesson-/.test(p)) : [], skills: L ? L.skills : [] }; }),
  projects: man.projects.map((p) => ({ id: p.id, number: p.number, title: p.title, level: p.level, capstone: p.capstone, runtime: p.runtime, available: availProjects.has(p.id), url: projUrl(p.id) })),
  assessments: assessments.map((a) => ({ id: a.id, title: a.title, available: true, url: "assessments/" + a.slug + "/" })),
  skills,
};
write("assets/data/curriculum.json", JSON.stringify(runtimeCurriculum));

// ---------- lesson pages
const SECTIONS = [["opening", "Opening question"], ["start", "Start with working code"], ["objective", "Objective and prerequisites"], ["explanation", "Explanation"], ["definitions", "Definitions"], ["visual", "Visual learning object"], ["examples", "Examples"], ["exercises", "Guided exercises"], ["prediction", "Prediction"], ["debugging", "Debugging investigation"], ["scenario", "Practical scenario"], ["knowledge-check", "Knowledge check"], ["solutions", "Solutions and tests"], ["source", "Source files"], ["summary", "Summary and next steps"], ["prompts", "AI learning prompts"]];
for (const L of lessons) {
  const url = lessonUrl(L.id), rel = relFor(url), mod = modById[L.module], lv = levelByNum[L.level];
  const dbg = debugging.find((d) => d.id === L.debugging);
  const exData = {};
  L.exerciseData.forEach((x, i) => {
    const nextX = L.exerciseData[i + 1];
    const z = zipDir(x.dir, x.id, "exercises/" + x.id + ".zip"); downloads.push(z);
    exData[x.id] = { id: x.id, type: x.type, title: x.title, objective: x.objective, instructions: x.instructions, sampleInput: x.sampleInput, expectedOutput: x.expectedOutput, hints: x.hints, prediction: x.prediction || null, starter: x.starter, solution: x.solution, tests: x.tests, env: x.env || "worker", html: x.html || "", css: x.css || "", zip: rel + "downloads/" + z.file, next: nextX ? { id: nextX.id, href: "#" + nextX.id } : (L.next && availLessons.has(L.next) ? { id: L.next, href: rel + lessonUrl(L.next) } : null) };
    exerciseIndex[x.id] = { id: x.id, title: x.title, type: x.type, lesson: L.id, url: url + "#" + x.id };
  });
  const lz = zipDir(L.path, L.slug, "lessons/" + L.slug + ".zip"); downloads.push(lz);
  const exMap = Object.fromEntries(L.examples.map((e) => [e.id, { id: e.id, title: e.title, env: e.env, code: e.code, html: e.html, css: e.css, filename: path.basename(e.files.js), expectError: !!e.expectedError || /Uncaught [A-Z][a-z]+Error/.test((e.expectedOutput || []).join("\n")) }]));
  const data = { lessonId: L.id, examples: exMap, exercises: exData, quiz: { [L.id]: L.quiz }, prediction: L.prediction, debugging: dbg ? { [dbg.id]: dbg } : {}, objects: {} };
  const obj = objects.find((o) => o.id === L.visual.object);
  if (obj) data.objects[obj.module] = obj; else data.objects[L.visual.object] = { lesson: L.id };
  const src = (f) => REPO_URL + "/blob/main/" + L.path + "/" + f;
  const sec = (id, n, h, inner) => `<section class="section" id="${id}" aria-labelledby="${id}-h"><h2 id="${id}-h"><span class="num">${String(n).padStart(2, "0")}</span>${esc(h)}</h2>${inner}</section>`;
  let n = 0;
  const body = `
<div class="lesson-head lv lv-${L.level}">
<div class="meta">${levelTag(L.level)}<a class="badge" href="${rel}${modUrl(mod.id)}">Module ${mod.number}: ${esc(mod.title)}</a><span class="badge">Lesson ${L.number} of 150</span><span class="badge">About ${L.estimatedMinutes} minutes</span></div>
<h1>Lesson ${L.number}: ${esc(L.title)}</h1>
</div>
<div class="lesson-layout lv lv-${L.level}">
<nav class="toc" aria-label="Lesson sections"><ol>${SECTIONS.map(([id, t]) => `<li><a href="#${id}">${esc(t)}</a></li>`).join("")}</ol></nav>
<div>
${sec("opening", ++n, "Opening question", `<p class="opening">${md(L.openingQuestion)}</p><p class="muted">Keep the question in mind. By the end of the lesson you will be able to answer it, and prove it with working code.</p>`)}
${sec("start", ++n, "Start with working code", `<p>${md(L.starter.note)}</p><div class="example" data-example="${L.id}-start"><div class="code-slot"><pre class="static-code">${hl(L.starter.code)}</pre></div></div>`)}
${sec("objective", ++n, "Objective and prerequisites", `<p><strong>Learning objective:</strong> ${md(L.objective)}</p><p><strong>You need:</strong> ${L.prerequisites.map((p) => /^lesson-/.test(p) ? lessonLink(rel, p) : esc(p)).join(", ")}</p><p class="small muted">Skills practised: ${L.skills.map((s) => esc(skills[s] ? skills[s].title : s)).join(", ")}.</p>`)}
${sec("explanation", ++n, "Explanation", `<div data-explain><div class="seg explain-tabs" role="group" aria-label="Explanation level"><button type="button" data-explain-set="beginner">Beginner</button><button type="button" data-explain-set="professional">Professional</button></div><div data-explain-pane="beginner">${L.beginner.map((p) => `<p>${md(p)}</p>`).join("")}</div><div data-explain-pane="professional" hidden>${L.professional.map((p) => `<p>${md(p)}</p>`).join("")}</div></div>`)}
${sec("definitions", ++n, "Definitions", `<dl class="defs">${L.definitions.map((d) => `<div><dt>${esc(d.term)}</dt><dd>${md(d.definition)}</dd></div>`).join("")}</dl><p class="small"><a href="${rel}glossary/">Open the full glossary</a></p>`)}
${sec("visual", ++n, "Visual learning object", `<p><strong>${esc(L.visual.title)}.</strong> ${md(L.visual.caption)}</p><div class="obj-stage" data-object="${esc(L.visual.object)}"><p class="muted">Loading the interactive object…</p></div>${obj ? `<p class="small"><a href="${rel}${objUrl(obj)}">Open the full ${esc(obj.title)} page</a> with its guided experiment.</p>` : ""}`)}
${sec("examples", ++n, "Examples", L.examples.map((e) => `<article class="example" id="${e.id}" data-example="${e.id}"><h3><span class="id">${e.id}</span>${esc(e.title)} <span class="env ${e.env === "dom" ? "dom" : "worker"}">${e.env === "dom" ? "Browser page (sandboxed preview)" : "Browser-executable JavaScript"}</span></h3><p>${md(e.explanation)}</p><div class="code-slot"><pre class="static-code">${hl(e.code)}</pre></div><dl class="kv small"><dt>Sample input</dt><dd>${md(e.sampleInput)}</dd><dt>Expected output</dt><dd><div class="expected">${e.expectedOutput.length ? esc(e.expectedOutput.join("\n")) : esc(e.expectedError ? "No output: " + e.expectedError.name + " on line " + e.expectedError.line : "(no output)")}</div>${e.expectedPreview ? `<p class="small">${md(e.expectedPreview)}</p>` : ""}</dd><dt>Common mistake</dt><dd>${e.mistakes.map(md).join("<br>")}</dd><dt>Try this</dt><dd>${md(e.challenge)}</dd><dt>Source</dt><dd><a href="${src(e.files.js)}">${esc(e.files.js)}</a></dd></dl></article>`).join(""))}
${sec("exercises", ++n, "Guided exercises", `<p class="guided-only muted">Three exercises: explore and modify, complete the implementation, then build independently. Tests check behaviour, so any correct solution passes.</p>${L.exerciseData.map((x) => `<article class="exercise" data-exercise="${x.id}"><h3 id="${x.id}">${esc(x.title)}</h3><p>${md(x.objective)}</p><pre class="static-code">${hl(x.starter)}</pre></article>`).join("")}`)}
${sec("prediction", ++n, "Prediction", `<p>Commit to an answer first, then run the real code to compare.</p><div data-prediction><pre class="static-code">${hl(L.prediction.code)}</pre><p>${md(L.prediction.question)}</p></div>`)}
${sec("debugging", ++n, "Debugging investigation", dbg ? `<article class="panel" data-debug="${dbg.id}"><h3>${esc(dbg.title)}</h3><p>${md(dbg.problem)}</p><pre class="static-code">${hl(dbg.broken)}</pre></article><p class="small"><a href="${rel}debugging/">More cases in the Debugging Detective Laboratory</a></p>` : "")}
${sec("scenario", ++n, "Practical scenario", `<h3>${esc(L.scenario.title)}</h3><p>${md(L.scenario.text)}</p>${L.scenario.code ? `<div class="example" data-example="${L.id}-scenario"><div class="code-slot"><pre class="static-code">${hl(L.scenario.code)}</pre></div></div>` : ""}`)}
${sec("knowledge-check", ++n, "Knowledge check", `<div data-quiz="${L.id}">${L.quiz.map((q, i) => `<div class="panel"><p><strong>${i + 1}. ${md(q.question)}</strong></p>${q.code ? `<pre class="static-code">${hl(q.code)}</pre>` : ""}<ul>${q.options.map((o) => `<li>${md(o)}</li>`).join("")}</ul></div>`).join("")}</div>`)}
${sec("solutions", ++n, "Solutions and tests", `<p>Each exercise's solution appears in the exercise once you have run its tests. Solutions are one possible answer: the tests accept any implementation with the same behaviour.</p><details><summary>Automated acceptance tests for this lesson</summary><div class="body"><p class="small">These are the same checks the exercises run. They are visible on purpose: client-side tests help you learn and are not secret.</p><ul class="small">${L.exerciseData.map((x) => `<li><strong>${esc(x.title)}</strong>: ${x.tests.map((t) => esc(t.name) + (t.hidden ? " (extra case)" : "")).join("; ")}</li>`).join("")}${L.examples.filter((e) => e.env !== "dom").map((e) => `<li><strong>${e.id}</strong>: output matches the documented expected output</li>`).join("")}</ul></div></details><p class="small">${zipLink(rel, lz.file, "Download the whole lesson folder (examples, exercises, solutions, tests) as ZIP")}</p>`)}
${sec("source", ++n, "Source files", `<p>The lesson lives in the companion repository at <code>${esc(L.path)}/</code>. Every example on this page is generated from those files.</p><ul class="small"><li><a href="${src("README.md")}">README.md</a></li><li><a href="${src("lesson.json")}">lesson.json</a> (lesson metadata)</li>${L.examples.map((e) => `<li><a href="${src(e.files.js)}">${esc(e.files.js)}</a></li>`).join("")}${L.exerciseData.map((x) => `<li><a href="${REPO_URL}/tree/main/${x.dir}">${esc(x.dir.split("/").slice(-2).join("/"))}/</a></li>`).join("")}</ul><p class="small muted">These links open the files in the GitHub repository (${esc(REPO_URL)}). You can also use the ZIP download above.</p>`)}
${sec("summary", ++n, "Summary and next steps", `<ul>${L.summary.map((s) => `<li>${md(s)}</li>`).join("")}</ul><div class="grid-2"><div class="card"><h3>Related project</h3><p>${projLink(rel, L.relatedProject)}</p></div><div class="card"><h3>${L.next ? "Suggested next lesson" : "What comes next"}</h3><p>${L.next ? lessonLink(rel, L.next) : `This is the final lesson of the academy. Continue with the capstone project and record your work on the <a href="${rel}portfolio/">Portfolio</a> page.`}</p></div></div>`)}
${sec("prompts", ++n, "AI learning prompts", `<p class="muted">Copy a prompt into the AI assistant of your choice. Then verify what it says by running code here. No AI service is connected to this page.</p>${L.prompts.map((p) => `<div class="prompt"><span class="badge info">${esc(p.category)}</span> <strong>${esc(p.title)}</strong><pre>${esc(p.prompt)}</pre><div class="row"><button type="button" class="btn-sm" data-copy-prompt>Copy prompt</button></div></div>`).join("")}`)}
</div></div>`;
  // starter + scenario are runnable examples too
  data.examples[L.id + "-start"] = { id: L.id + "-start", title: "Starting example", env: L.starter.env || "worker", html: L.starter.html || "", css: L.starter.css || "", code: L.starter.code, filename: "start.js", expectError: /\berror\b/i.test(L.starter.note) && /fix/i.test(L.starter.note) };
  if (L.scenario.code) data.examples[L.id + "-scenario"] = { id: L.id + "-scenario", title: L.scenario.title, env: "worker", code: L.scenario.code, filename: "scenario.js" };
  page(url, layout({ rel, url, title: `Lesson ${L.number}: ${L.title} · JavaScript Tutorial`, description: `${L.objective} Interactive JavaScript lesson with ${L.examples.length} runnable examples, ${L.exercises.length} guided exercises, a debugging investigation and a knowledge check.`.slice(0, 300), crumbs: [["Learn", "learn/"], [lv.shortTitle, levelUrl(L.level)], ["Module " + mod.number, modUrl(mod.id)], ["Lesson " + L.number, url]], body, data, nav: "learn/", jsonld: [{ "@context": "https://schema.org", "@type": "LearningResource", name: `Lesson ${L.number}: ${L.title}`, description: L.objective, educationalLevel: lv.title, learningResourceType: "Interactive lesson", inLanguage: "en", isAccessibleForFree: true, author: { "@type": "Person", name: AUTHOR }, teaches: L.definitions.map((d) => d.term), timeRequired: "PT" + L.estimatedMinutes + "M", isPartOf: { "@type": "Course", name: NAME, url: SITE } }] }));
}

// ---------- level, module pages
const LEVEL_INTRO = {
  1: "Start from zero: what JavaScript is, values, decisions, loops and functions. By the end you can write small programs that calculate and decide, and you have built ten small applications.",
  2: "Work with real data: arrays, objects, array methods such as map, filter and reduce, modern syntax and how scope and closures work.",
  3: "Build interactive web pages: the DOM, events, forms and validation, application state, persistence and maintainable browser architecture.",
  4: "Asynchronous JavaScript, fetch and APIs, classes and prototypes, modules and advanced browser capabilities such as Canvas, Workers and offline apps.",
  5: "Professional tooling and Node.js: Git, npm, command-line tools, HTTP servers, REST APIs, testing, security and performance. Projects run on your own computer.",
  6: "Design and deliver complete applications: requirements, architecture, engineering patterns, AI-assisted development, production readiness and a portfolio capstone.",
};
for (const lv of man.levels) {
  const url = levelUrl(lv.number), rel = relFor(url);
  const mods = lv.modules.map((m) => modById[m]);
  const body = `<div class="lv lv-${lv.number}"><p>${levelTag(lv.number)}</p><h1>Level ${lv.number}: ${esc(lv.title)}</h1><p class="lede">${esc(LEVEL_INTRO[lv.number])}</p>
<p class="small muted">Lessons ${(lv.number - 1) * 25 + 1}–${lv.number * 25} · 5 modules · 10 projects. ${mods.some((m) => m.lessons.some((x) => availLessons.has(x))) ? "" : "The lessons of this level are in development; the outline below shows what it will cover."}</p>
${mods.map((m) => `<section class="panel lvbar"><h2>${m.lessons.some((x) => availLessons.has(x)) ? `<a href="${rel}${modUrl(m.id)}">Module ${m.number}: ${esc(m.title)}</a>` : `Module ${m.number}: ${esc(m.title)}`}</h2><ol start="${lessonById[m.lessons[0]].number}">${m.lessons.map((id) => `<li>${lessonLink(rel, id, lessonById[id].title)}</li>`).join("")}</ol></section>`).join("")}
<section class="panel"><h2>Level ${lv.number} projects</h2><ol start="${(lv.number - 1) * 10 + 1}">${lv.projects.map((p) => `<li>${projLink(rel, p).replace(/^<a href="([^"]+)">Project \d+: /, '<a href="$1">').replace(/^Project \d+: /, "")}${projById[p].capstone ? ` <span class="badge">${esc(projById[p].capstone)}</span>` : ""}</li>`).join("")}</ol></section></div>`;
  page(url, layout({ rel, url, title: `Level ${lv.number}: ${lv.title}`, description: `${LEVEL_INTRO[lv.number]} Part of a 150-lesson interactive JavaScript course from beginner to professional.`, crumbs: [["Learn", "learn/"], [lv.shortTitle, url]], body, nav: "learn/" }));
}
for (const m of man.modules.filter((m) => m.lessons.some((x) => availLessons.has(x)))) {
  const url = modUrl(m.id), rel = relFor(url), lv = levelByNum[m.level];
  const ls = m.lessons.map((id) => lessons.find((x) => x.id === id) || lessonById[id]);
  const ass = assessments.find((a) => a.module === m.id);
  const body = `<div class="lv lv-${m.level}"><p>${levelTag(m.level)}</p><h1>Module ${m.number}: ${esc(m.title)}</h1>
<div class="grid">${ls.map((L) => `<a class="card" href="${availLessons.has(L.id) ? rel + lessonUrl(L.id) : "#"}"><span class="small muted">Lesson ${L.number}</span><h3>${esc(L.title)}</h3>${L.objective ? `<p class="small">${md(L.objective)}</p><p class="small"><span data-lesson-state="${L.id}"></span></p>` : '<span class="badge planned">planned</span>'}</a>`).join("")}</div>
${ass ? `<section class="panel"><h2>Module mastery assessment</h2><p>${esc(ass.description)}</p><p><a class="btn btn-primary" href="${rel}assessments/${ass.slug}/">Take the ${esc(ass.title)}</a></p></section>` : ""}</div>`;
  page(url, layout({ rel, url, title: `Module ${m.number}: ${m.title}`, description: `Five interactive JavaScript lessons: ${m.lessons.map((id) => lessonById[id].title).join("; ")}.`, crumbs: [["Learn", "learn/"], [lv.shortTitle, levelUrl(m.level)], ["Module " + m.number, url]], body, nav: "learn/" }));
}

// ---------- roadmap
{
  const url = "learn/", rel = relFor(url);
  const body = `<h1>Learning roadmap</h1><p class="lede">Six levels, 30 modules, 150 lessons and 60 projects, from your first line of code to professional application development. Nothing is locked: start wherever fits you.</p>
<p class="row"><a class="btn btn-primary" href="${rel}${lessonUrl("lesson-001")}">Start Lesson 1</a><a class="btn" href="${rel}assessments/diagnostic/">Find my current level</a></p>
<div class="legend" aria-label="Legend"><span><i class="state-dot" data-s="not-started"></i>Not started</span><span><i class="state-dot" data-s="explored"></i>Explored</span><span><i class="state-dot" data-s="practiced"></i>Practiced</span><span><i class="state-dot" data-s="demonstrated"></i>Demonstrated</span><span><i class="state-dot" data-s="mastered"></i>Mastered</span><span><span class="badge planned">planned</span> not built yet</span></div>
<div data-workspace="roadmap" id="roadmap">${man.levels.map((lv) => `<section class="road-level lv lv-${lv.number}"><header><h2><a href="${rel}${levelUrl(lv.number)}">Level ${lv.number}: ${esc(lv.title)}</a></h2></header><div class="road-mods">${lv.modules.map((mid) => { const m = modById[mid]; return `<div class="road-mod"><h3>Module ${m.number}: ${esc(m.title)}</h3><ol>${m.lessons.map((id) => `<li><span class="ln">${lessonById[id].number}</span>${lessonLink(rel, id, lessonById[id].title)}</li>`).join("")}</ol></div>`; }).join("")}</div><div class="road-projects"><strong>Projects:</strong> ${lv.projects.map((p) => projLink(rel, p)).join(" · ")}</div></section>`).join("")}</div>`;
  page(url, layout({ rel, url, title: "Learning Roadmap: Learn JavaScript from Beginner to Advanced", description: "The complete JavaScript Professional Engineering Academy roadmap: 6 levels, 30 modules, 150 lessons and 60 projects, with your progress and recommended next step.", crumbs: [["Learn", url]], body, nav: "learn/", data: { workspace: "roadmap" } }));
}

// ---------- projects
for (const p of projects) {
  const url = projUrl(p.id), rel = relFor(url), lv = levelByNum[p.level];
  const stageZips = p.stages.map((s) => { const z = zipDir(p.path + "/" + s.dir, p.id + "-stage-" + String(s.n).padStart(2, "0"), "projects/" + p.id + "/stage-" + String(s.n).padStart(2, "0") + ".zip"); downloads.push(z); return z; });
  const zStarter = zipDir(p.path + "/starter", p.id + "-starter", "projects/" + p.id + "/starter.zip");
  const zSol = zipDir(p.path + "/solution", p.id + "-solution", "projects/" + p.id + "/solution.zip");
  const zAll = zipDir(p.path, projById[p.id].slug, "projects/" + p.id + "/complete-project.zip");
  downloads.push(zStarter, zSol, zAll);
  const stages = p.stages.map((s, i) => {
    const files = (kind) => Object.fromEntries(s[kind + "Files"].map((f) => [f, readText(p.path + "/" + s.dir + "/" + kind + "/" + f)]));
    return { ...s, starter: files("starter"), complete: files("complete"), tests: readJSON(p.path + "/" + s.dir + "/tests.json"), zip: rel + "downloads/" + stageZips[i].file };
  });
  const data = { project: { id: p.id, title: p.title, stages, readme: readText(p.path + "/README.md") } };
  const shots = fs.existsSync(path.join(ROOT, p.path, "screenshots")) ? fs.readdirSync(path.join(ROOT, p.path, "screenshots")).filter((f) => f.endsWith(".png")) : [];
  shots.forEach((f) => { fs.mkdirSync(path.join(OUT, "assets/img/projects", p.id), { recursive: true }); fs.copyFileSync(path.join(ROOT, p.path, "screenshots", f), path.join(OUT, "assets/img/projects", p.id, f)); });
  const arch = p.architecture;
  const body = `<div class="lv lv-${p.level}"><p>${levelTag(p.level)} <span class="badge">Project ${p.id.split("-")[1]} of 60</span> <span class="env ${p.runtime === "node" ? "node" : "dom"}">${p.runtime === "browser" ? "Runs in the browser" : esc(p.runtime)}</span></p>
<h1>Project ${Number(p.id.split("-")[1])}: ${esc(p.title)}</h1><p class="lede">${md(p.summary)}</p>
${p.recurring ? `<div class="note">${md(p.recurring)}</div>` : ""}${p.scope ? `<div class="note">${md(p.scope)}</div>` : ""}
<div class="grid-2">
<section class="panel"><h2>1 · The problem</h2><p>${md(p.problem)}</p><h3>User stories</h3><ul>${p.userStories.map((u) => `<li>${md(u)}</li>`).join("")}</ul></section>
<section class="panel"><h2>2 · Requirements</h2><ul>${p.requirements.map((r) => `<li>${md(r)}</li>`).join("")}</ul><h3>Acceptance criteria</h3><ul>${p.acceptance.map((a) => `<li>${md(a)}</li>`).join("")}</ul></section>
</div>
<section class="panel"><h2>Architecture</h2><div class="table-wrap"><table><thead><tr><th>Layer</th><th>File</th><th>Responsibility</th></tr></thead><tbody>${arch.layers.map((l) => `<tr><td>${esc(l.name)}</td><td><code>${esc(l.file)}</code></td><td>${md(l.role)}</td></tr>`).join("")}</tbody></table></div><p><strong>Flow:</strong> <code>${esc(arch.flow)}</code></p></section>
${shots.length ? `<section class="panel"><h2>Expected result</h2><div class="grid">${shots.map((f) => `<figure class="card"><img src="${rel}assets/img/projects/${p.id}/${f}" alt="${esc(p.title)}: ${esc(f.replace(/[-_]/g, " ").replace(/\.png$/, ""))}" loading="lazy" width="640"><figcaption class="small muted">${esc(f.replace(/\.png$/, "").replace(/[-_]/g, " "))}</figcaption></figure>`).join("")}</div><p class="small muted">Screenshots are captured automatically from the solution by the browser test suite.</p></section>` : ""}
<section class="panel" id="studio"><h2>Build it: guided stages</h2><p class="muted">Pick a stage, load its starter files, follow the steps, then run the app and the tests. Every stage is preserved separately, so loading one never overwrites another.</p>
<div data-workspace="project" id="project-studio"><ol>${p.stages.map((s) => `<li><strong>Stage ${s.n}: ${esc(s.title)}</strong> · ${md(s.goal)}</li>`).join("")}</ol></div></section>
<div class="grid-2">
<section class="panel"><h2>Troubleshooting</h2><dl>${p.troubleshooting.map((t) => `<dt><strong>${esc(t.problem)}</strong></dt><dd>${md(t.fix)}</dd>`).join("")}</dl></section>
<section class="panel"><h2>Extension challenges</h2><ol>${p.extensions.map((e) => `<li>${md(e)}</li>`).join("")}</ol></section>
</div>
<section class="panel"><h2>Downloads</h2><ul><li>${zipLink(rel, zStarter.file, "Starter files")}</li>${p.stages.map((s, i) => `<li>${zipLink(rel, stageZips[i].file, "Stage " + s.n + ": " + s.title + " (starter, complete, tests)")}</li>`).join("")}<li>${zipLink(rel, zSol.file, "Complete solution")}</li><li>${zipLink(rel, zAll.file, "Whole project folder (README, requirements, architecture, checkpoints, tests, sample data, prompts)")}</li></ul><p class="small muted">Browser projects open directly from <code>index.html</code>. Node.js unit tests: run <code>node --test</code> in the project folder.</p></section>
<section class="panel"><h2>AI development prompts</h2>${p.prompts.map((x) => `<div class="prompt"><pre>${esc(x)}</pre><div class="row"><button type="button" class="btn-sm" data-copy-prompt>Copy prompt</button></div></div>`).join("")}</section>
<section class="panel"><h2>Source</h2><p>Repository folder: <code>${esc(p.path)}/</code> · <a href="${REPO_URL}/tree/main/${p.path}">view on GitHub</a></p></section></div>`;
  page(url, layout({ rel, url, title: `Project: ${p.title} · JavaScript Project`, description: `${p.summary} Guided stages, starter files, checkpoints, automated tests and downloads.`, crumbs: [["Projects", "projects/"], ["Project " + Number(p.id.split("-")[1]), url]], body, data, nav: "projects/", jsonld: [{ "@context": "https://schema.org", "@type": "LearningResource", name: p.title, description: p.summary, learningResourceType: "Project", educationalLevel: lv.title, isAccessibleForFree: true, author: { "@type": "Person", name: AUTHOR } }] }));
}
{
  const url = "projects/", rel = relFor(url);
  const body = `<h1>60 JavaScript application projects</h1><p class="lede">Ten projects per level, each a complete guided build with requirements, starter files, checkpoints, tests and downloads. ${projects.length} are ready now; the rest are planned and shown so you can see where the path leads.</p>
${man.levels.map((lv) => `<section class="lv lv-${lv.number}"><h2>${levelTag(lv.number)} ${esc(lv.title)}</h2><div class="grid">${lv.projects.map((pid) => { const P = projById[pid], ok = availProjects.has(pid), full = projects.find((x) => x.id === pid); return `${ok ? `<a class="card pcard" href="${rel}${projUrl(pid)}">` : '<div class="card pcard planned">'}<span class="pn">Project ${P.number}</span><h3>${esc(P.title)}</h3>${P.capstone ? `<span class="badge">${esc(P.capstone)}</span>` : ""}<span class="small muted">${P.runtime === "node" ? "Local Node.js project" : P.runtime.includes("ai") ? "Browser · optional AI (fixtures by default)" : P.runtime.includes("api") ? "Browser · external API" : "Browser application"}</span>${ok ? `<p class="small">${md(full.summary)}</p><span class="badge ok">Ready · ${full.stages.length} stages</span>` : '<span class="badge planned">planned</span>'}${ok ? "</a>" : "</div>"}`; }).join("")}</div></section>`).join("")}`;
  page(url, layout({ rel, url, title: "60 JavaScript Coding Projects with Guided Steps and Tests", description: "JavaScript application projects from a tip calculator to professional capstones: requirements, starter files, checkpoints, automated tests and downloadable source.", crumbs: [["Projects", url]], body, nav: "projects/" }));
}

// ---------- examples library
const allExamples = [];
for (const L of lessons) for (const e of L.examples) allExamples.push({ id: e.id, title: e.title, lesson: L.id, lessonNumber: L.number, lessonTitle: L.title, level: L.level, env: e.env, concepts: e.concepts, difficulty: e.difficulty, feature: e.feature, browserApi: e.browserApi || "", appType: e.appType, explanation: e.explanation, expectedOutput: e.expectedOutput, code: e.code, html: e.html, css: e.css, url: lessonUrl(L.id) + "#" + e.id, source: L.path + "/" + e.files.js, filename: path.basename(e.files.js) });
{
  const url = "examples/", rel = relFor(url);
  const body = `<h1>JavaScript code examples</h1><p class="lede">${allExamples.length} runnable examples, each generated from its source file, with expected output, common mistakes and a modification challenge. Filter by concept, level, feature or environment.</p>
<div data-workspace="examples"><div class="grid">${allExamples.map((e) => `<a class="card" href="${rel}${e.url}"><span class="small muted">${e.id} · Lesson ${e.lessonNumber}</span><h3>${esc(e.title)}</h3><p class="small">${md(e.explanation)}</p></a>`).join("")}</div></div>`;
  page(url, layout({ rel, url, title: "JavaScript Code Examples You Can Run", description: "Runnable JavaScript examples organised by concept, difficulty, lesson, feature and browser API, each with expected output and a challenge.", crumbs: [["Examples", url]], body, nav: "learn/", data: { examples: Object.fromEntries(allExamples.map((e) => [e.id, e])), exampleList: allExamples.map((e) => e.id) } }));
}

// ---------- exercises studio
{
  const url = "exercises/", rel = relFor(url);
  const xs = lessons.flatMap((L) => L.exerciseData.map((x) => ({ ...x, L })));
  const body = `<h1>Guided Exercise Studio</h1><p class="lede">${xs.length} guided exercises with predictions, three-level hints, automatic verification and solutions. Open one below or work through them inside each lesson.</p>
<div data-workspace="exercises">${lessons.map((L) => `<section class="panel"><h2>Lesson ${L.number}: ${esc(L.title)}</h2><ul>${L.exerciseData.map((x) => `<li><a href="${rel}${lessonUrl(L.id)}#${x.id}">Exercise ${x.type}: ${esc(x.title)}</a> <span data-exercise-state="${x.id}" class="small"></span></li>`).join("")}</ul></section>`).join("")}</div>`;
  page(url, layout({ rel, url, title: "JavaScript Interactive Exercises with Automatic Tests", description: "Guided JavaScript exercises: explore and modify, complete the implementation and build independently, verified by automated tests.", crumbs: [["Exercises", url]], body, nav: "learn/", data: { workspace: "exercises" } }));
}

// ---------- debugging lab
{
  const url = "debugging/", rel = relFor(url);
  const data = { debugging: Object.fromEntries(debugging.map((d) => [d.id, d])) };
  const body = `<h1>Debugging Detective Laboratory</h1><p class="lede">Realistic bugs to investigate: reproduce the problem, read the evidence, form a hypothesis, repair the code and verify the fix with automated checks. ${debugging.length} cases are open now.</p>
<div class="note"><p><strong>How to investigate:</strong> reproduce → locate → inspect → change one thing → verify. Resist replacing the code wholesale (with AI or otherwise): the goal is to find the cause.</p></div>
${debugging.map((d) => `<article class="panel" id="${d.id}" data-debug="${d.id}"><h2>${esc(d.title)}</h2><p>${md(d.problem)}</p><pre class="static-code">${hl(d.broken)}</pre></article>`).join("")}`;
  page(url, layout({ rel, url, title: "JavaScript Debugging Exercises: Investigate Real Bugs", description: "JavaScript debugging investigations with broken code, reproduction steps, hints, automated verification and root-cause explanations.", crumbs: [["Debugging", url]], body, data, nav: "debugging/" }));
}

// ---------- learning objects
{
  const url = "objects/", rel = relFor(url);
  const groups = [...new Set(man.learningObjects.map((o) => o.group))];
  const ready = new Set(objects.map((o) => o.id));
  const body = `<h1>Interactive learning objects</h1><p class="lede">Small interactive tools that make one idea visible. ${objects.length} of the planned 100 are ready; each has editable inputs, a real result, a guided experiment and a prediction.</p>
${groups.map((g) => `<section><h2>${esc(g)}</h2><div class="grid">${man.learningObjects.filter((o) => o.group === g).map((o) => ready.has(o.id) ? `<a class="card" href="${rel}${objUrl(objects.find((x) => x.id === o.id))}"><span class="small muted">${o.number}</span><h3>${esc(o.title)}</h3><span class="badge ok">Ready</span></a>` : `<div class="card pcard planned"><span class="small muted">${o.number}</span><h3>${esc(o.title)}</h3><span class="badge planned">planned</span></div>`).join("")}</div></section>`).join("")}`;
  page(url, layout({ rel, url, title: "Interactive JavaScript Learning Objects", description: "Interactive tools that visualise JavaScript concepts: variables, data types, expressions and template literals, with guided experiments.", crumbs: [["Learning objects", url]], body, nav: "learn/" }));
  for (const o of objects) {
    const u = objUrl(o), r = relFor(u);
    const b = `<p><span class="badge">Learning object ${Number(o.id.split("-")[1])} of 100</span></p><h1>${esc(o.title)}</h1><p class="lede">${md(o.intro)}</p>
<div class="obj-stage" data-object="${o.module}"><p class="muted">Loading…</p></div>
<div class="grid-2"><section class="panel"><h2>What it shows</h2><p>${md(o.explanation)}</p></section><section class="panel"><h2>Guided experiment</h2><ol>${o.experiment.map((x) => `<li>${md(x)}</li>`).join("")}</ol></section></div>
<section class="panel"><h2>Predict</h2><div data-object-predict></div><p>${md(o.prediction.question)}</p></section>
<section class="panel"><h2>Related</h2><p><strong>Lessons:</strong> ${o.lessons.map((l) => lessonLink(r, l)).join(", ")}</p><p><strong>Projects:</strong> ${o.projects.map((p) => projLink(r, p)).join(", ")}</p><p class="small">Source: <code>web/assets/js/objects/${o.module}.js</code> in the companion repository.</p></section>`;
    page(u, layout({ rel: r, url: u, title: o.title + " · Interactive JavaScript Tool", description: o.intro.slice(0, 250), crumbs: [["Learning objects", "objects/"], [o.title, u]], body: b, data: { objects: { [o.module]: o }, objectPrediction: o.prediction }, nav: "learn/" }));
  }
}

// ---------- playground, visualizer
{
  const url = "playground/", rel = relFor(url);
  const starters = allExamples.filter((e) => e.env !== "dom").map((e) => ({ id: e.id, title: e.title, code: e.code }));
  const body = `<h1>JavaScript Engineering Playground</h1><p class="lede">A real editor with console output, error reporting, time limits and examples. Your code is saved in this browser as you type.</p><div data-workspace="playground"><pre class="static-code">// Loading the playground…</pre></div>
<details><summary>How the playground runs your code</summary><div class="body"><ul class="small"><li>Plain JavaScript runs in a Web Worker inside a sandboxed frame with no access to this page, cookies or saved progress.</li><li>Runs stop after 5 seconds; loops stop after 2,000,000 repetitions.</li><li>Top-level <code>await</code> works, and timers are allowed to finish (up to 1.5 seconds after the code ends).</li><li>Browser page mode runs HTML, CSS and JavaScript together in a sandboxed preview.</li></ul></div></details>`;
  page(url, layout({ rel, url, title: "JavaScript Playground: Run JavaScript Online", description: "Write and run JavaScript in your browser with a sandboxed console, error explanations, browser-page previews and starter examples.", crumbs: [["Playground", url]], body, nav: "playground/", data: { starters } }));
}
{
  const url = "visualizer/", rel = relFor(url);
  const body = `<h1>JavaScript Execution Visualizer</h1><p class="lede">Step through your own code: the current line, the variables in each scope and the call stack at every step.</p>
<div class="note"><p><strong>Educational model.</strong> The visualizer runs your code with tracing calls added before each statement. Values are real, taken from the running program, but this is not the JavaScript engine's internal debugger: it does not show engine optimisations, and async functions and generators run without appearing on the drawn call stack. Up to 1,500 steps are recorded.</p></div>
<div data-workspace="visualizer"><pre class="static-code">// Loading…</pre></div>`;
  page(url, layout({ rel, url, title: "JavaScript Execution Visualizer: Variables, Scope and Call Stack", description: "Visualise JavaScript execution step by step: variables, scope chain and call stack from an instrumented run of your code.", crumbs: [["Visualizer", url]], body, nav: "playground/", data: { presets: [{ title: "Variables change", code: "let score = 10;\nconst bonus = 5;\nscore = score + bonus;\nconsole.log(score);\n" }, { title: "Function calls", code: "function lineTotal(price, qty) {\n  const total = price * qty;\n  return total;\n}\nfunction cartTotal() {\n  const a = lineTotal(25, 2);\n  const b = lineTotal(40, 1);\n  return a + b;\n}\nconsole.log(cartTotal());\n" }, { title: "Loop", code: "let sum = 0;\nfor (let i = 1; i <= 4; i++) {\n  sum = sum + i;\n}\nconsole.log(sum);\n" }, { title: "Temporal dead zone", code: "console.log(\"start\");\nconsole.log(typeof later);\nlet later = 1;\n" }] } }));
}

// ---------- reference and glossary
{
  const url = "reference/", rel = relFor(url);
  const entry = (r, api) => `<article class="panel" id="${r.id}"><h3>${esc(r.name)} <span class="badge">${esc(r.group)}</span></h3><p>${md(r.definition)}</p><dl class="kv small"><dt>Syntax</dt><dd><pre class="static-code">${esc(r.syntax)}</pre></dd><dt>Parameters</dt><dd>${md(r.parameters)}</dd><dt>Returns</dt><dd>${md(r.returns)}</dd><dt>Example</dt><dd><div class="example" data-example="${r.id}"><div class="code-slot"><pre class="static-code">${hl(r.example)}</pre></div><p class="small">Expected output:</p><div class="expected">${esc(r.output.join("\n"))}</div></div></dd><dt>Common mistakes</dt><dd>${r.mistakes.map(md).join("<br>")}</dd><dt>Practical use</dt><dd>${md(r.practical)}</dd><dt>Lessons</dt><dd>${r.lessons.map((l) => lessonLink(rel, l)).join(", ")}</dd><dt>Official docs</dt><dd><a href="${esc(r.docs)}" rel="noopener">MDN Web Docs</a>${api ? "" : ' · <a href="https://tc39.es/ecma262/" rel="noopener">ECMAScript specification</a>'}</dd></dl></article>`;
  const exMap = {};
  refJS.forEach((r) => (exMap[r.id] = { id: r.id, title: r.name, env: "worker", code: r.example, filename: r.id + ".js" }));
  refAPI.forEach((r) => (exMap[r.id] = { id: r.id, title: r.name, env: "dom", code: r.example, html: r.html || "<p>Preview</p>", filename: r.id + ".js" }));
  const body = `<h1>JavaScript reference</h1><p class="lede">An educational reference for the language features and browser APIs used in the academy, with runnable examples. It grows with each lesson; for the complete language, follow the MDN and ECMAScript links.</p>
<div class="field"><label for="ref-search">Search the reference</label><input id="ref-search" type="search" placeholder="for example console, Number, querySelector" data-filter-target="#ref-list article"></div>
<div id="ref-list"><h2>Language</h2>${refJS.map((r) => entry(r, false)).join("")}<h2 id="browser-apis">Browser APIs</h2>${refAPI.map((r) => entry(r, true)).join("")}</div>`;
  page(url, layout({ rel, url, title: "JavaScript Reference with Runnable Examples", description: "Searchable JavaScript and browser API reference: syntax, parameters, return values, runnable examples, common mistakes and MDN links.", crumbs: [["Reference", url]], body, nav: "reference/", data: { examples: exMap } }));
}
{
  const url = "glossary/", rel = relFor(url);
  const body = `<h1>JavaScript glossary</h1><p class="lede">${glossary.length} terms explained for beginners, with an optional technical definition and links to the lessons that use them.</p>
<div class="field"><label for="g-search">Search terms</label><input id="g-search" type="search" placeholder="Type a term" data-filter-target="#glossary-list > div"></div>
<dl id="glossary-list" class="defs">${glossary.slice().sort((a, b) => a.term.localeCompare(b.term)).map((g) => `<div id="${g.id}"><dt>${esc(g.term)}</dt><dd>${md(g.beginner)}<details><summary class="small">Technical definition</summary><div class="body small">${md(g.technical)}</div></details>${g.example ? `<pre class="static-code">${esc(g.example)}</pre>` : ""}<p class="tiny">${g.lessons.map((l) => lessonLink(rel, l, "Lesson " + lessonById[l].number)).join(" · ")}</p></dd></div>`).join("")}</dl>`;
  page(url, layout({ rel, url, title: "JavaScript Glossary for Beginners and Professionals", description: "JavaScript terms explained simply, with technical definitions, examples and links to interactive lessons.", crumbs: [["Glossary", url]], body, nav: "reference/" }));
}

// ---------- help
{
  const url = "help/", rel = relFor(url);
  const body = `<h1>Help Center</h1><p class="lede">Everything about using the academy, in one place.</p><div class="field"><label for="help-search">Search help</label><input id="help-search" type="search" placeholder="for example hints, storage, keyboard" data-filter-target="#help-list details"></div>
<div id="help-list">${help.map((t) => `<details id="${t.id}"><summary>${esc(t.title)}</summary><div class="body"><ul>${t.body.map((b) => `<li>${md(b)}</li>`).join("")}</ul></div></details>`).join("")}</div>`;
  page(url, layout({ rel, url, title: "Help Center", description: "How to use the JavaScript Professional Engineering Academy: running code, errors, exercises, tests, projects, storage, accessibility and Presenter Mode.", crumbs: [["Help", url]], body, nav: "help/" }));
}

// ---------- portfolio
{
  const url = "portfolio/", rel = relFor(url);
  const body = `<h1>Learning portfolio</h1><p class="lede">Your demonstrated work: lessons, exercises, investigations, projects and skills, plus your own applications. Everything is stored only in this browser.</p><div class="note warn"><p>This portfolio records your learning. It is not an accredited professional certification.</p></div><div data-workspace="portfolio"><p class="muted">Loading your progress…</p></div>`;
  page(url, layout({ rel, url, title: "Your JavaScript Portfolio and Progress", description: "Track demonstrated JavaScript skills, completed exercises and projects, and export a portfolio README.", crumbs: [["Portfolio", url]], body, nav: "", data: { workspace: "portfolio", exerciseIndex, debuggingIndex: debugging.map((d) => ({ id: d.id, title: d.title })) } }));
}

// ---------- prompts library
{
  const url = "prompts/", rel = relFor(url);
  const all = lessons.flatMap((L) => L.prompts.map((p) => ({ ...p, source: "Lesson " + L.number, url: lessonUrl(L.id) + "#prompts" }))).concat(projects.flatMap((p) => p.prompts.map((x) => ({ category: "Project development", title: p.title, prompt: x, source: "Project " + Number(p.id.split("-")[1]), url: projUrl(p.id) })))).concat(prompts);
  const cats = [...new Set(all.map((p) => p.category))].sort();
  const body = `<h1>AI development prompts</h1><p class="lede">${all.length} reusable prompts. Each states the context, the task, constraints, expected behaviour and how to test the answer. Use them with any AI assistant, then verify the result by running code.</p>
<div class="note"><p>Use AI to explain, review and suggest; then inspect the code, run it, run the tests and check security yourself. No AI service is connected to the academy.</p></div>
<div class="field"><label for="p-search">Filter prompts</label><input id="p-search" type="search" placeholder="for example debugging" data-filter-target="#prompt-list .prompt"></div>
<div id="prompt-list">${cats.map((c) => `<h2>${esc(c)}</h2>${all.filter((p) => p.category === c).map((p) => `<div class="prompt"><span class="badge">${esc(p.source || "")}</span> <strong>${esc(p.title)}</strong><pre>${esc(p.prompt)}</pre><div class="row"><button type="button" class="btn-sm" data-copy-prompt>Copy prompt</button>${p.url ? `<a class="btn btn-sm" href="${rel}${p.url}">Open source page</a>` : ""}</div></div>`).join("")}`).join("")}</div>`;
  page(url, layout({ rel, url, title: "AI Prompts for Learning and Building JavaScript", description: "Reusable AI development prompts for JavaScript: explanation, prediction, debugging, testing, refactoring and code review, with constraints and tests.", crumbs: [["AI prompts", url]], body, nav: "" }));
}

// ---------- assessments
for (const a of assessments) {
  const url = "assessments/" + a.slug + "/", rel = relFor(url);
  const body = `<h1>${esc(a.title)}</h1><p class="lede">${esc(a.description)}</p><div data-workspace="assessment"><p class="muted">Loading…</p></div>`;
  page(url, layout({ rel, url, title: a.title, description: a.description, crumbs: [["Learn", "learn/"], [a.title, url]], body, nav: "learn/", data: { assessment: a } }));
}

// ---------- presenter
{
  const url = "presenter/", rel = relFor(url);
  const body = `<h1>Presenter Mode</h1><p class="lede">Ready-to-record demonstrations: narration and exact screen actions beside the live academy page. ${demos.length} of the planned 50 demonstrations are ready.</p><div data-workspace="presenter"><ul>${demos.map((d) => `<li><a href="${rel}presenter/?demo=${d.id}">${esc(d.title)}</a></li>`).join("")}</ul></div>`;
  page(url, layout({ rel, url, title: "Presenter Mode: JavaScript Video Demonstrations", description: "Ready-to-record JavaScript demonstrations with narration, exact screen actions and expected output, plus CSV export for video production.", crumbs: [["Presenter", url]], body, nav: "", data: { demos } }));
}

// ---------- home
{
  const url = "", rel = "";
  const L1 = lessons[0];
  const body = `<section class="hero"><p class="small muted">JavaScript Professional Engineering Academy · by ${AUTHOR}</p><h1>What could you build if you truly understood JavaScript?</h1><p class="lede">Learn, experiment, build, debug and engineer professional JavaScript applications. Predict what code will do, run it, inspect it, test it, and build a portfolio of working applications, from your first line of code to professional development.</p>
<div class="actions4">
<a class="action" href="${lessonUrl("lesson-001")}"><span class="n">1</span><span><strong>Start My First JavaScript Lesson</strong><span>Lesson 1: ${esc(L1.title)}</span></span></a>
<a class="action" href="projects/"><span class="n">2</span><span><strong>Explore the 60 Application Projects</strong><span>From a tip calculator to professional capstones</span></span></a>
<a class="action" href="assessments/diagnostic/"><span class="n">3</span><span><strong>Find My Current Skill Level</strong><span>12 questions, about 5 minutes</span></span></a>
<a class="action" href="playground/"><span class="n">4</span><span><strong>Open the JavaScript Engineering Playground</strong><span>Write and run code right now</span></span></a>
</div></section>
<section class="mission" id="mission" aria-labelledby="mission-h"><h2 id="mission-h">Your three-minute mission</h2><p class="muted">Seven small steps. No setup, no account. The code runs safely in your browser.</p><div data-workspace="mission"><pre class="static-code">console.log("Hello! I am writing JavaScript.");</pre></div></section>
<section><h2>How the academy works</h2><div class="grid">
<div class="card"><h3>Discover → Predict → Understand</h3><p>Every lesson opens with a question and a small working example, then asks you to predict before you run.</p></div>
<div class="card"><h3>Experiment → Build → Test</h3><p>Three guided exercises per lesson, verified by automated tests that accept any correct solution.</p></div>
<div class="card"><h3>Explain → Reflect → Extend</h3><p>Debugging investigations, knowledge checks and AI prompts that make you verify, not just accept.</p></div>
<div class="card"><h3>Three learning modes</h3><p>Guided, Independent Exploration or Professional Engineering. Switch any time in the header; progress is kept.</p></div>
</div></section>
<section><h2>Six levels to professional</h2><div class="grid">${man.levels.map((lv) => `<a class="card lv lv-${lv.number} lvbar" href="${levelUrl(lv.number)}"><span class="lvtag">Level ${lv.number}</span><h3>${esc(lv.title)}</h3><p class="small">${esc(LEVEL_INTRO[lv.number])}</p></a>`).join("")}</div></section>
<section class="panel"><h2>What is ready today</h2><p>This academy is being built in phases, and only finished, tested material is published. Available now: ${readySummary} with ${allExamples.length} examples, ${Object.keys(exerciseIndex).length} guided exercises and ${debugging.length} debugging investigations, the Tip Calculator and the ten-stage Shopping Cart projects, ${objects.length} learning objects, ${assessments.length - 1} module mastery assessments, the playground, the execution visualizer and the Help Center. <a href="coverage/">See the full coverage report</a>.</p></section>
<section><h2>More from DiscoveryVIP</h2><p>Laurence Svekis's other guides, courses and Vibe Learning resources are in the <a href="https://discoveryvip.com/guides.php">DiscoveryVIP guide library</a>.</p></section>`;
  page(url, layout({ rel, url, title: NAME + ": Learn JavaScript from Beginner to Professional", description: "An interactive JavaScript course: 150 lessons, runnable examples, guided exercises with tests, debugging investigations and 60 application projects, from first line of code to professional development.", body, nav: "", data: { workspace: "mission" }, jsonld: [{ "@context": "https://schema.org", "@type": "Course", name: NAME, description: "Learn, experiment, build, debug and engineer professional JavaScript applications.", provider: { "@type": "Organization", name: "DiscoveryVIP", sameAs: "https://discoveryvip.com/" }, author: { "@type": "Person", name: AUTHOR }, isAccessibleForFree: true, inLanguage: "en", hasCourseInstance: { "@type": "CourseInstance", courseMode: "online", courseWorkload: "PT100H" } }] }));
}

// ---------- coverage page (rendered from coverage.json written by scripts/coverage.mjs)
{
  const url = "coverage/", rel = relFor(url);
  const cov = exists("reports/coverage.json") ? readJSON("reports/coverage.json") : null;
  const issues = exists("reports/issues.json") ? readJSON("reports/issues.json") : [];
  const body = `<h1>Coverage, test results and known limitations</h1><p class="lede">An honest record of what is implemented, reviewed and tested. Empty pages, placeholders and non-working controls are never counted.</p>
${cov ? `<p class="small muted">Generated ${esc(cov.generated)}.</p><div class="table-wrap"><table><thead><tr><th>Item</th><th>Target</th><th>Implemented</th><th>Tested</th><th>Status</th></tr></thead><tbody>${cov.items.map((i) => `<tr><td>${esc(i.name)}</td><td>${i.target}</td><td>${i.implemented}</td><td>${i.tested ?? "–"}</td><td><span class="badge ${i.implemented >= i.target ? "ok" : i.implemented ? "warn" : "planned"}">${i.implemented >= i.target ? "complete" : i.implemented ? "partial" : "not started"}</span>${i.note ? `<div class="tiny muted">${esc(i.note)}</div>` : ""}</td></tr>`).join("")}</tbody></table></div>
<h2>Test results</h2><ul>${cov.tests.map((t) => `<li>${esc(t.suite)}: <strong>${t.passed}</strong> passed, <strong>${t.failed}</strong> failed${t.note ? " · " + esc(t.note) : ""}</li>`).join("")}</ul>` : "<p>Coverage report not generated.</p>"}
<h2>Functionality status</h2><div class="table-wrap"><table><thead><tr><th>Area</th><th>Status</th></tr></thead><tbody>${(cov ? cov.status : []).map((s) => `<tr><td>${esc(s.area)}</td><td><span class="badge ${s.state === "implemented and tested" ? "ok" : s.state === "simulated" ? "warn" : "planned"}">${esc(s.state)}</span> ${esc(s.note || "")}</td></tr>`).join("")}</tbody></table></div>
<h2>Known limitations</h2><ul>${(cov ? cov.limitations : []).map((l) => `<li>${md(l)}</li>`).join("")}</ul>
<h2>Issue register</h2>${issues.length ? `<div class="table-wrap"><table><thead><tr><th>ID</th><th>Issue</th><th>Status</th></tr></thead><tbody>${issues.map((i) => `<tr><td>${esc(i.id)}</td><td>${md(i.text)}</td><td>${esc(i.status)}</td></tr>`).join("")}</tbody></table></div>` : "<p>No open issues.</p>"}`;
  page(url, layout({ rel, url, title: "Coverage Report and Known Limitations", description: "What the JavaScript Professional Engineering Academy has implemented and tested so far, and its known limitations.", crumbs: [["Coverage", url]], body, nav: "" }));
}

// ---------- 404-safe extras, sitemap, manifest of the build
write("assets/img/favicon.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="7" fill="#f0db4f"/><text x="16" y="22" font-family="Menlo,monospace" font-size="14" font-weight="700" text-anchor="middle" fill="#1d1d1d">JS</text></svg>');
write(".htaccess", "# JavaScript Professional Engineering Academy\nOptions -Indexes\nAddType text/javascript .js .mjs\nAddType application/json .json\nAddType application/zip .zip\n<IfModule mod_headers.c>\n  <FilesMatch \"\\.(css|js|svg|png)$\">\n    Header set Cache-Control \"public, max-age=3600\"\n  </FilesMatch>\n</IfModule>\n");
write("sitemap-urls.txt", pages.join("\n") + "\n");
write("assets/data/build.json", JSON.stringify({ built: new Date().toISOString(), pages: pages.length, downloads: downloads.length }, null, 1));
console.log(`Built ${pages.length} pages and ${downloads.length + 0} ZIP downloads into ${path.relative(process.cwd(), OUT) || OUT}`);
