const pkg = { dependencies: { "chart-lib": "^3.2.1", "date-tools": "~2.30.0", "icon-set": "1.4.0" } };
const installed = { "chart-lib": "3.2.4", "date-tools": "2.30.1", "icon-set": "1.4.0" };
const available = {
  "chart-lib": ["3.2.4", "3.6.0", "4.1.0"],
  "date-tools": ["2.30.1", "2.30.3", "2.31.0"],
  "icon-set": ["1.4.0", "1.5.0"]
};
const parse = (v) => v.split(".").map(Number);
const compare = (a, b) => { const x = parse(a), y = parse(b); return x[0] - y[0] || x[1] - y[1] || x[2] - y[2]; };
function satisfies(version, range) {
  const kind = range[0];
  if (kind !== "^" && kind !== "~") return compare(version, range) === 0;
  const base = range.slice(1), v = parse(version), b = parse(base);
  if (compare(version, base) < 0) return false;
  if (kind === "~") return v[0] === b[0] && v[1] === b[1];
  return b[0] > 0 ? v[0] === b[0] : v[0] === 0 && v[1] === b[1];
}
let updatable = 0;
for (const [name, range] of Object.entries(pkg.dependencies)) {
  const sorted = [...available[name]].sort(compare);
  const wanted = sorted.filter((v) => satisfies(v, range)).at(-1);
  const latest = sorted.at(-1);
  if (compare(wanted, installed[name]) > 0) updatable++;
  console.log(name + ": current " + installed[name] + ", wanted " + wanted + ", latest " + latest);
}
console.log(updatable + " package(s) can be updated without changing package.json");
