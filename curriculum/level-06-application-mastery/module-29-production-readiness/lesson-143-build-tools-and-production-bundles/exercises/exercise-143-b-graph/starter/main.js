// bundleOrder(modules, entry) returns module names so each module comes after everything it imports
// (dependencies first, depth-first in import order), each once. Throw Error("Missing module <name>")
// when an import names a module that does not exist.
const modules = {
  "main.js": ["router.js", "store.js"],
  "router.js": ["utils.js"],
  "store.js": ["utils.js", "api.js"],
  "api.js": [],
  "utils.js": [],
  "unused.js": ["utils.js"]
};
console.log(bundleOrder(modules, "main.js"));
try { bundleOrder({ "a.js": ["b.js"] }, "a.js"); } catch (e) { console.log(e.message); }
