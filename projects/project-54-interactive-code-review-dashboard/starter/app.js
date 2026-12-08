// app.js · draws the changed files, the code with its findings, the filterable findings table, the risk meter and the decision. You write this file.

const KEY = "jspa-review-dismissed";
const $ = (id) => document.querySelector("#" + id);
const files = parseDiff(DIFF);
const findings = reviewDiff(files, RULES);
let dismissed = loadDismissed();
let selected = files[0] ? files[0].file : null;

// The changed files.
function renderFiles() {
  // TODO (stage 1): #diff-stats '3 files · +14 −3'; a button per file 'src/cart.js +8 −1' (data-file, aria-current on the selected one)
}

// The added lines of the selected file, with findings under them.
function renderCode() {
  // TODO (stage 1): #code: one line per added line 'nn + text', followed by '    ↳ severity: message' for each open finding on that line
}

// The findings table.
function renderFindings() {
  // TODO (stage 2): rows for the open findings that match #filter: severity badge, 'file:line', message, and a Dismiss button (data-dismiss = id, aria-label names the location)
}

// The risk meter.
function renderRisk() {
  // TODO (stage 2): #risk value and #risk-text 'Risk 37/100 (high)' from the open findings
}

// File and filter events.
function bindView() {
  // TODO (stage 2): file buttons change selected; the filter re-renders the table
}

// Dismissing findings.
function bindDismiss() {
  // TODO (stage 3): Dismiss: dismiss(dismissed, id, #reason value) in try/catch; errors go to #dismiss-error and focus #reason; success clears the reason, saves and re-renders
}

// The decision and the Markdown comment.
function renderDecision() {
  // TODO (stage 3): #decision 'Request changes: 3 errors must be fixed.'; #markdown gets reviewMarkdown
}

// Loads saved dismissals.
function loadDismissed() {
  // TODO (stage 3): parse KEY in try/catch; keep it only when it is a plain object of strings; otherwise {}
  return {};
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
