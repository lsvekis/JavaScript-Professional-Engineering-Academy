const graph = {
  "main.js": ["cart.js", "user.js"],
  "cart.js": ["pricing.js"],
  "pricing.js": ["user.js"],
  "user.js": ["cart.js"]
};
function findCycle(graph) {
  const visiting = new Set(), done = new Set();
  function visit(node, path) {
    if (visiting.has(node)) return [...path.slice(path.indexOf(node)), node];
    if (done.has(node)) return null;
    visiting.add(node);
    for (const dep of graph[node] || []) {
      const cycle = visit(dep, [...path, node]);
      if (cycle) return cycle;
    }
    visiting.delete(node);
    done.add(node);
    return null;
  }
  for (const node of Object.keys(graph)) { const c = visit(node, []); if (c) return c; }
  return null;
}
console.log(findCycle(graph).join(" -> "));
graph["user.js"] = [];
console.log(findCycle(graph));
