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
  // TODO (stage 2): analysis = analyzeResources(RESOURCES); one <li> per issue
}

// Checks the budget from the form.
function renderBudget() {
  // TODO (stage 2): read the four inputs as numbers, checkBudget, draw rows with 'Pass' (class pass) or 'Over by n KB' (class fail); numbers formatted with toLocaleString('en-US')
}

// Measures two implementations on this machine.
function runBenchmark() {
  // TODO (stage 3): benchmark two ways of building a 2,000-line string with performance.now(); list each median and p95, then the compare() sentence
}

renderResources();
renderIssues();
renderBudget();
$("budget-form").addEventListener("submit", (event) => {
  event.preventDefault();
  renderBudget();
});
$("run-bench").addEventListener("click", runBenchmark);
