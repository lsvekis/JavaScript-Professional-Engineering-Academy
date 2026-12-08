const registry = {
  "chart-lib": ["color-utils", "math-kit"],
  "color-utils": ["math-kit"],
  "math-kit": [],
  "date-tools": ["locale-data"],
  "locale-data": []
};
function allDependencies(name, seen = new Set()) {
  for (const dep of registry[name]) {
    if (!seen.has(dep)) { seen.add(dep); allDependencies(dep, seen); }
  }
  return seen;
}
for (const top of ["chart-lib", "date-tools"]) console.log(top + " brings: " + [...allDependencies(top)].join(", "));
const installed = new Set(["chart-lib", "date-tools", ...allDependencies("chart-lib"), ...allDependencies("date-tools")]);
console.log("packages installed: " + installed.size);
