function loadOrder(graph) {
  const done = new Set(), visiting = new Set(), order = [];
  function visit(file, path) {
    if (done.has(file)) return;
    if (visiting.has(file)) {
      const cycle = [...path.slice(path.indexOf(file)), file];
      throw new Error("Circular import: " + cycle.join(" -> "));
    }
    visiting.add(file);
    for (const dep of graph[file] || []) visit(dep, [...path, file]);
    visiting.delete(file);
    done.add(file);
    order.push(file);
  }
  for (const file of Object.keys(graph)) visit(file, []);
  return order;
}
const graph = {
  "main.js": ["ui.js", "api.js"],
  "ui.js": ["logic.js", "format.js"],
  "api.js": ["format.js"],
  "logic.js": [],
  "format.js": []
};
console.log(loadOrder(graph).join(", "));
