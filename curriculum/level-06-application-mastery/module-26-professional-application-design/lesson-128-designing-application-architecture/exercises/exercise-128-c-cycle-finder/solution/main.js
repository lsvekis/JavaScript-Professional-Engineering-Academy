function findCycle(graph) {
  const done = new Set();
  function visit(node, path) {
    if (path.includes(node)) return [...path.slice(path.indexOf(node)), node].join(" -> ");
    if (done.has(node)) return null;
    for (const next of graph[node] || []) { const c = visit(next, [...path, node]); if (c) return c; }
    done.add(node);
    return null;
  }
  for (const node of Object.keys(graph)) { const c = visit(node, []); if (c) return c; }
  return null;
}
const graph = { app: ["orders", "ui"], orders: ["billing"], billing: ["customers"], customers: ["orders"], ui: [] };
console.log(findCycle(graph));
console.log(findCycle({ a: ["b"], b: ["c"], c: [] }));
