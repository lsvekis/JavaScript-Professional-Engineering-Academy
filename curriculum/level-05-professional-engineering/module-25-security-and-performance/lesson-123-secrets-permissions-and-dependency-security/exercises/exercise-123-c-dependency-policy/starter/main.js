// checkPolicy(pkg, lock) returns a list of problems (strings) in this order:
//   1. for each dependency in pkg.dependencies whose range starts with "*" or is "latest": "<name>: unpinned range <range>"
//   2. for each package in lock (an object name -> { version, license, hasInstallScript }):
//        license not in ["MIT", "ISC", "Apache-2.0", "BSD-3-Clause"]  -> "<name>: license <license> needs review"
//        hasInstallScript true                                       -> "<name>: runs an install script"
//   3. if pkg.scripts has no "audit" script: "missing audit script"
const pkg = { dependencies: { express: "^4.21.0", leftpad: "*", chalk: "latest" }, scripts: { test: "node --test" } };
const lock = { express: { version: "4.21.1", license: "MIT" }, leftpad: { version: "1.0.0", license: "WTFPL" }, sharp: { version: "0.33.0", license: "Apache-2.0", hasInstallScript: true } };
for (const p of checkPolicy(pkg, lock)) console.log(p);
