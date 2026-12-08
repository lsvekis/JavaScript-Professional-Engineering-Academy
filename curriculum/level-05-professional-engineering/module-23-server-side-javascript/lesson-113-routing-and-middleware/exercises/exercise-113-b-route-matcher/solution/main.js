function matchRoute(pattern, path) {
  const keys = [];
  const source = pattern.replace(/:(\w+)/g, (_, k) => { keys.push(k); return "([^/]+)"; }).replace(/\*$/, () => { keys.push("*"); return "(.*)"; });
  const clean = path.length > 1 ? path.replace(/\/$/, "") : path;
  const m = clean.match(new RegExp("^" + source + "$"));
  return m ? Object.fromEntries(keys.map((k, i) => [k, decodeURIComponent(m[i + 1])])) : null;
}
console.log(JSON.stringify(matchRoute("/products/:id", "/products/42")));
console.log(JSON.stringify(matchRoute("/files/*", "/files/docs/2026/report.pdf")));
console.log(JSON.stringify(matchRoute("/products/:id", "/products/42/reviews")));
