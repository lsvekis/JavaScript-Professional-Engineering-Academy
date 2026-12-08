const lock = { "chart-lib": "3.2.4", "math-kit": "1.0.2", "locale-data": "5.1.0" };
const advisories = [
  { pkg: "math-kit", below: "1.0.5", severity: "high", title: "Prototype pollution in merge()" },
  { pkg: "locale-data", below: "4.0.0", severity: "low", title: "Slow regular expression" }
];
const lower = (a, b) => { const x = a.split(".").map(Number), y = b.split(".").map(Number); for (let i = 0; i < 3; i++) if (x[i] !== y[i]) return x[i] < y[i]; return false; };
const found = advisories.filter((a) => lock[a.pkg] && lower(lock[a.pkg], a.below));
for (const a of found) console.log(a.severity.toUpperCase() + " " + a.pkg + "@" + lock[a.pkg] + ": " + a.title + " (fix: >= " + a.below + ")");
console.log(found.length + " vulnerable package(s)");
