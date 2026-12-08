function checkPolicy(pkg, lock) {
  const problems = [];
  for (const [name, range] of Object.entries(pkg.dependencies || {})) if (range.startsWith("*") || range === "latest") problems.push(name + ": unpinned range " + range);
  const OK = ["MIT", "ISC", "Apache-2.0", "BSD-3-Clause"];
  for (const [name, info] of Object.entries(lock)) {
    if (!OK.includes(info.license)) problems.push(name + ": license " + info.license + " needs review");
    if (info.hasInstallScript) problems.push(name + ": runs an install script");
  }
  if (!(pkg.scripts && pkg.scripts.audit)) problems.push("missing audit script");
  return problems;
}
const pkg = { dependencies: { express: "^4.21.0", leftpad: "*", chalk: "latest" }, scripts: { test: "node --test" } };
const lock = { express: { version: "4.21.1", license: "MIT" }, leftpad: { version: "1.0.0", license: "WTFPL" }, sharp: { version: "0.33.0", license: "Apache-2.0", hasInstallScript: true } };
for (const p of checkPolicy(pkg, lock)) console.log(p);
