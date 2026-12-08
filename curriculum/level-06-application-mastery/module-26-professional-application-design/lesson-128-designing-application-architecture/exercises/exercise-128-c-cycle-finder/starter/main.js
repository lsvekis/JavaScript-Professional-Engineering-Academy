// findCycle(graph) where graph is { module: [imports] } returns the first cycle found as "a -> b -> c -> a",
// or null when there is none. Visit modules in object order and imports in array order (depth-first search).
const graph = { app: ["orders", "ui"], orders: ["billing"], billing: ["customers"], customers: ["orders"], ui: [] };
console.log(findCycle(graph));
console.log(findCycle({ a: ["b"], b: ["c"], c: [] }));
