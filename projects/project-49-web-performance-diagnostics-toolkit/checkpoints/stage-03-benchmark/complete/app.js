// app.js · draws the resource table, the issues, the budget check and the benchmark results. You write this file.

const $ = (id) => document.querySelector("#" + id);
const td = (text, cls) => Object.assign(document.createElement("td"), { textContent: text, className: cls || "" });
let analysis = null;

// Draws the resource table and the timing line.
function renderResources() {
  $("resources").tBodies[0].replaceChildren(...RESOURCES.map((r) => {
    const tr = document.createElement("tr");
    tr.append(td(r.name), td(r.type), td(r.sizeKB + " KB", "num"), td(formatMs(r.durationMs), "num"), td(r.renderBlocking ? "Yes" : "No"));
    return tr;
  }));
  const s = stats(RESOURCES.map((r) => r.durationMs));
  $("timing").textContent = s.count + " requests · median " + formatMs(s.median) + " · p95 " + formatMs(s.p95);
}

// Lists the advice.
function renderIssues() {
  analysis = analyzeResources(RESOURCES);
  $("issues").replaceChildren(...analysis.issues.map((i) => Object.assign(document.createElement("li"), { textContent: i })));
}

// Checks the budget from the form.
function renderBudget() {
  const n = (id) => Number($(id).value);
  const rows = checkBudget(analysis, { totalKB: n("b-total"), scriptKB: n("b-script"), imageKB: n("b-image"), requests: n("b-requests") });
  const fmt = (v, unit) => v.toLocaleString("en-US") + (unit ? " " + unit : "");
  $("budget").tBodies[0].replaceChildren(...rows.map((r) => {
    const tr = document.createElement("tr");
    tr.append(td(r.metric), td(fmt(r.actual, r.unit), "num"), td(fmt(r.limit, r.unit), "num"), td(r.ok ? "Pass" : "Over by " + fmt(r.actual - r.limit, r.unit), r.ok ? "pass" : "fail"));
    return tr;
  }));
}

// Measures two implementations on this machine.
function runBenchmark() {
  const lines = Array.from({ length: 2000 }, (_, i) => "Row " + i);
  const plus = () => {
    let s = "";
    for (const l of lines) s += l + "\n";
    return s;
  };
  const join = () => lines.map((l) => l + "\n").join("");
  const a = benchmark(plus);
  const b = benchmark(join);
  const line = (name, samples) => {
    const s = stats(samples);
    return name + ": median " + formatMs(s.median) + ", p95 " + formatMs(s.p95) + " (" + s.count + " runs)";
  };
  $("bench").replaceChildren(...[line("+= concatenation", a), line("array join", b), compare("+= concatenation", a, "array join", b)].map((t) => Object.assign(document.createElement("li"), { textContent: t })));
}

renderResources();
renderIssues();
renderBudget();
$("budget-form").addEventListener("submit", (event) => {
  event.preventDefault();
  renderBudget();
});
$("run-bench").addEventListener("click", runBenchmark);
