// Functional browser tests for the built academy (Chromium via Playwright).
// Usage: serve dist/ (python3 -m http.server 8765 in dist), then node tests/browser/functional.cjs [baseUrl] [--screenshots]
const { chromium } = require("playwright");
const fs = require("fs"), path = require("path");
const BASE = (process.argv.find((a) => a.startsWith("http")) || "http://localhost:8765/javascript-professional-academy/");
const SHOTS = process.argv.includes("--screenshots");
const ROOT = path.join(__dirname, "../..");
const results = []; let current = "";
const say = (ok, msg) => { results.push({ group: current, ok: !!ok, msg }); console.log((ok ? "  ✓ " : "  ✗ ") + msg); };
const DIST = path.join(ROOT, "dist/javascript-professional-academy");
const LESSONS = fs.readdirSync(path.join(DIST, "lessons")).filter((d) => /^lesson-\d{3}-/.test(d) && fs.existsSync(path.join(DIST, "lessons", d, "index.html"))).sort();
let exerciseTotal = 0;
const ready = (page) => page.waitForFunction(() => document.documentElement.dataset.hydrated === "true", null, { timeout: 20000 });
async function open(ctx, url) { const page = await ctx.newPage(); const errs = []; page.on("pageerror", (e) => errs.push(e.message)); await page.goto(BASE + url); await ready(page); page.errs = errs; return page; }
async function setEditor(loc, value) { await loc.evaluate((ta, v) => { ta.value = v; ta.dispatchEvent(new Event("input", { bubbles: true })); }, value); }
const data = (page) => page.evaluate(() => JSON.parse(document.getElementById("page-data").textContent));

