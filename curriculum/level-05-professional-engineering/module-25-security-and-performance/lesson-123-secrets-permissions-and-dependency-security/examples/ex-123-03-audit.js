const audit = [
  { name: "minimist", severity: "critical", via: "mkdirp > minimist", dev: true, fixAvailable: true },
  { name: "semver", severity: "moderate", via: "semver", dev: false, fixAvailable: true },
  { name: "express", severity: "high", via: "express", dev: false, fixAvailable: true },
  { name: "ansi-regex", severity: "low", via: "chalk > ansi-regex", dev: true, fixAvailable: false }
];
const rank = { critical: 4, high: 3, moderate: 2, low: 1 };
const sorted = [...audit].sort((a, b) => Number(a.dev) - Number(b.dev) || rank[b.severity] - rank[a.severity]);
for (const f of sorted) console.log((f.dev ? "dev " : "prod") + "  " + f.severity.padEnd(8) + " " + f.name.padEnd(10) + " via " + f.via + (f.fixAvailable ? "" : "  (no fix yet)"));
