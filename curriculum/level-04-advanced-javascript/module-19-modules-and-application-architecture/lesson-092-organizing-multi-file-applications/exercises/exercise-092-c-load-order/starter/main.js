// loadOrder(graph) returns the files in an order where every file comes after the files it imports
// (a topological sort). Visit files in the order of Object.keys and their imports in listed order.
// If there is a cycle, throw Error("Circular import: a.js -> b.js -> a.js").
const graph = {
  "main.js": ["ui.js", "api.js"],
  "ui.js": ["logic.js", "format.js"],
  "api.js": ["format.js"],
  "logic.js": [],
  "format.js": []
};
console.log(loadOrder(graph).join(", "));
