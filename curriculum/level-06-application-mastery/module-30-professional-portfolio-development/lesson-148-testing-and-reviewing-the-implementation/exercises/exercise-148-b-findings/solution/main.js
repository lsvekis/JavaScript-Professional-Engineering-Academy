function summarise(findings) {
  const rank = { high: 0, medium: 1, low: 2 };
  const open = findings.filter((f) => f.status === "open").sort((a, b) => rank[a.severity] - rank[b.severity] || a.id.localeCompare(b.id));
  const count = (s) => open.filter((f) => f.severity === s).length;
  return [
    count("high") + " high, " + count("medium") + " medium, " + count("low") + " low open",
    ...open.map((f) => f.id + " [" + f.severity + "] " + f.note),
    count("high") ? "fix high findings first" : "ready to publish"
  ];
}
const findings = [
  { id: "F3", severity: "low", status: "open", note: "inconsistent button labels" },
  { id: "F1", severity: "high", status: "fixed", note: "XSS in comment list" },
  { id: "F4", severity: "medium", status: "open", note: "no loading state on save" },
  { id: "F2", severity: "high", status: "open", note: "API key in client bundle" },
  { id: "F5", severity: "low", status: "wontfix", note: "IE11 layout" }
];
console.log(summarise(findings).join("\n"));
