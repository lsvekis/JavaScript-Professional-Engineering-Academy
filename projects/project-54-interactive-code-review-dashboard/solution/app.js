// app.js · draws the changed files, the code with its findings, the filterable findings table, the risk meter and the decision. You write this file.

const KEY = "jspa-review-dismissed";
const $ = (id) => document.querySelector("#" + id);
const files = parseDiff(DIFF);
const findings = reviewDiff(files, RULES);
let dismissed = loadDismissed();
let selected = files[0] ? files[0].file : null;

// The changed files.
function renderFiles() {
  const s = diffStats(files);
  $("diff-stats").textContent = s.files + " files · +" + s.added + " −" + s.removed;
  $("files").replaceChildren(...files.map((f) => {
    const li = document.createElement("li");
    const b = Object.assign(document.createElement("button"), { type: "button", textContent: f.file + " +" + f.added.length + " −" + f.removed });
    b.dataset.file = f.file;
    b.setAttribute("aria-current", String(f.file === selected));
    li.append(b);
    return li;
  }));
}

// The added lines of the selected file, with findings under them.
function renderCode() {
  const f = files.find((x) => x.file === selected);
  if (!f) return;
  const open = openFindings(findings, dismissed);
  const out = [];
  for (const a of f.added) {
    out.push(String(a.line).padStart(3) + " + " + a.text);
    for (const x of open.filter((x) => x.file === f.file && x.line === a.line)) out.push("    ↳ " + x.severity + ": " + x.message);
  }
  $("code").textContent = out.join("\n");
}

// The findings table.
function renderFindings() {
  const filter = $("filter").value;
  const open = openFindings(findings, dismissed).filter((f) => filter === "all" || f.severity === filter);
  $("findings").replaceChildren(...open.map((f) => {
    const tr = document.createElement("tr");
    tr.dataset.id = f.id;
    const badge = Object.assign(document.createElement("span"), { className: "sev sev-" + f.severity, textContent: f.severity });
    const b = Object.assign(document.createElement("button"), { type: "button", textContent: "Dismiss" });
    b.dataset.dismiss = f.id;
    b.setAttribute("aria-label", "Dismiss " + f.file + ":" + f.line);
    const cells = [badge, f.file + ":" + f.line, f.message, b].map((v) => {
      const td = document.createElement("td");
      td.append(v);
      return td;
    });
    tr.append(...cells);
    return tr;
  }));
}

// The risk meter.
function renderRisk() {
  const r = riskScore(openFindings(findings, dismissed), diffStats(files));
  $("risk").value = r.score;
  $("risk-text").textContent = "Risk " + r.score + "/100 (" + r.level + ")";
}

// File and filter events.
function bindView() {
  $("files").addEventListener("click", (event) => {
    const b = event.target.closest("[data-file]");
    if (!b) return;
    selected = b.dataset.file;
    render();
  });
  $("filter").addEventListener("change", renderFindings);
}

// Dismissing findings.
function bindDismiss() {
  $("findings").addEventListener("click", (event) => {
    const b = event.target.closest("[data-dismiss]");
    if (!b) return;
    try {
      dismissed = dismiss(dismissed, b.dataset.dismiss, $("reason").value);
    } catch (error) {
      $("dismiss-error").textContent = error.message;
      $("reason").focus();
      return;
    }
    $("dismiss-error").textContent = "";
    $("reason").value = "";
    localStorage.setItem(KEY, JSON.stringify(dismissed));
    render();
  });
}

// The decision and the Markdown comment.
function renderDecision() {
  const open = openFindings(findings, dismissed);
  const result = decide(open);
  $("decision").textContent = result.decision + ": " + result.reason;
  $("markdown").value = reviewMarkdown(open, result);
}

// Loads saved dismissals.
function loadDismissed() {
  try {
    const d = JSON.parse(localStorage.getItem(KEY));
    return d && typeof d === "object" && !Array.isArray(d) && Object.values(d).every((v) => typeof v === "string") ? d : {};
  } catch (e) {
    return {};
  }
}

function render() {
  renderFiles();
  renderCode();
  renderFindings();
  renderRisk();
  renderDecision();
}
bindView();
bindDismiss();
render();
