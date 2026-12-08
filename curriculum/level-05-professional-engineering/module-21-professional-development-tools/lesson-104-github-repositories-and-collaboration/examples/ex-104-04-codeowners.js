const rules = [["*", "@team-leads"], ["/web/", "@frontend"], ["*.test.js", "@qa"], ["/web/payments/", "@payments"]];
function owners(path) {
  let match = null;
  for (const [pattern, who] of rules) {
    const ok = pattern === "*" || (pattern.startsWith("/") && pattern.endsWith("/") ? ("/" + path).startsWith(pattern) : pattern.startsWith("*") ? path.endsWith(pattern.slice(1)) : path === pattern);
    if (ok) match = who;
  }
  return match;
}
for (const p of ["README.md", "web/cart.js", "web/cart.test.js", "web/payments/card.js"]) console.log(p.padEnd(22) + owners(p));
