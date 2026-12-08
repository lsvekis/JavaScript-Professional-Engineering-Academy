function bundleOrder(modules, entry) {
  const order = [], seen = new Set();
  const visit = (name) => {
    if (!(name in modules)) throw new Error("Missing module " + name);
    if (seen.has(name)) return;
    seen.add(name);
    for (const dep of modules[name]) visit(dep);
    order.push(name);
  };
  visit(entry);
  return order;
}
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
