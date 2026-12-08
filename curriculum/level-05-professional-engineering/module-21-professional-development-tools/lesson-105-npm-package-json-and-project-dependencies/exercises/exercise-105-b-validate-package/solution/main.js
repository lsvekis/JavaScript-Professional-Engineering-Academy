function validatePackage(pkg) {
  const problems = [];
  if (!/^(@[a-z0-9-._]+\/)?[a-z0-9-._]+$/.test(pkg.name || "")) problems.push("name must be lowercase with no spaces");
  if (!/^\d+\.\d+\.\d+$/.test(pkg.version || "")) problems.push("version must be MAJOR.MINOR.PATCH");
  if (!(pkg.scripts ?? {}).test) problems.push("missing test script");
  if ("eslint" in (pkg.dependencies ?? {})) problems.push("eslint belongs in devDependencies");
  return problems;
}
const good = { name: "@academy/task-cli", version: "1.2.0", scripts: { test: "node --test" }, dependencies: {}, devDependencies: { eslint: "^9.0.0" } };
const bad = { name: "Task CLI", version: "1.2", scripts: {}, dependencies: { eslint: "^9.0.0" } };
console.log(validatePackage(good));
console.log(validatePackage(bad));
