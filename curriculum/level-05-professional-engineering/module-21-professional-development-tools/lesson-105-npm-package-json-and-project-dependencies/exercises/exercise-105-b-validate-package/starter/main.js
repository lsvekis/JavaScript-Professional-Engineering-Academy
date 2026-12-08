// validatePackage(pkg) returns problems:
//  - "name must be lowercase with no spaces" (allowed: a-z, 0-9, -, ., _ ; optional @scope/ prefix)
//  - "version must be MAJOR.MINOR.PATCH"
//  - "missing test script"
//  - "eslint belongs in devDependencies" when eslint is in dependencies
const good = { name: "@academy/task-cli", version: "1.2.0", scripts: { test: "node --test" }, dependencies: {}, devDependencies: { eslint: "^9.0.0" } };
const bad = { name: "Task CLI", version: "1.2", scripts: {}, dependencies: { eslint: "^9.0.0" } };
console.log(validatePackage(good));
console.log(validatePackage(bad));
