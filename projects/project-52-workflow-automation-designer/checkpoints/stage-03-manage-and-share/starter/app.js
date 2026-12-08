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
  // TODO (stage 3): clicks on #rules: data-move → moveRule(rules, id, -1); data-delete → remove; then save and renderRules
}

// Import and export.
function bindImportExport() {
  // TODO (stage 3): Export puts exportRules(rules) in #io; Import runs importRules(#io), reports 'Imported n rules.' plus the errors, and replaces the rules only when at least one is valid
}

// Saves the rule list.
function save() {
  // TODO (stage 3): write exportRules(rules) to KEY
}

// Loads the rule list.
function loadRules() {
  // TODO (stage 3): read KEY with importRules and fall back to a copy of DEFAULT_RULES
  return structuredClone(DEFAULT_RULES);
}

bindForm();
bindRuleList();
bindImportExport();
renderRules();
renderTable(TICKETS);
