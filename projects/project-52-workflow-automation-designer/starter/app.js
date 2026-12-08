// app.js · draws the rule list, the rule builder form, the ticket table and the run log, and handles import and export. You write this file.

const KEY = "jspa-workflow";
const $ = (id) => document.querySelector("#" + id);
let rules = loadRules();
let lastRun = null;
let nextId = 100;

// Draws the rule list.
function renderRules() {
  // TODO (stage 1): one li per rule: describeRule text plus Up and Delete buttons (data-move, data-delete with the rule id; aria-label naming the rule)
}

// Draws the ticket table.
function renderTable(records) {
  // TODO (stage 1): a row per record: id, subject, priority, assignee (or '—'), tags joined with ', ' (or '—')
}

// Runs the workflow and shows the result.
function run() {
  // TODO (stage 2): run: lastRun = runWorkflow(rules, TICKETS); table, summary and a log line 'T-101: Money questions to Billing' per match
}

// The builder form.
function bindForm() {
  // TODO (stage 2): build a rule from the form (one condition, one action); show validateRule messages in #rule-errors or add it, save, reset and re-render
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
