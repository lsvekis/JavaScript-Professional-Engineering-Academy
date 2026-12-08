// summarise(findings): findings are { id, severity: "high"|"medium"|"low", status: "open"|"fixed"|"wontfix", note }
// Returns lines: "<open high> high, <open medium> medium, <open low> low open"
// then one line per OPEN finding, sorted high -> medium -> low then by id: "<id> [<severity>] <note>"
// then "ready to publish" if no high findings are open, else "fix high findings first".
const findings = [
  { id: "F3", severity: "low", status: "open", note: "inconsistent button labels" },
  { id: "F1", severity: "high", status: "fixed", note: "XSS in comment list" },
  { id: "F4", severity: "medium", status: "open", note: "no loading state on save" },
  { id: "F2", severity: "high", status: "open", note: "API key in client bundle" },
  { id: "F5", severity: "low", status: "wontfix", note: "IE11 layout" }
];
console.log(summarise(findings).join("\n"));
