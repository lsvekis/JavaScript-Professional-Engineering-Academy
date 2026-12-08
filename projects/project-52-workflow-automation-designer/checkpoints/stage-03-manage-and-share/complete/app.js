// app.js · draws the rule list, the rule builder form, the ticket table and the run log, and handles import and export. You write this file.

const KEY = "jspa-workflow";
const $ = (id) => document.querySelector("#" + id);
let rules = loadRules();
let lastRun = null;
let nextId = 100;

// Draws the rule list.
function renderRules() {
  $("rules").replaceChildren(...rules.map((rule) => {
    const li = document.createElement("li");
    li.dataset.id = rule.id;
    const text = Object.assign(document.createElement("span"), { className: "rule-text", textContent: rule.name + ": " + describeRule(rule) });
    const up = Object.assign(document.createElement("button"), { type: "button", textContent: "Up" });
    up.dataset.move = rule.id;
    up.setAttribute("aria-label", "Move " + rule.name + " up");
    const del = Object.assign(document.createElement("button"), { type: "button", textContent: "Delete" });
    del.dataset.delete = rule.id;
    del.setAttribute("aria-label", "Delete " + rule.name);
    li.append(text, up, del);
    return li;
  }));
}

// Draws the ticket table.
function renderTable(records) {
  $("tickets").replaceChildren(...records.map((r) => {
    const tr = document.createElement("tr");
    tr.dataset.id = r.id;
    for (const v of [r.id, r.subject, r.priority, r.assignee || "—", r.tags.join(", ") || "—"]) tr.append(Object.assign(document.createElement("td"), { textContent: v }));
    return tr;
  }));
}

// Runs the workflow and shows the result.
function run() {
  lastRun = runWorkflow(rules, TICKETS);
  renderTable(lastRun.records);
  $("summary").textContent = summarize(lastRun);
  $("log").replaceChildren(...lastRun.log.map((e) => Object.assign(document.createElement("li"), { textContent: e.record + ": " + e.rule })));
}

// The builder form.
function bindForm() {
  $("rule-form").addEventListener("submit", (event) => {
    event.preventDefault();
    const rule = {
      id: "r" + nextId,
      name: $("rule-name").value.trim(),
      match: "all",
      conditions: [{ field: $("cond-field").value, op: $("cond-op").value, value: $("cond-value").value.trim() }],
      actions: [{ type: $("act-type").value, value: $("act-value").value.trim() }],
    };
    if ($("rule-stop").checked) rule.stop = true;
    const errors = validateRule(rule);
    $("rule-errors").replaceChildren(...errors.map((e) => Object.assign(document.createElement("li"), { textContent: e })));
    if (errors.length) return;
    nextId += 1;
    rules = [...rules, rule];
    save();
    $("rule-form").reset();
    renderRules();
  });
  $("run").addEventListener("click", run);
}

// Reorders and deletes rules.
function bindRuleList() {
  $("rules").addEventListener("click", (event) => {
    const move = event.target.closest("[data-move]");
    const del = event.target.closest("[data-delete]");
    if (move) rules = moveRule(rules, move.dataset.move, -1);
    else if (del) rules = rules.filter((r) => r.id !== del.dataset.delete);
    else return;
    save();
    renderRules();
  });
}

// Import and export.
function bindImportExport() {
  $("export").addEventListener("click", () => {
    $("io").value = exportRules(rules);
    $("io-status").textContent = "Exported " + rules.length + " rules.";
  });
  $("import").addEventListener("click", () => {
    const result = importRules($("io").value);
    if (result.rules.length) {
      rules = result.rules;
      save();
      renderRules();
    }
    $("io-status").textContent = [result.rules.length ? "Imported " + result.rules.length + " rules." : "Nothing imported.", ...result.errors].join(" ");
  });
}

// Saves the rule list.
function save() {
  localStorage.setItem(KEY, exportRules(rules));
}

// Loads the rule list.
function loadRules() {
  const saved = localStorage.getItem(KEY);
  const result = saved ? importRules(saved) : { rules: [] };
  return result.rules.length ? result.rules : structuredClone(DEFAULT_RULES);
}

bindForm();
bindRuleList();
bindImportExport();
renderRules();
renderTable(TICKETS);
