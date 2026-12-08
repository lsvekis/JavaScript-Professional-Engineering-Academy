function compile(pattern) {
  const names = [];
  const re = new RegExp("^" + pattern.replace(/:(\w+)/g, (_, n) => { names.push(n); return "([^/]+)"; }) + "$");
  return (path) => { const m = path.match(re); return m && Object.fromEntries(names.map((n, i) => [n, decodeURIComponent(m[i + 1])])); };
}
const routes = [["GET", "/products", "list"], ["GET", "/products/:id", "read"], ["GET", "/users/:userId/orders/:orderId", "order"]].map(([m, p, name]) => ({ m, match: compile(p), name }));
function find(method, path) {
  for (const r of routes) { const params = r.method === undefined && r.m === method && r.match(path); if (params) return r.name + " " + JSON.stringify(params); }
  return "no route";
}
console.log(find("GET", "/products"));
console.log(find("GET", "/products/42"));
console.log(find("GET", "/users/7/orders/a%20b"));
console.log(find("POST", "/products/42"));