(async () => {
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ viewport: { width: 1280, height: 900 } });

  current = "Lesson examples run in the browser";
  console.log(current);
  for (const L of LESSONS) {
    const page = await open(ctx, "lessons/" + L + "/");
    const d = await data(page);
    for (const [id, ex] of Object.entries(d.examples)) {
      const host = page.locator(`[data-example="${id}"]`);
      await host.locator("button.primary").first().click();
      await host.locator("button.primary").first().waitFor({ state: "visible" });
      await page.waitForFunction((id) => { const b = document.querySelector(`[data-example="${id}"] button.primary`); return b && !b.disabled; }, id, { timeout: 15000 });
      const err = await host.locator(".errbox").count();
      const lines = await host.locator(".console li").allTextContents();
      const expectErr = !!ex.expectError && err > 0; // the lesson 5 starter shows an error on purpose
      say(err === 0 || expectErr, `${id} (${ex.env}) runs: ${lines.length} console lines${err ? ", shows an error (intended)" : ""}`);
    }
    say(!page.errs.length, `${L}: no page errors`);
    await page.close();
  }

  current = "Exercises: starter fails, solution passes, state persists";
  console.log(current);
  for (const L of LESSONS) {
    const page = await open(ctx, "lessons/" + L + "/");
    const d = await data(page);
    for (const [id, ex] of Object.entries(d.exercises)) {
      exerciseTotal++;
      const host = page.locator(`[data-exercise="${id}"]`);
      const runTests = host.getByRole("button", { name: "✓ Run Tests" });
      await runTests.click(); await page.waitForFunction((id) => document.querySelector(`[data-exercise="${id}"] .tests-head`), id, { timeout: 15000 });
      const before = await host.locator(".tests-head").textContent();
      await setEditor(host.locator("textarea").first(), ex.solution);
      await runTests.click(); await page.waitForFunction((id) => /All tests pass/.test(document.querySelector(`[data-exercise="${id}"] .tests-head`)?.textContent || ""), id, { timeout: 15000 }).catch(() => {});
      const after = await host.locator(".tests-head").textContent();
      say(!/All tests pass/.test(before) && /All tests pass/.test(after), `${id}: starter "${before.replace(/All tests pass|Keep going/, "").trim()}" → solution "${after.replace(/All tests pass|Keep going/, "").trim()}"`);
      const hint = host.getByRole("button", { name: /Show Hint/ });
      if (await hint.count()) { await hint.click(); say(/Hint 1/.test(await host.textContent()), `${id}: first hint opens`); }
    }
    // debugging investigation: broken fails, fixed passes
    for (const [id, dbg] of Object.entries(d.debugging)) {
      const host = page.locator(`[data-debug="${id}"]`);
      const verify = host.getByRole("button", { name: "✓ Verify Fix" });
      await verify.click(); await page.waitForTimeout(400); await page.waitForFunction((id) => document.querySelector(`[data-debug="${id}"] .tests-head`), id, { timeout: 15000 });
      const before = await host.locator(".tests-head").textContent();
      await setEditor(host.locator("textarea").first(), dbg.fixed);
      await verify.click(); await page.waitForFunction((id) => /All tests pass/.test(document.querySelector(`[data-debug="${id}"] .tests-head`)?.textContent || ""), id, { timeout: 15000 }).catch(() => {});
      const after = await host.locator(".tests-head").textContent();
      say(!/All tests pass/.test(before) && /All tests pass/.test(after), `${id}: broken fails, fixed passes`);
    }
    await page.reload(); await ready(page);
    const passed = await page.locator("[data-exercise] .badge.ok").count();
    say(passed === Object.keys(d.exercises).length, `${L}: ${passed} exercises still show Passed after reload (IndexedDB)`);
    await page.close();
  }
  {
    const page = await open(ctx, "learn/");
    const dots = await page.locator('#roadmap .state-dot[data-s="practiced"], #roadmap .state-dot[data-s="demonstrated"], #roadmap .state-dot[data-s="mastered"]').count();
    say(dots >= 5, `Roadmap shows progress states for ${dots} lessons`);
    await page.close();
  }

  current = "Project Studio: every stage";
  console.log(current);
  for (const P of fs.readdirSync(path.join(DIST, "projects")).filter((d) => /^project-\d+-/.test(d)).sort()) {
    const page = await open(ctx, "projects/" + P + "/");
    const d = await data(page);
    for (const s of d.project.stages) {
      const r = await page.evaluate(async (n) => { const st = document.querySelector("#project-studio").jspaStudio; await st.load(n, "complete"); await new Promise((r) => setTimeout(r, 300)); const c = await st.run(true); await st.load(n, "starter"); const s = await st.run(true); return { c: c.results.filter((t) => t.pass).length, ct: c.results.length, s: s.results.filter((t) => t.pass).length, st: s.results.length, err: c.r.error && c.r.error.message }; }, s.n);
      say(r.ct > 0 && r.c === r.ct && r.s < r.st, `${P} stage ${s.n} (${s.env}): complete ${r.c}/${r.ct}, starter ${r.s}/${r.st}${r.err ? " error: " + r.err : ""}`);
    }
    // stages are preserved: edit stage 1, switch, come back
    const kept = await page.evaluate(async () => { const st = document.querySelector("#project-studio").jspaStudio; await st.load(1); const ta = document.querySelector("#project-studio textarea"); ta.value = ta.value + "\n// my note"; ta.dispatchEvent(new Event("input", { bubbles: true })); await new Promise((r) => setTimeout(r, 700)); await st.load(2); await st.load(1); return document.querySelector("#project-studio textarea").value.includes("// my note"); });
    say(kept, `${P}: edits to stage 1 survive switching stages`);
    if (SHOTS) {
      const last = d.project.stages.at(-1);
      await page.evaluate(async (n) => { const st = document.querySelector("#project-studio").jspaStudio; await st.load(n, "complete"); }, last.n);
      await page.waitForTimeout(900);
      const dir = path.join(ROOT, "projects", P, "screenshots"); fs.mkdirSync(dir, { recursive: true });
      if (P.startsWith("project-09")) await page.frameLocator("#project-studio iframe").locator("[data-add=\"A\"]").evaluate((b) => { b.click(); b.click(); document.querySelector('[data-add="B"]').click(); document.querySelector("#code").value = "SAVE10"; document.querySelector("#code-form").requestSubmit(); });
      if (P.startsWith("project-01")) await page.frameLocator("#project-studio iframe").locator("form").evaluate((f) => { const set = (s, v) => { const e = f.querySelector(s); if (e) e.value = v; }; set("#bill", "120"); set("#percent", "15"); set("#people", "3"); f.requestSubmit(); });
      const demo = JSON.parse(fs.readFileSync(path.join(ROOT, "projects", P, "project.json"), "utf8")).demo;
      if (demo) await page.frameLocator("#project-studio iframe").locator("body").evaluate((b, code) => { new Function(code)(); }, demo).catch((e) => say(false, `${P}: demo script failed: ${e.message.split("\n")[0]}`));
      await page.locator("#project-studio iframe").evaluate((f) => { f.style.height = "820px"; document.querySelectorAll(".toast").forEach((t) => t.remove()); });
      await page.waitForTimeout(400);
      await page.locator("#project-studio iframe").screenshot({ path: path.join(dir, "finished-app.png") });
      say(true, `${P}: screenshot saved`);
    }
    say(!page.errs.length, `${P}: no page errors ${page.errs.join("; ")}`);
    await page.close();
  }

  current = "Learning objects and workspaces";
  console.log(current);
  {
    const page = await open(ctx, "objects/002-data-type-inspector/");
    await page.getByRole("button", { name: '""', exact: true }).click(); await page.waitForTimeout(800);
    const rows = await page.locator(".kv-table tr").allTextContents();
    say(rows.some((r) => /Number\(value\)\s*0/.test(r)) && rows.some((r) => /typeof\s*"string"/.test(r)), "Data type inspector: \"\" is a string that converts to 0");
    await page.close();
  }
  {
    const page = await open(ctx, "objects/005-mathematical-expression-evaluator/");
    await page.getByRole("button", { name: "2 ** 3 ** 2" }).click(); await page.waitForTimeout(800);
    say(/512/.test(await page.locator(".esteps").textContent()), "Expression evaluator: 2 ** 3 ** 2 = 512 (right-associative)");
    await page.fill("#mee-input", "4 + alert(1)"); await page.getByRole("button", { name: "Evaluate" }).click(); await page.waitForTimeout(400);
    say(await page.locator(".errbox").count() === 1, "Expression evaluator rejects non-arithmetic input");
    await page.close();
  }
  {
    const page = await open(ctx, "objects/004-template-literal-builder/");
    await page.fill("#tlb-quantity", "4"); await page.waitForTimeout(900);
    const out = await page.locator(".tlb-out").textContent();
    say(/4 × Notebook = 18/.test(out) && /match exactly/.test(out), "Template literal builder: three outputs, template and + match");
    await page.close();
  }
  {
    // Learning objects 003–035: each computes a real result in the sandbox.
    const checks = [
      ["003-string-manipulation-laboratory", async (p) => { await p.selectOption("#slab-m", { label: ".trim()" }); }, /"Ada Lovelace"/],
      ["006-type-conversion-explorer", null, /parseInt\(v, 10\)\s*42/],
      ["007-equality-comparison-laboratory", null, /disagree/],
      ["008-logical-operator-explorer", async (p) => { await p.getByRole("button", { name: '""  ·  "Guest"' }).click(); }, /"Guest".*right side evaluated/s],
      ["011-for-loop-execution-explorer", null, /Body ran\s*5 times/],
      ["013-nested-loop-pattern-builder", null, /Inner body ran\s*10 times/],
      ["014-function-argument-explorer", async (p) => { await p.getByRole("button", { name: "Default used" }).click(); }, /"Canada".*default was used/s],
      ["009-conditional-decision-tree", null, /Shipping: 4\.99/],
      ["010-switch-statement-visualizer", null, /pro 12/],
      ["012-while-loop-visualizer", null, /4 1000/],
      ["015-function-return-value-visualizer", null, /21/],
      ["016-array-operation-explorer", null, /changed \(mutated\)/],
      ["017-array-indexing-visualizer", null, /"green".*element number 2/s],
      ["018-array-sorting-laboratory", null, /disagree.*\[1, 3, 10, 25, 100\]/s],
      ["019-array-search-explorer", null, /The value is in the array/],
      ["020-map-transformation-visualizer", null, /\.map\(\) returned \[24, 50, 16, 80\]/],
      ["021-filter-selection-visualizer", null, /\.filter\(\) returned \[25, 40\]/],
      ["022-reduce-accumulator-explorer", null, /\.reduce\(\) returned 85/],
      ["023-data-pipeline-builder", null, /2 \[30, 45\] 75/],
      ["024-object-property-inspector", null, /"pro".*is an own property/s],
      ["025-nested-object-explorer", null, /"York".*Every step exists/s],
      ["026-reference-versus-value-laboratory", null, /10 15/],
      ["027-shallow-versus-deep-copy-explorer", null, /Report \["draft", "urgent"\]/],
      ["028-destructuring-visualizer", null, /Ada pro/],
      ["029-spread-and-rest-explorer", null, /2 \["apple", "pear", "bread"\]/],
      ["030-optional-chaining-laboratory", null, /TypeError.*keeps it/s],
      ["031-set-operations-explorer", null, /duplicate value/],
      ["032-map-collection-visualizer", null, /2 4/],
      ["033-scope-chain-explorer", null, /Shop 40 Free delivery/],
      ["034-closure-visualizer", null, /3 1/],
      ["035-hoisting-and-temporal-dead-zone-explorer", null, /\$4\.50/],
    ];
    const toEnd = async (p) => { await p.waitForFunction(() => { const r = document.querySelector('.obj-stage input[type=range]'); return r && !r.disabled; }, null, { timeout: 15000 }); await p.evaluate(() => { const r = document.querySelector('.obj-stage input[type=range]'); r.value = r.max; r.dispatchEvent(new Event("input", { bubbles: true })); }); };
    for (const c of checks) if (/^(009|010|012|015|023|026|027|028|029|032|033|034|035)-/.test(c[0])) c[1] = toEnd;
    for (const [slug, act, re] of checks) {
      const page = await open(ctx, "objects/" + slug + "/");
      await page.waitForTimeout(700); if (act) { await act(page); await page.waitForTimeout(900); }
      const t = await page.locator(".obj-stage").textContent();
      say(re.test(t) && !page.errs.length, "Learning object " + slug + " computes its result");
      await page.close();
    }
  }
  {
    // Level 3 browser learning objects: wait for the object (and its sandboxed preview, where it has one) to finish
    const l3 = [
      ["036-dom-tree-inspector", /4 elements \(including body\)/],
      ["037-css-selector-explorer", /3 matches in document order/],
      ["038-element-creation-laboratory", /3 items created/],
      ["039-dom-update-visualizer", /b elements in #b: 1/],
      ["040-event-listener-laboratory", /click number 1/],
      ["041-event-propagation-visualizer", /capture outer phase 1/],
      ["042-event-delegation-explorer", /clicked item 1/],
      ["043-form-data-inspector", /getAll\(topic\): \["css"\]/],
      ["044-input-validation-laboratory", /"200" valid: false \| failed: rangeOverflow/],
      ["045-application-state-visualizer", /derived total: 0/],
      ["046-state-to-interface-rendering-explorer", /2 of 3 tasks shown/],
      ["047-local-storage-inspector", /visits: 1/],
      ["048-json-serialization-laboratory", /changed on the way through JSON/],
      ["049-indexeddb-data-explorer", /records:.*Buy milk.*Call Sam/],
      ["050-dynamic-list-rendering-laboratory", /3\. .*toggle/],
      ["051-search-and-filter-interface", /all 8 -> searched 8 -> filtered 8 -> page 1\/3/],
      ["052-pagination-explorer", /Page 1 of 5/],
      ["053-component-lifecycle-model", /Counter 1 created/],
      ["054-accessible-interaction-laboratory", /active: Info/],
      ["055-responsive-application-preview", /Ready\. Switch widths/],
    ];
    for (const [slug, re] of l3) {
      const page = await open(ctx, "objects/" + slug + "/");
      await page.waitForFunction((src) => new RegExp(src, "s").test(document.querySelector(".obj-stage")?.textContent || ""), re.source, { timeout: 15000 }).catch(() => {});
      const t = await page.locator(".obj-stage").textContent();
      say(re.test(t) && !page.errs.length, "Learning object " + slug + " computes its result");
      await page.close();
    }
    const page = await open(ctx, "objects/047-local-storage-inspector/");
    await page.waitForFunction(() => /visits: 1/.test(document.querySelector(".obj-stage").textContent), null, { timeout: 15000 }).catch(() => {});
    await page.getByRole("button", { name: "Simulate a page reload" }).click();
    await page.waitForFunction(() => /visits: 2/.test(document.querySelector(".obj-stage .console").textContent), null, { timeout: 15000 }).catch(() => {});
    say(/visits: 2/.test(await page.locator(".obj-stage .console").textContent()), "Local storage inspector keeps stored data across a simulated reload");
    await page.close();
  }
  {
    const page = await open(ctx, "lessons/" + LESSONS[4] + "/");
    await page.selectOption("#ed-sample", { label: "Misspelled variable" }); await page.waitForTimeout(900);
    const t = await page.locator("[data-object] table").textContent();
    say(/ReferenceError/.test(t) && /totl is not defined/.test(t), "Error decoder reproduces and decodes a real ReferenceError");
    await page.close();
  }
  {
    const page = await open(ctx, "lessons/" + LESSONS[0] + "/");
    for (let i = 0; i < 9; i++) await page.locator(`input[name="host-${i}"]`).first().check();
    await page.getByRole("button", { name: "Check my sorting" }).click();
    say(/of 9 sorted correctly/.test(await page.locator(".sorter + .runbar + .feedback").textContent()), "Host sorter gives per-item feedback");
    await page.close();
  }
  {
    const page = await open(ctx, "visualizer/");
    await page.getByRole("button", { name: "Function calls" }).click(); await page.waitForTimeout(800);
    let sawNested = false;
    for (let i = 0; i < 12; i++) { await page.getByRole("button", { name: "Step ▶" }).click(); const st = await page.locator("ol.stack").textContent(); if (/lineTotal/.test(st) && /cartTotal/.test(st)) { sawNested = true; break; } }
    say(sawNested, "Visualizer shows lineTotal above cartTotal on the call stack");
    await page.close();
  }
  {
    const page = await open(ctx, "");
    const ta = page.locator("#mission textarea"); const run = page.locator("#mission").getByRole("button", { name: "▶ Run Code" });
    const codes = ['console.log("Hello! I am writing JavaScript.");', 'console.log("Hello from Sam");', 'console.log("Hello from Sam");\nconsole.log("Second line");', 'console.log("Hello from Sam");\nconsole.log(25 * 2 + 40);', 'const price = 25;\nconsole.log("Hi");\nconsole.log(price * 2);', 'const price = 25;\nconsole.log("Hi);', 'const price = 25;\nconsole.log("Hi");'];
    for (const c of codes) { await setEditor(ta, c); await run.click(); await page.waitForTimeout(500); }
    say(/Mission complete/.test(await page.locator("#mission").textContent()), "Home mission: seven steps complete from real runs");
    await page.close();
  }
  {
    const page = await open(ctx, "playground/");
    await setEditor(page.locator("textarea").first(), 'let r = [];\ntry { r.push(parent.document.title); } catch (e) { r.push("parent blocked: " + e.name); }\ntry { r.push(String(localStorage.length)); } catch (e) { r.push("storage blocked"); }\ntry { r.push(document.cookie); } catch (e) { r.push("no document"); }\nconsole.log(r.join(" | "));\nwhile (true) {}');
    await page.getByRole("button", { name: "▶ Run Code" }).click();
    await page.waitForFunction(() => document.querySelector(".errbox"), null, { timeout: 15000 });
    const out = await page.locator(".console").textContent(), err = await page.locator(".errbox").textContent();
    say(!/JavaScript Playground/.test(out) && /blocked|no document|undefined/.test(out), "Sandbox: learner code cannot read the academy page (" + out.replace(/Console output\d+ lines?/, "").trim().slice(0, 90) + ")");
    say(/Loop limit|TimeoutError|time/.test(err), "Sandbox: an infinite loop is stopped");
    await page.reload(); await ready(page);
    say(/while \(true\)/.test(await page.locator("textarea").first().inputValue()), "Playground code is restored after reload");
    await page.close();
  }

  current = "Assessments, presenter, portfolio";
  console.log(current);
  {
    const page = await open(ctx, "assessments/module-01-mastery/");
    const d = await data(page);
    for (const q of d.assessment.questions) await page.locator(`input[name="${q.id}"][value="${q.answer}"]`).check();
    await setEditor(page.locator("textarea").first(), d.assessment.practical.solution);
    await page.getByRole("button", { name: "▶ Run Code and Tests" }).click(); await page.waitForTimeout(1200);
    await page.getByRole("button", { name: "Check my answers" }).click(); await page.waitForTimeout(300);
    say(/Module mastery demonstrated/.test(await page.locator("[data-workspace]").textContent()), "Module 1 mastery: correct answers + passing practical = demonstrated");
    await page.close();
  }
  {
    const page = await open(ctx, "assessments/diagnostic/");
    const d = await data(page);
    for (const q of d.assessment.questions) await page.locator(`input[name="${q.id}"][value="${q.band === "foundations" ? q.answer : (q.answer + 1) % q.options.length}"]`).check();
    await page.getByRole("button", { name: "See my result" }).click(); await page.waitForTimeout(300);
    say(/Go to Lesson 6/.test(await page.locator("[data-workspace]").textContent()), "Diagnostic: strong foundations, weak core → recommends Lesson 6");
    await page.close();
  }
  {
    const demos = JSON.parse(fs.readFileSync(path.join(ROOT, "presenter/demos.json"), "utf8"));
    for (const d of demos) {
      const page = await open(ctx, d.page);
      const missing = [];
      for (const s of d.steps) {
        const found = await page.evaluate((t) => { if (t.selector) return !!document.querySelector(t.selector); return [...document.querySelectorAll("button, a, summary, label, select, [role=tab]")].some((el) => el.textContent.trim() === t.text); }, s.target);
        if (!found) missing.push(s.target.text || s.target.selector);
      }
      say(!missing.length, `${d.id} "${d.title}": ${d.steps.length - missing.length}/${d.steps.length} named controls exist${missing.length ? " · missing " + missing.join(", ") : ""}`);
      await page.close();
    }
    const page = await open(ctx, "presenter/?demo=demo-07");
    await page.waitForFunction(() => /control named in this step is on the page/.test(document.body.textContent), null, { timeout: 20000 }).catch(() => {});
    say(/control named in this step is on the page/.test(await page.locator("[data-workspace]").textContent()), "Presenter view verifies the live page beside the script");
    const [dl] = await Promise.all([page.waitForEvent("download"), page.getByRole("button", { name: /Export all demonstrations/ }).click()]);
    const csv = fs.readFileSync(await dl.path(), "utf8");
    say(csv.split("\r\n").length > 20 && csv.startsWith('"demo_id"'), "Presenter CSV export has a header and one row per step");
    await page.close();
  }
  {
    const page = await open(ctx, "portfolio/");
    const stats = await page.locator(".stats").textContent();
    say(new RegExp("Exercises passed\\s*" + exerciseTotal + " / " + exerciseTotal).test(stats), "Portfolio counts " + exerciseTotal + " passed exercises (" + stats.replace(/\s+/g, " ").trim() + ")");
    const [dl] = await Promise.all([page.waitForEvent("download"), page.getByRole("button", { name: "Download portfolio README" }).click()]);
    const md = fs.readFileSync(await dl.path(), "utf8");
    say(md.includes("## Exercises passed (" + exerciseTotal + ")") && /not an accredited certification/.test(md), "Portfolio README export lists the passed work honestly");
    const [dj] = await Promise.all([page.waitForEvent("download"), page.getByRole("button", { name: "Export progress (JSON)" }).click()]);
    const exp = JSON.parse(fs.readFileSync(await dj.path(), "utf8"));
    say(exp.app === "javascript-professional-academy" && Object.keys(exp.data).length > 20, "Progress export is a valid JSON file (" + Object.keys(exp.data).length + " entries)");
    await page.close();
  }

  current = "Accessibility and layout";
  console.log(current);
  {
    const mob = await browser.newContext({ viewport: { width: 375, height: 800 }, isMobile: true, hasTouch: true });
    for (const u of ["", "lessons/" + LESSONS[1] + "/", "projects/project-09-shopping-cart-price-calculator/", "playground/", "visualizer/", "objects/005-mathematical-expression-evaluator/", "portfolio/", "learn/"]) {
      const page = await open(mob, u);
      const w = await page.evaluate(() => ({ sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth }));
      say(w.sw <= w.cw + 1, `375px wide: no horizontal page scroll on /${u} (${w.sw} ≤ ${w.cw})`);
      await page.close();
    }
    await mob.close();
    const page = await open(ctx, "lessons/" + LESSONS[0] + "/");
    await page.keyboard.press("Tab");
    say(await page.evaluate(() => document.activeElement.classList.contains("skip")), "First Tab focuses the skip link");
    const a11y = await page.evaluate(() => {
      const issues = [];
      document.querySelectorAll("img").forEach((i) => { if (!i.hasAttribute("alt")) issues.push("img without alt"); });
      document.querySelectorAll("button").forEach((b) => { if (!b.textContent.trim() && !b.getAttribute("aria-label")) issues.push("button without a name"); });
      document.querySelectorAll("input, select, textarea").forEach((el) => { if (el.type === "hidden" || el.closest("[aria-hidden=true]")) return; const id = el.id; const named = el.getAttribute("aria-label") || el.getAttribute("aria-labelledby") || (id && document.querySelector(`label[for="${id}"]`)) || el.closest("label"); if (!named) issues.push("unlabelled " + el.tagName.toLowerCase() + (el.name ? "[" + el.name + "]" : "")); });
      const ids = [...document.querySelectorAll("[id]")].map((e) => e.id); const dup = ids.filter((x, i) => ids.indexOf(x) !== i); if (dup.length) issues.push("duplicate ids: " + [...new Set(dup)].join(","));
      const h1 = document.querySelectorAll("h1").length; if (h1 !== 1) issues.push(h1 + " h1 elements");
      if (!document.documentElement.lang) issues.push("no lang");
      return issues;
    });
    say(!a11y.length, "Lesson 1 structural accessibility checks" + (a11y.length ? ": " + a11y.slice(0, 8).join("; ") : ""));
    await page.emulateMedia({ colorScheme: "dark" }); await page.waitForTimeout(200);
    const bg = await page.evaluate(() => getComputedStyle(document.body).backgroundColor);
    say(bg !== "rgb(255, 255, 255)" && bg !== "rgba(0, 0, 0, 0)", "Dark colour scheme applies (" + bg + ")");
    await page.close();
  }

  await browser.close();
  const failed = results.filter((r) => !r.ok);
  console.log(`\nFunctional: ${results.length - failed.length} of ${results.length} checks passed.`);
  if (failed.length) console.log("Failed:\n" + failed.map((f) => " - [" + f.group + "] " + f.msg).join("\n"));
  fs.mkdirSync(path.join(ROOT, "reports"), { recursive: true });
  fs.writeFileSync(path.join(ROOT, "reports/browser-functional.json"), JSON.stringify({ when: new Date().toISOString(), passed: results.length - failed.length, failed: failed.length, results }, null, 1));
  process.exit(failed.length ? 1 : 0);
})().catch((e) => { console.error(e); process.exit(2); });
